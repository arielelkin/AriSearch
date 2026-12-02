from itertools import combinations, product

z = QQbar.zeta(24)
g = AA(2).sqrt()+AA(3).sqrt()
lp = (1,1,-19/12*g^3+1/6*g^2+179/12*g+7/6,
      5/6*g^3+7/12*g^2-49/6*g-59/12,5/12*g^3+1/3*g^2-55/12*g-7/6)
lq = (2,lp[4],lp[3],lp[2]+lp[3],1,5/6*g^3+1/3*g^2-43/6*g-14/3,1)

def polygon(headings, lengths):
    points = [QQbar(0)]
    for h,l in zip(headings,lengths):
        points.append(points[-1]+l*z^h)
    assert points.pop()==0
    return tuple(points)

def pose(poly, vertex, at, heading, sign=1):
    origin = poly[vertex]
    if sign==1:
        return tuple(at+(p-origin)*z^heading for p in poly)
    return tuple(at+(p-origin).conjugate()*z^heading for p in poly)

p = polygon((0,4,11,13,18),lp)
q = polygon((0,2,5,10,13,15,22),lq)
m = pose(p,0,0,12,-1)
n = pose(p,4,p[2],22)
a = pose(q,0,p[1],12)
b = pose(q,3,p[3],13)
i = QQbar.gen()
offset1 = (-25/24*g^3-1/3*g^2+251/24*g+47/12) + i*(7/8*g^3+1/2*g^2-77/8*g-1/4)
offset2 = (-37/24*g^3-1/3*g^2+383/24*g+65/12) + i*(-7/24*g^3+1/6*g^2+77/24*g-25/12)
patch = (p,m,n,a,b,pose(p,0,-1,8),pose(p,0,offset1,12),pose(p,0,offset2,10))

def xy(w):
    return w.real(),w.imag()

def solid(poly):
    return Polyhedron(vertices=list(map(xy,poly)),base_ring=AA,backend="field")

solids = tuple(map(solid,patch))
for poly,sld in zip(patch,solids):
    assert len(poly)==len(sld.vertices())
assert all(a.intersection(b).dim()<2 for a,b in combinations(solids,2))
assert solids[3].intersection(solids[4]).is_empty()
assert (a[0],a[1])==(p[1],m[1])
assert (b[3],b[4])==(p[3],n[3])
assert lq[0]/lq[3] not in QQ
assert ((a[1]-a[0])/(b[4]-b[3])).imag()!=0
assert 0 < AA((n[0]-p[2])/(p[1]-p[2])) < 1

def turn(a,b,p):
    return ((b-a).conjugate()*(p-a)).imag()

def at_small_distance(point, ray):
    # Test the sign of each supporting half-plane on the open infinitesimal ray.
    present = []
    for i,poly in enumerate(patch):
        sign = turn(*poly[:3]).sign()
        edges = zip(poly,poly[1:]+poly[:1])
        if all(sign*turn(a,b,point)>0 or
               (turn(a,b,point)==0 and sign*turn(a,b,a+ray)>0) for a,b in edges):
            present.append(i)
    assert len(present)<=1
    return present

z48 = QQbar.zeta(48)
def gaps(point):
    occupied = [bool(at_small_distance(point,z48^(2*i+1))) for i in range(24)]
    starts = [i for i in range(24) if not occupied[i] and occupied[i-1]]
    return [(i,next(j for j in range(1,25) if occupied[(i+j)%24])) for i in starts]

for point in (a[1],b[3],b[4],p[4]):
    assert gaps(point)==[]
assert gaps(a[0])==[(22,6)]
assert gaps(n[0])==[(16,6)]
assert sum(bool(at_small_distance(p[4],z48^(2*j+1))) for j in range(24))==24
print("Verified eight tiles, three host endpoints and the reflected seam tip.")
print("Remaining gaps at the first host endpoint and the short asymmetric seam tip:",gaps(a[0]),gaps(n[0]))
