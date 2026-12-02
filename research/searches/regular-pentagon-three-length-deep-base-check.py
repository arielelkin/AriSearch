"""Audit an exact arbitrary base-grown pentagon/hexagon patch."""
from collections import Counter,defaultdict,deque
from functools import cache
from itertools import combinations
from pathlib import Path
import json
import runpy
from sage.all import AA, CIF, QQ, CyclotomicField
K=CyclotomicField(20); z=K.gen()
ROOT=Path(__file__).resolve().parents[2]
core=runpy.run_path(str(ROOT/'research/searches/regular-pentagon-three-length-second-coronas.py'))
def check(d):
    w=d['angles'];q=d['length_classes']
    coeff=lambda seq:K([QQ(s) for s in seq])
    ls=[coeff(row) for row in d['side_lengths']]
    assert all(AA(v)>0 for v in ls) and ls[0]==1
    assert all((q[i]==q[j])==(ls[i]==ls[j]) for i,j in combinations(range(6),2))
    nat=(core['polygon']([6]*5,[1]*5),core['polygon'](w,ls))
    pp=[];species=[]
    for t,r,m,h in d['poses']:
        p=nat[t]
        if m:p=tuple(a.conjugate() for a in reversed(p))
        pp.append(tuple(coeff(h)+z**r*a for a in p));species.append(t)
    # Reconstruct the fourth native metric directly from its prescribed closure.
    assert w==[7,7,7,4,8,7] and q==[0,1,2,0,0,1]
    h=core['directions'](w)
    coeffs=[sum((z**r for r,k in zip(h,q) if k==j),K(0)) for j in range(3)]
    def det(x,y):
        a=x.conjugate()*y
        return (a-a.conjugate())*(-z**5)/2
    unit,b,c=coeffs
    assert ls[1]==-det(unit,c)/det(b,c) and ls[2]==-det(b,unit)/det(b,c)
    # The first four poses of this independently grown disk are representatives
    # of the same four-face torus, even though its deep patch has a different order.
    u=2+z**4-z**6
    v=(6-7*z**2-2*z**4-9*z**6)/5
    cell=pp[:4]
    assert species[:4].count(0)==species[:4].count(1)==2
    A=det(u,v)
    assert sum(AA(sum(det(a,b) for a,b in zip(p,p[1:]+p[:1])))/2 for p in cell)==abs(AA(A))>0
    bounds=[]
    for f in cell:
        ucoord=[AA(det(x,v)/A) for x in f]
        vcoord=[AA(det(u,x)/A) for x in f]
        bounds.append((min(ucoord),max(ucoord),min(vcoord),max(vcoord)))
    for i,f in enumerate(cell):
        a,b,c,dv=bounds[i]
        for j,g in enumerate(cell):
            e,h,l,r=bounds[j]
            for m in range((a-h).ceil(),(b-e).floor()+1):
                for n in range((c-r).ceil(),(dv-l).floor()+1):
                    if i==j and m==n==0:continue
                    other=tuple(x+u*m+v*n for x in g)
                    assert core['separate'](f,other) or core['separate'](other,f)
    print('Four-face mixed torus verified from the first four exact poses.',flush=True)
    pts=sorted(set().union(*map(set,pp)),key=str);ids={p:i for i,p in enumerate(pts)}
    polys=[tuple(ids[x] for x in p) for p in pp]
    mult=[CIF(z**(-k)) for k in range(10)]
    projections=[[(m*CIF(v)).imag() for m in mult] for v in pts]
    @cache
    def cmp(a,b,k):
        if a==b:return 0
        x,y=projections[a][k],projections[b][k]
        if x.upper()<y.lower():return -1
        if x.lower()>y.upper():return 1
        val=(pts[a]-pts[b])*z**(-k)
        if val==val.conjugate():return 0
        return int(AA((val-val.conjugate())*(-z**5)).sign())
    @cache
    def heading(delta):
        return next(k for k in range(20) if (f:=delta*z**(-k))==f.conjugate() and AA(f)>0)
    ranges=[];constraints=[]
    for face in polys:
        rr=[]
        for k in range(10):
            a=b=face[0]
            for v in face[1:]:
                if cmp(v,a,k)<0:a=v
                if cmp(v,b,k)>0:b=v
            rr.append((a,b))
        ranges.append(rr)
        constraints.append([(a,heading(pts[b]-pts[a])) for a,b in zip(face,face[1:]+face[:1])])
    for i,j in combinations(range(len(pp)),2):
        assert any(cmp(hi,l,k)<=0 or cmp(h,lo,k)<=0 for k,((lo,hi),(l,h)) in enumerate(zip(ranges[i],ranges[j]))),(i,j)
    dirs=[sum(1<<((k+i)%20) for i in range(10)) for k in range(20)]
    full=(1<<20)-1;occ=[0]*len(pts);incident=[[] for v in pts]
    for i,edges in enumerate(constraints):
        for v in range(len(pts)):
            bits=full
            for a,k in edges:
                s=cmp(v,a,k%10)*(1 if k<10 else -1)
                if s<0:bits=0;break
                if s==0:bits &= dirs[k]
            if bits:
                assert not bits&occ[v]
                occ[v]|=bits;incident[v].append(i)
    adj=[set() for p in pp];boundary=set();gaps=Counter()
    for v,tiles in enumerate(incident):
        for i,j in combinations(tiles,2):
            adj[i].add(j);adj[j].add(i)
        if occ[v]!=full:
            boundary.update(tiles)
            for k in range(20):
                if occ[v]>>k&1 or not occ[v]>>((k-1)%20)&1:continue
                n=next(n for n in range(1,21) if occ[v]>>((k+n)%20)&1)
                gaps[n]+=1
    assert all(occ)
    depth={i:0 for i in boundary};queue=deque(sorted(boundary))
    while queue:
        i=queue.popleft()
        for j in adj[i]:
            if j not in depth:depth[j]=depth[i]+1;queue.append(j)
    assert len(depth)==len(pp)
    root=next(i for i,p in enumerate(pp) if frozenset(p)==frozenset(nat[0]))
    sizes=Counter((depth[i],species[i]) for i in range(len(pp)))
    print('counts_by_depth_species',dict(sorted(sizes.items())),'root_depth',depth[root],
          'root_neighbors',Counter(species[i] for i in adj[root]),'outer_gaps',dict(sorted(gaps.items())),flush=True)
    types=tuple(sorted(set(w+[6])))
    assert all(core['sums'](types,n) or core['sums'](types,n-10) for n in gaps)
    assert len(pp)==101 and depth[root]==4 and sizes[4,0]==sizes[4,1]==1
    assert sum(sizes[k,t] for k in range(1,5) for t in (0,1))==54
    return depth[root],sizes
if __name__=='__main__':
    path=ROOT/'research/certificates/regular-pentagon-three-length-fourth-deep-base.json'
    check(json.loads(path.read_text()))
