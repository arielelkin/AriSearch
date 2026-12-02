"""Finite translation-cell attack on two selected metrics and three star words."""
from pathlib import Path
src = Path("research/searches/two-host-compulsory-period.sage")
exec(preparse(src.read_text().split("control = tuple")[0]))

records = json.loads(Path("research/certificates/two-host-changed-angle.json").read_text())

def point(z):
    return V([K([QQ(c) for c in coords]) for coords in z])

def action(w,k,s):
    return rotate(V((w[0],s*w[1])),k)

def translations(native):
    specs=[]
    for tile in native:
        s=1 if cross(tile[1]-tile[0],tile[2]-tile[1])>0 else -1
        specs.append((len(tile),ray(tile[1]-tile[0]),s,tile[0]))
    groups={}
    shifts=set()
    for (n,k,s,b),(m,j,t,c) in product(specs,repeat=2):
        if n!=m:
            continue
        hand=t*s
        heading=(j-hand*k)%24
        shift=c-action(b,heading,hand)
        groups.setdefault((heading,hand),set()).add(tuple(shift))
        if hand==-1:
            shifts.add(tuple(shift+action(shift,heading,hand)))
    for group in groups.values():
        for b,c in combinations(sorted(group),2):
            shifts.add(tuple(V(b)-V(c)))
    shifts.discard(tuple(ZERO))
    return tuple(V(w) for w in sorted({min(w,tuple(-V(w))) for w in shifts}))

def strip(tiles,u,stats):
    length=u*u
    folded={}
    for t in tiles:
        move=floor(t[0]*u/length)*u
        g=tuple(p-move for p in t)
        folded.setdefault(key(g),g)
    reps=tuple(folded.values())
    heights=[cross(u,p) for t in reps for p in t]
    band=max(heights)-min(heights)
    if sum(map(area,reps))==band:
        stats["strip area matches"]+=1
        v=band*rotate(u,6)/length
        if verify_cell(reps,u,v):
            return reps,(u,v)
    return None

original_verify = verify_cell
stats = Counter()

def verify_cell(tiles,u,v):
    stats["area-compatible cells checked"]+=1
    return original_verify(tiles,u,v)

rectangle=tuple(map(V,((0,0),(2,0),(2,1),(0,1))))
assert original_verify((rectangle,),V((2,0)),V((0,1)))
assert not original_verify((rectangle,),V((1,0)),V((0,2)))

def attempts(records):
    global stats
    for index in (3,6):
        cert = records[index]
        patch = tuple(ccw(tuple(map(point,t))) for t in cert["patch"])
        prototypes = patch[0],patch[3]
        angles = tuple(tuple(a) for a in cert["angles"])
        headings = [[ray(b-a) for a,b in edges(t)] for t in prototypes]
        placements = {}
        for k,t in enumerate(prototypes):
            for i,a in enumerate(angles[k]):
                for h in (1,-1):
                    first = headings[k][i] if h==1 else -(headings[k][i-1]+12)
                    placements.setdefault(a,[]).append((t,i,h,first))
        stats = Counter()
        for b,c in ((4,9),(5,8),(6,7)):
            for x,y in ((b,c),(c,b)):
                for specs in product(placements[11],placements[x],placements[y]):
                    tiles = tuple(ccw(posed(t,i,ZERO,(start-first)%24,h))
                                  for (t,i,h,first),start in zip(specs,(0,11,11+x)))
                    stats["star poses"]+=1
                    if not all(clean(p,q) for p,q in combinations(tiles,2)):
                        continue
                    stats["star packings"]+=1
                    if all(sum(net(t)[d] for t in tiles)==0 for d in range(12)):
                        stats["balanced stars"]+=1
                        found=basis(tiles)
                        if found:
                            return index,tiles,found
        signatures = [net(t) for t in patch]
        for size in range(1,len(patch)+1):
            for ids in combinations(range(len(patch)),size):
                stats["patch subsets"]+=1
                if any(sum(signatures[i][d] for i in ids) for d in range(12)):
                    continue
                stats["balanced subsets"]+=1
                tiles = tuple(patch[i] for i in ids)
                found=basis(tiles)
                if found:
                    return index,tiles,found

        native = tuple(tuple(map(point,t)) for t in cert["patch"])
        motions = translations(native)
        stats["repeated-motion shifts"] = len(motions)
        for k in range(len(prototypes)):
            stats["two-tile inventories"]+=1
            found=mixed_joins(prototypes[k],prototypes[k],stats)
            if found:
                return index,*found
        stats["two-tile inventories"]+=1
        found=mixed_joins(*prototypes,stats)
        if found:
            return index,*found
        areas=tuple(map(area,prototypes))
        inventories={a*areas[0]+b*areas[1] for a,b in product(
            range(sum(len(t)==5 for t in patch)+1),
            range(sum(len(t)==7 for t in patch)+1)) if a+b}
        for u,v in combinations(motions,2):
            stats["repeated-motion bases"]+=1
            denom=cross(u,v)
            if abs(denom) not in inventories:
                continue
            stats["area-compatible repeated-motion bases"]+=1
            folded={}
            for t in patch:
                move=floor(cross(t[0],v)/denom)*u+floor(cross(u,t[0])/denom)*v
                g=tuple(p-move for p in t)
                folded.setdefault(key(g),g)
            reps=tuple(folded.values())
            if verify_cell(reps,u,v):
                return index,reps,(u,v)
        for u in motions:
            stats["straight-strip shifts"]+=1
            hit=strip(patch,u,stats)
            if hit:
                return index,*hit
        print("METRIC",index,dict(stats),flush=True)

found=attempts(records)
if found:
    index,tiles,(u,v)=found
    assert verify_cell(tiles,u,v)
    def encode(p):
        return [[str(c) for c in x.list()] for x in p]
    path=Path("research/certificates/two-host-changed-angle-period.json")
    path.write_text(json.dumps(dict(metric=int(index),tiles=[[encode(p) for p in t] for t in tiles],
                                    basis=[encode(u),encode(v)]),indent=2)+"\n")
    print("PERIOD",index,u,v,flush=True)
else:
    print("NO CELL IN FINITE DOMAIN",flush=True)
