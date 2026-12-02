from itertools import combinations, product

z = QQbar.zeta(24)
s, r = AA(2).sqrt(), AA(3).sqrt()
c = (3*s+r*s)/2
lp = (1,r+c,s,1+c,1)
lq = (2,1,r+c,s+1+c,1,1+2*r+3*s/2-r*s/2,r+c)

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

p = polygon((0,4,11,16,18),lp)
q = polygon((0,4,6,9,13,18,20),lq)
m = pose(p,0,0,12,-1)
n = pose(p,3,p[2],15,-1)
a = pose(q,0,p[1],12)
b = pose(q,3,p[3],14)
patch = (p,m,n,a,b,pose(p,1,p[1],16),pose(p,1,m[1],4),
         pose(p,1,p[3],4),pose(p,0,n[4],21))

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
assert (b[3],b[4])==(p[3],n[4])
assert lq[0]/lq[3] not in QQ
assert ((a[1]-a[0])/(b[4]-b[3])).imag()!=0
assert (p[1]-p[2])/(n[2]-n[3]) in AA
assert 0 < AA((n[2]-n[3])/(p[1]-p[2])) < 1

def stocks_at(point):
    return [i for i,poly in enumerate(solids) if poly.contains(xy(point))]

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

for t in (p[1],m[1],p[3],n[4]):
    assert gaps(t)==[]
short_gaps = []
for point in dict.fromkeys(w for poly in patch[:5] for w in poly):
    for start,length in gaps(point):
        if length<5:
            short_gaps.append((stocks_at(point),start,length))
assert short_gaps
print("Nine tiles, four closed endpoints and disjoint irrational-length hosts verified")
print("Small gaps in the nine-tile patch (tile indices, direction, angle in 15-degree units):",short_gaps)

# The changed 135-degree tip case passes the first angular screen, but
# its pentagon alone tiles periodically. Check one exact searched metric.
g = s+r
lengths = (1,5*g^3/12+5*g^2/12-49*g/12+23/12,
           -11*g^3/12+7*g^2/12+103*g/12-11/12,
           (-g^3-g^2+23*g+11)/12,(-g^3-g^2+23*g+11)/12)
tile = polygon((0,3,10,15,18),lengths)
center2 = tile[2]+tile[3]
opposite = tuple(center2-w for w in tile)
hexagon = (tile[4],tile[0],tile[1],opposite[4],opposite[0],opposite[1])
assert all(turn(a,b,c)>0 for a,b,c in zip(hexagon,hexagon[1:]+hexagon[:1],hexagon[2:]+hexagon[:2]))
assert solid(tile).intersection(solid(opposite)).dim()==1

def area2(poly):
    return sum((a.conjugate()*b).imag() for a,b in zip(poly,poly[1:]+poly[:1]))

u = hexagon[0]+hexagon[1]-center2
v = hexagon[1]+hexagon[2]-center2
det = (u.conjugate()*v).imag()
assert 2*abs(det)==area2(hexagon)==2*area2(tile)
x = [(w.conjugate()*v).imag()/det for w in hexagon]
y = [(u.conjugate()*w).imag()/det for w in hexagon]
# Interior overlap would require strict overlap of both lattice-coordinate projections.
tested = 0
for i,j in product(range(floor(min(x)-max(x))+1,ceil(max(x)-min(x))),
                   range(floor(min(y)-max(y))+1,ceil(max(y)-min(y)))):
    if i==0 and j==0:
        continue
    shifted = tuple(w+i*u+j*v for w in hexagon)
    assert solid(hexagon).intersection(solid(shifted)).dim()<2
    tested += 1
print("Adjacent-supplementary safe-tip example has a P-only period, verified shifts:",tested)
