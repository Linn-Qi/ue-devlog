from collections import defaultdict, Counter

def cycle(ids):
    ids=tuple(ids)
    if not ids:return ids
    return min(ids[i:]+ids[:i] for i in range(len(ids)))

def boundary(faces):
    edges=Counter()
    for ids in faces:
        for a,b in zip(ids,ids[1:]+ids[:1]):
            if a==b:continue
            if edges[b,a]:
                edges[b,a]-=1
                if not edges[b,a]:del edges[b,a]
            else:edges[a,b]+=1
    return edges

def map_protected(current,reference,current_lamps,reference_lamps,current_ceiling,reference_ceiling):
    # Faces are (point IDs, stable name/part labels). New lamp topology is excluded.
    curids=sorted({v for i,(ids,labels) in enumerate(current) if i not in current_lamps for v in ids})
    refids=sorted({v for i,(ids,labels) in enumerate(reference) if i not in reference_lamps for v in ids})
    if len(curids)!=len(refids):
        raise ValueError('灯以外的引用点数发生变化，停止保护性适配。')
    point_map=dict(zip(curids,refids))
    lookup=defaultdict(list)
    for i,(ids,labels) in enumerate(reference):
        if i not in reference_lamps:lookup[cycle(ids),labels].append(i)
    mapping={};pending=[]
    for i,(ids,labels) in enumerate(current):
        if i in current_lamps:continue
        key=(cycle(tuple(point_map[v] for v in ids)),labels)
        matches=lookup.get(key)
        if matches:mapping[i]=matches.pop(0)
        else:pending.append(i)
    incidents=defaultdict(set)
    for i in reference_ceiling-reference_lamps:
        for v in reference[i][0]:incidents[v].add(i)
    for i in pending:
        ids,labels=current[i]
        if i not in current_ceiling:
            raise ValueError('非灯/非顶棚的面无法严格匹配：当前面 %d，标识 %s'%(i,labels))
        mapped=tuple(point_map[v] for v in ids)
        candidates=set.intersection(*(incidents.get(v,set()) for v in mapped))
        candidates=[j for j in candidates if reference[j][1]==labels
                    and len(set(reference[j][0]))==len(reference[j][0])
                    and cycle(tuple(v for v in reference[j][0] if v in set(mapped)))==cycle(mapped)]
        if len(candidates)!=1:
            raise ValueError('顶棚面 %d 不是可证明的原面拆分，候选=%s；未修改。'%(i,candidates))
        mapping[i]=candidates[0]
    byref=defaultdict(list)
    for i,j in mapping.items():byref[j].append(tuple(point_map[v] for v in current[i][0]))
    for j,(ids,labels) in enumerate(reference):
        if j in reference_lamps:continue
        if j not in byref:
            raise ValueError('旧非灯面没有完整保留：参考面 %d，标识 %s'%(j,labels))
        if boundary(byref[j])!=boundary([ids]):
            raise ValueError('参考面 %d 的新面没有形成相同边界，停止。'%j)
    return point_map,mapping,len(pending)
