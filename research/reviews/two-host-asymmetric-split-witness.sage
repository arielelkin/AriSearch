from itertools import combinations

Z = QQbar.zeta(24)
rt = AA(2).sqrt()
rs = AA(3).sqrt()
g = rt+rs
P = [(0,0),(rs/2,0),((rs+rt)/2,rt/2),(rt/2,(rt+1)/2),(0,1/2)]
L = [rs,1/2,1/2,2,1/2,
     -13*g^3/8-g^2/8+129*g/8+9/8,
     3*g^3/4+g^2/2-27*g/4-5]
q = [QQbar(0)]
for h,l in zip([0,4,7,9,14,16,18],L):
    q.append(q[-1]+l*Z^h)
assert q.pop()==0
p = [QQbar(x)+Z^6*y for x,y in P]
patch = [p,[-z.conjugate() for z in p],[z+p[2]-p[3] for z in p],
         [p[1]-z for z in q],[p[3]+Z^13*(z-q[3]) for z in q]]
assert {patch[3][0],patch[3][1]}=={p[1],patch[1][1]}
assert {patch[4][3],patch[4][4]}=={p[3],patch[2][2]}
assert rs/2 not in QQ
solids = [Polyhedron(vertices=[(z.real(),z.imag()) for z in tile],
                     base_ring=AA,backend="field") for tile in patch]
assert [len(x.vertices()) for x in solids]==[5,5,5,7,7]
assert all(a.intersection(b).dim()<2 for a,b in combinations(solids,2))
assert solids[3].intersection(solids[4]).is_empty()
print("Five tiles and two disjoint hosts verified")
