"""Exact independent reconstruction and whole-parent test of seed 37."""
from functools import lru_cache
from pathlib import Path

src=Path("research/reviews/two-host-changed-angle-check.sage").read_text()
exec(preparse(src.split("records=json.loads")[0]))
src=Path("research/reviews/changed-angle-q6-directed-repeat-check.sage").read_text()
exec(preparse(src[src.index("def clip("):src.index("def hit(")]))
exec(preparse(src[src.index("@lru_cache(None)"):src.index("def fan_data(")]))

saved=json.loads(Path("research/certificates/changed-angle-q6-double-charge-growth.json").read_text())[37]["children"][0]["patch"]
H=((0,5,13,14,18),(0,5,6,13,14,15,18))
W=tuple(tuple((h[j-1]+12-a)%24 for j,a in enumerate(h)) for h in H)
alphabet=set(sum(W,())+(12,))
L=tuple(tuple(map(decode,r)) for r in saved["lengths"])
T=[]
for hs,ls in zip(H,L):
    vertices=[vector(AA,(0,0))]
    for a,l in zip(hs,ls):
        assert l>0
        vertices.append(vertices[-1]+l*u[a])
    assert vertices.pop()==vertices[0]
    T.append(tuple(vertices))

def pose(spec,z):
    k,j,h,s=spec
    x,y=u[h]
    M=matrix(AA,[[x,-s*y],[y,s*x]])
    return tuple(z+M*(v-T[k][j]) for v in T[k])

P=tuple(tuple(map(point,t["vertices"])) for t in saved["tiles"])
for R,t in zip(P,saved["tiles"]):
    assert pose(t["spec"],R[t["spec"][1]])==R
    assert all(det(b-a,x-a)>0 for a,b in edges(ccw(R)) for x in R if x not in (a,b))

def clip_area(a,b):
    if any(max(x[j] for x in a)<=min(x[j] for x in b) or
           max(x[j] for x in b)<=min(x[j] for x in a) for j in (0,1)):
        return AA(0)
    return area2(clip(a,b))

def collision_list(R,after=0):
    return [(i,j) for i,j in combinations(range(len(R)),2) if j>=after and clip_area(R[i],R[j])>0]

def roster(R,x):
    return tuple((i,p.index(x)) if x in p else (i,("edge",k))
                 for i,p in enumerate(R) for k,(a,b) in enumerate(edges(p))
                 if x==a or (x not in p and on(a,b,x)))

def fan(R,x):
    gaps,widths=star(R,x)
    ordinary=tuple(product(*(words(n) for a,n in gaps)))
    return roster(R,x),gaps,widths,ordinary

def failures(R):
    cloud={tuple(x):x for p in R for x in p}
    return tuple(f for x in cloud.values() if not (f:=fan(R,x))[3])

def tip(R,z,heading,ids):
    result=[]
    for i in ids:
        for j,x in enumerate(R[i]):
            if x!=z and ray_test(x-z,heading):
                result.append((i,j,(x-z)*u[heading],x))
    return sorted(result,key=lambda t:(t[2],t[0],t[1]))

def ray_test(v,h):
    return det(v,u[h])==0 and v*u[h]>0

cert=json.loads(Path("research/certificates/changed-angle-q6-seed37-joint.json").read_text())

def certified_pose(row):
    polygon=tuple(map(point,row["vertices"]))
    assert pose(row["spec"],polygon[row["spec"][1]])==polygon
    return polygon

def forbidden_alignment(R):
    return [(i,j) for i,a in enumerate(R) if len(a)==5
            for j,b in enumerate(R) if len(b)==7 and a[0]==b[5]
            and turn(a)!=turn(b) and det(a[4]-a[0],b[4]-b[5])==0
            and (a[4]-a[0])*(b[4]-b[5])>0]

def charge_failures(R):
    result=[]
    for x in {tuple(v):v for p in R for v in p}.values():
        r,g,w,o=fan(R,x)
        if not any(good(w+sum(ws,())) for ws in o):
            result.append((r,g,w))
    return result

assert len(P)==7 and not collision_list(P) and not failures(P)
assert not forbidden_alignment(P) and not charge_failures(P)
p,q=L
assert all(a!=b for a,b in [(p[0],q[0]),(p[1],q[5]),(p[2],q[3]),(p[4],q[2]),(q[4],q[6])])
assert q[1]==p[3]<p[4]==q[3]<p[2]<p[1]

z=P[5][3]
assert z==P[6][2] and star(P,z)==(((17,8),),(5,11))
trials={s:a for w in words(8) for s,a in cases(z,w,17).items()}
records={tuple(tuple(t["spec"]) for t in r["added"]):r for r in cert["trials"]}
assert len(trials)==6 and set(trials)==set(records)
live={}
for s,a in trials.items():
    record=records[s]
    R=P+a
    assert a==tuple(map(certified_pose,record["added"]))
    assert collision_list(R,len(P))==record["overlaps"]==[]
    expected={17,1} if len(a)==1 else {17,21,1}
    assert {h for h,_ in record["rays"]}==expected
    for h,fs in record["rays"]:
        ids=tuple(range(7,len(R))) if h==21 else (5,6)+(7 if h==17 else len(R)-1,)
        sites={tuple(f[3]) for f in tip(R,z,h,ids)}
        assert sites=={tuple(point(r["point"])) for r in fs}
        for r in fs:
            participants,gaps,widths,ordinary=fan(R,point(r["point"]))
            assert json.loads(json.dumps(participants,default=int))==r["roster"]
            assert list(map(list,gaps))==r["gaps"] and list(widths)==r["widths"]
            assert [[list(w) for w in piece] for piece in ordinary]==r["ordinary"]
    bad=failures(R)
    assert {(f[0],f[1]) for f in bad}=={(roster(R,point(r["point"])),tuple(map(tuple,r["gaps"])))
                                        for r in record["failures"]}
    if len(a)==2:
        assert star((P[5],a[1]),P[5][4])==(((1,1),),(11,12))
        lhand,rhand=s[0][3],s[1][3]
        if lhand==1 and rhand==-1:
            assert a[0][1]==a[1][1] and star(a,a[0][1])==(((16,10),),(7,7))
        elif lhand==-1 and rhand==1:
            assert a[0][3]==a[1][3] and star(a,a[0][3])==(((20,2),),(11,11))
        elif lhand==1:
            assert star(a,a[1][3])==(((21,1),),(11,12))
        else:
            assert star(a,a[0][3])==(((20,1),),(11,12))
    elif s[0][3]==1:
        assert star((P[5],a[0]),a[0][3])==(((0,1),),(11,12))
    else:
        assert not bad
        live[s]=R
assert set(live)=={((0,4,19,-1),)}
R,=live.values()
A=R[7]
assert A[3]==P[6][1] and A[0]==P[5][4]
assert star(R,A[3])==(((12,6),),(7,11))
assert star(R,A[0])==(((19,7),),(6,11))
X,Y=cases(A[3],(6,),12),cases(A[0],(7,),19)
# No pose at the first corner reaches the other corner. The two
# endpoint completions can be checked as sixteen independent products.
assert all(not roster(a,A[0]) for a in X.values())
endpoints=set()
for xa,ya in product(X,Y):
    F=R+X[xa]+Y[ya]
    if not collision_list(F,8) and not failures(F) and not forbidden_alignment(F):
        endpoints.add(xa+ya)
assert endpoints=={tuple(tuple(t["spec"]) for t in f[8:]) for f in cert["endpoint_survivors"]}
assert len(endpoints)==6
print("Six reconstructed poses, five ordinary exclusions, sixteen endpoint products and six survivors",flush=True)

def enclosures(trace):
    if "enclosed" in trace:
        yield trace
    for rec in trace.get("attempts",[]):
        if "next" in rec:
            yield from enclosures(rec["next"])

branch,=tuple(t for root in cert["collar_search"] for t in enclosures(root))
F=tuple(map(certified_pose,branch["enclosed"]))
assert F[:8]==R and len(F)==13
assert F[8:10]==X[((0,0,18,-1),)]+Y[((0,1,7,-1),)]
assert star(F[:10],F[7][1])==(((14,11),),(6,7))
assert F[10:12]==cases(F[7][1],(4,7),14)[((0,2,7,-1),(0,1,6,-1))]
assert star(F[:12],F[7][2])==(((13,6),),(4,7,7))
assert F[12:]==cases(F[7][2],(6,),13)[((0,0,13,1),)]
assert not collision_list(F) and not failures(F) and not forbidden_alignment(F)

support=[]
for a,b in edges(F[7]):
    sites={tuple(x) for r in F for x in r if on(a,b,x)}
    assert sites=={tuple(a),tuple(b)}
    matches=[(i,k) for i,r in enumerate(F) if i!=7
             for k,(c,d) in enumerate(edges(r))
             if ((a,b)==(c,d) and turn(r)!=turn(F[7]))
             or ((a,b)==(d,c) and turn(r)==turn(F[7]))]
    match,=matches
    support.append(match)
    for x in (a,b):
        assert star(F,x)[0]==()
        distances=[dist2(x,c,d) for r in F if roster((r,),x)
                   for c,d in edges(r) if not on(c,d,x)]
        assert distances and min(distances)>QQ(1)/10^12
assert support==[(9,0),(10,1),(8,0),(6,1),(5,3)]
assert list(map(list,support))==[row[0]["opposing"][0] for row in branch["support"]]
print("Independent interval and positive-radius disk checks enclose tile 7",flush=True)
print("Conditional charge failures",charge_failures(F),flush=True)

# Form the native relative motions independently of the field search.
from collections import defaultdict
motions=defaultdict(set)
shifts=set()
def shift_key(v):
    w=tuple(v)
    return min(w,tuple(-v))
for a,b in product(F,repeat=2):
    if len(a)!=len(b):
        continue
    hand=turn(a)*turn(b)
    r=ray(b[1]-b[0])-hand*ray(a[1]-a[0])
    x,y=u[r%24]
    M=matrix(AA,[[x,-hand*y],[y,hand*x]])
    c=b[0]-M*a[0]
    assert tuple(M*t+c for t in a)==b
    motions[(r%24,hand)].add(tuple(c))
    if hand==-1:
        shifts.add(shift_key(c+M*c))
for cs in motions.values():
    for a,b in combinations(cs,2):
        shifts.add(shift_key(vector(AA,a)-vector(AA,b)))
shifts.discard((0,0))
shift_vectors=tuple(vector(AA,w) for w in sorted(shifts))
assert len(shift_vectors)==68

def fold(polys,coordinates,move):
    reps={}
    for poly in polys:
        poly=ccw(poly)
        v=move(*(floor(w) for w in coordinates(poly[0])))
        q=tuple(x-v for x in poly)
        reps.setdefault(frozenset(map(tuple,q)),q)
    return tuple(reps.values())

def cell_test(tiles,u,v):
    D=det(u,v)
    assert D!=0
    coords=lambda x: vector(AA,(det(x,v)/D,det(u,x)/D))
    lattice=tuple(tuple(coords(x) for x in p) for p in tiles)
    if sum(map(area2,lattice))!=2:
        return "folded area"
    box=[[(min(z[j] for z in p),max(z[j] for z in p)) for j in (0,1)] for p in lattice]
    for i,p in enumerate(lattice):
        for j in range(i,len(lattice)):
            ranges=[range(floor(a-d)+1,ceil(b-c)) for (a,b),(c,d) in zip(box[i],box[j])]
            for m,n in product(*ranges):
                if (i,m,n)!=(j,0,0) and area2(clip(p,tuple(x+vector(AA,(m,n)) for x in lattice[j]))):
                    return "intersection"
    return "cell"

from collections import Counter
areas=tuple(area2(t)/2 for t in T)
inventory={a*areas[0]+b*areas[1] for a,b in product(range(10),range(5)) if a+b}
assert sum(len(t)==5 for t in F)==9 and sum(len(t)==7 for t in F)==4
results=Counter()
bases=0
for v,w in combinations(shift_vectors,2):
    bases+=1
    D=det(v,w)
    if abs(D) in inventory:
        folded=fold(F,lambda x:(det(x,w)/D,det(v,x)/D),lambda m,n:m*v+n*w)
        results[cell_test(folded,v,w)]+=1
bands=0
for v in shift_vectors:
    folded=fold(F,lambda x:((x*v)/(v*v),),lambda m:m*v)
    heights=[det(v,x) for t in folded for x in t]
    band=max(heights)-min(heights)
    bands+=1
    if sum(area2(t)/2 for t in folded)==band:
        w=band*vector(AA,(-v[1],v[0]))/(v*v)
        results["band "+cell_test(folded,v,w)]+=1
assert bases==2278 and bands==68 and sum(results.values())==30
assert not results["cell"] and not results["band cell"]
print("Independent motion, area and band replay",bases,bands,dict(results),flush=True)
