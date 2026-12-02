"""AA replay of the finite Q6 certificates without the search, FME or period code."""
from pathlib import Path
from itertools import permutations
src=Path("research/reviews/two-host-changed-angle-check.sage")
exec(preparse(src.read_text().split("records=json.loads")[0]))
W=((6,7,4,11,8),(6,7,11,5,11,11,9))
H=((0,5,13,14,18),(0,5,6,13,14,15,18))
A=(4,5,6,7,8,9,11,12)

def partition(n,alphabet=A):
    if n==0:
        yield ()
    for i,w in enumerate(alphabet):
        if w<=n:
            for tail in partition(n-w,alphabet[i:]):
                yield (w,)+tail

def supported(w,g):
    for fill in product(*(tuple(partition(n)) for a,n in g)):
        v=w+sum(fill,())
        if v.count(11)==sum(v.count(i) for i in (5,7,9)):
            return True
    return False

def decode_metric(r):
    return tuple(tuple(map(decode,l)) for l in r["lengths"])

def build(L):
    T=[]
    for h,l in zip(H,L):
        z=[vector(AA,(0,0))]
        for a,b in zip(h,l):
            assert b>0
            z.append(z[-1]+b*u[a])
        assert z.pop()==z[0]
        T.append(z)
    return T

def put(T,spec,z):
    k,i,h,s=spec
    p=T[k]
    x,y=u[h]
    return tuple(z+vector(AA,(x*dx-s*y*dy,y*dx+s*x*dy)) for dx,dy in (v-p[i] for v in p))

O=vector(AA,(0,0))
rows=json.loads(Path("research/certificates/two-host-changed-angle.json").read_text())
fixed=json.loads(Path("research/certificates/changed-angle-q6-corona.json").read_text())
for index in (6,3):
    length=tuple(map(decode,rows[index]["lengths"]))
    L=length[:5],length[5:]
    T=build(L)
    claimed=[r for r in fixed if r["metric"]==index]
    keys=set()
    for r in claimed:
        order,k,i,p,s=r["star"]
        assert (order,k,i,p,s) not in keys
        keys.add((order,k,i,p,s))
        specs=r["specs"]
        assert specs[0]==[1,6,0,1]
        assert [x[:2]+x[3:] for x in specs[1:]]==([[0,2,p],[k,i,s]] if order==0 else [[k,i,s],[0,2,p]])
        patch=tuple(put(T,x,O) for x in specs)
        assert all(separation(p,q) for p,q in combinations(patch,2))
        assert star(patch,O)==((),(4,9,11))
        ends=[]
        for j,spec in enumerate(specs):
            kind,i,h,hand=spec
            ni=(j+1)%3
            k2,i2,h2,s2=specs[ni]
            aidx=(i-hand)%len(patch[j])
            bidx=(i2+s2)%len(patch[ni])
            a,b=patch[j][aidx],patch[ni][bidx]
            assert det(a,b)==0 and a*b>0
            ai=aidx if hand==1 else i
            bi=i2 if s2==1 else bidx
            relation=sign(a*a-b*b)
            z=a if relation<=0 else b
            g,w=star(patch,z)
            ends.append((g,w,(kind,ai),(k2,bi),relation))
        g,w,side,other,relation=next(e for e in ends if not supported(e[1],e[0]))
        assert [list(side),list(other),relation]==r["first_failure"]
    assert keys==set((o,k,i,p,s) for o,(k,i),p,s in product((0,1),((0,3),(1,2),(1,4),(1,5)),(1,-1),(1,-1)))
    print("verified all fixed roots and first failures",index,flush=True)

for name in ("free-collar","growth","tied-collar","tied-growth"):
    path=Path(f"research/certificates/changed-angle-q6-{name}.json")
    if not path.exists():
        continue
    for r in json.loads(path.read_text()):
        L=decode_metric(r)
        T=build(L)
        patch=tuple(tuple(map(point,t["vertices"])) for t in r["tiles"])
        for t,meta in zip(patch,r["tiles"]):
            s=meta["spec"]
            assert put(T,s,t[s[1]])==t
        assert all(separation(p,q) for p,q in combinations(patch,2))
        for equal,line in r.get("constraints",[]):
            t=sum(a*b for a,b in zip(line,sum(L,())))
            assert t==0 if equal else t>0
        sites={tuple(z) for t in patch for z in t}
        assert sites=={tuple(point(e["site"])) for e in r["fans"]}
        bad=[]
        disks=0
        for e in r["fans"]:
            z=point(e["site"])
            g,w=star(patch,z)
            assert list(w)==sorted(e["widths"]) and list(map(list,g))==e["gaps"]
            if not supported(w,g):
                bad.append(tuple(z))
            if not g:
                disks+=1
                nearby=[t for t in patch if any(on(a,b,z) for a,b in edges(t))]
                assert all(dist2(z,a,b)>QQ(1)/10^12 for t in nearby for a,b in edges(t) if not on(a,b,z))
        assert set(bad)=={tuple(point(e)) for e in r["bad"]}
        print("verified",name,r["kind"],len(patch),"tiles",disks,"disks",len(bad),"bad stars",flush=True)
    if name=="growth":
        children=[r for r in json.loads(path.read_text()) if len(r["tiles"])==8]
        assert {tuple(r["tiles"][-1]["spec"]) for r in children}=={(0,2,13,1),(0,2,19,-1)}
        assert all(r["bad"] for r in children)
    if name=="tied-growth":
        r=json.loads(path.read_text())[0]
        L=decode_metric(r)
        T=build(L)
        patch=tuple(tuple(map(point,t["vertices"])) for t in r["tiles"])
        z=point(r["empty_joint"])
        assert z==patch[1][0]
        assert star(patch,z)==(((20,6),),(6,12))
        losses=[]
        for k,s in product(range(2),(1,-1)):
            h=(20+(0 if s==1 else H[k][-1]+12))%24
            q=put(T,(k,0,h,s),z)
            overlaps=[i for i,t in enumerate(patch) if not separation(t,q)]
            assert overlaps
            losses.append((k,h,s,overlaps))
        print("all tied empty-joint hands independently rejected",losses,flush=True)

# The project's audited Table 2 transcription gives a separate P-only gate.
from runpy import run_path
table=run_path("research/searches/pentagrid_monohedral_family_filter.py")["FAMILIES"]
compatible=[]
for typ,(angles,lengths) in table.items():
    for o,s in product(range(5),(1,-1)):
        vertex=[W[0][(o+s*i)%5] for i in range(5)]
        if all(10*sum(a*b for a,b in zip(row,vertex))==24*n for row,n in angles):
            side=tuple((o+i if s==1 else o-i-1)%5 for i in range(5))
            compatible.append((typ,o,s,lengths,side))
assert [(t,o,s) for t,o,s,_,_ in compatible]==[(2,0,1),(2,1,-1),(5,0,1)]
for r,expected in [(rows[6],False),(rows[3],False)]+[(json.loads(Path(f"research/certificates/changed-angle-q6-{n}-collar.json").read_text())[0],True) for n in ("free","tied")]:
    p=tuple(map(decode,r["lengths"][:5])) if "metric" not in r else decode_metric(r)[0]
    matches=any(all(sum(x*p[i] for x,i in zip(line,side))==0 for line in tested)
                for _,_,_,tested,side in compatible)
    print("monohedral family match",matches,"expected",expected,flush=True)
r=json.loads(Path("research/certificates/changed-angle-q6-free-collar.json").read_text())[0]
eq=[list(line) for e,line in r["constraints"] if e]
for family,j in product(range(2),range(2)):
    eq.append([u[h][j] if k==family else 0 for k,h0 in enumerate(H) for h in h0])
assert matrix(AA,eq).rank()==10
tie=[0]*12
tie[1]=tie[3]=-1
tie[8]=1
assert matrix(AA,eq+[tie]).rank()==11
print("selected comparison cone ranks 10 without, and 11 with, the remote tie",flush=True)
