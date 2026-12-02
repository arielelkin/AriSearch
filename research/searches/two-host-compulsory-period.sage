"""Exact translation-cell attacks on the six-site witness and its tile pair."""
import json
import sys
from itertools import combinations, product
from collections import Counter

source = "research/searches/two-host-asymmetric-split.sage"
exec(preparse(open(source).read().split("# Directions and angle units")[0]))

def ccw(poly):
    return poly if cross(poly[1]-poly[0],poly[2]-poly[1])>0 else poly[::-1]

def edges(poly):
    return tuple(zip(poly,poly[1:]+poly[:1]))

def net(poly):
    amounts = [K(0)]*12
    for a,b in edges(poly):
        d = ray(b-a)
        amounts[d%12] += (b-a)*U[d%12]
    return tuple(amounts)

def verify_cell(tiles,u,v):
    det = cross(u,v)
    if det==0 or abs(det)!=sum(map(area,tiles)):
        return False
    def bounds(poly):
        x=[cross(p,v)/det for p in poly]
        y=[cross(u,p)/det for p in poly]
        return min(x),max(x),min(y),max(y)
    boxes = list(map(bounds,tiles))
    for i,a in enumerate(tiles):
        ax,Ax,ay,Ay = boxes[i]
        for j in range(i,len(tiles)):
            bx,Bx,by,By = boxes[j]
            for m in range(floor(ax-Bx)+1,ceil(Ax-bx)):
                for n in range(floor(ay-By)+1,ceil(Ay-by)):
                    if i==j and m==0 and n==0:
                        continue
                    if not clean(a,tuple(w+m*u+n*v for w in tiles[j])):
                        return False
    return True

def basis(tiles):
    vertices = sorted({tuple(z) for tile in tiles for z in tile})
    ds = tuple(V(w) for w in sorted({tuple(V(b)-V(a)) for a,b in combinations(vertices,2)}))
    target = sum(map(area,tiles))
    for u,v in combinations(ds,2):
        if abs(cross(u,v))==target and verify_cell(tiles,u,v):
            return u,v
    return None

def mixed_joins(p,q,stats):
    signature = net(p)
    for k,sign in product(range(24),(1,-1)):
        flipped = ccw(posed(q,0,ZERO,k,sign))
        stats["relative poses"] += 1
        if any(a+b for a,b in zip(signature,net(flipped))):
            continue
        seen = set()
        for (a,b),(c,d) in product(edges(p),edges(flipped)):
            if ray(b-a)!=(ray(d-c)+12)%24:
                continue
            for z,w in product((a,b),(c,d)):
                move = z-w
                if tuple(move) in seen:
                    continue
                # A nonzero interval of contact, allowing unequal edge lengths.
                direction = b-a
                tc,td = (c+move-a)*direction,(d+move-a)*direction
                if max(K(0),td)>=min(direction*direction,tc):
                    continue
                seen.add(tuple(move))
                tile = tuple(x+move for x in flipped)
                if clean(p,tile):
                    stats["endpoint anchored contact"] += 1
                    found = basis((p,tile))
                    if found:
                        return (p,tile),found
    return None

control = tuple(map(V,((0,0),(2,0),(2,1),(0,1))))
control2 = tuple(map(V,((0,0),(1,0),(1,1),(0,1))))
assert basis((control,)) is not None
assert mixed_joins(control,control2,Counter()) is not None

cert = json.load(open(sys.argv[1] if len(sys.argv)>1 else
                      "research/certificates/two-host-compulsory-sites.json"))
patch = tuple(ccw(tuple(V([sum(K(QQ(c))*g^i for i,c in enumerate(co)) for co in z])
                        for z in tile)) for tile in cert["patch"])
p,q = patch[0],patch[3]
for a,b in ((p,p),(q,q),(p,q)):
    stats = Counter()
    found = mixed_joins(a,b,stats)
    print("PAIR",len(a),len(b),dict(stats),"PERIOD",found,flush=True)
    if found:
        assert verify_cell(found[0],*found[1])
        quit()
stats = Counter()
signatures = [net(t) for t in patch]
for size in range(1,len(patch)+1):
    for ids in combinations(range(len(patch)),size):
        stats["patch subsets"] += 1
        if any(sum(signature[d] for i,signature in enumerate(signatures) if i in ids) for d in range(12)):
            continue
        stats["balanced patch subsets"] += 1
        motif = tuple(patch[i] for i in ids)
        print("DIRECTIONALLY BALANCED SUBSET",ids,flush=True)
        found = basis(motif)
        if found:
            assert verify_cell(motif,*found)
            print("SUBSET PERIOD",ids,found,flush=True)
            quit()
print("SUBSET ATTACK",dict(stats),flush=True)
