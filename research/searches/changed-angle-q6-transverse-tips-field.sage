"""Exact width-11 seam and prescribed P3-dimer repeat at seed 4."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"] = "1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

parent = Path("research/certificates/changed-angle-q6-adjacent-interiors.json")
saved = json.loads(parent.read_text())["patch"]
L = tuple(tuple(K(list(map(QQ,c))) for c in seq) for seq in saved["lengths"])
T = tuple(poly(h,l) for h,l in zip(H,L))
P = tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in saved["tiles"])


def read_face(row):
    return tuple(row["spec"]),tuple(map(read_point,row["vertices"]))

def label(r,z):
    return [(i,p.index(z)) for i,(_,p) in enumerate(r) if z in p]

def face(t):
    return dict(spec=t[0],vertices=list(map(point,t[1])))

def fans(r):
    return [dict(point=point(z),vertices=label(r,z),widths=sorted(w),gaps=g,
                 plain=list(product(*(compositions(n) for a,n in g))),
                 charged=double_options(w,g)) for z,w,g in forms(T,r)]

row=json.loads(Path("research/certificates/changed-angle-q6-directed-repeat.json").read_text())
seams=tuple(read_face(s["added"][0]) for s in row["trials"] if s["fans"])
parents=(P,*(P+(s,) for s in seams))
p,q=L
metric={name:encode(x) for name,x in (("p3",p[3]),("p1-p3",p[1]-p[3]),
        ("p2-p3",p[2]-p[3]),("q4-p4",q[4]-p[4]),("p2-(q4-p4)",p[2]-q[4]+p[4]),
        ("(q4-p4)-p1",q[4]-p[4]-p[1]))}
assert p[3]<p[2]<q[4]-p[4] and p[3]<p[1]<q[4]-p[4]
print("Exact differences",metric,flush=True)
tips={}
for i in (3,7):
    z=P[i][1][4]
    _,w,g=next(f for f in forms(T,P) if f[0]==z)
    ((a,n),)=g
    assert sorted(w)==[8,12] and compositions(n)==((4,),)
    support=P[0 if i==3 else 8][1]
    assert support[4]-z==(q[4]-p[4])*U[a]
    assert z-support[5]==p[4]*U[a]
    assert P[i][1][3]-z==p[3]*U[(a+4)%24]
    tips[i]=[place(T,ss[0],z) for ss in candidate_specs((4,),a)]

out=dict(metric=metric,tips={str(i):list(map(face,S)) for i,S in tips.items()},parents=[])
for R in parents:
    prior={tuple(z): (tuple(sorted(w)),g) for z,w,g in forms(T,R)}
    data=dict(seam=list(map(face,R[9:])),single=[],pair=[])
    for i in (3,7):
        for A in tips[i]:
            S=R+(A,)
            assert clean_add(R,(A,))
            changed=[f for f in fans(S) if prior.get(tuple(read_point(f["point"])))!=
                    (tuple(f["widths"]),f["gaps"])]
            assert any((i,3) in f["vertices"] and not f["plain"] for f in changed)
            data["single"].append(dict(tip=i,spec=A[0],changed=changed))
    for A,B in product(tips[3],tips[7]):
        S=R+(A,B)
        assert clean_add(R,(A,B))
        changed=[f for f in fans(S) if prior.get(tuple(read_point(f["point"])))!=
                 (tuple(f["widths"]),f["gaps"])]
        assert all(any((i,3) in f["vertices"] and not f["plain"] for f in changed) for i in (3,7))
        data["pair"].append(dict(specs=[A[0],B[0]],changed=changed))
    out["parents"].append(data)

# Exact finite period attack on new native motions. Include all candidate
# bases with at least one newly available shift, as well as new straight
# bands, for each contact packing. Inventory counts bound the tested cells.
areas=tuple(map(area,T))
def new_period(R,S):
    old={tuple(u) for u in translations(tuple(p for _,p in R))}
    shifts=translations(tuple(p for _,p in S))
    novel={tuple(u) for u in shifts}-old
    tiles=tuple(ccw(p) for _,p in S)
    counts=tuple(sum(len(p)==n for p in tiles) for n in (5,7))
    inventory={a*areas[0]+b*areas[1] for a,b in product(*(range(n+1) for n in counts)) if a+b}
    stats=Counter(new_shifts=len(novel))
    for u,v in combinations(shifts,2):
        if tuple(u) not in novel and tuple(v) not in novel:
            continue
        stats["new_bases"]+=1
        det=cross(u,v)
        if abs(det) not in inventory:
            continue
        stats["area_compatible_bases"]+=1
        folded={}
        for p in tiles:
            d=floor(cross(p[0],v)/det)*u+floor(cross(u,p[0])/det)*v
            tile=tuple(x-d for x in p)
            folded.setdefault(key(tile),tile)
        cell=tuple(folded.values())
        if verify_cell(cell,u,v):
            return stats,(cell,(u,v))
    for u in (V(w) for w in sorted(novel)):
        stats["bands"]+=1
        hit=strip(tiles,u,stats)
        if hit:
            return stats,hit
    return stats,None

dest=Path("research/certificates/changed-angle-q6-transverse-tips.json")
def save():
    dest.write_text(json.dumps(out,indent=2,default=int)+"\n")

save()
print("12 single and 12 paired packings; all fail by ordinary angle at a host P3",flush=True)
for R,data in zip(parents,out["parents"]):
    for (A,B),trial in zip(product(tips[3],tips[7]),data["pair"]):
        stats,hit=new_period(R,R+(A,B))
        trial["period"]=dict(stats)
        if hit:
            cells,uv=hit
            assert verify_cell(cells,*uv)
            trial["witness"]=dict(tiles=[list(map(point,t)) for t in cells],basis=list(map(point,uv)))
    save()
    print("New paired-motion attack",[(a["period"],"witness" in a) for a in data["pair"]],flush=True)
