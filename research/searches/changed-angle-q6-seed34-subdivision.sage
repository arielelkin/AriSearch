"""Exact seed-34 strict-cut enclosure and finite periodicity attack."""
from pathlib import Path
src = Path("research/searches/changed-angle-q6-seed37-joint.sage").read_text()
setup = src[:src.index("assert clean_add")]
setup = setup.replace('[37]["children"][0]', '[34]["children"][1]')
setup = setup.replace("seed37-joint.json", "seed34-subdivision.json")
setup = setup.replace("seed=37,child=0", "seed=34,child=1")
exec(preparse(setup))

z=parent[5][1][2]
target=2
joint=fan_at(parent,z)
assert joint["gaps"]==((17,8),) and joint["widths"]==[4,12]
assert clean_add((),parent) and not obstructions(parent)
out["joint"]=joint
eligible=[]
patches=[]
for word,add in options(T,z,joint):
    assert add is not None
    R=parent+add
    rows=[(h,tip_fans(R,z,h,tuple(range(len(R)))))
          for h in ((17,21,1) if len(add)==2 else (17,1))]
    rec=dict(added=list(map(face,add)),overlaps=overlaps(parent,add),rays=rows,
             corners=[fan_at(R,parent[target][1][j]) for j in (3,4)],
             failures=obstructions(R),conditional_charge_failures=flagged(forms(T,R)))
    out["trials"].append(rec)
    if not rec["overlaps"] and not rec["failures"]:
        eligible.append(R)
        rec["support"]=cover(R,target)
assert len(out["trials"])==6 and len(eligible)==1
out["enclosures"]=[]
save()

budget=240
seen=set()
def close(R,depth,trace):
    global budget
    key=tuple(sorted(tuple(tuple(x) for x in t) for _,t in R))
    if key in seen:
        trace["stop"]="duplicate patch"
        return
    seen.add(key)
    patches.append(R)
    c=cover(R,target)
    trace["exposed"]=[(j,I) for j,row in enumerate(c) for I in row if not I["opposing"]]
    if complete(c):
        for j,row in enumerate(c):
            a,b=edges(R[target][1])[j]
            for interval in row:
                for t in interval["end"]:
                    disk_ok(a+K(list(map(QQ,t)))*(b-a),R)
        trace["support"]=c
        out["enclosures"].append(dict(tiles=list(map(face,R)),support=c))
        print("ENCLOSED",len(R),"count",len(out["enclosures"]),flush=True)
        save()
        return
    sites={}
    for j,row in enumerate(c):
        a,b=edges(R[target][1])[j]
        for interval in row:
            for t,full in zip(interval["end"],interval["full"]):
                if not full:
                    x=a+K(list(map(QQ,t)))*(b-a)
                    sites[tuple(x)]=x
    candidates=[]
    for x in sites.values():
        f=fan_at(R,x)
        if f["gaps"]:
            candidates.append((x,f,tuple(options(T,x,f))))
    trace["open_disks"]=[f for _,f,_ in candidates]
    if not candidates or depth==0 or budget==0:
        trace["stop"]="no anchored site" if not candidates else "depth/budget"
        trace["restart"]=list(map(face,R))
        return
    x,f,picks=min(candidates,key=lambda r:(all(a is None for _,a in r[2]),len(r[2])))
    trace["fan"]=f
    trace["attempts"]=[]
    for word,add in picks:
        rec=dict(word=word,charged=word in f["charged"])
        trace["attempts"].append(rec)
        if add is None:
            rec["slide"]=dict(anchor=point(x),
                              oriented_gaps=f["gaps"],
                              parameters="for each 12 wedge, distance along its first ray to the first side endpoint lies strictly between 0 and that side length")
            rec["restart"]=list(map(face,R))
            continue
        if not budget:
            rec["stop"]="budget"
            rec["restart"]=list(map(face,R))
            return
        budget-=1
        rec["added"]=list(map(face,add))
        rec["overlaps"]=overlaps(R,add)
        if rec["overlaps"]:
            continue
        S=R+add
        rec["failures"]=obstructions(S)
        rec["conditional_charge_failures"]=flagged(forms(T,S))
        if rec["failures"]:
            continue
        rec["next"]={}
        close(S,depth-1,rec["next"])
    if depth>=6:
        print("LEVEL",depth,"faces",len(R),"options",len(picks),"left",budget,flush=True)
        save()

out["collar_search"]={}
close(eligible[0],7,out["collar_search"])
out["search_counts"]=dict(anchored_trial_budget=240,trials=240-budget,nonduplicate_patches=len(patches))
save()
for index,R in enumerate(reversed(patches)):
    stats,hit=attack(R)
    trial=dict(index=index,faces=len(R),stats=dict(stats))
    if hit:
        tiles,(u,v)=hit
        assert verify_cell(tiles,u,v)
        trial["source"]=list(map(face,R))
        trial["period"]=dict(tiles=[list(map(point,t)) for t in tiles],basis=[point(u),point(v)])
    out["period_attack"].append(trial)
    print("PERIOD",index,len(R),stats,"hit",bool(hit),flush=True)
    save()
    if hit:
        break
