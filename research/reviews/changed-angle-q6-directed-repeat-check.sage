"""Independent AA replay with polygon clipping for native intersections."""
from functools import lru_cache
from pathlib import Path
src=Path("research/reviews/two-host-changed-angle-check.sage").read_text()
exec(preparse(src.split("records=json.loads")[0]))

directory=Path("research/certificates")
load=lambda name: json.loads((directory/("changed-angle-q6-"+name+".json")).read_text())
saved=load("adjacent-interiors")["patch"]
row=load("directed-repeat")
P=tuple(tuple(map(point,x["vertices"])) for x in saved["tiles"])
H=((0,5,13,14,18),(0,5,6,13,14,15,18))
T=[]
for hs,ls in zip(H,saved["lengths"]):
    out=[vector(AA,(0,0))]
    for a,l in zip(hs,ls):
        length=decode(l)
        assert length>0
        out.append(out[-1]+length*u[a])
    assert out.pop()==out[0]
    T.append(tuple(out))
W=tuple(tuple((h[j-1]+12-a)%24 for j,a in enumerate(h)) for h in H)
alphabet=set(sum(W,())+(12,))

def pose(s,z):
    k,j,h,hand=s
    x,y=u[h]
    M=matrix(AA,[[x,-hand*y],[y,hand*x]])
    return tuple(z+M*(a-T[k][j]) for a in T[k])

def move(p,d):
    return tuple(x+d for x in p)

for p,meta in zip(P,saved["tiles"]):
    assert pose(meta["spec"],p[meta["spec"][1]])==p
    assert all(det(b-a,x-a)>0 for a,b in edges(ccw(p)) for x in p if x not in (a,b))

def clip(p,q):
    # Clip q by the closed supporting halfplanes of p. Positive area
    # of the intersection is equivalent to intersecting interiors.
    for a,b in edges(ccw(p)):
        if not q:
            break
        new=[]
        for x,y in edges(q):
            X,Y=det(b-a,x-a),det(b-a,y-a)
            if X>=0:
                new.append(x)
            if X*Y<0:
                new.append((X*y-Y*x)/(X-Y))
        q=tuple(new)
    return q

def area2(q):
    return abs(sum(det(x,y) for x,y in edges(q)))

def hit(p,q):
    if set(map(tuple,p))==set(map(tuple,q)):
        return False
    if any(max(x[j] for x in p)<=min(x[j] for x in q) or
           max(x[j] for x in q)<=min(x[j] for x in p) for j in (0,1)):
        return False
    return area2(clip(p,q))>0

def collisions(A,B):
    return [[i,j] for i,p in enumerate(A) for j,q in enumerate(B) if hit(p,q)]

assert not any(hit(p,q) for p,q in combinations(P,2))
v=P[7][0]-P[1][0]
assert v==point(row["v"]) and move(P[1],v)==P[7] and move(P[3],v)==P[4]
c=P[1][0]+P[4][0]
assert c==point(row["half_sum"])
assert [(i,j) for i,p in enumerate(P) for j,q in enumerate(P) if tuple(c-x for x in p)==q
        ]==[(0,8),(1,4),(2,6),(3,7),(4,1),(6,2),(7,3),(8,0)]
z=point(row["anchor"])
assert z==P[6][1]==P[8][0] and star(P,z)==(((1,11),),(6,7))
assert tuple(c-x for x in P[5])==tuple(map(point,row["half_mate"]["vertices"]))

@lru_cache(None)
def words(n):
    if n==0:
        return ((),)
    return tuple((w,)+s for w in sorted(alphabet) if w<=n for s in words(n-w))

def good(w):
    return w.count(11)==sum(w.count(j) for j in (5,7,9)) and w.count(6)==w.count(7)

def compositions(g,w):
    return tuple(s for s in product(*(words(n) for a,n in g)) if good(w+sum(s,())))

def cases(z,word,a):
    groups=[]
    for w in word:
        assert w<12
        picks={}
        for k,t in enumerate(T):
            for j in range(len(t)):
                if W[k][j]!=w:
                    continue
                for s in (-1,1):
                    native=ray(t[(j+1)%len(t)]-t[j]) if s==1 else -ray(t[j-1]-t[j])
                    spec=k,j,(a-native)%24,s
                    p=pose(spec,z)
                    assert star((p,),z)==((((a+w)%24,24-w),),(w,))
                    picks[spec]=p
        groups.append(picks)
        a=(a+w)%24
    return {ss:tuple(g[s] for g,s in zip(groups,ss)) for ss in product(*groups)}

def fan_data(R):
    out=set()
    for x in {tuple(a) for p in R for a in p}:
        g,w=star(R,vector(AA,x))
        out.add((x,w,g,compositions(g,w)))
    return out

def decode_fans(F):
    return {(tuple(point(x)),tuple(w),tuple(map(tuple,g)),tuple(tuple(map(tuple,s)) for s in o))
            for x,w,g,o in F}

def readface(t):
    return tuple(map(point,t["vertices"]))

single={s[0]:p[0] for s,p in cases(z,(11,),1).items()}
assert {tuple(t["added"][0]["spec"]) for t in row["trials"]}==set(single) and len(row["trials"])==8
Rlist=[]
for t in row["trials"]:
    spec=tuple(t["added"][0]["spec"])
    p=readface(t["added"][0])
    assert p==single[spec] and collisions(P,(p,))==t["overlaps"]==[]
    R=P+(p,)
    f=fan_data(R)
    bad={site for site in f if not site[-1]}
    assert bad==decode_fans(t["forbidden"])
    if not bad:
        assert f==decode_fans(t["fans"])
        Rlist.append(R)
    else:
        assert t["fans"] is None
assert len(Rlist)==2 and Rlist[0][-1]==readface(row["half_mate"])

D=(P[1],P[4])
for name,R in zip(("original","half","reflected","dimer"),(P,*Rlist,D)):
    patch=row[name]
    vals=[x*v for p in R for x in p]
    assert [min(vals),max(vals)]==list(map(decode,patch["projections"]))
    bound=floor((max(vals)-min(vals))/(v*v))
    assert bound==patch["bound"]
    assert [s["n"] for s in patch["shifts"]]==list(range(1,bound+1))
    for s in patch["shifts"]:
        S=tuple(move(p,s["n"]*v) for p in R)
        assert collisions(R,S)==s["overlaps"]
        assert [[i,j] for i,p in enumerate(R) for j,q in enumerate(S)
                if set(map(tuple,p))==set(map(tuple,q))]==s["identical"]

for n in (-1,1):
    S=tuple(move(p,n*v) for p in D)
    assert [collisions(R,S) for R in (P,*Rlist)]==row["dimer_added_"+str(n)]
assert row["dimer_added_-1"]==[[[0,0]]]*3 and row["dimer_added_1"]==[[[8,1]]]*3

outer_keys=set()
for e in row["outer_full_p3"]:
    i=e["across"]
    assert i in (3,7)
    spec=tuple(e["added"]["spec"])
    p=readface(e["added"])
    outer_keys.add((tuple(e["completion"]),i,spec[3]))
    assert spec[:2]==(0,3) and p==pose(spec,p[3])
    assert {tuple(x) for x in p[3:5]}=={tuple(x) for x in P[i][3:5]}
    a,b=P[i][3:5]
    assert det(b-a,p[0]-a)*det(b-a,P[i][0]-a)<0
    R=next(R for R in Rlist if pose(e["completion"],z)==R[-1])
    assert collisions(R,(p,))==e["overlaps"]==[[0 if i==3 else 8,0]]
assert len(row["outer_full_p3"])==len(outer_keys)==8

labels=tuple((n,k) for n in (-1,0,1) for k in (1,4))
S=tuple(move(P[k],n*v) for n,k in labels)
assert not any(hit(p,q) for p,q in combinations(S,2))
force=[]
assert [e["n"] for e in row["forcing"]]==[0,1]
for r in row["forcing"]:
    x=point(r["anchor"])
    assert x==P[1][0]+r["n"]*v
    assert star(S,x)==(((3,11),),(6,7))
    assert set(words(11))=={(4,7),(5,6),(6,5),(7,4),(11,)}
    domain={s:p for word in words(11) for s,p in cases(x,word,3).items()}
    assert len(domain)==len(r["trials"])==40
    assert set(domain)=={tuple(map(tuple,t["specs"])) for t in r["trials"]}
    for t in r["trials"]:
        ss=tuple(map(tuple,t["specs"]))
        A=domain[ss]
        obs=[[list(labels[i]),j] for i,j in collisions(S,A)]
        internal=any(hit(p,q) for p,q in combinations(A,2))
        assert obs==t["overlaps"] and internal==t["internal"]
        if not obs and not internal:
            assert ss==((1,4,13,1),)
            force.extend(A)
assert force==list(map(readface,row["forced_conflict"]))
assert force==[P[6],move(P[6],v)]
intersection=clip(*force)
assert area2(intersection)>0
witness=sum(intersection)/len(intersection)
assert all(det(b-a,witness-a)>0 for p in force for a,b in edges(ccw(p)))
print("verified 80 unrestricted trials and a point strictly inside both forced heptagons",flush=True)

# Compare atomic edge incidences by exact midpoint fans, independently
# of the search representation of oriented quotient segment pairs.
N=row["dimer"]["bound"]
near=tuple(move(p,n*v) for n in range(-N,N+1) for p in D)
V={tuple(x) for q in near for x in q}
mod=lambda x: tuple(x-floor(x*v/(v*v))*v)
out={}
interior=0
for p in D:
    for a,b in edges(ccw(p)):
        cuts=sorted((vector(AA,x) for x in V if on(a,b,vector(AA,x))),
                    key=lambda x:(x-a)*(b-a))
        for x,y in zip(cuts,cuts[1:]):
            g,w=star(near,(x+y)/2)
            if g:
                assert w==(12,) and mod(x) not in out
                out[mod(x)]=(mod(y),y-x)
            else:
                assert w==(12,12)
                interior+=1
B=row["bare_quotient"]
assert interior==2*B["internal_intervals"]
cycles=[]
while out:
    anchor=next(iter(out))
    end,delta=out.pop(anchor)
    step=[delta]
    while end!=anchor:
        end,delta=out.pop(end)
        step.append(delta)
    cycles.append(step)
saved_cycles=[list(map(point,S)) for S in B["steps"]]
spin=lambda S,i:S[i:]+S[:i]
assert all(sum(c)*v/(v*v) in (-1,1) for c in cycles)
assert len(cycles)==len(saved_cycles)==2 and sorted(B["windings"])==[-1,1]
assert all(any(c==spin(r,i) for r in saved_cycles for i in range(len(r))) for c in cycles)
normal=vector(AA,(-v[1],v[0]))
for a,b in product((-1,1),repeat=2):
    Q=matrix(AA,[v,normal]).transpose()
    M=Q*diagonal_matrix(AA,[a,b])*Q.inverse()
    for C,E in product(cycles,repeat=2):
        F=[M*x for x in C]
        if M.det()==1:
            F=[-x for x in reversed(F)]
        assert all(F!=spin(E,i) for i in range(len(E)))
assert B["exterior_bank_matches"]==[]
print("verified all eight native seam poses, projected translations, full P3 mates and quotient bank test",flush=True)
