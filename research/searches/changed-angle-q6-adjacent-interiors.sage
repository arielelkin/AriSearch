"""Exact directed growth from the doubly saturated Q6 seed 4."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"] = "1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

base = json.loads(Path("research/certificates/changed-angle-q6-double-charge-growth.json").read_text())[4]["children"][0]["patch"]
cone = json.loads(Path("research/certificates/changed-angle-q6-double-charge.json").read_text())["packings"][4]
L = tuple(tuple(K(list(map(QQ,c))) for c in seq) for seq in base["lengths"])
T = tuple(poly(h,l) for h,l in zip(H,L))
seed = tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in base["tiles"])

def contacts(patch,i,j):
    p = patch[i][1]
    a,b = edges(p)[j]
    v = b-a
    cuts = []
    for k,(_,q) in enumerate(patch):
        if i==k:
            continue
        for ell,(c,d) in enumerate(edges(q)):
            if cross(v,c-a) or cross(v,d-a):
                continue
            x,y = sorted(((c-a)*v/(v*v),(d-a)*v/(v*v)))
            lo,hi = max(K(0),x),min(K(1),y)
            if lo<hi:
                cuts.append((lo,hi,k,ell))
    return sorted(cuts)

def covered(cuts):
    end = K(0)
    for lo,hi,_,_ in cuts:
        if lo>end:
            return False
        end = max(end,hi)
    return end==1

def site_label(patch,z):
    return [(i,p.index(z)) for i,(_,p) in enumerate(patch) if z in p]

def anchored(patch,z):
    w,gaps = next((w,g) for v,w,g in forms(T,patch) if v==z)
    assert len(gaps)==1
    a,_ = gaps[0]
    for (word,) in double_options(w,gaps):
        assert 12 not in word
        for ss in candidate_specs(word,a):
            n = tuple(place(T,s,z) for s in ss)
            q = patch+n
            if not clean_add(patch,n):
                obstacles = [(i,j) for i,j in combinations(range(len(q)),2)
                             if j>=len(patch) and not clean(q[i][1],q[j][1])]
                yield ss,"overlap",obstacles
                continue
            bad = [(site_label(q,v),w,g) for v,w,g in forms(T,q) if not double_options(w,g)]
            yield ss,"bad" if bad else "live",bad or q

def coverage(patch):
    return [dict(tile=i, sides=[
        dict(covered=covered(cuts), intervals=[
            [encode(lo),encode(hi),int(k),int(j)] for lo,hi,k,j in cuts])
        for j in range(len(p)) for cuts in [contacts(patch,i,j)]])
        for i,(_,p) in enumerate(patch)]

def collect(patch,i,j):
    trials=[]
    for specs,result,data in anchored(patch,patch[i][1][j]):
        t=dict(specs=specs,result=result)
        if result=="overlap":
            t["collisions"]=data
        elif result=="bad":
            t["forbidden"]=data
        else:
            t["coverage"]=coverage(data)
            t["fronts"]=[(site_label(data,z),w,g,double_options(w,g))
                         for z,w,g in forms(T,data) if g]
        trials.append(t)
    return trials

assert clean_add((),seed) and off(L)
old_cover=coverage(seed)
assert [r["tile"] for r in old_cover if all(s["covered"] for s in r["sides"])]==[1]
assert all(double_options(w,g) for _,w,g in forms(T,seed))
z=seed[2][1][4]
assert z==seed[4][1][0]
first=collect(seed,2,4)
assert len(first)==4
assert [r["specs"] for r in first if r["result"]=="live"]==[((0,1,20,-1),)]
reflect=seed+(place(T,(0,1,20,-1),z),)
second=[dict(anchor=(4,j),trials=collect(reflect,4,j)) for j in (1,2)]
assert [len(r["trials"]) for r in second]==[8,10]
placed=place(T,(1,6,12,1),reflect[4][1][2])
assert placed[1]==place(T,(1,5,12,1),reflect[4][1][1])[1]
result=reflect+(placed,)
new_cover=coverage(result)
assert [r["tile"] for r in new_cover if all(s["covered"] for s in r["sides"])]==[1,4]
assert contacts(result,1,3)==[(0,1,4,3)]
assert all(double_options(w,g) for _,w,g in forms(T,result))
out=dict(seed=4,base_coverage=old_cover,first=first,second=second,
         patch=record("seed 4",L,base["star"],result,"two adjacent interior pentagons"),
         coverage=new_cover)
dest=Path("research/certificates/changed-angle-q6-adjacent-interiors.json")
dest.write_text(json.dumps(out,indent=2,default=int)+"\n")
print("cover verified for tiles 1 and 4, period attack started",flush=True)
stats,hit=period(T,result)
out["period_stats"]=dict(stats)
if hit:
    tiles,(u,v)=hit
    assert verify_cell(tiles,u,v)
    out["period"]=dict(tiles=[list(map(point,t)) for t in tiles],basis=[point(u),point(v)])
out["same_kind_motions"]=len(translations(tuple(t for _,t in result)))
dest.write_text(json.dumps(out,indent=2,default=int)+"\n")
print("period trials",dict(stats),"cell",bool(hit),flush=True)
