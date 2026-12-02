"""Independent native-coordinate replay of the strict seed-34 subdivision."""
from pathlib import Path
src = Path("research/reviews/changed-angle-q6-transverse-tips-check.sage").read_text()
src = src.split('cert=load("transverse-tips")')[0].replace(
    'load("adjacent-interiors")["patch"]',
    'load("double-charge-growth")[34]["children"][1]["patch"]')
exec(preparse(src))

cert=load("seed34-subdivision")
z=P[5][2]
a,b=edges(P[2])[3]
p,q=tuple(tuple(map(decode,r)) for r in saved["lengths"])
assert p[4]<p[2]<p[1]<p[3] and p[3]!=q[1]
assert p[0]==q[0] and p[1]==q[4] and p[2]==q[6] and p[4]==q[3]
assert a==P[5][1] and a==z+p[1]*u[5] and b==z+(p[3]-p[1])*u[17]
assert b-z==2*p[4]*u[17]
assert star(P,z)==(((17,8),),(4,12))
assert words(8)==((4,4),(8,))
assert all(separation(v,w) for v,w in combinations(P,2))

def cloud(R):
    return {tuple(x):x for t in R for x in t}

def roster(R,x):
    return [[int(i),int(j) if x==v else ["edge",int(j)]]
            for i,t in enumerate(R) for j,(v,w) in enumerate(edges(t))
            if x==v or (x!=w and on(v,w,x))]

def fan_data(R,x):
    g,w=star(R,x)
    ordinary=tuple(product(*(words(n) for _,n in g)))
    charged=tuple(word for word in ordinary if good(w+sum(word,())))
    return g,w,ordinary,charged

def compare_fan(R,row):
    x=point(row["point"])
    g,w,ord,charged=fan_data(R,x)
    def canon(s):
        return {tuple(map(tuple,t)) for t in s}
    assert roster(R,x)==row["roster"]
    assert g==tuple(map(tuple,row["gaps"])) and w==tuple(row["widths"])
    assert canon(ord)==canon(row["ordinary"]) and canon(charged)==canon(row["charged"])

def bad_sites(R):
    return {coords for coords,x in cloud(R).items()
            if any(not words(n) for _,n in star(R,x)[0])}

def read_pose(row):
    t=readface(row)
    assert pose(row["spec"],t[row["spec"][1]])==t
    return t

assert not bad_sites(P)
choices={s:A for w in words(8) for s,A in cases(z,w,17).items()}
records={tuple(tuple(t["spec"]) for t in r["added"]):r for r in cert["trials"]}
assert len(choices)==6 and set(choices)==set(records)
live=[]
for s,A in sorted(choices.items()):
    R=P+A
    rec=records[s]
    assert A==tuple(map(read_pose,rec["added"]))
    assert all(separation(R[i],R[j]) for i,j in combinations(range(len(R)),2) if j>=len(P))
    assert not rec["overlaps"]
    assert tuple(h for h,_ in rec["rays"])==((17,21,1) if len(A)==2 else (17,1))
    for h,rows in rec["rays"]:
        got={coords for coords,x in cloud(R).items() if det(x-z,u[h])==0 and (x-z)*u[h]>0}
        assert got=={tuple(point(r["point"])) for r in rows}
        for r in rows:
            compare_fan(R,r)
    assert (a,b)==tuple(point(r["point"]) for r in rec["corners"])
    for r in rec["corners"]:
        compare_fan(R,r)
    dead=bad_sites(R)
    assert dead=={tuple(point(r["point"])) for r in rec["failures"]}
    for r in rec["failures"]:
        compare_fan(R,r)
    if len(A)==2 or s[0][3]==1:
        x=P[5][3]
        gap=2 if len(A)==2 and s[-1][3]==-1 else 1
        assert star((P[5],A[-1]),x)[0][0][1]==gap
        assert tuple(x) in dead
    else:
        assert not dead
        charge_sites={coords for coords,x in cloud(R).items() if not fan_data(R,x)[3]}
        assert charge_sites=={tuple(A[0][0])}
        assert star(R,A[0][0])==(((19,6),),(6,12))
        live.append(R)
    print("Joint",s,"ordinary losses",len(dead),flush=True)

R,=live
C=R[7]
assert C[3]==z+p[3]*u[17] and C[0]==z+p[4]*u[1]
B=P[2][0]
assert B==P[4][1]==b+p[4]*u[13]
# Verify every opposing atomic interval and each disk of the strict-cut survivor.
trace=cert["collar_search"]
support=next(r["support"] for r in cert["trials"] if not r["failures"])
for j,((v,w),row) in enumerate(zip(edges(R[2]),support)):
    side=w-v
    cuts=sorted(((x-v)*side/(side*side),x) for x in cloud(R).values() if on(v,w,x))
    assert len(cuts)==len(row)+1
    for ((lo,x),(hi,y)),rec in zip(zip(cuts,cuts[1:]),row):
        against=[(i,k) for i,t in enumerate(R) if i!=2 for k,(c,d) in enumerate(edges(t))
                 if on(c,d,x) and on(c,d,y) and ((d-c)*side)*turn(t)*turn(R[2])<0]
        assert [lo,hi]==list(map(decode,rec["end"]))
        assert [list(t) for t in against]==rec["opposing"]
        assert [not star(R,t)[0] for t in (x,y)]==rec["full"]
        for x in (x,y):
            if not star(R,x)[0]:
                incident=(t for t in R if any(on(c,d,x) for c,d in edges(t)))
                assert min(dist2(x,c,d) for t in incident for c,d in edges(t) if not on(c,d,x))>0
assert [(j,r["starts"],r["ends"]) for j,row in enumerate(support) for r in row if not r["opposing"]]==[
    (4,roster(R,b),roster(R,B))]
assert star(R,b)==(((13,4),),(8,12))
assert star(R,B)==(((14,11),),(6,7))
assert star(R,z)==((),(4,8,12))

# The two endpoint caps must both overrun side 4. At B, compare the
# half-plane of each cap and the anchored wedge of tile 4.
assert words(4)==((4,),)
caps=cases(b,(4,),13)
rows={tuple(tuple(t["spec"]) for t in r["added"]):r for r in trace["attempts"]}
assert set(caps)==set(rows) and len(rows)==2
assert star((P[4],),B)==(((14,17),),(7,))
for s,(cap,) in caps.items():
    record=rows[s]
    assert cap==read_pose(record["added"][0])
    i,length=(3,p[2]) if s[0][3]==1 else (1,p[1])
    end=cap[i]
    assert end==b+length*u[13] and on(b,end,B) and B not in (b,end)
    assert star((cap,),B)==(((1,12),),(12,))
    exact=[(j,8) for j,t in enumerate(R) if not separation(cap,t)]
    assert exact==list(map(tuple,record["overlaps"]))==[(4,8)]
    intersection=clip(ccw(cap),ccw(P[4]))
    assert area2(intersection)>0
    witness=sum(intersection,vector(AA,(0,0)))/len(intersection)
    assert all(det(d-c,witness-c)>0 for t in (cap,P[4]) for c,d in edges(ccw(t)))
    # Move only the opposing fan to the cap tip to test the comparison tie.
    shift=end-B
    host_tip=tuple(x+shift for x in R[2])
    flank=tuple(x+shift for x in P[4])
    tie=star((host_tip,flank,cap),end)
    assert tie==(((),(6,7,11)) if i==3 else (((14,4),),(6,7,7)))
    print("Cap",s,"clashes with 4, equality fan",tie,flush=True)
assert cert["enclosures"]==[]
print("Strict cut and five side covers verified, side 4 the sole exposed interval.",flush=True)

# Independently recreate the same-kind motions, their glide squares and
# translational differences. Test all pairs and every folded straight band.
F=R
src=Path("research/reviews/changed-angle-q6-seed37-joint-check.sage").read_text()
src=src[src.index("from collections import defaultdict"):]
src=src.replace("assert len(shift_vectors)==68","assert len(shift_vectors)==25")
src=src.replace("product(range(10),range(5))","product(range(7),range(3))")
src=src.replace("==9 and sum(len(t)==7 for t in F)==4","==6 and sum(len(t)==7 for t in F)==2")
src=src.replace("assert bases==2278 and bands==68 and sum(results.values())==30",
                "assert bases==300 and bands==25 and not results")
exec(preparse(src))
