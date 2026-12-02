"""Bury a most constrained anchored joint at each exact off-locus sample."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge.sage").read_text()))
exec(preparse(Path("research/searches/two-host-changed-angle-period.sage").read_text().split("original_verify = ")[0]))

read_point=point
def point(z):
    return list(map(encode,z))

def flagged(f):
    return [(point(z),list(map(int,w)),[list(map(int,x)) for x in gaps])
            for z,w,gaps in f if not double_options(w,gaps)]

def period(T,p):
    stats=Counter()
    for i,j in ((0,0),(0,1),(1,1)):
        hit=mixed_joins(T[i],T[j],stats)
        if hit:
            return stats,hit
    native=tuple(t for _,t in p)
    tiles=tuple(ccw(t) for t in native)
    nets=tuple(net(t) for t in tiles)
    for n in range(1,len(tiles)+1):
        for ids in combinations(range(len(tiles)),n):
            stats["subsets"]+=1
            if any(sum(nets[i][d] for i in ids) for d in range(12)):
                continue
            stats["balanced subsets"]+=1
            motif=tuple(tiles[i] for i in ids)
            uv=basis(motif)
            if uv:
                return stats,(motif,uv)
    shifts=translations(native)
    areas=tuple(map(area,T))
    inventories={a*areas[0]+b*areas[1] for a,b in product(
        range(sum(len(t)==5 for t in native)+1),
        range(sum(len(t)==7 for t in native)+1)) if a+b}
    for u,v in combinations(shifts,2):
        stats["motion bases"]+=1
        det=cross(u,v)
        if abs(det) not in inventories:
            continue
        stats["area-compatible motion bases"]+=1
        folded={}
        for t in tiles:
            move=floor(cross(t[0],v)/det)*u+floor(cross(u,t[0])/det)*v
            q=tuple(x-move for x in t)
            folded.setdefault(key(q),q)
        motif=tuple(folded.values())
        if verify_cell(motif,u,v):
            return stats,(motif,(u,v))
    for u in shifts:
        stats["strip shifts"]+=1
        hit=strip(tiles,u,stats)
        if hit:
            return stats,hit
    return stats,None

def grow(T,p):
    tasks=[]
    slides=[]
    for z,w,gaps in forms(T,p):
        if len(w)<2 or len(gaps)!=1:
            continue
        a,_=gaps[0]
        words=tuple(x[0] for x in double_options(w,gaps))
        assert words
        if any(12 in w for w in words):
            slides.append((point(z),list(map(int,w)),[list(a) for a in gaps]))
            continue
        hits=[]
        for word in words:
            for ss in candidate_specs(word,a):
                add=tuple(place(T,s,z) for s in ss)
                if clean_add(p,add):
                    hits.append((ss,add))
        tasks.append((hits,z,w,gaps))
    if not tasks:
        return None,[],slides
    hits,z,w,gaps=min(tasks,key=lambda task:len(task[0]))
    return (point(z),w,gaps),hits,slides

def run_growth():
    data=json.loads(Path("research/certificates/changed-angle-q6-double-charge.json").read_text())
    out=[]
    attacks=0
    for i,row in enumerate(data["packings"]):
        L=tuple(tuple(K([QQ(x) for x in c]) for c in r) for r in row["lengths"])
        T=tuple(poly(h,l) for h,l in zip(H,L))
        p=tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in row["tiles"])
        before=forms(T,p)
        assert not flagged(before)
        joint,hits,slides=grow(T,p)
        children=[]
        for ss,add in hits:
            q=p+add
            f=forms(T,q)
            bad=flagged(f)
            children.append(dict(add=ss,bad=bad))
            if bad:
                continue
            r=record("double growth",L,row["star"],q,"buried next anchored joint")
            r["doubly_balanced_buried"]=sum(not g for _,_,g in f)
            assert r["doubly_balanced_buried"]>sum(not g for _,_,g in before)
            children[-1]["patch"]=r
            if attacks<3:
                attacks+=1
                stats,hit=period(T,q)
                children[-1]["period_stats"]=dict(stats)
                if hit:
                    tiles,(u,v)=hit
                    assert verify_cell(tiles,u,v)
                    children[-1]["period"]=dict(tiles=[list(map(point,t)) for t in tiles],basis=[point(u),point(v)])
        print("GROW",i,len(p),"joint",joint,"slides",len(slides),"packings",len(hits),
              "eligible",sum("patch" in c for c in children),flush=True)
        out.append(dict(seed=i,joint=joint,slides=slides,children=children))
        Path("research/certificates/changed-angle-q6-double-charge-growth.json").write_text(
            json.dumps(out,indent=2,default=int)+"\n")

if not os.environ.get("Q6_DOUBLE_GROWTH_IMPORT"):
    run_growth()
