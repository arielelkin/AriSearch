"""Simultaneous doubly saturated free Q6 collars."""
import os
from pathlib import Path
os.environ["Q6_FREE_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-corona-free.sage").read_text()))

def balanced(w):
    return sum(map(charge,w))==0 and w.count(6)==w.count(7)

@lru_cache(None)
def double_choices(a,b):
    return {rel: fills for rel,w in ((-1,(a,12)),(0,(a,b)),(1,(12,b)))
            if (fills:=tuple(c for c in compositions(24-sum(w)) if balanced(w+c)))}

@lru_cache(None)
def double_options(w,g):
    return tuple(c for c in product(*(compositions(n) for _,n in g))
                 if balanced(w+sum(c,())))

def double_outgoing(af,rs,fill):
    sides=(af,)+sum(tuple(rays(s) if s is not None else (None,None) for s in fill),())+(rs,)
    domains=[]
    for l,r in zip(sides[::2],sides[1::2]):
        if l is None or r is None:
            continue
        a,i=l
        b,j=r
        domains.append(tuple(con(i-j,rel) for rel in double_choices(a,b)))
    yield from product(*domains)

p13,p24,p34,p12=(lr((0,i))-lr((0,j)) for i,j in ((1,3),(2,4),(3,4),(1,2)))

def off(L):
    p=L[0]
    return p[1]!=p[3] and p[2]!=p[4] and (p[3]!=p[4] or p[1]!=p[2])

@lru_cache(None)
def solve_off(cs):
    L=solve(cs)
    if L is None or off(L):
        return L,cs
    for i,j,a,b in product((-1,1),(-1,1),(p34,p12),(-1,1)):
        d=conskey(cs+(con(p13,i),con(p24,j),con(a,b)))
        L=solve(d)
        if L is not None:
            assert off(L)
            return L,d
    return None,cs

def endpoint_domains(data,rows,rels):
    ds=[]
    for (((l,_),(r,_)),x,y),row,rel in zip(data,rows,rels):
        a,af,rs=endpoint(x,y,row,rel)
        ds.append(tuple((fill,cs) for word in double_choices(l,r)[rel]
                        for fill in fill_specs(word,a,(0,1))
                        for cs in double_outgoing(af,rs,fill)))
    return ds

def root_regions():
    saved=json.loads(Path("research/certificates/changed-angle-q6-free-roots.json").read_text())
    all_stars=dict(stars())
    root=(0,1,2,-1,1)
    saved.sort(key=lambda t:tuple(t["star"])!=root)
    for row in saved:
        star=tuple(row["star"])
        specs=all_stars[star]
        p=prescribed(specs)
        assert [[list([a,list(i)]),list([b,list(j)])] for (a,i),(b,j) in p]==row["rays"]
        data=tuple(zip(p,specs,specs[1:]+specs[:1]))
        rows=tuple(lr(i)-lr(j) for ((a,i),(b,j)),x,y in data)
        for rels in map(tuple,row["regions"]):
            if all(rel in double_choices(a,b) for rel,((a,i),(b,j)) in zip(rels,p)):
                yield star,specs,data,rows,rels

def run():
    roots=list(root_regions())
    assert len(roots)==20
    output=[]
    best=[]
    for star,specs,data,rows,rels in roots:
        ds=endpoint_domains(data,rows,rels)
        initial=conskey(con(row,rel) for row,rel in zip(rows,rels))
        print("ROOT",star,rels,"outgoing domains",list(map(len,ds)),flush=True)
        stats=Counter()
        candidates=[]
        for comb in product(*ds):
            stats["comparisons"]+=1
            fills=tuple(fill for fill,_ in comb)
            cs=conskey(initial+sum(tuple(cs for _,cs in comb),()))
            L,checked=solve_off(cs)
            if L is None:
                continue
            stats["off-locus"]+=1
            r=dict(star=star,relations=rels,fillers=fills,
                   constraints=[[bool(e),list(map(int,r))] for e,r in cs],
                   witness=[[encode(x) for x in l] for l in L])
            candidates.append(r)
            if any(None in fill for fill in fills):
                stats["slide"]+=1
                continue
            T=tuple(poly(h,l) for h,l in zip(H,L))
            p,n=actual(T,L,specs,rels,fills)
            p=tuple({(s[0],tuple(map(tuple,v))):(s,v) for s,v in p}.values())
            if not clean_add((),p):
                stats["sample overlap"]+=1
                continue
            f=forms(T,p)
            assert all(not g for z,w,g in f if z in n)
            bad=[(z,w,g) for z,w,g in f if not double_options(w,g)]
            stats["packing"]+=1
            stats["eligible"]+=int(not bad)
            r["double_bad"]=[[point(z),list(map(int,w)),[list(map(int,c)) for c in g]] for z,w,g in bad]
            best.append(dict(record("double",L,star,p,"doubly filtered collar"),**r))
        print("DONE",star,rels,dict(stats),flush=True)
        output.append(dict(star=star,relations=rels,domains=list(map(len,ds)),stats=dict(stats),survivors=candidates))
        Path("research/certificates/changed-angle-q6-double-charge.json").write_text(
            json.dumps(dict(roots=output,packings=best),indent=2,default=int)+"\n")

if not os.environ.get("Q6_DOUBLE_IMPORT"):
    run()
