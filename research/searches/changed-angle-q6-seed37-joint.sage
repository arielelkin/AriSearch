"""Unrestricted anchored joint and bounded enclosure search at seed 37."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

directory=Path("research/certificates")
saved=json.loads((directory/"changed-angle-q6-double-charge-growth.json").read_text())[37]["children"][0]["patch"]
L=tuple(tuple(K(list(map(QQ,c))) for c in r) for r in saved["lengths"])
T=tuple(poly(h,l) for h,l in zip(H,L))
parent=tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in saved["tiles"])
dest=directory/"changed-angle-q6-seed37-joint.json"
out=dict(seed=37,child=0,trials=[],endpoint_search=[],period_attack=[])
def save():
    dest.write_text(json.dumps(out,indent=2,default=int)+"\n")

seed15_src=Path("research/searches/changed-angle-q6-seed15-collar.sage").read_text()
exec(preparse(seed15_src[seed15_src.index("def face("):seed15_src.index("p,q = L")]))
exec(preparse(seed15_src[seed15_src.index("# Opposing edge coverage"):seed15_src.index("out[\"interior_test\"]")]))
exec(preparse(seed15_src[seed15_src.index("def aligned_seed4("):seed15_src.index("out[\"parent_seed4_aligned_contacts\"]")]))
exec(preparse(seed15_src[seed15_src.index("def targets("):seed15_src.index("budget = 160")]))
exec(preparse(seed15_src[seed15_src.index("areas=tuple(map(area,T))"):seed15_src.index("out[\"period_attack\"]")]))

def tip_fans(R,z,h,ids):
    sites={}
    for i in ids:
        for x in R[i][1]:
            if x!=z and cross(x-z,U[h])==0 and (x-z)*U[h]>0:
                sites[tuple(x)]=x
    return [fan_at(R,x) for x in sorted(sites.values(),key=lambda x:(x-z)*U[h])]

def summary(f):
    return f["roster"],f["widths"],f["gaps"]

assert clean_add((),parent) and not obstructions(parent) and not aligned_seed4(parent)
p,q=L
assert all(a!=b for a,b in [(p[0],q[0]),(p[1],q[5]),(p[2],q[3]),(p[4],q[2]),(q[4],q[6])])
assert q[1]==p[3]<p[4]==q[3]<p[2]<p[1]
z=parent[5][1][3]
assert z==parent[6][1][2]
joint=fan_at(parent,z)
assert joint["gaps"]==((17,8),) and joint["ordinary"]==(((4,4),),((8,),))
out["joint"]=joint
joint_live=[]
for word,add in options(T,z,joint):
    R=parent+add
    rec=dict(word=word,added=list(map(face,add)),overlaps=overlaps(parent,add),charged=word in joint["charged"])
    out["trials"].append(rec)
    assert not rec["overlaps"]
    rays=[(17,(5,6,7)),(1,(5,6,len(R)-1))]
    if len(add)==2:
        rays.insert(1,(21,(7,8)))
    rec["rays"]=[(h,tip_fans(R,z,h,ids)) for h,ids in rays]
    rec["failures"]=obstructions(R)
    rec["conditional_charge_failures"]=flagged(forms(T,R))
    if not rec["failures"]:
        joint_live.append(R)
    print("JOINT",[s for s,_ in add],[(h,list(map(summary,fs))) for h,fs in rec["rays"]],flush=True)
save()
assert len(out["trials"])==6 and len(joint_live)==1
R,=joint_live
i=7
A=R[i][1]
assert A[3]==parent[6][1][1] and A[0]==parent[5][1][4]

# Treat both forced endpoint fillings before the other exposed intervals.
def anchored_search(R,trace,anchors):
    if not anchors:
        return [R]
    x=anchors[0]
    f=fan_at(R,x)
    trace["fan"]=f
    trace["attempts"]=[]
    out=[]
    for word,add in options(T,x,f):
        rec=dict(word=word,charged=word in f["charged"])
        trace["attempts"].append(rec)
        if add is None:
            rec["slide"]=True
            continue
        rec["added"]=list(map(face,add))
        rec["overlaps"]=overlaps(R,add)
        if rec["overlaps"]:
            print("END",summary(f),[s for s,_ in add],"overlap",rec["overlaps"],flush=True)
            continue
        S=R+add
        rec["failures"]=obstructions(S)
        rec["conditional_charge_failures"]=flagged(forms(T,S))
        rec["aligned_seed4"]=aligned_seed4(S)
        print("END",summary(f),[s for s,_ in add],"gaps",list(map(summary,rec["failures"])),
              "aligned",rec["aligned_seed4"],flush=True)
        if not rec["failures"] and not rec["aligned_seed4"]:
            rec["next"]={}
            out.extend(anchored_search(S,rec["next"],anchors[1:]))
    return out

endpoint_trace={}
out["endpoint_search"].append(endpoint_trace)
live=anchored_search(R,endpoint_trace,(A[3],A[0]))
out["endpoint_survivors"]=[list(map(face,S)) for S in live]
save()

budget=180
def close(R,depth,trace):
    global budget
    c=cover(R,i)
    if complete(c):
        for j,row in enumerate(c):
            a,b=edges(R[i][1])[j]
            for interval in row:
                for t in interval["end"]:
                    disk_ok(a+K(list(map(QQ,t)))*(b-a),R)
        trace["enclosed"]=list(map(face,R))
        trace["support"]=c
        return R
    sites={}
    for j,row in enumerate(c):
        a,b=edges(R[i][1])[j]
        for interval in row:
            for t,full in zip(interval["end"],interval["full"]):
                if not full:
                    x=a+K(list(map(QQ,t)))*(b-a)
                    sites[tuple(x)]=x
    candidates=[]
    for x in sites.values():
        f=fan_at(R,x)
        if f["gaps"]:
            candidates.append((f,tuple(options(T,x,f))))
    exposed=[(j,I) for j,row in enumerate(c) for I in row if not I["opposing"]]
    trace["exposed"]=exposed
    trace["open_disks"]=[f for f,_ in candidates]
    if not candidates or depth==0 or budget==0:
        trace["stop"]="no anchored site" if not candidates else "depth/budget"
        return
    f,picks=min(candidates,key=lambda r:(all(a is None for _,a in r[1]),len(r[1])))
    trace["fan"]=f
    trace["attempts"]=[]
    for word,add in picks:
        rec=dict(word=word,charged=word in f["charged"])
        trace["attempts"].append(rec)
        if add is None:
            rec["slide"]=True
            continue
        if not budget:
            rec["stop"]="budget"
            return
        budget-=1
        rec["added"]=list(map(face,add))
        rec["overlaps"]=overlaps(R,add)
        if rec["overlaps"]:
            continue
        S=R+add
        rec["failures"]=obstructions(S)
        rec["conditional_charge_failures"]=flagged(forms(T,S))
        rec["aligned_seed4"]=aligned_seed4(S)
        if rec["failures"] or rec["aligned_seed4"]:
            continue
        rec["next"]={}
        result=close(S,depth-1,rec["next"])
        if result is not None:
            return result

out["collar_search"]=[]
for k,S in enumerate(live):
    trace=dict(index=k)
    out["collar_search"].append(trace)
    result=close(S,5,trace)
    print("COLLAR",k,"faces",len(result) if result else None,"remaining",budget,
          "exposed",[(j,I["starts"],I["ends"]) for j,I in trace.get("exposed",[])],flush=True)
    save()
    if result:
        stats,hit=attack(result)
        trial=dict(faces=len(result),stats=dict(stats))
        if hit:
            tiles,(u,v)=hit
            assert verify_cell(tiles,u,v)
            trial["period"]=dict(tiles=[list(map(point,t)) for t in tiles],basis=[point(u),point(v)])
        out["period_attack"].append(trial)
        save()
        print("PERIOD",trial,flush=True)
        break
