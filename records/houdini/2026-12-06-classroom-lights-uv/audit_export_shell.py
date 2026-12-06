exec(r'''
import hou, numpy as np, hashlib, os, json, datetime
root = hou.node('/obj/classroom_generator/geo1')
if root is None:
    raise RuntimeError('找不到教室 geo1。')
uvin, out, pack, rop = [root.node(s) for s in
    ('ROOM_UV_ANIM_INPUT', 'ROOM_UV_ANIM_OUT', 'pack1', 'rop_alembic1')]
if any(n is None for n in (uvin, out, pack, rop)):
    raise RuntimeError('缺少教室 UV 或 Alembic 导出节点。')
frame = hou.frame()
flags = [(n, n.isDisplayFlagSet(), n.isRenderFlagSet())
         for n in root.children() if isinstance(n, hou.SopNode)]
temporary = None
report = {'original_frame': frame, 'frames': [], 'warnings': [], 'failures': []}
expected_uv_hash = '64262e18bb543588ce5a157261d04d77bd45df9fa2cb28af75c23818f70802b3'

def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def cook(n):
    try:
        n.cook(force=True)
    except Exception as exc:
        raise RuntimeError(n.path() + '\n' + ('\n'.join(n.errors()) or str(exc))) from None
    require(not n.errors(), n.path() + '\n' + '\n'.join(n.errors()))
    for warning in n.warnings():
        text = n.name() + '：' + warning
        if text not in report['warnings']:
            report['warnings'].append(text)
    return n.geometry()

def P(g):
    p = np.frombuffer(g.pointFloatAttribValuesAsString('P'), dtype=np.float32).reshape(-1, 3).copy()
    require(np.isfinite(p).all(), '模型位置含 NaN/Inf。')
    return p

def fingerprint(g, use_ids=True):
    uv = g.findVertexAttrib('uv')
    require(uv is not None and uv.size() == 3, '缺少三分量顶点 UV。')
    h = hashlib.sha256()
    outside = 0
    for p in g.prims():
        vs = p.vertices()
        require(len(vs) >= 3, '出现少于三个角点的面：' + str(p.number()))
        h.update(np.asarray([len(vs)], dtype='<i8').tobytes())
        if use_ids:
            h.update(np.asarray([v.point().number() for v in vs], dtype='<i8').tobytes())
        a = np.asarray([v.attribValue(uv) for v in vs], dtype='<f4')
        require(np.isfinite(a).all(), 'UV 含 NaN/Inf，面号：' + str(p.number()))
        outside += int(np.any((a[:, :2] < -1e-5) | (a[:, :2] > 1.00001), axis=1).sum())
        a[a == 0] = 0
        h.update(a.tobytes())
    require(outside == 0, '发现 UV 越出 0—1 的角点：' + str(outside))
    return h.hexdigest()

def compare_payload(a, b):
    ap, bp = a.prims(), b.prims()
    require(len(ap) == len(bp), 'Pack 解包后的面数与最终输出不同。')
    au, bu = a.findVertexAttrib('uv'), b.findVertexAttrib('uv')
    require(au is not None and bu is not None, 'Pack 内部丢失顶点 UV。')
    an, bn = a.findVertexAttrib('N'), b.findVertexAttrib('N')
    require(an is None or bn is not None, 'Pack 内部丢失顶点法线。')
    for pa, pb in zip(ap, bp):
        av, bv = pa.vertices(), pb.vertices()
        require(len(av) == len(bv), 'Pack 解包后的面角点数不同。')
        aa = np.asarray([tuple(v.point().position()) for v in av])
        bb = np.asarray([tuple(v.point().position()) for v in bv])
        require(np.allclose(aa, bb, atol=2e-6, rtol=0), 'Pack 内部位置或面绕序发生变化。')
        aa = np.asarray([v.attribValue(au) for v in av])
        bb = np.asarray([v.attribValue(bu) for v in bv])
        require(np.allclose(aa, bb, atol=1e-7, rtol=0), 'Pack 内部 UV 与最终输出不同。')
        if an is not None:
            require(np.allclose([v.attribValue(an) for v in av], [v.attribValue(bn) for v in bv], atol=2e-5, rtol=0), 'Pack 内部法线发生变化。')
    for name in ('shop_materialpath', 'material_name'):
        if a.findPrimAttrib(name) is not None:
            require(b.findPrimAttrib(name) is not None and a.primStringAttribValues(name) == b.primStringAttribValues(name), 'Pack 内部材质丢失或次序改变：' + name)

try:
    source, reference = uvin.input(0), uvin.input(1)
    require(source is not None and reference is not None, 'UV 输入接线不完整。')
    require(pack.input(0) == out, 'pack1 未直接连接 ROOM_UV_ANIM_OUT，请核对导出源。')
    export_source = rop.input(0)
    if rop.parm('use_sop_path') is not None and rop.parm('use_sop_path').eval():
        export_source = rop.node(rop.parm('sop_path').evalAsString())
    require(export_source == pack, 'Alembic 实际导出源不是 pack1。')
    require(not pack.isBypassed() and not pack.isHardLocked(), 'pack1 被旁路或锁定，可能是旧数据。')
    for n in (uvin, out):
        require(not n.isBypassed() and not n.isHardLocked(), n.name() + ' 被旁路或锁定。')
        require('PAPER_GAP_125_V2' in n.parm('python').evalAsString(), '纸张保护代码标记缺失。')
    require(fingerprint(cook(reference)) == expected_uv_hash, '当前 UV 参考与已经核验的缓存不一致。')
    report['export_node'] = rop.path()
    report['export_file'] = rop.parm('filename').evalAsString()
    print('检查导出：', report['export_file'])
    if os.path.isfile(report['export_file']):
        report['existing_export_modified'] = datetime.datetime.fromtimestamp(os.path.getmtime(report['export_file'])).isoformat()
        print('磁盘现有导出文件修改时间：', report['existing_export_modified'])
    print('本次不重导出；通过检查后仍需重新导出文件，再导入 UE。')
    print('已核验缓存的逐面角 UV 指纹一致。')
    matrix = np.asarray(root.worldTransform().asTuple(), dtype=float).reshape(4, 4)
    det = float(np.linalg.det(matrix[:3, :3]))
    require(np.isfinite(matrix).all() and abs(det) > 1e-12, '物体世界变换无效或有零缩放。')
    report['object_world_transform'] = matrix.tolist()
    if det < 0:
        report['warnings'].append('物体存在镜像/负缩放，需在 UE 检查面朝向及导入变换。')
    if rop.parm('save_attributes') is not None:
        require(bool(rop.parm('save_attributes').eval()), 'Alembic 的 Save Attributes 被关闭。')
    pattern = rop.parm('vertexAttributes').evalAsString() if rop.parm('vertexAttributes') else '*'
    if pattern.strip() not in ('*', 'uv N', 'N uv'):
        report['warnings'].append('Alembic 顶点属性过滤为 ' + pattern + '，需要确认包含 uv 和 N。')
    if rop.parm('facesets') is not None and rop.parm('facesets').evalAsString() in ('no', 'none', 'off'):
        report['warnings'].append('Alembic 面分组导出被关闭，UE 材质分区需要核对。')

    frames = {float(frame)}
    if rop.parm('f1') is not None and rop.parm('f2') is not None:
        start, stop = rop.parm('f1').eval(), rop.parm('f2').eval()
        mode = rop.parm('trange').evalAsString() if rop.parm('trange') else ''
        if mode not in ('off', 'current'):
            frames.update((float(start), float(stop), float(int((start + stop) / 2))))
    report['sampled_frames'] = sorted(frames)
    print('抽查帧：', report['sampled_frames'])
    temporary = root.createNode('unpack', '__ROOM_UV_AUDIT_UNPACK', run_init_scripts=False)
    temporary.setInput(0, pack)
    first = None
    for f in sorted(frames):
        hou.setFrame(f)
        raw = cook(source)
        fixed = cook(uvin)
        ref = cook(reference)
        require(np.array_equal(P(raw), P(fixed)), 'UV 输入阶段意外移动了模型。')
        require(fingerprint(fixed) == fingerprint(ref), 'UV 输入没有按参考逐面角复制。')
        before = cook(out.input(0)).freeze()
        final = cook(out).freeze()
        final_hash = fingerprint(final)
        delta_attr = before.findPointAttrib('wp_gap_delta')
        require(delta_attr is not None, '最终输出前纸张位移属性丢失。')
        delta = np.frombuffer(before.pointFloatAttribValuesAsString('wp_gap_delta'), dtype=np.float32).reshape(-1, 3)
        require(np.isfinite(delta).all(), '纸张位移包含无效数值。')
        require(np.any(delta != 0), '纸张间距位移为空。')
        expected = P(before) + delta
        actual = P(final)
        require(expected.shape == actual.shape and np.allclose(expected, actual, atol=2e-6, rtol=0), '最终位置与原模型加纸张位移不一致。')
        normal = final.findVertexAttrib('N')
        if normal is None:
            report['warnings'].append('第 ' + str(f) + ' 帧没有顶点法线，需要核对导入时法线设置。')
        else:
            ns = np.frombuffer(final.vertexFloatAttribValuesAsString('N'), dtype=np.float32)
            require(np.isfinite(ns).all(), '最终顶点法线包含 NaN/Inf。')
        require(final.findPrimAttrib('shop_materialpath') is not None, '最终输出缺少材质路径。')
        materials = final.primStringAttribValues('shop_materialpath')
        require(all(s.strip() for s in materials), '最终输出存在未分配材质的面。')
        require('uvquickshade' not in ' '.join(materials).lower(), '最终材质路径中仍有 UV 棋盘格预览材质。')
        info = str(final.findVertexAttrib('uv').typeInfo())
        if 'texture' not in info.lower():
            report['warnings'].append('UV 类型为 ' + info + '，需确认 Alembic 会识别为纹理坐标。')
        packed = cook(pack)
        payload = cook(temporary)
        compare_payload(final, payload)
        material_hash = hashlib.sha256(json.dumps(list(materials), ensure_ascii=False).encode()).hexdigest()
        state = (final_hash, material_hash)
        if first is None:
            first = state
        elif state != first:
            report['warnings'].append('第 ' + str(f) + ' 帧的最终拓扑、UV 或材质面序与首个抽查帧不同；需确认动画导入设置。')
        row = {'frame': f, 'points': int(final.intrinsicValue('pointcount')),
               'faces': len(final.prims()), 'materials': len(set(materials)),
               'paper_points': int(np.any(delta != 0, axis=1).sum()),
               'pack_payload_matches': True, 'uv_topology_hash': final_hash}
        report['frames'].append(row)
        print('通过：帧', f, '；面数', row['faces'], '；材质', row['materials'], '；Pack 内模型位置/UV/法线/材质一致。')
except Exception as exc:
    report['failures'].append(str(exc))
    print('【未通过】' + str(exc))
finally:
    if temporary is not None:
        try:
            temporary.destroy()
        except Exception as exc:
            report['failures'].append('临时检查节点清理失败：' + str(exc))
    try:
        hou.setFrame(frame)
    except Exception as exc:
        report['failures'].append('恢复原帧失败：' + str(exc))
    for n, d, r in flags:
        if d:
            n.setDisplayFlag(True)
        if r:
            n.setRenderFlag(True)
    report['warnings'] = list(dict.fromkeys(report['warnings']))
    report['houdini_sample_checks_passed'] = not report['failures']
    print('\n========== 检查结果 ==========')
    print('失败：', len(report['failures']), '；待确认：', len(report['warnings']))
    for warning in report['warnings']:
        print('【待确认】' + warning)
    if not report['failures'] and not report['warnings']:
        print('Houdini 抽查及导出输入检查通过。')
    elif not report['failures']:
        print('主要数据检查通过，以上待确认项仍需查看。')
    print('已恢复原时间和显示；临时解包节点已删除；未改参数/接线，未导出或覆盖资产。')
    print('这是 Houdini 端抽查，不等同于 UE 导入及整段动画已验收。')
    try:
        folder = os.path.join(hou.text.expandString('$HIP'), 'uv_audit_reports')
        os.makedirs(folder, exist_ok=True)
        filename = os.path.join(folder, 'room_uv_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f') + '.json')
        with open(filename, 'w', encoding='utf-8') as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2)
        print('检查报告：' + filename)
    except Exception as exc:
        print('报告未写出：' + str(exc))
''')
