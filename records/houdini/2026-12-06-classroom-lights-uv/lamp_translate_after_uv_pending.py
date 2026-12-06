exec(r'''
import hou, numpy as np, hashlib, json, os, datetime
root = hou.node('/obj/classroom_generator/geo1')
if root is None:
    raise RuntimeError('找不到教室 geo1。')
uvin, tag, out, lamp, lamps = [root.node(n) for n in
    ('ROOM_UV_ANIM_INPUT', 'ROOM_UV_TAG_AS_TEXTURE', 'ROOM_UV_ANIM_OUT', 'transform1', 'fuse3')]
if any(n is None for n in (uvin, tag, out, lamp, lamps)):
    raise RuntimeError('与已核验工程的节点不同，未修改。')
if root.node('ROOM_LIGHT_TRANSLATE_AFTER_UV') is not None:
    raise RuntimeError('位置控制已存在，请调 ROOM_LIGHT_TRANSLATE_AFTER_UV 的“灯位置 Z”，不要重复安装。')
if tag.input(0) != uvin or uvin.input(1) is None:
    raise RuntimeError('UV 接线不同，未修改。')
z = lamp.parm('tz')
if z.keyframes():
    raise RuntimeError('原灯 Z 已有表达式或动画，停止以保护关键帧。')
old_z, old_lock = z.eval(), z.isLocked()
base_z = 0.30099998926743865
if abs(old_z - base_z) < 1e-6:
    raise RuntimeError('原灯已经在成功基准位置；没有本次待转移的 Z 位移。')
expected_slots = ('ROOM_AC', 'ROOM_Blackboard', 'ROOM_Books', 'ROOM_Ceiling',
    'ROOM_Curtain', 'ROOM_Floor', 'ROOM_Glass', 'ROOM_LampShade', 'ROOM_LampTube',
    'ROOM_Metal', 'ROOM_Paper', 'ROOM_Speaker', 'ROOM_Tape', 'ROOM_Walls',
    'ROOM_Windows', 'ROOM_Wood', 'WALL_BOARD_01', 'WALL_BOARD_02')
codes = {n.path(): n.parm('python').evalAsString() for n in (uvin, out)}
links = [(n, i) for n in root.children() for i, src in enumerate(n.inputs()) if src == tag]
if not links:
    raise RuntimeError('UV 类型节点没有后续接线，未修改。')
flags = [(n, n.isDisplayFlagSet(), n.isRenderFlagSet()) for n in root.children() if isinstance(n, hou.SopNode)]

def cook(n):
    try:
        n.cook(force=True)
    except Exception as exc:
        raise RuntimeError(n.path() + '\n' + ('\n'.join(n.errors()) or str(exc))) from None
    if n.errors():
        raise RuntimeError(n.path() + '\n' + '\n'.join(n.errors()))
    return n.geometry().freeze()

def P(g):
    a = np.frombuffer(g.pointFloatAttribValuesAsString('P'), dtype=np.float32).reshape(-1, 3).copy()
    if not np.isfinite(a).all():
        raise RuntimeError('位置中有无效数值。')
    return a

def uvhash(g):
    a = g.findVertexAttrib('uv')
    if a is None:
        raise RuntimeError('缺少顶点 UV。')
    h = hashlib.sha256()
    for p in g.prims():
        vs = p.vertices()
        h.update(np.asarray([len(vs)], dtype='<i8').tobytes())
        h.update(np.asarray([v.point().number() for v in vs], dtype='<i8').tobytes())
        uv = np.asarray([v.attribValue(a) for v in vs], dtype='<f4')
        if not np.isfinite(uv).all():
            raise RuntimeError('UV 中有无效数值。')
        uv[uv == 0] = 0
        h.update(uv.tobytes())
    return h.hexdigest()

def verify_materials(g):
    if g.findPrimAttrib('material_name') is None or g.findPrimAttrib('shop_materialpath') is None:
        raise RuntimeError('缺少正式材质名称或路径。')
    labels, paths = g.primStringAttribValues('material_name'), g.primStringAttribValues('shop_materialpath')
    if set(labels) != set(expected_slots):
        raise RuntimeError('最终材质分类与原 18 槽不同：缺少 ' + str(set(expected_slots)-set(labels)) + '；新增 ' + str(set(labels)-set(expected_slots)))
    seen = set()
    for name in expected_slots:
        group = g.findPrimGroup(name)
        if group is None or not group.prims():
            raise RuntimeError('缺少材质面组：' + name)
        for p in group.prims():
            i = p.number()
            if i in seen or labels[i] != name or paths[i].rsplit('/', 1)[-1] != name:
                raise RuntimeError('材质面归属不一致：' + name + '，面 ' + str(i))
            seen.add(i)
    if len(seen) != len(g.prims()):
        raise RuntimeError('有面没有对应原 18 槽中的材质组。')

def nonlamp_hash(g):
    uv = g.findVertexAttrib('uv')
    labels = g.primStringAttribValues('material_name')
    paths = g.primStringAttribValues('shop_materialpath')
    rows = []
    for p in g.prims():
        i = p.number()
        if labels[i] in ('ROOM_LampShade', 'ROOM_LampTube'):
            continue
        corners = tuple(tuple(v.point().position()) + tuple(v.attribValue(uv)) for v in p.vertices())
        corners = min(corners[k:] + corners[:k] for k in range(len(corners)))
        row = labels[i].encode() + b'\0' + paths[i].encode() + b'\0'
        a = np.asarray(corners, dtype='<f4').copy()
        a[a == 0] = 0
        row += a.tobytes()
        rows.append(hashlib.sha256(row).digest())
    return hashlib.sha256(b''.join(sorted(rows))).hexdigest()

folder = os.path.join(hou.text.expandString('$HIP'), 'light_move_backups')
os.makedirs(folder, exist_ok=True)
backup = os.path.join(folder, 'defer_lamp_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f') + '.json')
with open(backup, 'w', encoding='utf-8') as f:
    json.dump({'original_source_Z': old_z, 'original_lock': old_lock,
        'baseline_Z': base_z, 'reference': uvin.input(1).path(),
        'original_code': codes, 'expected_UE_material_slots': list(expected_slots),
        'connections': [(n.path(), i, tag.path()) for n, i in links]}, f, ensure_ascii=False, indent=2)
mode = hou.updateModeSetting()
new = None
with hou.undos.group('灯位移放到 UV 后，保护原材质与其他模型'):
    try:
        hou.setUpdateMode(hou.updateMode.AutoUpdate)
        desired = P(cook(lamps))
        z.lock(False)
        z.set(base_z)
        baseline_lamps = P(cook(lamps))
        if desired.shape != baseline_lamps.shape:
            raise RuntimeError('纯位移前后的灯源点数不同，停止。')
        delta = desired - baseline_lamps
        shift = delta.mean(axis=0)
        if not np.allclose(delta, shift, atol=2e-6, rtol=0):
            raise RuntimeError('灯源不是统一平移，不能用本次 Z 控制安全转移。')
        axis = np.round(shift / (old_z - base_z), 6)
        axis[np.abs(axis) < 1e-5] = 0
        base = cook(tag)
        expected_hash = '64262e18bb543588ce5a157261d04d77bd45df9fa2cb28af75c23818f70802b3'
        if uvhash(base) != expected_hash:
            raise RuntimeError('恢复上次成功基准后，UV 仍不对应已核验参考。')
        before_final = cook(out)
        verify_materials(before_final)
        protected = nonlamp_hash(before_final)
        group_order = tuple(g.name() for g in before_final.primGroups())
        g = base.findPrimGroup('ROOM_Lights')
        if g is None or not g.prims():
            raise RuntimeError('缺少 ROOM_Lights 分组。')
        faces = {p.number() for p in g.prims()}
        ids = {v.point().number() for p in g.prims() for v in p.vertices()}
        others = {v.point().number() for p in base.prims() if p.number() not in faces for v in p.vertices()}
        if ids & others:
            raise RuntimeError('灯与其他部件共用点，停止。')
        new = root.createNode('xform', 'ROOM_LIGHT_TRANSLATE_AFTER_UV')
        new.setInput(0, tag)
        new.parm('group').set('ROOM_Lights')
        new.parm('attribs').set('P')
        ptg = new.parmTemplateGroup()
        ptg.append(hou.FloatParmTemplate('lamp_z', '灯位置 Z（原 Translate Z）', 1, default_value=(old_z,), min=-1, max=1))
        new.setParmTemplateGroup(ptg)
        for p, coefficient in zip(('tx', 'ty', 'tz'), axis):
            new.parm(p).setExpression('%.17g * (ch("lamp_z") - %.17g)' % (coefficient, base_z), hou.exprLanguage.Hscript)
        new.setUserData('lamp_position_backup', backup)
        new.setPosition(tag.position() + hou.Vector2(2, -1))
        moved = cook(new)
        before_p, after_p = P(base), P(moved)
        mask = np.zeros(len(before_p), dtype=bool)
        mask[list(ids)] = True
        expected = before_p.copy()
        expected[mask] += (axis * (old_z - base_z)).astype(np.float32)
        if not np.array_equal(before_p[~mask], after_p[~mask]) or not np.allclose(after_p[mask], expected[mask], atol=2e-6, rtol=0):
            raise RuntimeError('灯的位移不符或非灯位置改变，停止。')
        if uvhash(moved) != uvhash(base):
            raise RuntimeError('新增位移节点改变了 UV 或点面序，停止。')
        for n, i in links:
            n.setInput(i, new)
        final = cook(out)
        verify_materials(final)
        if nonlamp_hash(final) != protected:
            raise RuntimeError('下游减面对其他模型有联动；非灯几何/UV/材质保护未通过，已停止。')
        if tuple(g.name() for g in final.primGroups()) != group_order:
            raise RuntimeError('最终分组枚举顺序发生变化，已停止。')
        for path, code in codes.items():
            if hou.node(path).parm('python').evalAsString() != code:
                raise RuntimeError('原 UV 或纸张代码发生变化，停止。')
        z.lock(True)
        out.setDisplayFlag(True)
        print('灯的位置控制已接入：' + new.path())
        print('灯位置 Z =', old_z, '；以后调新节点的“灯位置 Z”，原 transform1.tz 已锁定为 UV 基准。')
        print('当前帧非灯几何、UV、材质面归属与最终分组顺序保护通过。')
        print('原 18 槽名称表已核对；UE 导入后的实际槽位索引仍需对照，不能以本次 Houdini 检查代替。')
        print('未改导出设置，未自动保存 HIP 或导出。备份：' + backup)
    except Exception as exc:
        print('具体失败原因：\n' + str(exc))
        for n, i in links:
            n.setInput(i, tag)
        if new is not None:
            new.destroy()
        z.lock(False)
        z.set(old_z)
        z.lock(old_lock)
        for n, d, r in flags:
            if d:
                n.setDisplayFlag(True)
            if r:
                n.setRenderFlag(True)
        print('已恢复本次原参数和接线；没有改 UV、材质代码或导出设置。')
        raise
    finally:
        hou.setUpdateMode(mode)
''')
