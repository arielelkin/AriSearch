"""Finite local contact pruning and forced six-pentagon group for the sliding fixture."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
from math import gcd
import json

from sage.all import AA, QQ


def decode(points):
    return [tuple(map(Fraction,p)) for p in points]


def sub(u,v):
    return (u[0]-v[0],u[1]-v[1])


def dot(u,v):
    return u[0]*v[0]+3*u[1]*v[1]


def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]


def edges(poly):
    return list(zip(poly,poly[1:]+poly[:1]))


def angle(u,v):
    c,s=dot(u,v),cross(u,v)
    q=c.denominator*s.denominator
    x,y=int(c*q),int(s*q)
    g=gcd(x,y)
    assert y>0
    return (x//g,y//g)


def inventory(polys):
    rays,lengths,nxt=[],[],[]
    for poly in polys:
        k=len(rays)
        for i,(u,v) in enumerate(edges(poly)):
            rays.append(angle(sub(v,u),sub(poly[i-1],u)))
            lengths.append(AA(QQ(dot(sub(u,v),sub(u,v)))).sqrt())
            nxt.append(k+(i+1)%len(poly))
    types=sorted(set(rays))
    octants=[]
    for x,y in types:
        h=AA(3).sqrt()*y
        assert h > x and h>0
        octants.append(1 if x>0 else 2 if h>-x else 3)
    half,full=[],[]
    for size in range(2,8):
        for st in combinations_with_replacement(range(len(types)),size):
            a,b,lo=1,0,0
            for i in st:
                u,v=types[i]
                a,b=a*u-3*b*v,a*v+b*u
                lo+=octants[i]
            w=tuple(types[i] for i in st)
            if b==0 and a>0 and lo<=8<lo+size:full.append(w)
            if b==0 and a<0 and lo<=4<lo+size:half.append(w)
    return rays,lengths,nxt,half,full


def profile_closure(rays,lengths,nxt,half,full):
    pairs={p for st in half+full for p in permutations(st,2)}
    cuts={p for st in half for p in permutations(st,2)}
    hostable={j for st in half for j in st}
    junctions={p for st in half+full for p in permutations(st,3)}
    junctions.update((None,a,b) for a,b in cuts)
    junctions.update((a,b,None) for a,b in cuts)
    assert all(v>0 for v in lengths)
    available=[(i,x,y) for i in range(len(rays)) for x,y in ((i,nxt[i]),(nxt[i],i))]
    profiles={}
    for i,T in enumerate(lengths):
        todo=[(edge,) for edge in available]
        while todo:
            seq=todo.pop()
            if len(seq)==1 or sum(lengths[e] for e,_,_ in seq[1:]) < T:
                todo.extend(seq+(e,) for e in available if (rays[seq[-1][2]],rays[e[1]]) in cuts)
            for left in (False,True):
                for right in (False,True):
                    a,b=rays[i],rays[nxt[i]]
                    x,y=rays[seq[0][1]],rays[seq[-1][2]]
                    if left and a not in hostable or right and b not in hostable:continue
                    if not left and (a,x) not in pairs or not right and (b,y) not in pairs:continue
                    total=sum(lengths[e] for e,_,_ in seq)
                    if len(seq)==1:
                        fits=total>T if left or right else total==T
                    else:
                        lower=total-int(left)*lengths[seq[0][0]]-int(right)*lengths[seq[-1][0]]
                        fits=lower<T<total if left or right else T==total
                    if not fits:continue
                    contacts=[]
                    for k,(j,u,v) in enumerate(seq):
                        L=(i if k==0 else -1, -1 if left and k==0 else u)
                        R=(nxt[i] if k==len(seq)-1 else -1, -1 if right and k==len(seq)-1 else v)
                        contacts.append((i,j,tuple(sorted((L,R)))))
                    profiles[i,seq,left,right]=(None if left else x,None if right else y,contacts)
    sizes=[len(profiles)]
    while True:
        present={item for _,_,lst in profiles.values() for item in lst}
        flank=[{(x,y) for (j,_,_,_),(x,y,_) in profiles.items() if j==i} for i in range(len(rays))]
        survive={}
        for key,(x,y,contacts) in profiles.items():
            i=key[0]
            if any((j,i,tuple(sorted((b,a) for a,b in tips))) not in present for _,j,tips in contacts):
                continue
            if (not any((prev,rays[i],x) in junctions for _,prev in flank[nxt.index(i)])
                    or not any((y,rays[nxt[i]],n) in junctions for n,_ in flank[nxt[i]])):
                continue
            survive[key]=(x,y,contacts)
        if len(profiles)==len(survive):break
        profiles=survive
        sizes.append(len(profiles))
    forced={}
    for i in range(len(rays)):
        states=[(s,l,r) for j,s,l,r in profiles if j==i]
        if len(states)==1 and len(states[0][0])==1 and states[0][1:]==(False,False):
            forced[i]=states[0][0][0]
    return sizes, forced, profiles


def close_profiles(polys):
    rays,lengths,nxt,half,full=inventory(polys)
    hostable={j for st in half for j in st}
    assert [i for i,v in enumerate(rays) if v in hostable and rays[nxt[i]] in hostable] == [0]
    assert 2*lengths[0] > max(lengths)
    sizes,forced,_=profile_closure(rays,lengths,nxt,half,full)
    assert sizes==[134,56,34,27]
    assert forced=={1:(8,9,8),2:(3,4,3),7:(4,0,4),8:(1,2,1)}
    print("Local profile counts",sizes,"and forced reversed seams",forced)


def check_group(polys,data):
    one=[(row["tile"],decode(row["polygon"])) for row in data["double"][:6]]
    assert [j for j,_ in one]==[0,0,0,1,1,1]
    h=decode(data["parent"])
    def area(p):
        return sum(cross(a,b) for a,b in edges(p))
    def separate(p,q):
        return any(all(cross(sub(v,u),sub(w,u))<=0 for w in q) for u,v in edges(p))
    for j,p in one:
        assert area(p)>0
        for a,b in combinations(range(5),2):
            assert dot(sub(p[a],p[b]),sub(p[a],p[b]))==dot(sub(polys[j][a],polys[j][b]),sub(polys[j][a],polys[j][b]))
    for (_,p),(_,q) in combinations(one,2):
        assert separate(p,q) or separate(q,p)
    assert area(h)>0 and sum(area(p) for _,p in one)==area(h)
    assert all(cross(sub(v,u),sub(w,u))>=0 for u,v in edges(h) for _,p in one for w in p)
    def mate(k,i,t,j):
        a,b=edges(one[k][1])[i]
        found=[n for n,(s,p) in enumerate(one) if s==t and edges(p)[j]==(b,a)]
        assert len(found)==1
        return found[0]
    cycle=[mate(k,2,0,3) for k in range(3)]
    qs=[mate(k,1,1,3) for k in range(3)]
    assert set(qs)=={3,4,5} and {0,cycle[0],cycle[cycle[0]]}=={0,1,2}
    assert [mate(q,3,0,1) for q in qs]==[0,1,2]
    hlen=[]
    for i,(u,v) in enumerate(edges(h)):
        a,b=sub(v,u),sub(h[i-1],u)
        assert cross(a,b)>0 and dot(a,b)<0 and 4*dot(a,b)**2==dot(a,a)*dot(b,b)
        hlen.append(dot(a,a))
    assert set(hlen)=={36,Fraction(101,17)**2} and all(hlen[i]!=hlen[i-1] for i in range(6))
    print("Forced P2-neighbor permutation",cycle,"and unique Qs on P1",qs)


if __name__=="__main__":
    path=Path(__file__).parents[1]/"certificates/voronoi-sliding-macro-seam-2026-12-01.json"
    data=json.loads(path.read_text())
    polygons=list(map(decode,data["polygons"]))
    close_profiles(polygons)
    check_group(polygons,data)
