"""Exact algebraic-real replay of double charges, directed cones and positive geometry."""
from pathlib import Path
from functools import lru_cache
from collections import Counter

src=Path("research/reviews/two-host-changed-angle-check.sage")
exec(preparse(src.read_text().split("records=json.loads")[0]))

H=((0,5,13,14,18),(0,5,6,13,14,15,18))
W=tuple(tuple((h[i-1]+12-a)%24 for i,a in enumerate(h)) for h in H)
alphabet=(4,5,6,7,8,9,11,12)
O=vector(AA,(0,0))

@lru_cache(None)
def parts(n):
    if n==0:
        return ((),)
    return tuple((w,)+v for w in alphabet if w<=n for v in parts(n-w))

def charges(s):
    return sum(s.count(i) for i in (5,7,9))-s.count(11),s.count(6)-s.count(7)

for w in parts(24):
    a,b=charges(w)
    assert a>=0 and 4*a+b>=0 and (4*a+b==0)==(a==b==0)
assert tuple(map(charges,W))==((0,0),(0,0))
complete={tuple(sorted(w)) for w in parts(24) if charges(w)==(0,0)}
assert complete=={(4,4,4,4,4,4),(4,4,4,4,8),(4,4,4,12),(4,4,8,8),
                  (4,8,12),(8,8,8),(12,12),(4,9,11),(5,8,11),(6,7,11),(4,4,5,11)}
print("verified full angle partitions",len({tuple(sorted(x)) for x in parts(24)}),len(complete),flush=True)

E=VectorSpace(QQ,12)
e={(k,i):E.gen(5*k+i) for k,h in enumerate(H) for i in range(len(h))}
closure=tuple(tuple(u[a][j] if k==family else AA(0) for k,h in enumerate(H) for a in h)
              for family,j in product(range(2),repeat=2))
gates=tuple(e[0,i]-e[0,j] for i,j in ((1,3),(2,4),(3,4),(1,2)))

def rays(k,i,s):
    j=(i-1)%len(W[k])
    forward=(i,(i+1)%len(W[k]))
    backward=(j,j)
    return (forward,backward) if s==1 else (backward,forward)

def width(S):
    k,i,_,_=S
    return W[k][i]

def slot(k,i,s,a):
    return k,i,s,a%24

def lengths(S,side):
    k,i,s,a=S
    j,tip=rays(k,i,s)[side]
    return W[k][tip],e[k,j],slot(k,tip,s,a)

def relation(l,r):
    a,I,A=l
    b,J,B=r
    for v,pair in ((-1,(a,12)),(0,(a,b)),(1,(12,b))):
        fillings=tuple(w for w in parts(24-sum(pair)) if charges(pair+w)==(0,0))
        if fillings:
            yield v,fillings

def normalized(d,r):
    if r==0 and next((c for c in d if c),0)<0:
        d=-d
    return r==0,tuple(d if r==0 else r*d)

def next_end(A,B,z,rel):
    a,I,SA=lengths(A,1)
    b,J,SB=lengths(B,0)
    if rel<=0:
        leave=a
        left=lengths(SA,1)
    else:
        leave=12
        left=a,I-J,None
    right=lengths(SB,0) if rel>=0 else (b,J-I,None)
    return (z+12+leave)%24,left,right

def at(S):
    if S is None:
        return None
    k,i,s,a=S
    r=H[k][i] if s==1 else -H[k][i-1]-12
    return k,i,(a-r)%24,s

def fills(word,a):
    if not word:
        yield ()
        return
    w=word[0]
    possible=[slot(k,i,s,a) for k in range(2) for i,c in enumerate(W[k]) if c==w for s in (-1,1)]
    if w==12:
        possible=[None]
    for S,F in product(possible,tuple(fills(word[1:],a+w))):
        yield (S,)+F

def around(A,B,rel,words):
    z=(A[3]+width(A))%24
    assert z==B[3]
    a,left,right=next_end(A,B,z,rel)
    for word in words:
        for F in fills(word,a):
            sides=(left,)+sum(((None,None) if S is None else (lengths(S,0),lengths(S,1)) for S in F),())+(right,)
            tests=[]
            for l,r in zip(sides[::2],sides[1::2]):
                if l is not None and r is not None:
                    tests.append(tuple(normalized(l[1]-r[1],t) for t,_ in relation(l,r)))
            for signs in product(*tests):
                yield tuple(map(at,F)),signs

@lru_cache(None)
def space(eq):
    return matrix(AA,closure+eq).right_kernel().basis_matrix()

@lru_cache(None)
def eligible(cs):
    B=space(tuple(r for equal,r in cs if equal))
    def project(r):
        return tuple(B*vector(AA,r))
    g=list(map(project,gates))
    if not any(g[0]) or not any(g[1]) or not any(g[2]+g[3]):
        return False
    # Relative openness of the strict constraints means a finite union of
    # proper hyperplanes cannot kill a nonempty strict region in this kernel.
    directions=tuple(map(project,tuple(map(tuple,E.basis()))+tuple(r for equal,r in cs if not equal)))
    if any(not any(r) for r in directions):
        return False
    # The normalized weak polytope is compact as each length is >=0 and
    # their sum is one. Average its vertices to test joint strict feasibility.
    norm=project([1]*12)
    if not any(norm):
        return False
    p=Polyhedron(ieqs=[(0,)+r for r in directions],eqns=[(-1,)+norm],base_ring=AA,backend="field")
    vs=p.vertices_list()
    if not vs:
        return False
    total=vector(AA,[sum(q) for q in zip(*vs)])
    return all(total*vector(AA,r)>0 for r in directions)

parent=Path("research/certificates")
data=json.loads((parent/"changed-angle-q6-double-charge.json").read_text())
saved=json.loads((parent/"changed-angle-q6-free-roots.json").read_text())
saved={tuple(r["star"]):r["regions"] for r in saved}
region_records={(tuple(r["star"]),tuple(r["relations"])):r for r in data["roots"]}
checked=set()
for order,(k,i),p,s in product((0,1),((0,3),(1,2),(1,4),(1,5)),(1,-1),(1,-1)):
    label=order,k,i,p,s
    Q=slot(1,6,1,18)
    A,B=[(0,2,p),(k,i,s)][::1 if order==0 else -1]
    R=slot(*A,3)
    S=slot(*B,3+width(R))
    root=Q,R,S
    seams=tuple(zip(root,root[1:]+root[:1]))
    pairs=tuple((lengths(A,1),lengths(B,0)) for A,B in seams)
    for choice in product(*(tuple(relation(l,r)) for l,r in pairs)):
        rels=tuple(c[0] for c in choice)
        if list(rels) not in saved.get(label,[]):
            continue
        key=label,rels
        out=region_records[key]
        checked.add(key)
        ds=[tuple(around(A,B,r,w)) for (A,B),(r,w) in zip(seams,choice)]
        assert list(map(len,ds))==out["domains"]
        initial=tuple(normalized(l[1]-r[1],v) for (l,r),v in zip(pairs,rels))
        marked=Counter((tuple(tuple(tuple(S) if S is not None else None for S in word) for word in c["fillers"]),
                        tuple((e,tuple(r)) for e,r in c["constraints"])) for c in out["survivors"])
        first=Counter()
        for combo in product(*ds):
            f=tuple(S for S,_ in combo)
            cs=tuple(sorted(set(initial+sum((c for _,c in combo),()))))
            if eligible(cs):
                first[f,cs]+=1
        assert first==marked
assert checked==region_records.keys() and len(checked)==20
print("independent weak-polytope replay of all labeled off-locus comparison decisions",flush=True)

def options(w,gaps):
    return tuple(p for p in product(*(parts(n) for a,n in gaps))
                 if tuple(sorted(w+sum(p,()))) in complete)

def build(row):
    L=tuple(tuple(map(decode,v)) for v in row["lengths"])
    p=L[0]
    assert p[1]!=p[3] and p[2]!=p[4] and (p[3]!=p[4] or p[1]!=p[2])
    T=[]
    for h,l in zip(H,L):
        z=[O]
        for a,b in zip(h,l):
            assert b>0
            z.append(z[-1]+b*u[a])
        assert z.pop()==O
        T.append(z)
    for equal,r in row.get("constraints",[]):
        nxt=sum(a*b for a,b in zip(r,sum(L,())))
        assert nxt==0 if equal else nxt>0
    return T

def put(T,spec,z):
    k,i,h,s=spec
    p=T[k]
    x,y=u[h]
    return tuple(z+vector(AA,(x*dx-s*y*dy,y*dx+s*x*dy)) for dx,dy in (v-p[i] for v in p))

def verify_patch(row):
    T=build(row)
    P=[]
    for m in row["tiles"]:
        s=m["spec"]
        p=tuple(map(point,m["vertices"]))
        assert put(T,s,p[s[1]])==p
        t=ccw(p)
        assert all(det(b-a,z-a)>0 for i,(a,b) in enumerate(edges(t))
                   for j,z in enumerate(t) if j not in (i,(i+1)%len(t)))
        P.append(p)
    assert all(separation(p,q) for p,q in combinations(P,2))
    actual=set()
    disks=0
    for coord in {tuple(q) for p in P for q in p}:
        z=vector(AA,coord)
        g,w=star(P,z)
        assert options(w,g)
        actual.add((coord,w,g))
        if not g:
            disks+=1
            near=[p for p in P if any(on(a,b,z) for a,b in edges(p))]
            assert all(dist2(z,a,b)>QQ(1)/10^12 for p in near for a,b in edges(p) if not on(a,b,z))
    saved={(tuple(point(r["site"])),tuple(sorted(r["widths"])),tuple(map(tuple,r["gaps"]))) for r in row["fans"]}
    assert actual==saved
    return T,P,disks

old=json.loads((parent/"changed-angle-q6-tied-growth.json").read_text())[0]
old_patch=tuple(tuple(map(point,t["vertices"])) for t in old["tiles"])
site=old_patch[1][0]
assert site==point(old["empty_joint"])
g,w=star(old_patch,site)
assert (g,w)==(((20,6),),(6,12)) and not options(w,g)

packings=data["packings"]
assert len(packings)==45
assert all(verify_patch(r)[2]==4 for r in packings)
grown=json.loads((parent/"changed-angle-q6-double-charge-growth.json").read_text())
survivors=[c["patch"] for r in grown for c in r["children"] if "patch" in c]
assert len(survivors)==15
assert Counter(verify_patch(r)[2] for r in survivors)=={5:8,6:7}
T,P,_=verify_patch(packings[0])
z,given_w,given_g=grown[0]["joint"]
z=point(z)
g,w=star(P,z)
assert w==tuple(given_w) and g==tuple(map(tuple,given_g))
assert options(w,g)==(((5,),),)
for c in grown[0]["children"]:
    added,=c["add"]
    q=put(T,added,z)
    assert all(separation(p,q) for p in P)
    if "patch" in c:
        _,R,_=verify_patch(c["patch"])
        assert P+[q]==R and star(R,z)==((),(5,8,11))
    else:
        assert all(star(P+[q],point(x))==(tuple(map(tuple,gaps)),tuple(sorted(ws)))
                   and not options(tuple(ws),tuple(map(tuple,gaps))) for x,ws,gaps in c["bad"])
print("verified 45 simultaneous collars, 15 one-joint extensions, and the old (6,12) failure",flush=True)

def area(P):
    return abs(sum(det(x,y) for x,y in edges(P)))/2

def net(P):
    widths=[AA(0)]*12
    for a,b in edges(ccw(P)):
        h=ray(b-a)%12
        widths[h]+=(b-a)*u[h]
    return tuple(widths)

def balanced_patch(P):
    return not any(sum(q) for q in zip(*map(net,P)))

def cell(P,a,b):
    D=det(a,b)
    if not D or abs(D)!=sum(map(area,P)):
        return False
    def box(poly):
        x=[det(z,b)/D for z in poly]
        y=[det(a,z)/D for z in poly]
        return min(x),max(x),min(y),max(y)
    B=list(map(box,P))
    for i,p in enumerate(P):
        x0,x1,y0,y1=B[i]
        for j in range(i,len(P)):
            s0,s1,t0,t1=B[j]
            for m,n in product(range(floor(x0-s1)+1,ceil(x1-s0)),range(floor(y0-t1)+1,ceil(y1-t0))):
                if (i,j,m,n)!=(i,i,0,0) and not separation(p,tuple(z+m*a+n*b for z in P[j])):
                    return False
    return True

def basis_trial(P):
    points=sorted({tuple(z) for p in P for z in p})
    shifts={tuple(vector(AA,y)-vector(AA,x)) for x,y in combinations(points,2)}
    A=sum(map(area,P))
    return any(cell(P,a,b) for a,b in combinations([vector(AA,t) for t in shifts],2) if abs(det(a,b))==A)

def attack(T,P):
    stats=Counter()
    for i,j in ((0,0),(0,1),(1,1)):
        p=tuple(T[i])
        for h,s in product(range(24),(-1,1)):
            stats["relative poses"]+=1
            q=ccw(put(T,(j,0,h,s),O))
            if not balanced_patch((p,q)):
                continue
            shifts=set()
            for (a,b),(c,d) in product(edges(p),edges(q)):
                v=b-a
                if det(v,d-c) or v*(d-c)>=0:
                    continue
                for x,y in product((a,b),(c,d)):
                    shift=x-y
                    left=max(AA(0),(d+shift-a)*v)
                    right=min(v*v,(c+shift-a)*v)
                    if left<right:
                        shifts.add(tuple(shift))
            for shift in map(lambda x:vector(AA,x),shifts):
                r=tuple(z+shift for z in q)
                if separation(p,r):
                    stats["endpoint anchored contact"]+=1
                    assert not basis_trial((p,r))
    for size in range(1,len(P)+1):
        for motif in combinations(P,size):
            stats["subsets"]+=1
            if balanced_patch(motif):
                stats["balanced subsets"]+=1
                assert not basis_trial(motif)

    def motion(t,h,s):
        x,y=u[h]
        return vector(AA,(x*t[0]-s*y*t[1],y*t[0]+s*x*t[1]))
    Is={}
    ds=[]
    for p,q in product(P,repeat=2):
        if len(p)!=len(q):
            continue
        s=turn(p)*turn(q)
        h=(ray(q[1]-q[0])-s*ray(p[1]-p[0]))%24
        shift=q[0]-motion(p[0],h,s)
        Is.setdefault((h,s),set()).add(tuple(shift))
        if s==-1:
            ds.append(shift+motion(shift,h,s))
    for vectors in Is.values():
        ds.extend(vector(AA,x)-vector(AA,y) for x,y in combinations(vectors,2))
    ds=[vector(AA,z) for z in {min(tuple(z),tuple(-z)) for z in ds if z!=O}]
    inventories={i*area(T[0])+j*area(T[1]) for i,j in product(
        range(1+sum(len(p)==5 for p in P)),range(1+sum(len(p)==7 for p in P))) if i+j}
    for a,b in combinations(ds,2):
        stats["motion bases"]+=1
        assert abs(det(a,b)) not in inventories
    for a in ds:
        stats["strip shifts"]+=1
        folded=set()
        for p in map(ccw,P):
            v=floor(p[0]*a/(a*a))*a
            folded.add(tuple(tuple(z-v) for z in p))
        folded=tuple(tuple(vector(AA,z) for z in p) for p in folded)
        heights=[det(a,z) for p in folded for z in p]
        assert max(heights)-min(heights)!=sum(map(area,folded))
    return dict(stats)

import os
if os.environ.get("Q6_DOUBLE_PERIOD_REPLAY"):
    for row in grown:
        for c in row["children"]:
            if "period_stats" in c:
                assert "period" not in c
                T,P,_=verify_patch(c["patch"])
                assert attack(T,P)==c["period_stats"]
    print("independently verified finite period attacks at the first three extension entries",flush=True)

first=next(c["patch"] for c in grown[0]["children"] if "patch" in c)
T,P,_=verify_patch(first)
labels={tuple(z):tuple((j,p.index(z)) for j,p in enumerate(P) if z in p) for t in P for z in t}
ends=[]
for xy,ids in labels.items():
    z=vector(AA,xy)
    g,w=star(P,z)
    if len(w)>=2 and len(g)==1:
        counts=0
        for word, in options(w,g):
            if 12 in word:
                counts=None
                break
            for f in fills(word,g[0][0]):
                q=tuple(put(T,at(S),z) for S in f)
                counts+=all(separation(a,b) for a,b in combinations(tuple(P)+q,2))
        ends.append((ids,w,g,counts))
print("first extension next anchored endpoints (tile, native corner), widths, gaps, nonoverlapping hands",ends,flush=True)
