"""Independent geometry and exposed-sector audit for the 11-tile witness."""
import json
import sys
from itertools import combinations, product
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv)>1 else
           "research/certificates/two-host-compulsory-sites.json")
data = json.loads(src.read_text())
g = AA(2).sqrt()+AA(3).sqrt()
def real(coefficients):
    return sum(QQ(c)*g^i for i,c in enumerate(coefficients))
def point(x):
    return vector(AA, [real(c) for c in x])
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def edges(poly):
    return list(zip(poly,poly[1:]+poly[:1]))
def norm(a):
    return a*a
def ccw(poly):
    return poly if sum(det(a,b) for a,b in edges(poly))>0 else poly[::-1]

patch = tuple(tuple(point(z) for z in tile) for tile in data["patch"])
sites = tuple(map(point,data["sites"]))
lengths = list(map(real,data["lengths"]))
assert min(lengths)>0
assert len(set(map(tuple,sites)))==6
assert [len(t) for t in patch[:5]]==[5,5,5,7,7]
for tile in patch:
    oriented = ccw(tile)
    assert all(det(b-a,c-a)>0 for i,(a,b) in enumerate(edges(oriented))
               for j,c in enumerate(oriented) if j not in (i,(i+1)%len(oriented)))
    original = patch[0 if len(tile)==5 else 3]
    assert any(all(norm(tile[i]-tile[j])==norm(
        original[(offset+sign*i)%len(tile)]-original[(offset+sign*j)%len(tile)])
        for i,j in combinations(range(len(tile)),2))
        for offset,sign in product(range(len(tile)),(1,-1)))
for tile,expected in [(patch[0],lengths[:5]),(patch[3],lengths[5:])]:
    assert [norm(b-a) for a,b in edges(tile)]==[side^2 for side in expected]
polys = [Polyhedron(vertices=[tuple(v) for v in t],base_ring=AA,backend="field")
         for t in patch]
assert all(a.intersection(b).dim()<2 for a,b in combinations(polys,2))
assert polys[3].intersection(polys[4]).is_empty()
assert sites[2:4]==patch[3][:2]
assert any(sites[4:6]==(a,b) for a,b in edges(patch[4]))

zeta = QQbar.zeta(24)
rays = [vector(AA,[(zeta^i).real(),(zeta^i).imag()]) for i in range(24)]
def ray(x):
    return next(i for i,d in enumerate(rays) if det(x,d)==0 and x*d>0)
def on(a,b,z):
    return det(b-a,z-a)==0 and (z-a)*(b-z)>=0

for tile,angles in zip((patch[0],patch[3]),data["angles"]):
    assert [(ray(tile[i-1]-z)-ray(tile[(i+1)%len(tile)]-z))%24
            for i,z in enumerate(tile)]==angles

def gaps_at(tiles,z):
    occ = set()
    for tile in map(ccw,tiles):
        for i,(a,b) in enumerate(edges(tile)):
            if z==a:
                start = ray(b-a)
                width = (ray(tile[i-1]-a)-start)%24
                break
            if z!=b and on(a,b,z):
                start, width = ray(b-a),12
                break
        else:
            continue
        adds = {(start+i)%24 for i in range(width)}
        assert not occ & adds
        occ |= adds
    assert occ
    return tuple((start,next(i for i in range(1,24) if (start+i)%24 in occ))
                 for start in range(24) if start not in occ and (start-1)%24 in occ)

closed = [i for i,z in enumerate(sites) if not gaps_at(patch,z)]
assert closed==data["closed"]
assert 1 in closed and 2 in closed
seed = patch[:5]
assert all(gaps_at(seed,z) for z in sites)
assert not gaps_at(patch[:7],sites[1]) and not gaps_at(patch[:7],sites[2])
print("SEED FANS", [gaps_at(seed,z) for z in sites], "CLOSED",closed,flush=True)

vertices = {tuple(z) for tile in patch for z in tile}
vertices = [vector(AA,v) for v in vertices]
boundary = {}
for tile in patch:
    for a,b in edges(tile):
        cuts = sorted((z for z in vertices if on(a,b,z)),key=lambda z:(z-a)*(b-a))
        for u,v in zip(cuts,cuts[1:]):
            key = tuple(sorted((tuple(u),tuple(v))))
            boundary[key] = boundary.get(key,0)+1
assert set(boundary.values()) <= {1,2}
def dist2(c,a,b):
    t = min(AA(1),max(AA(0),((c-a)*(b-a))/norm(b-a)))
    return norm(c-a-t*(b-a))
center = sum(patch[0])/len(patch[0])
border = [(vector(AA,a),vector(AA,b)) for (a,b),m in boundary.items() if m==1]
clearance = min(dist2(center,a,b) for a,b in border)
diameter = max(norm(a-b) for t in (patch[0],patch[3]) for a,b in combinations(t,2))
normalized = clearance/diameter
lo = floor(10^8*normalized)/10^8
hi = lo+1/10^8
assert lo <= normalized < hi
print("ROOT RADIUS SQUARED / MAX DIAMETER SQUARED INTERVAL",(lo,hi),
      "RADIUS RATIO",float(normalized.sqrt()),flush=True)
print("BURIED NATIVE CORNERS",
      [sum(not gaps_at(patch,z) for z in tile) for tile in patch],flush=True)

bad = [(tuple(z),k,a) for z in vertices for k,a in gaps_at(patch,z)
       if 0<a<min(map(min,data["angles"]))]
print("SUBMINIMAL GAPS",sorted(set(a for _,_,a in bad)),"COUNT",len(bad),flush=True)
if bad:
    z,k,a = min(bad)
    print("GAP CERTIFICATE",[(i,j) for i,t in enumerate(patch) for j,w in enumerate(t) if tuple(w)==z],
          k,a,"edge interiors",[(i,j) for i,t in enumerate(patch) for j,(b,c) in enumerate(edges(t))
                                if vector(AA,z) not in (b,c) and on(b,c,vector(AA,z))],
          flush=True)

if len(sys.argv)>2:
    colors = ("#ffd36a","#84d2cf","#9dc2e6")
    pic = Graphics()
    for i,t in enumerate(patch):
        col = colors[0 if i==0 else (1 if len(t)==5 else 2)]
        pic += polygon([tuple(map(float,z)) for z in t],rgbcolor=col,
                       edgecolor="#172642",thickness=1)
        pic += text(str(i),tuple(map(float,sum(t)/len(t))),color="#172642",fontsize=9)
    for i,z in enumerate(sites):
        pic += point2d(tuple(map(float,z)),color="#bd274d",size=17)
    pic += circle(tuple(map(float,center)),float(clearance.sqrt()),color="#485f29",
                  linestyle="--",thickness=1)
    pic.save(sys.argv[2],axes=False,aspect_ratio=1,figsize=7)
