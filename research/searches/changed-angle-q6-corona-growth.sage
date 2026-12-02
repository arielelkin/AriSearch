"""Grow the certified free collar at its smallest anchored joint domain."""
from pathlib import Path
import os
os.environ["Q6_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-corona.sage").read_text()))
exec(preparse(Path("research/searches/two-host-changed-angle-period.sage").read_text().split("original_verify = ")[0]))

tied=bool(os.environ.get("Q6_TIED"))
name="tied" if tied else "free"
source="tied-collar" if tied else "free-collar"
rows=json.loads(Path(f"research/certificates/changed-angle-q6-{source}.json").read_text())
row=next(r for r in rows if r["kind"]=="tied grew") if tied else rows[-1]
L=tuple(tuple(K([QQ(x) for x in c]) for c in r) for r in row["lengths"])
T=tuple(poly(h,l) for h,l in zip(H,L))
seed=tuple((tuple(t["spec"]),tuple(map(point,t["vertices"]))) for t in row["tiles"])
star=tuple(row["star"])
# The parent search uses point() to encode in record().
def point(z):
    return list(map(encode,z))

positive=[]
rejected=[]
largest=(seed,)
complete=[]
budget=200
max_additions=4
frontier_records=[]

def grow(patch,depth):
    global largest,budget
    if budget==0:
        complete.append(("budget",patch))
        return
    budget-=1
    C["nodes"]+=1
    f,bad=audit(T,patch)
    if bad:
        C["forbidden exterior"]+=1
        rejected.append(patch)
        print("BAD",patch[-1][0],[(point(z),w,g) for z,w,g in bad],flush=True)
        return
    positive.append(patch)
    if len(patch)>len(largest[-1]):
        largest+=(patch,)
    if depth==max_additions:
        complete.append(("depth",patch))
        return
    tasks=[]
    for z,w,g in f:
        if len(w)<2 or len(g)!=1:
            continue
        a,_=g[0]
        words=tuple(x[0] for x in complete_options(w,g))
        if any(12 in word for word in words):
            continue
        hits=tuple(fits(T,patch,z,a,words))
        if not hits:
            C["empty anchored joint"]+=1
            if len(frontier_records)<10:
                frontier_records.append((patch,z,w,g))
            return
        tasks.append((hits,z,w,g))
    if not tasks:
        complete.append(("no finite joint selected",patch))
        return
    hits,z,w,g=min(tasks,key=lambda task:len(task[0]))
    print("GROW",depth,len(patch),"joint",point(z),w,g,"hands",len(hits),flush=True)
    for add in hits:
        grow(patch+add,depth+1)

def period(patches):
    pstats=Counter()
    for i,L0 in ((6,metric(6)),(3,metric(3)),("free",L)):
        P=poly(H[0],L0[0])
        print("P_ONLY_NECESSARY",i, "signs",
              [sign(L0[0][a]-L0[0][b]) for a,b in ((2,4),(3,4),(1,2))],flush=True)
    for k,j in ((0,0),(0,1),(1,1)):
        hit=mixed_joins(T[k],T[j],pstats)
        if hit:
            return pstats,hit
    for p in patches:
        native=tuple(t for _,t in p)
        tiles=tuple(ccw(t) for t in native)
        nets=tuple(net(t) for t in tiles)
        for mask in range(1,2^len(tiles)):
            ids=tuple(i for i in range(len(tiles)) if mask&(1<<i))
            pstats["patch subsets"]+=1
            if any(sum(nets[i][d] for i in ids) for d in range(12)):
                continue
            pstats["balanced subsets"]+=1
            motif=tuple(tiles[i] for i in ids)
            u=basis(motif)
            if u:
                return pstats,(motif,u)
        shifts=translations(native)
        contents=tuple(sum(len(t)==size for t in tiles) for size in (5,7))
        areas=tuple(map(area,T))
        inventories={a*areas[0]+b*areas[1] for a,b in product(
            range(contents[0]+1),range(contents[1]+1)) if a+b}
        for u,v in combinations(shifts,2):
            pstats["motion bases"]+=1
            det=cross(u,v)
            if abs(det) not in inventories:
                continue
            pstats["area-compatible motion bases"]+=1
            folded={}
            for t in tiles:
                b=floor(cross(t[0],v)/det)*u+floor(cross(u,t[0])/det)*v
                g=tuple(x-b for x in t)
                folded.setdefault(key(g),g)
            motif=tuple(folded.values())
            if verify_cell(motif,u,v):
                return pstats,(motif,(u,v))
        for u in shifts:
            pstats["straight strips"]+=1
            hit=strip(tiles,u,pstats)
            if hit:
                return pstats,hit
    return pstats,None

grow(seed,0)
print("GROWTH",dict(C),"frontier",len(complete),"largest",len(largest[-1]),flush=True)
out=[record(name,L,star,p,"growth frontier "+reason) for reason,p in complete]
for p,z,w,g in frontier_records:
    r=record(name,L,star,p,"empty anchored joint")
    r["empty_joint"]=point(z)
    out.append(r)
for p in rejected:
    out.append(record(name,L,star,p,"forbidden exterior after growth"))
for p in largest:
    out.append(record(name,L,star,p,"largest at visit"))
Path("research/certificates/changed-angle-q6-"+("tied-" if tied else "")+"growth.json").write_text(json.dumps(out,indent=2)+"\n")
pstats,hit=period(positive)
print("PERIOD",dict(pstats),bool(hit),flush=True)
if hit:
    tiles,(u,v)=hit
    assert verify_cell(tiles,u,v)
    Path("research/certificates/changed-angle-q6-period.json").write_text(
        json.dumps(dict(lengths=row["lengths"],period=[point(u),point(v)],
                        tiles=[list(map(point,t)) for t in tiles]),indent=2)+"\n")
