"""Exact forced-star continuation of the seven-tile two-host restart."""
import json
import os
from pathlib import Path

prefix = "research/searches/two-host-full-flank-inverse.sage"
exec(preparse(Path(prefix).read_text().split("control = (tuple")[0]))
prefix = "research/searches/two-host-separated-tip-closure.sage"
exec(preparse("def gaps"+Path(prefix).read_text().split("def gaps",1)[1].split("metrics.append")[0]))

src = Path("research/certificates/two-host-angulargate-sites.json")
data = json.loads(src.read_text())
def decode(coeffs):
    return K([QQ(c) for c in coeffs])

def from_point(coordinates):
    return V(list(map(decode,coordinates)))

patch = tuple(tuple(map(from_point,tile)) for tile in data["patch"])
sites = tuple(map(from_point,data["sites"]))
ap,aq = map(tuple,data["angles"])
lengths = list(map(decode,data["lengths"]))
model = [(poly(headings(ap),lengths[:5]),ap,headings(ap)),
         (poly(headings(aq),lengths[5:]),aq,headings(aq))]
catalogue = corner_catalogue(model)
assert all(clean(a,b) for a,b in combinations(patch,2))
assert apart(patch[3],patch[4])
assert tuple(i for i,z in enumerate(sites) if not gaps(patch,z))==(1,2)

palette = sorted(set(ap+aq))
sums = {0,12,24}
for _ in range(6):
    sums |= {a+b for a in palette for b in sums if a+b<=24}

def options(patch,z,start,width):
    result = []
    for a in palette:
        if a>width or width-a not in sums:
            continue
        for proto in catalogue.get((start,a),{}).values():
            q = tuple(z+w for w in proto)
            if all(clean(p,q) for p in patch):
                result.append(q)
    return result

def label(tiles,z):
    return [(i,j) for i,t in enumerate(tiles) for j,w in enumerate(t) if z==w]

for start,width in gaps(patch,sites[5]):
    assert width==6 and 2*min(palette)>width
    for proto in catalogue[(start,width)].values():
        q = tuple(sites[5]+w for w in proto)
        print("FAR CAP COLLIDES WITH",
              [i for i,t in enumerate(patch) if not clean(t,q)],flush=True)

print("ROOT TARGETS",[(i,gaps(patch,z),[len(options(patch,z,a,w)) for a,w in gaps(patch,z)])
                      for i,z in enumerate(sites)],flush=True)
cap = int(os.environ.get("BRIDGE_NODES","100"))
frontier = os.environ.get("BRIDGE_FRONTIER","0")=="1"
stats = Counter()
best = patch
best_score = (2,len(patch))

def visit(tiles):
    global best,best_score
    if stats["nodes"]>=cap:
        stats["budget cuts"]+=1
        return
    stats["nodes"]+=1
    vertices = {tuple(z) for tile in tiles for z in tile}
    scans = {z:gaps(tiles,V(z)) for z in sorted(vertices)}
    failures = [(label(tiles,V(z)),a,w) for z,fan in scans.items() for a,w in fan if w not in sums]
    if failures:
        stats["angular deaths"]+=1
        print("ANGULAR DEATH",len(tiles),failures,flush=True)
        return
    closed = sum(not scans[tuple(z)] for z in sites)
    if (closed,len(tiles))>best_score:
        best,best_score = tiles,(closed,len(tiles))
        print("EXACT IMPROVEMENT",best_score,flush=True)
    target = [(i,z,a,w) for i,z in enumerate(sites) for a,w in scans[tuple(z)]]
    if not target and not frontier:
        stats["six-site witnesses"]+=1
        return
    preferred = target if target else [(None,V(z),a,w) for z,fan in scans.items() for a,w in fan if w<12]
    if not preferred:
        stats["frontier leaves"]+=1
        return
    domains = [(i,z,a,w,options(tiles,z,a,w)) for i,z,a,w in preferred]
    i,z,a,w,choices = min(domains,key=lambda item:len(item[-1]))
    print("BRANCH",len(tiles),"site",i,"vertex",label(tiles,z),"fan",(a,w),"options",len(choices),flush=True)
    if not choices:
        stats["geometric deaths"]+=1
    for q in choices:
        visit(tiles+(q,))

visit(patch)
if best!=patch:
    def encode(point):
        return [[str(c) for c in x.list()] for x in point]
    data["patch"] = [[encode(z) for z in tile] for tile in best]
    data["closed"] = [int(i) for i,z in enumerate(sites) if not gaps(best,z)]
    path = Path("research/certificates/two-host-bridge-continuation.json")
    path.write_text(json.dumps(data,indent=2)+"\n")
print("RESULT",dict(stats),"BEST",best_score,flush=True)
