"""Independent algebraic-real audit of the Q6 adjacent interior witness."""
from pathlib import Path

audit_source=Path("research/reviews/changed-angle-q6-double-charge-check.sage").read_text()
exec(preparse(audit_source.split("E=VectorSpace")[0]))
exec(preparse("def options"+audit_source.split("def options",1)[1].split("old=json.loads")[0]))
exec(preparse("def area"+audit_source.split("def area",1)[1].split("import os")[0]))

parent=Path("research/certificates")
row=json.loads((parent/"changed-angle-q6-adjacent-interiors.json").read_text())
saved=json.loads((parent/"changed-angle-q6-double-charge-growth.json").read_text())[
    row["seed"]]["children"][0]["patch"]
cone=json.loads((parent/"changed-angle-q6-double-charge.json").read_text())["packings"][row["seed"]]
assert row["patch"]["lengths"]==saved["lengths"]==cone["lengths"]
T=build(cone)
_,base,nb=verify_patch(saved)
_,patch,np=verify_patch(row["patch"])
assert base==patch[:7] and nb==6 and np==9
assert [tuple(map(point,m["vertices"])) for m in cone["tiles"]]==base[:6]
p,q=[tuple(map(decode,L)) for L in saved["lengths"]]
assert q[3]==p[4] and p[1]==q[5] and q[1]==q[6]
assert p[1]<p[0]<q[4]<q[0] and q[1]<p[0] and q[4]>p[4]
assert base[6][4]==base[1][0] and base[6][3]==base[1][4]
assert patch[7][1]==base[2][4]==base[4][0]
assert patch[7][0]==base[4][1]==patch[8][5]
assert patch[8][6]==base[4][2]==base[6][2]
assert patch[8][0]==base[6][1]

def verify_coverage(P,records):
    assert [r["tile"] for r in records]==list(range(len(P)))
    whole=[]
    vertices={tuple(z) for t in P for z in t}
    for i,r in enumerate(records):
        assert len(r["sides"])==len(P[i])
        boundary_sites=set()
        for (a,b),side in zip(edges(P[i]),r["sides"]):
            cuts=sorted((vector(AA,z) for z in vertices if on(a,b,vector(AA,z))),
                        key=lambda z:(z-a)*(b-a))
            assert cuts[0]==a and cuts[-1]==b
            boundary_sites.update(map(tuple,cuts))
            intervals=[(decode(lo),decode(hi),j,k) for lo,hi,j,k in side["intervals"]]
            assert len(set(intervals))==len(intervals)
            S=b-a
            # Reconstruct the exterior incidence of each atomic interval
            # by intersecting the two exact support lines at its midpoint.
            missing=[]
            for x,y in zip(cuts,cuts[1:]):
                m=(x+y)/2
                t=(m-a)*S/(S*S)
                exterior=[]
                for j,Q in enumerate(P):
                    if j==i:
                        continue
                    for k,(c,d) in enumerate(edges(Q)):
                        if on(c,d,m) and not det(S,d-c):
                            far=next(z for z in Q if det(S,z-a))
                            own=next(z for z in P[i] if det(S,z-a))
                            assert det(S,far-a)*det(S,own-a)<0
                            exterior.append((j,k))
                assert len(exterior)<=1
                assert exterior==[(j,k) for lo,hi,j,k in intervals if lo<t<hi]
                missing.append(not exterior)
            for lo,hi,j,k in intervals:
                c,d=edges(P[j])[k]
                assert 0<=lo<hi<=1 and not det(S,d-c)
                assert a+lo*S in cuts and a+hi*S in cuts
                assert lo==max(AA(0),min((c-a)*S,(d-a)*S)/(S*S))
                assert hi==min(AA(1),max((c-a)*S,(d-a)*S)/(S*S))
            assert side["covered"]==(not any(missing))
        if all(s["covered"] for s in r["sides"]):
            assert all(star(P,vector(AA,z))[0]==() for z in boundary_sites)
            whole.append(i)
    return whole

assert verify_coverage(base,row["base_coverage"])==[1]
assert verify_coverage(patch,row["coverage"])==[1,4]
lo,hi,j,k=row["coverage"][1]["sides"][3]["intervals"][0]
assert (decode(lo),decode(hi),j,k)==(0,1,4,3)

def verify_completions(P,z,trials):
    gaps,w=star(P,z)
    (a,n),=gaps
    domain={}
    for (word,) in options(w,gaps):
        assert 12 not in word
        individual=[]
        first=a
        for x in word:
            matches={}
            for k,A in enumerate(T):
                for i in range(len(A)):
                    entering=ray(A[i-1]-A[i])
                    departing=ray(A[(i+1)%len(A)]-A[i])
                    if (entering-departing)%24!=x:
                        continue
                    for s in (-1,1):
                        native_start=departing if s==1 else -entering
                        spec=k,i,(first-native_start)%24,s
                        t=put(T,spec,z)
                        g,w=star([t],z)
                        assert (g,w)==((((first+x)%24,24-x),),(x,))
                        matches[spec]=t
            individual.append((x,matches))
            first=(first+x)%24
        for keys in product(*(d.keys() for _,d in individual)):
            domain[keys]=[d[key] for (_,d),key in zip(individual,keys)]
    assert set(domain)=={tuple(map(tuple,t["specs"])) for t in trials}
    good=[]
    for trial in trials:
        ss=tuple(map(tuple,trial["specs"]))
        R=P+domain[ss]
        conflicts=[[i,j] for i,j in combinations(range(len(R)),2) if j>=len(P) and not separation(R[i],R[j])]
        if conflicts:
            assert trial["result"]=="overlap" and conflicts==trial["collisions"]
            continue
        bad=[]
        fronts=[]
        sites=dict.fromkeys(tuple(x) for t in R for x in t)
        for k in sites:
            v=vector(AA,k)
            g,w=star(R,v)
            poss=options(w,g)
            labels=[[i,t.index(v)] for i,t in enumerate(R) if v in t]
            if g:
                fronts.append((labels,w,g,poss))
            if not poss:
                bad.append((labels,w,g))
        if bad:
            assert trial["result"]=="bad"
            assert json.loads(json.dumps(bad,default=int))==[
                [labels,sorted(w),g] for labels,w,g in trial["forbidden"]]
        else:
            assert trial["result"]=="live"
            verify_coverage(R,trial["coverage"])
            observed=[(labels,tuple(sorted(w)),tuple(map(tuple,g)),{tuple(map(tuple,o)) for o in poss})
                      for labels,w,g,poss in trial["fronts"]]
            assert observed==[(labels,w,g,set(poss)) for labels,w,g,poss in fronts]
            good.append((ss,R))
    return good

initial=verify_completions(base,base[2][4],row["first"])
assert initial==[(((0,1,20,-1),),patch[:8])]
for leg in row["second"]:
    i,j=leg["anchor"]
    good=verify_completions(patch[:8],patch[i][j],leg["trials"])
    assert [R for _,R in good].count(patch)==1
print("independently verified four initial poses, 18 outgoing trials, and all contact subdivisions",flush=True)
def verify_repeated_motions():
    P=patch
    specs=[m["spec"] for m in row["patch"]["tiles"]]
    groups={}
    shifts=set()
    for i,j in product(range(len(P)),repeat=2):
        k,_,h,s=specs[i]
        l,_,r,t=specs[j]
        if k!=l:
            continue
        hand=s*t
        heading=(r-hand*h)%24
        x,y=u[heading]
        A=matrix(AA,[[x,-hand*y],[y,hand*x]])
        b=P[j][0]-A*P[i][0]
        assert tuple(A*z+b for z in P[i])==P[j]
        groups.setdefault((heading,hand),set()).add(tuple(b))
        if hand==-1:
            shifts.add(tuple(b+A*b))
    for group in groups.values():
        for b,c in combinations(group,2):
            shifts.add(tuple(vector(AA,b)-vector(AA,c)))
    shifts.discard(tuple(O))
    shifts=[vector(AA,z) for z in {min(z,tuple(-vector(AA,z))) for z in shifts}]
    stats=row["period_stats"]
    assert row["same_kind_motions"]==stats["strip shifts"]==len(shifts)
    inventory={i*area(T[0])+j*area(T[1]) for i,j in product(
        range(1+sum(s[0]==0 for s in specs)),range(1+sum(s[0]==1 for s in specs))) if i+j}
    pairs=tuple(combinations(shifts,2))
    assert len(pairs)==stats["motion bases"]
    assert all(abs(det(a,b)) not in inventory for a,b in pairs)
    for a in shifts:
        folded=set()
        for p in P:
            q=ccw(p)
            v=floor(q[0]*a/(a*a))*a
            folded.add(tuple(sorted(tuple(z-v) for z in q)))
        folded=[tuple(vector(AA,z) for z in t) for t in folded]
        heights=[det(a,z) for q in folded for z in q]
        # Sorting to canonicalize a polygon discards its boundary order.
        # Recover each representative area from its face count.
        assert max(heights)-min(heights)!=sum(area(T[int(len(q)==7)]) for q in folded)

import os
if "period" in row:
    result=row["period"]
    assert cell([tuple(map(point,t)) for t in result["tiles"]],*map(point,result["basis"]))
else:
    verify_repeated_motions()
    assert row["period_stats"]["subsets"]==2^len(patch)-1
    assert row["period_stats"]["balanced subsets"]==sum(
        balanced_patch(motif) for n in range(1,len(patch)+1) for motif in combinations(patch,n))
    print("independently verified repeated-motion and strip attacks, and balanced-subset count",flush=True)
    if os.environ.get("Q6_ADJACENT_FULL_PERIOD_REPLAY"):
        assert attack(T,patch)==row["period_stats"]
        print("independently verified the full finite period attack",flush=True)
