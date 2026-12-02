"""Grow a six-tile corona by exhausting required sub-sectors of its outer vertices."""
from functools import cache
from pathlib import Path
from collections import Counter
import runpy
shared = runpy.run_path(str(Path(__file__).with_name("regular-pentagon-two-length-hexagon-coronas.py")))
AA, K, z, stars = (shared[k] for k in ("AA", "K", "z", "stars"))
from itertools import combinations
import sys
xs=[((5,9,4,8,9,5),(0,1,0,0,0,1),-z**6+z**4+1),((5,9,4,9,5,8),(0,1,1,0,1,1),(-3*z**7+z**5+z**3+2*z)/5)]
def polygon(w,lengths):
    v=[K(0)]; h=0
    for i,angle in enumerate(w):
        h=(h+(10-angle if i else 0))%20
        v.append(v[-1]+lengths[i]*z**h)
    assert v.pop()==0
    return tuple(v)
@cache
def sign(x):
    return int(AA(x).sign())
@cache
def normal(d):
    # The imaginary part times 2, using z^5=i.
    return (d-d.conjugate())*(-z**5)
def cross(d,e):return sign(normal(d.conjugate()*e))
@cache
def sep(a,b):
    return any(all(cross(y-x,t-x)<=0 for t in b) for x,y in zip(a,a[1:]+a[:1]))
def clean(a,b):return sep(a,b) or sep(b,a)
@cache
def heading(d):
    return next(i for i in range(20) if (e:=d*z**(-i))==e.conjugate() and sign(e)>0)
def sectors(ps):
    verts=set(sum(ps,()))
    for v in verts:
        taken=set()
        for p in ps:
            h=[heading(y-x) for x,y in zip(p,p[1:]+p[:1])]
            if v in p:
                i=p.index(v);a=h[i];b=(h[i-1]+10)%20
            else:
                for i,(x,y) in enumerate(zip(p,p[1:]+p[:1])):
                    d=(v-x)/(y-x)
                    if d==d.conjugate() and sign(d)>0 and sign(1-d)>0:
                        a=h[i]; b=(a+10)%20; break
                else: continue
            wedge={(a+j)%20 for j in range((b-a)%20)}
            assert wedge.isdisjoint(taken)
            taken|=wedge
        for a in range(20):
            if a in taken or (a-1)%20 not in taken:continue
            yield v,a,next(j for j in range(1,21) if (a+j)%20 in taken)
def run(w,codes,b,budget):
    ps=[polygon((6,)*5,[1]*5),polygon(w,[b if c else 1 for c in codes])]
    p,q=ps
    seed=(p,)+tuple(tuple(p[(i+1)%5]-x*z**(4*i) for x in q) for i in range(5))
    assert all(clean(x,y) for x,y in combinations(seed,2))
    catalog={}
    for source in ps:
        for f in (source,tuple(v.conjugate() for v in source[::-1])):
            for i,v in enumerate(f):
                h=heading(f[(i+1)%len(f)]-v)
                angle=(heading(f[i-1]-v)-h)%20
                for a in range(20):
                    pose=tuple(z**(a-h)*(x-v) for x in f)
                    catalog.setdefault((angle,a),{})[frozenset(pose)]=pose
    types=tuple(sorted(set(w+(6,))))
    def domains(patch):
        best=None
        for v,a,ang in sectors(patch):
            if ang>=10 and stars(types,ang-10):continue
            decomps=stars(types,ang)
            if not decomps:return []
            angles={x for s in decomps for x in s}
            domain=[]
            for x in angles:
                for part in catalog[x,a].values():
                    new=tuple(v+y for y in part)
                    if all(clean(new,r) for r in patch):domain.append(new)
            if not domain:return []
            if best is None or len(domain)<len(best):best=domain
        return best
    nodes=0; best=0; leaves=Counter()
    def search(patch):
        nonlocal nodes,best
        if nodes>=budget:leaves["budget"]+=1;return
        nodes+=1
        if len(patch)>best:
            best=len(patch)
            print("record",nodes,best,flush=True)
        d=domains(patch)
        if d is None or len(patch)>32:
            leaves["open"]+=1
        elif not d: leaves["closed"]+=1
        else:
            for n in d:search(patch+(n,))
    print("seed gaps",Counter(ang for v,a,ang in sectors(seed)), flush=True)
    search(seed);print(nodes,best,leaves,flush=True)
if __name__=="__main__":run(*xs[int(sys.argv[1])],int(sys.argv[2]))
