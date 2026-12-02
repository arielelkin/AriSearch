"""Independent algebraic-real clipping and angular replay of transverse tips."""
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

def readface(t):
    return tuple(map(point,t["vertices"]))



cert=load("transverse-tips")
assert not any(hit(p,q) for p,q in combinations(P,2))
seams=tuple(t["added"][0] for t in row["trials"] if t["fans"])
parents=(P,*(P+(readface(s),) for s in seams))
p,q=tuple(tuple(map(decode,r)) for r in saved["lengths"])
r=q[4]-p[4]
assert p[3]<p[2]<r and p[3]<p[1]<r
exact=(("p3",p[3]),("p1-p3",p[1]-p[3]),("p2-p3",p[2]-p[3]),
       ("q4-p4",r),("p2-(q4-p4)",p[2]-r),("(q4-p4)-p1",r-p[1]))
assert all(decode(cert["metric"][key])==val for key,val in exact)

tips={}
for i,k in ((3,0),(7,8)):
    z=P[i][4]
    gaps,w=star((P[i],P[k]),z)
    assert (gaps,w)==star(P,z)
    ((a,n),)=gaps
    assert w==(8,12) and words(n)==((4,),)
    assert P[k][4]==z+r*u[a] and P[k][5]==z-p[4]*u[a]
    assert P[i][3]==z+p[3]*u[(a+4)%24]
    domain={s[0]:p[0] for s,p in cases(z,(4,),a).items()}
    assert len(domain)==2
    assert cert["tips"][str(i)] and {tuple(t["spec"]):readface(t) for t in cert["tips"][str(i)]}==domain
    tips[i]=domain
    for s,Q in domain.items():
        direct=s[3]==1
        assert Q[3]==z+p[2]*u[(a if direct else a+4)%24]
        assert Q[1]==z+p[1]*u[(a+4 if direct else a)%24]
        assert star((P[i],Q),P[i][3])==((((a+4)%24,1),),(11,12))
        if direct:
            assert star((P[k],Q),Q[3])==(((a,1),),(11,12))
        else:
            assert star((P[k],Q),Q[1])==(((a,5),),(7,12))
            assert words(5)==((5,),) and not good((7,12,5))
    print("verified independent tip",i,"poses",sorted(domain),flush=True)

def vertex_cloud(S):
    return {tuple(x) for p in S for x in p}

def verify_changed(prior,R,add,data):
    assert not collisions(R,add) and not any(hit(p,q) for p,q in combinations(add,2))
    S=R+add
    expected=set()
    # Existing fans change only at points incident to an added polygon.
    for coords in vertex_cloud(S):
        x=vector(AA,coords)
        if not any(any(on(a,b,x) for a,b in edges(p)) for p in add):
            continue
        gaps,w=star(S,x)
        if prior.get(coords)==(gaps,w):
            continue
        plain=tuple(product(*(words(n) for a,n in gaps)))
        charged=tuple(word for word in plain if good(w+sum(word,())))
        roster=tuple((i,p.index(x)) for i,p in enumerate(S) if x in p)
        expected.add((coords,w,gaps,plain,charged,roster))
    def record(d):
        fan=lambda k: tuple(tuple(map(tuple,s)) for s in d[k])
        return (tuple(point(d["point"])),tuple(d["widths"]),tuple(map(tuple,d["gaps"])),
                fan("plain"),fan("charged"),tuple(map(tuple,d["vertices"])))
    assert expected=={record(d) for d in data}

for i,(R,data) in enumerate(zip(parents,cert["parents"])):
    assert tuple(map(readface,data["seam"]))==R[9:]
    assert not any(hit(p,q) for p,q in combinations(R,2))
    prior={x:star(R,vector(AA,x)) for x in vertex_cloud(R)}
    seen=set()
    for trial in data["single"]:
        tip=trial["tip"]
        spec=tuple(trial["spec"])
        seen.add((tip,spec))
        verify_changed(prior,R,(tips[tip][spec],),trial["changed"])
        assert any([tip,3] in d["vertices"] and not d["plain"] for d in trial["changed"])
    assert seen=={(k,s) for k in tips for s in tips[k]} and len(data["single"])==4
    seen=set()
    for trial in data["pair"]:
        s,t=map(tuple,trial["specs"])
        seen.add((s,t))
        verify_changed(prior,R,(tips[3][s],tips[7][t]),trial["changed"])
        assert all(any([k,3] in d["vertices"] and not d["plain"] for d in trial["changed"]) for k in tips)
    assert seen==set(product(tips[3],tips[7])) and len(data["pair"])==4
    print("verified ordinary and charged fan changes in parent",i,flush=True)

anchors=(None,(0,6),(0,6),(0,5),(1,3),(0,0),(1,0),(2,4),(4,2))
def contacts(S):
    out=set()
    for i,p in enumerate(S):
        for j,q in enumerate(S):
            if i==j:
                continue
            for k,(b,c) in enumerate(edges(p)):
                for ell,z in enumerate(q):
                    if on(b,c,z):
                        out.add((i,k,j,ell,z==b,z==c))
    return out

old_contacts=contacts(P)
metric=load("transverse-metric")
assert set(metric["signs"])=={"p1-p3","p2-p3","r-p1","r-p2"}
for name,rows in metric["signs"].items():
    assert set(rows)=={"-1","0","1"}
    for sign_text,lengths in rows.items():
        local=tuple(tuple(map(decode,s)) for s in lengths)
        p,q=local
        r=q[4]-p[4]
        val={"p1-p3":p[1]-p[3],"p2-p3":p[2]-p[3],"r-p1":r-p[1],"r-p2":r-p[2]}[name]
        sg=int(sign_text)
        assert sign(val)==sg and r>0
        T=[]
        for hs,ls in zip(H,local):
            verts=[vector(AA,(0,0))]
            for h,length in zip(hs,ls):
                assert length>0
                verts.append(verts[-1]+length*u[h])
            assert verts.pop()==verts[0]
            T.append(tuple(verts))
        S=[]
        for anchor,meta in zip(anchors,saved["tiles"]):
            z=S[anchor[0]][anchor[1]] if anchor else vector(AA,(0,0))
            S.append(pose(meta["spec"],z))
        assert not any(hit(x,y) for x,y in combinations(S,2))
        assert contacts(S)==old_contacts
        for i,k,a in ((3,0,2),(7,8,14)):
            z=S[i][4]
            assert star((S[i],S[k]),z)==(((a,4),),(8,12))
            poses={s[0][3]:A[0] for s,A in cases(z,(4,),a).items()}
            if name=="p2-p3":
                end=z+min(p[2],p[3])*u[(a+4)%24]
                g,w=star((S[i],poses[-1]),end)
                assert w==((11,11) if sg==0 else (11,12))
                assert len(g)==1 and g[0][1]==(2 if sg==0 else 1)
            if name=="r-p2":
                end=z+min(p[2],r)*u[a]
                g,w=star((S[k],poses[1]),end)
                assert w==((11,11) if sg==0 else (11,12))
                assert len(g)==1 and g[0][1]==(2 if sg==0 else 1)
    print("verified all comparison signs and preserved incidences for",name,flush=True)
