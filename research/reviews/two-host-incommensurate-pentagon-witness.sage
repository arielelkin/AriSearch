# Independent of the producer: explicit P coordinates, direct matrix
# isometries, and exact polyhedral intersection rather than a SAT checker.
from itertools import combinations

K = QuadraticField(3, 'r', embedding=AA(3).sqrt())
r = K.gen()
a = r-1/4
b = r/4
T = matrix(K,[[r/2,-1/2],[1/2,r/2]])
angles = [(3,4,3,4,4),(4,4,5,4,4,5,4)]

def check(lengths, poses, capped, x=1/2, q_angles=angles[1], incoming=False):
    a,b = r-x/2,r*x/2
    P = [(0,0),(a,0),(r,b),(r/2,b+1/2),(0,b)]
    lengths = [2*(b if incoming else a),*lengths]
    local_angles = [angles[0],q_angles]
    Q = [vector(K,(0,0))]
    heading = vector(K,(1,0))
    for i, length in enumerate(lengths):
        Q.append(Q[-1]+length*heading)
        heading = T**(6-q_angles[(i+1)%7])*heading
    assert Q.pop()==vector(K,(0,0))
    placed = []
    for species,x,y,k,s in poses:
        native = [vector(K,p) for p in (P,Q)[species]]
        for i,j in product_indices(len(native)):
            u = native[(i+1)%len(native)]-native[i]
            w = native[j]-native[i]
            assert u[0]*w[1]-u[1]*w[0]>0
        A = T**k * diagonal_matrix(K,[1,s])
        placed.append(tuple(tuple(A*v+vector(K,(x,y))) for v in native))
    solids = [Polyhedron(vertices=p,base_ring=K,backend="field") for p in placed]
    assert all(v.dim()==2 for v in solids)
    for i,j in combinations(range(len(placed)),2):
        assert solids[i].intersection(solids[j]).dim()<2
    for host,j,corner,side in [(3,1,0,0),(4,2,2,3)]:
        split = placed[0][corner]
        end = 4 if host==3 and incoming else corner+1
        x,y = placed[0][end],placed[j][end]
        assert [x[k]+y[k] for k in (0,1)]==[2*v for v in split]
        assert {x,y}=={placed[host][side],placed[host][side+1]}
    assert solids[3].intersection(solids[4]).is_empty()
    assert (b if incoming else a) not in QQ
    for i,j in capped:
        point = placed[i][j]
        assert sum(local_angles[item[0]][tile.index(point)] for tile,item in zip(placed,poses)
                   if point in tile)==12
    print(len(placed), "verified tiles and two disjoint hosts")

def product_indices(n):
    return ((i,j) for i in range(n) for j in range(n)
            if j not in (i,(i+1)%n))

common = [(0,0,0,0,1),(0,0,0,6,-1),(0,3*r/2-3/8,r/8-3/2,4,-1)]
check([b,1,2,1,5*r/4-1/2,1/2],
      common+[(1,a,0,6,1),(1,21*r/8-1/2,b+15/8,6,1),
              (0,-3*r/2+3/8,r/8-3/2,2,1),(0,r/2,5*r/4+1/4,9,-1),
              (0,11*r/8+3/2,3*r/4-5/8,7,1),(0,r/8-3/2,3*r/4-1/8,11,1)],
      [(1,1),(0,3),(2,3),(0,4)])
check([a,1,2,1,2*r-3/4,1/2],
      common+[(1,-a,0,0,-1),(1,3*r-5/8,r/8+3,6,1),
              (0,r/2-3/8,r/8+1/2,4,-1),(0,3/8,3*r/8,4,1)],
      [])

check([3/4,1,2,1,3/2,3/4],
      [(0,0,0,0,1),(0,0,0,0,-1),(0,3*r/2-9/16,3*r/16-3/2,4,-1),
       (1,0,-3*r/8,3,1),(1,13*r/8,3*r/8+15/8,6,1),
       (0,r/2-9/16,9*r/16+3/2,8,1),
       (0,r/2-9/16,-9*r/16-3/2,4,-1),
       (0,r/2+9/16,-9*r/16-3/2,2,1)],
      [],x=3/4,q_angles=(5,5,4,4,4,4,4),incoming=True)
