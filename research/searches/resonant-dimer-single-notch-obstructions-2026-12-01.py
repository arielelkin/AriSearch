"""Exact compulsory-sector audit of the seven notch mates at two resonant metrics."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from collections import Counter
import runpy

DIR=Path(__file__).parent
h=runpy.run_path(str(DIR/"voronoi-resonant-dimer-2026-12-01.py"))
K,spin,add,sub,dot,cross,sg,neg=(h[k] for k in ("K","spin","add","sub","dot","cross","sign","neg"))
H=[h["rotation"](k) for k in range(12)]
@lru_cache(None)
def ray(v):
    return next(i for i,d in enumerate(H) if cross(v,d)==0 and sg(dot(v,d))>0)
def shape_case(a):
    poses=h["poly_poses"](a)
    @lru_cache(None)
    def data(pose):
        k,f,t=pose
        return tuple(tuple(add(v,t) for v in (poly[::-1] if f else poly)) for poly in poses[k,f])
    @lru_cache(None)
    def box(pose):
        from sage.all import AA
        D=data(pose)[2]
        return tuple((min((v[i] for v in D),key=AA),max((v[i] for v in D),key=AA)) for i in range(2))
    @lru_cache(None)
    def overlap(u,v):
        b,c=box(u),box(v)
        if any(sg(hi-x)<=0 or sg(y-lo)<=0 for (lo,hi),(x,y) in zip(b,c)):return False
        return any(h["interior_overlap"](A,B) for A in data(u)[:2] for B in data(v)[:2])
    @lru_cache(None)
    def sector(pose,at):
        D=data(pose)[2]
        if at in D:
            j=D.index(at);i=ray(sub(D[(j+1)%7],at));n=(ray(sub(D[j-1],at))-i)%12
        else:
            e=next(((x,y) for x,y in h["edges"](D) if cross(sub(at,x),sub(y,x))==0 and sg(dot(sub(at,x),sub(y,at)))>0),None)
            if not e:return 0
            i=ray(sub(e[1],e[0]));n=6
        return sum(1<<((i+k)%12) for k in range(n))
    possible={}
    for pose,parts in poses.items():
        D=parts[2]
        for j,q in enumerate(D):
            u,v=sub(D[(j+1)%7],q),sub(D[j-1],q)
            if pose[1]:u,v=v,u
            i,l=ray(u),ray(v)
            possible.setdefault((i,(l-i)%12),[]).append((*pose,q))
    def explore(patch,depth,budget,stats):
        if budget[0]<=0:return False
        budget[0]-=1
        stats['nodes']+=1
        points={p for tile in patch for p in data(tile)[2]}
        gaps=[]
        for at in sorted(points, key=lambda p:(str(p[0]),str(p[1]))):
            mask=0
            for tile in patch:
                wedge=sector(tile,at)
                assert not wedge&mask
                mask|=wedge
            for i in range(12):
                if mask&(1<<i) or not mask&(1<<((i-1)%12)):continue
                n=next(j for j in range(1,13) if mask&(1<<((i+j)%12)))
                if n in (1,2,5):
                    stats['bad gap']+=1
                    return True
                if n in (3,4):
                    opts=[]
                    for k,f,q in possible[i,n]:
                        loc=(k,f,sub(at,q))
                        if all(not overlap(loc,t) for t in patch):opts.append(loc)
                    if not opts:
                        stats['empty sector']+=1
                        return True
                    gaps.append(opts)
        if not gaps or not depth:
            stats['open']+=1;return False
        opts=min(gaps,key=len)
        return all(explore(patch+(t,),depth-1,budget,stats) for t in opts)
    def run(move):
        root=(0,0,(K(0),K(0)))
        other=h["compose"](root,move)
        assert not overlap(root,other)
        stats=Counter()
        rejected=explore((root,other),4,[100],stats)
        return rejected,dict(stats)
    return run


def inspect_parent(a,move):
    poses=h["poly_poses"](a)
    root=(0,0,(K(0),K(0)))
    at=root
    members=[]
    for i in range(3):
        members.append(h["placed"](poses,at))
        at=h["compose"](at,move)
    assert at==root
    for i,parts in enumerate(members):
        for other in members[i+1:]:
            assert not any(h["interior_overlap"](p,q) for p in parts[:2] for q in other[:2])
    outlined=runpy.run_path(str(DIR/"voronoi-regularized-mixed-macros-2026-12-01.py"))
    H=outlined["outline"]([u[2] for u in members])
    assert len(H)==6 and h["area"](H)==sum(h["area"](u[2]) for u in members)
    lengths=[]
    for i,u in enumerate(H):
        e=sub(H[(i+1)%6],u);v=sub(H[i-1],u)
        assert sg(cross(e,v))>0 and sg(dot(e,v))<0 and 4*dot(e,v)**2==dot(e,e)*dot(v,v)
        lengths.append(dot(e,e))
    assert len(set(lengths))==2 and all(u!=lengths[i-1] for i,u in enumerate(lengths))
    return list(map(str,lengths[:2]))


def check_glide_strip(a,move):
    from sage.all import AA, ceil, floor
    root=(0,0,(K(0),K(0)))
    second=h["compose"](root,move)
    k,f,t=h["compose"](second,move)
    assert (k,f)==(0,0) and dot(t,t)>0
    poses=h["poly_poses"](a)
    row=[h["placed"](poses,p) for p in (root,second)]
    bounds=[]
    for group in row:
        proj=[dot(v,t)/dot(t,t) for v in group[2]]
        bounds.append((min(proj,key=AA),max(proj,key=AA)))
    checks=0
    for i,group in enumerate(row):
        for j,other in enumerate(row):
            l,u=bounds[i];c,d=bounds[j]
            for n in range(ceil(AA(l-d)),floor(AA(u-c))+1):
                if i==j and n==0:continue
                for P,Q in product(group[:2],other[:2]):
                    assert not h["interior_overlap"](P,tuple(add(v,(n*t[0],n*t[1])) for v in Q))
                checks+=1
    return checks


def main():
    for a in [K(15)/2-h["r21"],6-h["r21"]]:
        source=h["report"](a)
        assert source["forced"][1]==(8,9,8) and source["forced"][8]==(1,2,1)
        run=shape_case(a)
        moves=h["notch_moves"](h["poly_poses"](a))
        assert len(moves)==7
        glide,=[m for m in moves if (m[0],m[1],m[3])==(7,1,1)]
        print("Infinite glide strip translate checks:",check_glide_strip(a,glide))
        surviving=[]
        print("a =", a)
        for move in moves:
            rejected,stats=run(move)
            mark=(move[0],move[1],move[3])
            print(mark, "rejected" if rejected else "retained", stats)
            if rejected:
                assert "open" not in stats and stats["nodes"]<=4
            else:
                surviving.append(move)
        assert [(m[0],m[1],m[3]) for m in surviving]==[(4,0,6)]
        print("Forced parent squared side lengths:",inspect_parent(a,surviving[0]))


if __name__=="__main__":
    main()
