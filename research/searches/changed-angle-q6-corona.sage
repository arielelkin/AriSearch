"""Exact simultaneous outer-end experiment for a saturated direct Q6."""
from pathlib import Path
from functools import lru_cache

src = Path("research/searches/two-host-compulsory-period.sage")
exec(preparse(src.read_text().split("control = tuple")[0]))

W = ((6,7,4,11,8), (6,7,11,5,11,11,9))
H = ((0,5,13,14,18), (0,5,6,13,14,15,18))
WIDTHS = tuple(sorted(set(W[0]+W[1]+(12,))))
C = Counter()
CERT = Path("research/certificates/changed-angle-q6-corona.json")

def charge(a):
    return int(a in (5,7,9))-int(a==11)

@lru_cache(None)
def compositions(n, alphabet=WIDTHS):
    if n==0:
        return ((),)
    return tuple((a,)+w for a in alphabet if a<=n for w in compositions(n-a,alphabet))

def start(spec):
    k,i,h,s = spec
    return (h+(H[k][i] if s==1 else -H[k][i-1]-12))%24

def spec_at(k,i,s,a):
    return k,i,(a-start((k,i,0,s)))%24,s

def width(spec):
    return W[spec[0]][spec[1]]

def tips(spec):
    k,i,_,s = spec
    j = (i-1)%len(W[k])
    return ((W[k][(i+1)%len(W[k])],(k,i)), (W[k][j],(k,j)))[::s]

def stars():
    for order,(k,i),p,s in product(range(2),((0,3),(1,2),(1,4),(1,5)),(1,-1),(1,-1)):
        q = (1,6,0,1)
        pair = ((0,2,p),(k,i,s))[::1 if order==0 else -1]
        a = (start(q)+9)%24
        l = spec_at(*pair[0],a)
        r = spec_at(*pair[1],a+width(l))
        yield (order,k,i,p,s),(q,l,r)

def choices(a,b,alphabet=WIDTHS):
    result = {}
    for rel,w in ((-1,(a,12)),(0,(a,b)),(1,(12,b))):
        fills = tuple(c for c in compositions(24-sum(w),alphabet) if not sum(map(charge,w+c)))
        if fills:
            result[rel] = fills
    return result

def prescribed(specs):
    return tuple((tips(a)[1],tips(b)[0]) for a,b in zip(specs,specs[1:]+specs[:1]))

def length(L,side):
    return L[side[0]][side[1]]

def place(T,spec,z):
    k,i,h,s = spec
    return (spec,posed(T[k],i,z,h,s))

def ray_endpoint(tile, finish):
    spec,p = tile
    k,i,h,s = spec
    return p[(i+(-1 if (s==1)==finish else 1))%len(p)]

def forms(T,patch):
    geometry = []
    sites = {}
    for spec,p in patch:
        k,_,h,s = spec
        starts = [(h+s*H[k][i] if s==1 else h+s*(H[k][i-1]+12))%24
                  for i in range(len(p))]
        hs = [(h+s*x)%24 for x in H[k]]
        geometry.append((p,starts,hs,s,W[k]))
        for z in p:
            sites[tuple(z)] = z
    out=[]
    for z in sites.values():
        mask=set()
        widths=[]
        for p,starts,hs,s,w in geometry:
            if z in p:
                i=p.index(z)
                a,b=starts[i],w[i]
            else:
                for i,(l,r) in enumerate(edges(p)):
                    if cross(r-l,z-l)==0 and (z-l)*(r-z)>0:
                        a,b=(hs[i]+(0 if s==1 else 12))%24,12
                        break
                else:
                    continue
            add={(a+j)%24 for j in range(b)}
            assert mask.isdisjoint(add)
            mask.update(add)
            widths.append(b)
        gaps=tuple((a,next(j for j in range(1,24) if (a+j)%24 in mask))
                   for a in range(24) if a not in mask and (a-1)%24 in mask)
        out.append((z,tuple(widths),gaps))
    return out

@lru_cache(None)
def complete_options(widths,gaps,alphabet=WIDTHS):
    return tuple(g for g in product(*(compositions(n,alphabet) for _,n in gaps))
                 if not sum(map(charge,widths+sum(g,()))))

def candidate_specs(word,a,kinds=(0,1)):
    options=[]
    for w in word:
        assert w!=12
        options.append(tuple(spec_at(k,i,s,a) for k in kinds
                             for i,x in enumerate(W[k]) if x==w for s in (1,-1)))
        a += w
    return product(*options)

def clean_add(patch,add):
    return all(clean(p,q) for (_,p),(_,q) in combinations(patch+add,2))

def fits(T,patch,z,a,words,kinds=(0,1)):
    for word in words:
        if 12 in word:
            yield ("slide",word)
            continue
        for specs in candidate_specs(word,a,kinds):
            add=tuple(place(T,s,z) for s in specs)
            if clean_add(patch,add):
                yield add

def audit(T,patch,kinds=(0,1)):
    alphabet=tuple(sorted({12}|{w for k in kinds for w in W[k]}))
    f=forms(T,patch)
    bad=[(z,w,g) for z,w,g in f if not complete_options(w,g,alphabet)]
    return f,bad

def encode(x):
    return [str(c) for c in K(x).list()]

def point(z):
    return list(map(encode,z))

def disk_ok(z,patch):
    # A complete fan contains the disk up to the nearest nonincident edge
    # of one of its incident polygons.
    for _,p in patch:
        e=edges(p)
        incident=lambda a,b: cross(b-a,z-a)==0 and (z-a)*(b-z)>=0
        if not any(incident(a,b) for a,b in e):
            continue
        for a,b in e:
            if incident(a,b):
                continue
            t=min(K(1),max(K(0),((z-a)*(b-a))/((b-a)*(b-a))))
            d=z-a-t*(b-a)
            assert d*d>1/10^12

def record(origin,L,star,patch,kind):
    T=tuple(poly(h,l) for h,l in zip(H,L))
    f,bad=audit(T,patch)
    for z,_,g in f:
        if not g:
            disk_ok(z,patch)
    return dict(metric=origin,kind=kind,star=list(map(int,star)),
                lengths=[[encode(x) for x in row] for row in L],
                tiles=[dict(spec=list(map(int,s)),vertices=list(map(point,t))) for s,t in patch],
                fans=[dict(site=point(z),widths=list(map(int,w)),
                           gaps=[list(map(int,p)) for p in g]) for z,w,g in f],
                bad=list(map(point,(z for z,_,_ in bad))))

def outer(T,L,star,specs):
    patch=tuple(place(T,s,ZERO) for s in specs)
    assert clean_add((),patch)
    endpoints=[]
    for ((a,i),(b,j)),x,y in zip(prescribed(specs),patch,patch[1:]+patch[:1]):
        rel=sign(length(L,i)-length(L,j))
        allowed=choices(a,b).get(rel)
        if not allowed:
            return patch,(),(i,j,rel)
        z=ray_endpoint(x,True) if rel<=0 else ray_endpoint(y,False)
        endpoints.append(z)
    assert len(set(map(tuple,endpoints)))==3
    return patch,tuple(endpoints),None

def simultaneous(T,patch,endpoints):
    for z in endpoints:
        f=next((w,g) for x,w,g in forms(T,patch) if x==z)
        w,g=f
        if not g:
            continue
        assert len(g)==1
        moves=complete_options(w,g)
        for add in fits(T,patch,z,g[0][0],(x[0] for x in moves)):
            if add[0]=="slide":
                C["explicit slide frontiers"]+=1
                continue
            yield from simultaneous(T,patch+add,tuple(x for x in endpoints if x!=z))
        return
    yield patch

records=json.loads(Path("research/certificates/two-host-changed-angle.json").read_text())

def metric(index):
    l=tuple(K([QQ(c) for c in v]) for v in records[index]["lengths"])
    return l[:5],l[5:]

def fixed(index):
    L=metric(index)
    T=tuple(poly(h,l) for h,l in zip(H,L))
    keep=[]
    best=None
    for star,specs in stars():
        C["roots"]+=1
        p,z,why=outer(T,L,star,specs)
        if why is not None:
            C["first ray rejects"]+=1
            keep.append(dict(metric=int(index),star=list(map(int,star)),
                             specs=[list(map(int,s)) for s in specs],
                             first_failure=[list(map(int,why[0])),list(map(int,why[1])),int(why[2])]))
            continue
        C["directed roots"]+=1
        print("DIRECTED",index,star,flush=True)
        for q in simultaneous(T,p,z):
            C["simultaneous packings"]+=1
            f,bad=audit(T,q)
            if bad:
                C["forbidden exterior"]+=1
            else:
                C["angle-eligible packings"]+=1
            score=(not bad,len(q),-len(bad))
            if best is None or score>best[0]:
                best=score,record(int(index),L,star,q,"best simultaneous packing")
    if best:
        keep.append(best[1])
    print("FIXED",index,dict(C),flush=True)
    C.clear()
    return keep

if not __import__("os").environ.get("Q6_IMPORT"):
    result=fixed(6)+fixed(3)
    CERT.write_text(json.dumps(result,indent=2)+"\n")
