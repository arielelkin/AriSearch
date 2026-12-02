"""Verify four mixed regular-pentagon second coronas in the twentieth cyclotomic field."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import json
import runpy
from pathlib import Path
from sage.all import AA, CyclotomicField

K=CyclotomicField(20); z=K.gen()
@cache
def side(u,v):
    a=u.conjugate()*v
    return int(AA((a-a.conjugate())*(-z**5)).sign())
def directions(w):
    h=[0]
    for a in w[1:]:h.append((h[-1]+10-a)%20)
    return h
def polygon(w,lengths):
    p=[K(0)]
    for h,l in zip(directions(w),lengths):p.append(p[-1]+l*z**h)
    assert p.pop()==0
    return tuple(p)
@cache
def edges(p):
    return tuple(zip(p,p[1:]+p[:1]))
def separate(p,q):
    return any(all(side(b-a,v-a)<=0 for v in q) for a,b in edges(p))
@cache
def occupied(p,v):
    d=[(b-a,side(b-a,v-a)) for a,b in edges(p)]
    if any(s<0 for _,s in d):return 0
    return sum(1<<j for j in range(20) if all(s or side(h,z**j*(1+z))>0 for h,s in d))
@cache
def sums(types,n):
    if n==0:return [()]
    return [(v,)+s for i,v in enumerate(types) if v<=n for s in sums(types[i:],n-v)]
def realize(data):
    w,q=data['angle_word'],data['length_classes']
    u,v,d=[sum((z**j for j,t in zip(directions(w),q) if t==a),K(0)) for a in range(3)]
    def det(x,y):return x.conjugate()*y-y.conjugate()*x
    B=-det(u,d)/det(v,d);C=-det(v,u)/det(v,d)
    assert AA(B)>0 and AA(C)>0 and len({K(1),B,C})==3
    L=[(K(1),B,C)[i] for i in q]
    native=(polygon((6,)*5,(1,)*5),polygon(w,L))
    for p in native:
        assert all(side(b-a,v-a)>0 for a,b in edges(p) for v in p if v!=a and v!=b)
    patch=[native[0]]
    for t,mirrored,r,parent,corner,own in data['anchored_poses']:
        p=native[t]
        if mirrored:p=tuple(x.conjugate() for x in reversed(p))
        patch.append(tuple((x-p[own])*z**r+patch[parent][corner] for x in p))
    assert all(separate(p,q) or separate(q,p) for p,q in combinations(patch,2))
    verts=set().union(*map(set,patch))
    incomplete=[]
    gaps=Counter()
    for v in verts:
        taken=0
        for p in patch:
            sector=occupied(p,v)
            assert taken&sector==0
            taken|=sector
        if taken!=(1<<20)-1:
            incomplete.append(v)
        for j in range(20):
            if taken>>j&1 or not taken>>((j-1)%20)&1:continue
            n=next(n for n in range(1,21) if taken>>((j+n)%20)&1)
            gaps[n]+=1
    buried=[j for j,p in enumerate(patch) if all(not occupied(p,v) for v in incomplete)]
    localtypes=tuple(sorted(set(w+[6])))
    assert all(sums(localtypes,n) or sums(localtypes,n-10) for n in gaps)
    single=tuple(sorted(set(w))); single_possible={a for star in sums(single,10)+sums(single,20) for a in star}
    assert set(single)-single_possible and not (sums((6,),10) or sums((6,),20))
    assert all(i in buried for i in range(6))
    # Verify disk topology. Every exposed atomic boundary interval is counted
    # once, all other atomic intervals have two opposite native edge directions.
    directed=Counter()
    for p in patch:
        for a,b in edges(p):
            vals=[]
            for v in verts:
                s=(v-a)/(b-a)
                if s==s.conjugate() and 0<=AA(s)<=1:vals.append((AA(s),v))
            pts=[v for _,v in sorted(vals)]
            for j,k in zip(pts,pts[1:]):directed[j,k]+=1
    assert max(directed.values())==1
    boundary={j:k for j,k in directed if (k,j) not in directed}
    assert len(boundary)==sum((k,j) not in directed for j,k in directed)
    root=next(iter(boundary));v=root;visited=set()
    while v not in visited:
        visited.add(v);v=boundary[v]
    assert v==root and len(visited)==len(boundary)
    here=Path(__file__).resolve().parent
    close=runpy.run_path(str(here/'sliding-pentagon-reciprocal-covers-2026-12-01.py'))['profile_closure']
    nxt=[1,2,3,4,0,6,7,8,9,10,5]
    sizes,_,profiles=close([6]*5+w,[AA(1)]*5+list(map(AA,L)),nxt,
                           sums(localtypes,10),sums(localtypes,20))
    assert {k[0] for k in profiles}==set(range(11))
    fans=runpy.run_path(str(here.parent/'reviews/regular-pentagon-two-length-crown-full-fans.py'))['exhaust_fans']
    nodes=fans(native,patch,1200,center=sum(native[0])/5)
    return {'tile_counts':dict(Counter(map(len,patch))),'buried':buried,'boundary_atoms':len(boundary),'reciprocal_counts':sizes,'extension_nodes':nodes,
            'gap_inventory':dict(sorted(gaps.items())),'hex_alone_missing_angles':sorted(set(single)-single_possible)}
if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'certificates/regular-pentagon-three-length-second-coronas.json'
    data=json.loads(path.read_text())
    for d in data:
        result=realize(d)
        assert result['tile_counts']=={5:11,6:10} and result['buried']==list(range(6))
        assert result['boundary_atoms']==35
        print(d['angle_word'],result,flush=True)
