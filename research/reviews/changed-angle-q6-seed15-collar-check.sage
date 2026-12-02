"""Independent exact clipping, product enumeration, and collar verification."""
from functools import lru_cache
from pathlib import Path
src = Path("research/reviews/two-host-changed-angle-check.sage").read_text()
exec(preparse(src.split("records=json.loads")[0]))
src = Path("research/reviews/changed-angle-q6-directed-repeat-check.sage").read_text()
exec(preparse(src[src.index("def clip("):src.index("def collisions(")]))
exec(preparse(src[src.index("@lru_cache(None)"):src.index("def fan_data(")]))

directory = Path("research/certificates")
read_cert = lambda name: json.loads((directory / ("changed-angle-q6-"+name+".json")).read_text())
saved = read_cert("double-charge-growth")[15]["children"][0]["patch"]
cert = read_cert("seed15-collar")

H = ((0,5,13,14,18),(0,5,6,13,14,15,18))
L = tuple(tuple(map(decode,ls)) for ls in saved["lengths"])
T = []
for hs,ls in zip(H,L):
    vertices=[vector(AA,(0,0))]
    for a,l in zip(hs,ls):
        assert l>0
        vertices.append(vertices[-1]+l*u[a])
    assert vertices.pop()==vertices[0]
    T.append(tuple(vertices))
W = tuple(tuple((h[j-1]+12-a)%24 for j,a in enumerate(h)) for h in H)
alphabet = set(sum(W,())+(12,))

def pose(spec,z):
    k,j,h,hand=spec
    x,y=u[h]
    M=matrix(AA,[[x,-hand*y],[y,hand*x]])
    return tuple(z+M*(a-T[k][j]) for a in T[k])

def certified_pose(row):
    polygon=tuple(map(point,row["vertices"]))
    assert pose(row["spec"],polygon[row["spec"][1]])==polygon
    return polygon

P=tuple(map(certified_pose,saved["tiles"]))
assert len(P)==7
assert all(det(b-a,x-a)>0 for p in P for a,b in edges(ccw(p)) for x in p if x not in (a,b))

collision_cache={}
def collides(a,b):
    # Keep both tuples alive as witnesses for the identity keys.
    k=tuple(sorted((id(a),id(b))))
    if k not in collision_cache:
        overlap=all(max(x[j] for x in a)>min(x[j] for x in b) and
                    max(x[j] for x in b)>min(x[j] for x in a) for j in (0,1))
        collision_cache[k]=(a,b,overlap and area2(clip(a,b))>0)
    return collision_cache[k][2]

def conflicts(R,base=0):
    return [(i,j) for i,j in combinations(range(len(R)),2) if j>=base and collides(R[i],R[j])]

def cloud(R):
    return {tuple(x) for p in R for x in p}

def forbidden(R):
    return {x for x in cloud(R) if any(not words(n) for a,n in star(R,vector(AA,x))[0])}

def check_fan(R,x,record):
    gaps,w=star(R,x)
    plain=tuple(product(*(words(n) for a,n in gaps)))
    charged=tuple(word for word in plain if good(w+sum(word,())))
    assert x==point(record["point"])
    assert ([list(g) for g in gaps],list(w))==(record["gaps"],record["widths"])
    for key,ws in (("ordinary",plain),("charged",charged)):
        assert record[key]==[[list(w) for w in word] for word in ws]
    participants=[]
    for i,p in enumerate(R):
        if x in p:
            participants.append([i,p.index(x)])
        else:
            participants.extend([i,["edge",j]] for j,(a,b) in enumerate(edges(p)) if on(a,b,x))
    assert participants==record["roster"]
    return gaps,plain

def check_summary(R,base,record):
    collision=conflicts(R,base)
    assert record["overlaps"]==list(map(list,collision))
    if not collision:
        for f in record["ordinary_failures"]:
            gaps,_=check_fan(R,point(f["point"]),f)
            assert any(not words(n) for a,n in gaps)

assert not conflicts(P) and not forbidden(P)
p,q=L
z=P[0][4]
assert z==P[3][6] and p[2]==q[3] and p[1]==q[5] and p[2]<q[5]
check_fan(P,z,cert["joint"])
assert star(P,z)==(((1,4),),(9,11)) and words(4)==((4,),)
initial=cases(z,(4,),1)
assert set(initial)=={(tuple(trial["inserted"]["spec"]),) for trial in cert["trials"]}
trial_r,trial_d=sorted(cert["trials"],key=lambda t:t["inserted"]["spec"][3])
A,=initial[((0,2,12,1),)]
B,=initial[((0,2,18,-1),)]
for poly,trial in ((A,trial_d),(B,trial_r)):
    assert poly==certified_pose(trial["inserted"])
    check_summary(P+(poly,),7,trial)

# At this metric P3 is the nearer reflected tip, on side 5 of tile 3.
s=B[3]
assert s==z+p[2]*u[5] and P[3][5]==z+q[5]*u[5]
assert star((P[3],B),s)==(((4,1),),(11,12))
check_fan(P+(B,),s,trial_r["endpoints"][0])
assert words(1)==() and trial_r["choices"]==[[]]

R=P+(A,)
x,y=A[3],A[1]
assert x==P[0][3]==z+p[2]*u[1]
assert y==P[3][5]==z+p[1]*u[5]
for site,record in zip((x,y),trial_d["endpoints"]):
    check_fan(R,site,record)
assert star(R,x)==(((18,8),),(5,11))
assert star(R,y)==(((0,6),),(7,11))
assert words(8)==((4,4),(8,)) and words(6)==((6,),)
X={s:polys for w in words(8) for s,polys in cases(x,w,18).items()}
Y=cases(y,(6,),0)
assert len(X)==6 and len(Y)==4

for rec in trial_d["choices"][0]:
    spec=tuple(map(tuple,rec["specs"]))
    S=R+X[spec]
    check_summary(S,8,rec)
    if spec!=((0,4,0,1),):
        assert not conflicts(S,8)
        gaps,widths=star((P[0],X[spec][0]),P[0][2])
        assert gaps==((17,1),) and widths==(11,12)
assert {tuple(map(tuple,rec["specs"])) for rec in trial_d["choices"][0]}==set(X)
first=((0,4,0,1),)
S=R+X[first]
assert star(S,y)==star(R,y)
for rec in trial_d["choices"][1]:
    yn=tuple(map(tuple,rec["specs"]))
    F=S+Y[yn]
    check_summary(F,9,rec)
    if yn[0][3]==-1:
        assert star((P[3],Y[yn][0]),P[3][4])==(((6,1),),(11,12))
assert {tuple(map(tuple,rec["specs"])) for rec in trial_d["choices"][1]}==set(Y)

# Compare the full joint product without the search's intermediate pruning.
live=set()
for xa,ya in product(X,Y):
    F=R+X[xa]+Y[ya]
    if conflicts(F,8):
        continue
    if xa!=first:
        assert star((P[0],X[xa][0]),P[0][2])==(((17,1),),(11,12))
        continue
    if ya[0][3]==-1:
        assert star((P[3],Y[ya][0]),P[3][4])==(((6,1),),(11,12))
        continue
    if not forbidden(F):
        live.add((xa,ya))
assert live=={(first,((k,0,0,1),)) for k in (0,1)}
assert live=={tuple(tuple(map(tuple,ss)) for ss in row["history"]) for row in cert["survivors"]}
for row in cert["survivors"]:
    xa,ya=tuple(tuple(map(tuple,ss)) for ss in row["history"])
    assert R+X[xa]+Y[ya]==tuple(map(certified_pose,row["tiles"]))
print("Two initial hands, 24 independent joint products, two ordinary survivors",flush=True)

def forbidden_alignment(R):
    matches=[]
    for i,A in enumerate(R):
        if len(A)!=5:
            continue
        for j,B in enumerate(R):
            if len(B)!=7 or A[0]!=B[5]:
                continue
            v,w=A[4]-A[0],B[4]-B[5]
            if det(v,w)==0 and v*w>0 and turn(A)!=turn(B):
                matches.append([i,j])
    return matches

ten=tuple(tuple(map(certified_pose,row["tiles"])) for row in cert["survivors"])
assert [forbidden_alignment(R) for R in (P,)+ten]==cert["parent_seed4_aligned_contacts"]
assert forbidden_alignment(ten[0])==[[9,3]] and not forbidden_alignment(ten[1])
print("The P0 finish inherits the forbidden incidence (9,3); the Q0 finish avoids it",flush=True)

branch=next(b for b in cert["collar_search"] if b.get("target")==7)
assert branch["parent"]==1 and len(branch["trials"])==1
step,=branch["trials"]
R=ten[1]
site=R[7][4]
assert site==R[8][3]
check_fan(R,site,branch["site"])
assert star(R,site)==(((1,5),),(8,11)) and words(5)==((5,),)
assert set(cases(site,(5,),1))=={((1,3,12,1),),((1,3,19,-1),)}
C,=cases(site,(5,),1)[((1,3,12,1),)]
assert (C,)==tuple(map(certified_pose,step["tiles"]))
F=R+(C,)
assert F==tuple(map(certified_pose,step["search"]["tiles"]))
assert not conflicts(F) and not forbidden(F) and not forbidden_alignment(F)
assert step["search"]["interior"]==7 and not step["charge_failures"]
assert all(any(good(w+sum(ws,())) for ws in product(*(words(n) for a,n in gaps)))
           for x in cloud(F) for gaps,w in [star(F,vector(AA,x))])

# Recompute the cuts from all vertex incidences and explicitly check
# that the opposing edge runs in the opposite CCW direction.
support=[]
for j,(a,b) in enumerate(edges(F[7])):
    sites=sorted((vector(AA,t) for t in cloud(F) if on(a,b,vector(AA,t))),
                 key=lambda x:(x-a)*(b-a))
    assert sites==[a,b]
    matches=[(i,k) for i,Q in enumerate(F) if i!=7
             for k,(c,d) in enumerate(edges(Q)) if a==d and b==c and turn(Q)==1
             or i!=7 and a==c and b==d and turn(Q)==-1]
    assert len(matches)==1
    support.extend(matches)
    for x in sites:
        assert star(F,x)[0]==()
        distances=[dist2(x,c,d) for Q in F
                   if any(on(e,f,x) for e,f in edges(Q))
                   for c,d in edges(Q) if not on(c,d,x)]
        assert distances and min(distances)>QQ(1)/10^12
assert support==[(9,0),(3,5),(0,3),(8,3),(10,2)]
assert support==[tuple(s[0]["opposing"][0]) for s in branch["coverage"]]
print("Tile 7 collar has five complete full-side supports and five positive-radius disks",flush=True)

# Exact fundamental cell check in lattice coordinates. Area 1 on the
# unit torus plus pairwise disjoint interiors implies full coverage.
trial,=tuple(r for r in cert["period_attack"] if "period" in r)
assert trial["patch"]==2
u0,v0=map(point,trial["period"]["basis"])
center_sum=F[1][0]+F[4][0]
assert u0==center_sum-F[9][0]-F[10][0]
assert v0==center_sum-F[0][0]-F[10][0]
D=det(u0,v0)
assert D!=0
to_basis=lambda z: vector(AA,(det(z,v0)/D,det(u0,z)/D))
cells=tuple(tuple(map(point,t)) for t in trial["period"]["tiles"])
lattice=tuple(tuple(to_basis(z) for z in p) for p in cells)
assert sum(map(area2,lattice))==2
assert sorted(map(len,cells))==[5]*4+[7]*4

def trace_to_source(Q,P):
    if len(Q)!=len(P):
        return False
    for A in (P,P[::-1]):
        for i in range(len(P)):
            B=A[i:]+A[:i]
            d=Q[0]-B[0]
            if tuple(x+d for x in B)==Q and all(x in ZZ for x in to_basis(d)):
                return True
    return False

reps=[tuple(i for i,p in enumerate(F) if trace_to_source(q,p)) for q in cells]
assert reps and all(reps) and sorted(sum(reps,()))==list(range(11))
bbox=[[(min(z[j] for z in p),max(z[j] for z in p)) for j in (0,1)] for p in lattice]
tests=0
for i,P in enumerate(lattice):
    for j in range(i,len(lattice)):
        Q=lattice[j]
        ranges=[range(floor(a-d)+1,ceil(b-c))
                for (a,b),(c,d) in zip(bbox[i],bbox[j])]
        for m,n in product(*ranges):
            if i==j and m==0 and n==0:
                continue
            tests+=1
            r=tuple(z+vector(AA,(m,n)) for z in Q)
            assert not area2(clip(P,r))
print("Verified exact unit-torus area and",tests,"lattice-image intersection tests",flush=True)
print("8 cell representatives from source classes",reps,flush=True)
