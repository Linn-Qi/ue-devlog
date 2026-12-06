exec(r'''
import hou, os, glob, hashlib, json, datetime
import numpy as np

root = hou.node('/obj/classroom_generator/geo1')
node = root.node('ROOM_UV_ANIM_INPUT') if root else None
end = root.node('ROOM_UV_ANIM_OUT') if root else None
if node is None or end is None:
    raise RuntimeError('找不到教室的 UV 输入或输出节点。')
source, oldref = node.input(0), node.input(1)
if source is None or oldref is None:
    raise RuntimeError('UV 输入接线不完整，未修改。')
if node.isHardLocked() or node.isBypassed() or end.isHardLocked() or end.isBypassed():
    raise RuntimeError('UV 节点被锁定或旁路，未修改。')
codes = {n.path(): n.parm('python').evalAsString() for n in (node, end)}
if any('PAPER_GAP_125_V2' not in s for s in codes.values()):
    raise RuntimeError('纸张保护代码版本不同，未修改。')

sha = '3b058187dd5976df5ca29b75832a6dc79e30fba5e288c00a176435aac5702b4c'
hip = hou.text.expandString('$HIP')
paths = glob.glob(os.path.join(hip, 'uv_reference_updates', '*', 'classroom_updated_lights.bgeo.sc'))
path = None
for candidate in dict.fromkeys(paths):
    if os.path.isfile(candidate):
        with open(candidate, 'rb') as f:
            if hashlib.sha256(f.read()).hexdigest() == sha:
                path = candidate
                break
if path is None:
    raise RuntimeError('未找到之前已核验的 classroom_updated_lights.bgeo.sc，未修改。')

def counts(g):
    return tuple(g.intrinsicValue(k) for k in ('pointcount', 'primitivecount', 'vertexcount'))

def check_corners(a, b, check_uv=False):
    if counts(a) != counts(b):
        raise RuntimeError('点/面/角点数不一致：' + str(counts(a)) + ' / ' + str(counts(b)))
    ua = a.findVertexAttrib('uv') if check_uv else None
    ub = b.findVertexAttrib('uv') if check_uv else None
    if check_uv and (ua is None or ub is None or ua.size() != ub.size()):
        raise RuntimeError('顶点 UV 格式不一致。')
    for pa, pb in zip(a.prims(), b.prims()):
        va, vb = pa.vertices(), pb.vertices()
        if pa.type() != pb.type() or tuple(v.point().number() for v in va) != tuple(v.point().number() for v in vb):
            raise RuntimeError('面角点顺序不同，面号：' + str(pa.number()))
        if check_uv:
            av = np.asarray([v.attribValue(ua) for v in va], dtype=np.float64)
            bv = np.asarray([v.attribValue(ub) for v in vb], dtype=np.float64)
            if not np.isfinite(av).all() or not np.isfinite(bv).all() or not np.allclose(av, bv, atol=1e-7, rtol=0):
                raise RuntimeError('该面的 UV 角点不同，面号：' + str(pa.number()))

def positions(g):
    return np.frombuffer(g.pointFloatAttribValuesAsString('P'), dtype=np.float32).reshape(-1, 3).copy()

def cook(n):
    try:
        n.cook(force=True)
    except Exception as exc:
        detail = '\n'.join(n.errors())
        raise RuntimeError(n.path() + '\n' + (detail or str(exc))) from None
    if n.errors():
        raise RuntimeError(n.path() + '\n' + '\n'.join(n.errors()))

flags = [(n, n.isDisplayFlagSet(), n.isRenderFlagSet())
         for n in root.children() if isinstance(n, hou.SopNode)]
folder = os.path.join(hip, 'light_move_backups')
os.makedirs(folder, exist_ok=True)
backup = os.path.join(folder, 'uv_corner_' + datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f') + '.json')
with open(backup, 'w', encoding='utf-8') as f:
    json.dump({'old_reference': oldref.path(), 'new_reference_file': path,
               'model_input': source.path(), 'original_code': codes,
               'flags': [(n.path(), d, r) for n, d, r in flags]}, f, ensure_ascii=False, indent=2)

mode = hou.updateModeSetting()
created = None
connected = False
with hou.undos.group('按面角接入更新后的灯 UV 参考'):
    try:
        hou.setUpdateMode(hou.updateMode.AutoUpdate)
        cook(source)
        current = source.geometry().freeze()
        cache = hou.Geometry()
        cache.loadFromFile(path)
        check_corners(current, cache)
        for attr in ('name', 'part'):
            if current.findPrimAttrib(attr) is not None and cache.findPrimAttrib(attr) is not None:
                if current.primStringAttribValues(attr) != cache.primStringAttribValues(attr):
                    raise RuntimeError('零件顺序不同：' + attr)
        before = positions(current)
        if not np.isfinite(before).all() or not np.isfinite(positions(cache)).all() or not np.allclose(before, positions(cache), atol=1e-6, rtol=0):
            raise RuntimeError('当前模型位置与已核验的缓存不同，未接入。')

        created = root.createNode('file', 'ROOM_UV_LIGHTS_REFERENCE_V2')
        created.parm('file').set(path)
        cook(created)
        check_corners(created.geometry(), cache, True)
        created.setHardLocked(True)
        created.setUserData('lamp_uv_original_reference', oldref.path())
        created.setUserData('lamp_uv_cache_sha256', sha)
        created.setUserData('lamp_uv_backup', backup)
        created.setComment('按面角核验的更新参考；原参考保留；未重建 UV。')
        created.setPosition(node.position() + hou.Vector2(3, 1))

        node.setInput(1, created)
        connected = True
        cook(node)
        fixed = node.geometry()
        check_corners(fixed, cache, True)
        if not np.array_equal(positions(fixed), before):
            raise RuntimeError('UV 输入节点意外移动了模型。')
        cook(end)
        for npath, code in codes.items():
            if hou.node(npath).parm('python').evalAsString() != code:
                raise RuntimeError('原 UV 代码发生变化。')
        if node.input(0) != source:
            raise RuntimeError('模型输入接线发生变化。')
        end.setDisplayFlag(True)
        print('接入成功：' + created.path())
        print('逐面逐角 UV 检查通过；当前点/面/角点：', counts(fixed))
        print('ROOM_UV_ANIM_INPUT 和 ROOM_UV_ANIM_OUT 均求值通过。')
        print('模型位置未改，灯维持当前位置；UV 代码和纸张逻辑未改。')
        print('本次只接入先前缓存，没有重新展开 UV。')
        print('原参考保留；备份：' + backup)
        print('未覆盖 HIP，未自动导出。')
    except Exception as exc:
        print('具体失败原因：\n' + str(exc))
        if connected:
            node.setInput(1, oldref)
        if created is not None:
            created.destroy()
        for n, d, r in flags:
            if d:
                n.setDisplayFlag(True)
            if r:
                n.setRenderFlag(True)
        print('已回退本次接线；原模型、参数、UV 代码及原参考保留。')
        raise
    finally:
        hou.setUpdateMode(mode)
''')
