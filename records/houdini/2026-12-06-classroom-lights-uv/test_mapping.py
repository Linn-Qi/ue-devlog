from mapping import map_protected
# Two ceiling quads, one protected paper quad, old lamp; new lamp adds many IDs.
r=[((0,1,2,3),('roof','')),((4,5,6,7),('roof','')),((8,9,10,11),('paper_001','front')),((12,13,14),('lamp',''))]
c=[((0,1,2),('roof','')),((0,2,3),('roof','')),((4,5,6),('roof','')),((4,6,7),('roof','')),((8,9,10,11),('paper_001','front')),((20,21,22,23),('lamp','')),((24,25,26),('lamp',''))]
p,m,n=map_protected(c,r,{5,6},{3},{0,1,2,3},{0,1})
assert m=={4:2,0:0,1:0,2:1,3:1} and n==4
print('PASS two extra ceiling faces map to original quads; protected paper exact')
# The point IDs after an altered lamp block can shift while relative protected IDs stay stable.
c2=[(tuple(v+33 for v in ids),labels) for ids,labels in c]
p2,m2,n2=map_protected(c2,r,{5,6},{3},{0,1,2,3},{0,1})
assert m2==m
print('PASS shifted global point numbers after changed lamp')
for label,faces,ceiling in [
 ('retriangulated protected paper',c[:4]+[((8,9,10),('paper_001','front')),((8,10,11),('paper_001','front'))]+c[5:],{0,1,2,3}),
 ('overlapping triangles and gap',[c[0],((0,1,3),('roof',''))]+c[2:],{0,1,2,3}),
 ('changed protected identity',c[:4]+[((8,9,10,11),('different_paper','front'))]+c[5:],{0,1,2,3})]:
 lamps={i for i,(ids,labels) in enumerate(faces) if labels[0]=='lamp'}
 try:map_protected(faces,r,lamps,{3},ceiling,{0,1})
 except ValueError:print('PASS rejects',label)
 else:raise AssertionError(label)
# Verify each protected corner can receive exactly its own reference UV, including seams.
uvs=[((0,0,0),(.4,0,0),(.4,.4,0),(0,.4,0)),
     ((.5,.5,0),(1,.5,0),(1,1,0),(.5,1,0)),
     ((.1,.6,0),(.3,.6,0),(.3,.9,0),(.1,.9,0))]
for i,j in m2.items():
 corner=dict(zip(r[j][0],uvs[j]))
 result=tuple(corner[p2[v]] for v in c2[i][0])
 if i==4:assert result==uvs[2]
 assert all(value in uvs[j] for value in result)
print('PASS protected paper UV exact; split ceiling corners inherit original UV without projection')
