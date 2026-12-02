"""Extract and exactly check candidate translation lattices of the fourth crown."""
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
import runpy
import sys

import numpy as np
from sage.all import QQ
import z3

BASE=Path(__file__).parent
A=runpy.run_path(str(BASE/"regular-pentagon-three-length-crown-periods.py"))
g=A["g"];K=A["K"];z=A["z"];cross=A["cross"]
native=g["Crown"](4).native


@lru_cache(None)
def xy(x):
    box=g["embedded"](x)
    return complex(float(box.real().center()),float(box.imag().center()))


def check_basis(patch, centers, signatures, u,v, need, stats):
    U,V=xy(u),xy(v)
    det=U.real*V.imag-U.imag*V.real
    def coeff(p):
        return ((p.real*V.imag-p.imag*V.real)/det,
                (U.real*p.imag-U.imag*p.real)/det)
    reps={}
    for i,c in enumerate(centers):
        a,b=coeff(xy(c));a,b=int(np.floor(a+1e-8)),int(np.floor(b+1e-8))
        cx,cy=coeff(xy(c-a*u-b*v))
        key=(signatures[i],round(cx,8),round(cy,8))
        if key not in reps:
            reps[key]=(i,a,b)
    reps=list(reps.values())
    if any(sum(len(patch[i])==k for i,_,_ in reps)<n for k,n in zip((5,6),need)):
        stats['insufficient observed classes']+=1
        return
    shapes=[]
    for i,a,b in reps:
        q=[coeff(xy(p)) for p in patch[i]]
        shapes.append(np.array([(x-a,y-b) for x,y in q]))
    boxes=[(*np.min(p,axis=0),*np.max(p,axis=0)) for p in shapes]
    axes=[np.roll(p,1,axis=0)-p for p in shapes]
    axes=[np.stack((-z[:,1],z[:,0]),axis=1) for z in axes]
    solver=z3.Solver()
    take=[z3.Bool('t'+str(j)) for j in range(len(shapes))]
    for k,n in zip((5,6),need):
        terms=[(var,1) for var,(i,_,_) in zip(take,reps) if len(patch[i])==k]
        solver.add(z3.PbEq(terms,n))
    for j,S in enumerate(shapes):
        x1,y1,x2,y2=boxes[j]
        for k in range(j,len(shapes)):
            a,b,c,d=boxes[k]
            conflict=False
            for m in range(int(np.floor(x1-c))+1,int(np.ceil(x2-a))):
                for n in range(int(np.floor(y1-d))+1,int(np.ceil(y2-b))):
                    if j==k and m==n==0:continue
                    T=shapes[k]+(m,n)
                    norms=np.concatenate((axes[j],axes[k]))
                    sp,tp=S@norms.T,T@norms.T
                    clear=np.any(np.max(sp,axis=0)<=np.min(tp,axis=0)+1e-9) or np.any(np.max(tp,axis=0)<=np.min(sp,axis=0)+1e-9)
                    if not clear:
                        conflict=True;break
                if conflict:break
            if conflict:solver.add(z3.Not(z3.And(take[j],take[k])))
    if solver.check()!=z3.sat:
        stats['subset conflict']+=1;return
    chosen=[i for (i,_,_),var in zip(reps,take) if z3.is_true(solver.model().eval(var))]
    tiles=[patch[i] for i in chosen]
    if A["verify_cell"](tiles,u,v):
        stats['periodic witness']+=1;return chosen
    stats['numeric proposals rejected exactly']+=1


def search(patch, cap=300):
    stats=Counter()
    centers=[sum(p,K(0))/len(p) for p in patch]
    signature=[frozenset(v-c for v in p) for p,c in zip(patch,centers)]
    delta=Counter()
    for i,j in combinations(range(len(patch)),2):
        if signature[i]!=signature[j]:continue
        d=centers[i]-centers[j]
        if not d:continue
        if tuple(d.list())<tuple((-d).list()):d=-d
        delta[d]+=1
    # Rank by repeated overlap witnessed in the supplied deep patch.
    ds=sorted(delta,key=lambda d:(-delta[d],abs(xy(d)),str(d)))[:cap]
    stats['same-pose vectors']=len(delta);stats['vectors tested']=len(ds)
    stats['max repeated support']=max(delta.values(),default=0)
    areas=list(map(A["area"],native));nums=[sum(len(p)==k for p in patch) for k in (5,6)]
    vals=sorted((xy(m*areas[0]+n*areas[1]).real,m,n) for m in range(1,nums[0]+1) for n in range(1,nums[1]+1))
    keys=[a for a,_,_ in vals]
    candidates=[]
    for u,v in combinations(ds,2):
        stats['vector pairs']+=1
        det=abs((xy(u).conjugate()*xy(v)).imag)
        hits=vals[bisect_left(keys,det-1e-7):bisect_right(keys,det+1e-7)]
        for _,m,n in hits:
            value=cross(u,v); target=m*areas[0]+n*areas[1]
            if value not in (target,-target):continue
            stats['exact mixed-area matches']+=1
            candidates.append((-min(delta[u],delta[v]),m+n,abs(xy(u))+abs(xy(v)),m,n,u,v))
    candidates.sort(key=lambda t:t[:5])
    print("basis proposals",len(candidates),"leading",[(r[0],r[3],r[4]) for r in candidates[:5]],flush=True)
    for _,_,_,m,n,u,v in candidates[:300]:
        stats['lattices tested']+=1
        chosen=check_basis(patch,centers,signature,u,v,(m,n),stats)
        if chosen is not None:
            return dict(stats),{"u":list(map(str,u.list())),"v":list(map(str,v.list())),"patch_indices":chosen}
    return dict(stats),None


def read_patch(path):
    data=json.loads(Path(path).read_text())
    if "poses" not in data:
        return g["placements"](native,data["anchored_poses"])
    patch=[]
    for t,r,m,h in data["poses"]:
        shift=K([QQ(v) for v in h]);oriented=g["face"](native[t],m)
        patch.append(tuple(shift+z**r*v for v in oriented))
    return patch


if __name__=="__main__":
    patch=read_patch(sys.argv[1])
    print("patch faces",len(patch),flush=True)
    print(json.dumps(search(patch),indent=2),flush=True)
