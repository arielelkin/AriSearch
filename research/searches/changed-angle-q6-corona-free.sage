"""Directed free lengths for the Q6 outer collar and its outgoing rays."""
import os
from pathlib import Path
os.environ["Q6_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-corona.sage").read_text()))

M = VectorSpace(QQ,12)
basisrow = { (k,i):M.gen(5*k+i) for k,h in enumerate(H) for i in range(len(h)) }
clos = tuple(tuple((U[h][j] if k==family else 0)
                   for k,heads in enumerate(H) for h in heads)
             for family,j in product(range(2),range(2)))

def lr(side):
    return basisrow[side]

def con(R,rel):
    if rel==0:
        q=tuple(R if next((x for x in R if x),0)>=0 else -R)
    else:
        q=tuple(rel*R)
    return rel==0,q

def conskey(C):
    return tuple(sorted(set(C)))

@lru_cache(None)
def kernel(eq):
    return matrix(K,clos+eq).right_kernel().basis_matrix()

def dedup(rows):
    if any(not any(r) for r in rows):
        return None
    return tuple(set(tuple(x/abs(next(q for q in r if q)) for x in r) for r in rows))

def fme(rows,d):
    if rows is None:
        return None
    if not rows:
        return (K(0),)*d
    def split(j):
        return ([r for r in rows if r[j]>0],[r for r in rows if r[j]<0],
                [r for r in rows if r[j]==0])
    j=min(range(d),key=lambda j:sum(r[j]>0 for r in rows)*sum(r[j]<0 for r in rows))
    p,n,z=split(j)
    reduced=[r[:j]+r[j+1:] for r in z]
    for a,b in product(p,n):
        reduced.append(tuple(a[k]/a[j]-b[k]/b[j] for k in range(d) if k!=j))
    rest=fme(dedup(reduced),d-1)
    if rest is None:
        return None
    def root(r):
        return -sum(x*y for x,y in zip(r[:j]+r[j+1:],rest))/r[j]
    lo=max(map(root,p)) if p else None
    hi=min(map(root,n)) if n else None
    x=(lo+hi)/2 if p and n else lo+1 if p else hi-1 if n else K(0)
    return rest[:j]+(x,)+rest[j:]

@lru_cache(None)
def solve(C):
    E=tuple(r for equal,r in C if equal)
    B=kernel(E)
    rows=tuple(tuple(B*vector(K,r)) for r in tuple(map(tuple,M.basis()))+tuple(r for e,r in C if not e))
    z=fme(dedup(rows),B.nrows())
    if z is None:
        return None
    x=vector(K,z)*B
    assert min(x)>0 and all(vector(K,c)*x==0 for c in clos)
    assert all((vector(K,r)*x==0 if e else vector(K,r)*x>0) for e,r in C)
    return tuple(x[:5]), tuple(x[5:])

def tip_spec(spec,finish):
    k,i,h,s=spec
    return k,(i+(-1 if (s==1)==finish else 1))%len(W[k]),h,s

def rays(spec):
    (a,i),(b,j)=tips(spec)
    return (a,lr(i)),(b,lr(j))

def endpoint(x,y,diff,rel):
    # Existing sectors in increasing angular order across the fill gap.
    A,B = tip_spec(x,True),tip_spec(y,False)
    a = (start(A)+width(A))%24 if rel<=0 else start(B)-(12-width(B))
    if rel<0:
        af,rs=rays(A)[1],(width(B),-diff)
    elif rel==0:
        af,rs=rays(A)[1],rays(B)[0]
    else:
        af,rs=(width(A),diff),rays(B)[0]
    return a,af,rs

def outgoing(af,rs,fill,alphabet=WIDTHS):
    sides=(af,)+sum(tuple(rays(s) if s is not None else (None,None) for s in fill),())+(rs,)
    possibilities=[]
    for l,r in zip(sides[::2],sides[1::2]):
        if l is None or r is None:
            continue
        a,i=l
        b,j=r
        opts=choices(a,b,alphabet)
        if not opts:
            return
        possibilities.append(tuple(con(i-j,rel) for rel in opts))
    for c in product(*possibilities):
        yield c

def fill_specs(word,a,kinds):
    if 12 not in word:
        yield from candidate_specs(word,a,kinds)
    else:
        idx=word.index(12)
        for l,r in product(candidate_specs(word[:idx],a,kinds),
                           candidate_specs(word[idx+1:],a+sum(word[:idx+1]),kinds)):
            yield l+(None,)+r

def designs(specs,kinds=(0,1)):
    alphabet=tuple(sorted({12}|{w for k in kinds for w in W[k]}))
    data=tuple(zip(prescribed(specs),specs,specs[1:]+specs[:1]))
    rows=tuple(lr(i)-lr(j) for ((a,i),(b,j)),x,y in data)
    domains=tuple(choices(a,b,alphabet) for ((a,i),(b,j)),x,y in data)
    for rels in product(*domains):
        initial=conskey(con(row,rel) for row,rel in zip(rows,rels))
        if solve(initial) is None:
            continue
        C["root comparison regions"]+=1
        choices_per_endpoint=[]
        for ((_,x,y),row,dom,rel) in zip(data,rows,domains,rels):
            a,af,rs=endpoint(x,y,row,rel)
            opts=[]
            for word in dom[rel]:
                for fill in fill_specs(word,a,kinds):
                    for conset in outgoing(af,rs,fill,alphabet):
                        cs=conskey(initial+conset)
                        if solve(cs) is not None:
                            opts.append((fill,conset))
            choices_per_endpoint.append(opts)
        for comb in product(*choices_per_endpoint):
            pending=conskey(initial+sum(tuple(cs for _,cs in comb),()))
            L=solve(pending)
            if L is not None:
                yield rels,tuple(fill for fill,_ in comb),pending,L

def actual(T,L,specs,rels,fills):
    p=tuple(place(T,s,ZERO) for s in specs)
    n=tuple(ray_endpoint(p[i],True) if rel<=0 else ray_endpoint(p[(i+1)%3],False)
            for i,rel in enumerate(rels))
    # Assert symbolic placement heading against the initial angular calculation.
    for z,fill in zip(n,fills):
        for s in fill:
            if s is not None:
                p+=(place(T,s,z),)
    return p,n

def free_root_table():
    table=[]
    for star,specs in stars():
        pairs=prescribed(specs)
        rows=tuple(lr(i)-lr(j) for ((a,i),(b,j)) in pairs)
        domains=tuple(choices(a,b) for ((a,i),(b,j)) in pairs)
        regions=[list(map(int,rels)) for rels in product(*domains)
                 if solve(conskey(con(row,rel) for row,rel in zip(rows,rels))) is not None]
        if regions:
            table.append(dict(star=list(map(int,star)),
                              rays=[[[int(a),list(map(int,i))],[int(b),list(map(int,j))]]
                                    for ((a,i),(b,j)) in pairs],
                              regions=regions))
    Path("research/certificates/changed-angle-q6-free-roots.json").write_text(json.dumps(table,indent=2)+"\n")
    print("FREE ROOTS",len(table),sum(len(row["regions"]) for row in table),flush=True)

if not os.environ.get("Q6_FREE_IMPORT"):
    out=[]
    frontier=[]
    for star,specs in stars():
        C.clear()
        for rels,fills,cs,L in designs(specs):
            C["surviving comparison regions"]+=1
            if any(None in fill for fill in fills):
                C["slide frontiers"]+=1
                continue
            T=tuple(poly(h,l) for h,l in zip(H,L))
            p,n=actual(T,L,specs,rels,fills)
            if not clean_add((),p):
                C["sample overlaps"]+=1
                continue
            f,bad=audit(T,p)
            assert all(not g for z,w,g in f if z in n)
            C["collar packings"]+=1
            C["eligible samples"]+=int(not bad)
            if len(out)==0 or not bad and out[-1]["bad"]:
                row = record("free",L,star,p,"free directed collar")
                row["relations"] = list(map(int,rels))
                row["fillers"] = [[None if s is None else list(map(int,s)) for s in f] for f in fills]
                row["constraints"] = [[bool(e),list(map(int,r))] for e,r in cs]
                out.append(row)
            if not bad:
                frontier.append((star,p,n,L))
                break
        print("FREE",star,dict(C),flush=True)
        if frontier:
            break
    if out:
        Path("research/certificates/changed-angle-q6-free-collar.json").write_text(json.dumps(out,indent=2)+"\n")
    free_root_table()
