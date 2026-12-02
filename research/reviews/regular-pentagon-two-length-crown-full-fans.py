"""Independently fill complete forced fans in the two prescribed pentagon crowns."""
from collections import Counter
from functools import cache
from itertools import combinations
from sage.all import AA, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
cases = [((5,9,4,8,9,5),(0,1,0,0,0,1),1+z**4-z**6),
         ((5,9,4,9,5,8),(0,1,1,0,1,1),(2*z+z**3+z**5-3*z**7)/5)]


@cache
def side(u,v):
    a=u.conjugate()*v
    return int(AA((a-a.conjugate())*(-z**5)).sign())


def polygon(word, sides):
    points=[K.zero()]
    k=0
    for i, length in enumerate(sides):
        points.append(points[-1]+length*z**k)
        k=(k+10-word[(i+1)%len(word)])%20
    assert points.pop()==0 and k==0
    return tuple(points)


@cache
def edges(p):
    return tuple((a,b-a) for a,b in zip(p,p[1:]+p[:1]))


@cache
def compatible(p,q):
    for r,s in ((p,q),(q,p)):
        if any(all(side(d,w-v)<=0 for w in s) for v,d in edges(r)):
            return True
    return False


@cache
def occupied(p,v):
    signs=[side(d,v-a) for a,d in edges(p)]
    if min(signs)<0:return 0
    active=[d for (_,d),s in zip(edges(p),signs) if s==0]
    return sum(1<<j for j in range(20) if all(side(d,z**j*(1+z))>0 for d in active))


def proof(case, number, budget=1200):
    w,codes,L=case
    pent=polygon((6,)*5,(1,)*5)
    hexa=polygon(w,tuple(L if code else 1 for code in codes))
    seed=[pent]+[tuple(pent[(i+1)%5]-x*z**(4*i) for x in hexa) for i in range(number)]
    return exhaust_fans((pent,hexa),seed,budget)


def exhaust_fans(native,seed,budget,center=None):
    assert all(compatible(p,q) for p,q in combinations(seed,2))
    catalog={}
    for p in native:
        for face in (p,tuple(v.conjugate() for v in reversed(p))):
            for i,v in enumerate(face):
                forward=face[(i+1)%len(face)]-v
                h=next(j for j in range(20) if side(z**j,forward)==0 and AA(z**(-j)*forward)>0)
                inward=occupied(face,v)
                ang=inward.bit_count()
                grounded=tuple((u-v)*z**(-h) for u in face)
                catalog.setdefault(ang,{})[frozenset(grounded)]=grounded
    @cache
    def totals(n):
        return n==0 or any(a<=n and totals(n-a) for a in catalog)
    visited=0
    def search(patch):
        nonlocal visited
        visited+=1
        assert visited<=budget
        vacancies=[]
        for v in sorted(set().union(*[set(p) for p in patch]),key=str):
            taken=0
            for p in patch:
                part=occupied(p,v)
                assert taken & part==0
                taken |= part
            for j in range(20):
                if taken>>j&1 or not taken>>((j-1)%20)&1:continue
                n=next(n for n in range(1,21) if taken>>((j+n)%20)&1)
                if n>=10 and totals(n-10):continue
                vacancies.append((n,j,v))
        if not vacancies:raise ValueError('open leaf')
        if any(not totals(n) for n,j,v in vacancies):return
        if center is None:
            n,j,v=min(vacancies,key=lambda t:(t[0],str(t[2]),t[1]))
        else:
            def priority(item):
                size,heading,vertex=item
                delta=vertex-center
                return AA(delta*delta.conjugate()),size,heading
            n,j,v=min(vacancies,key=priority)
        def fans(left,h,acc):
            if left==0:
                yield acc
                return
            for a, variants in catalog.items():
                if a>left or not totals(left-a):continue
                for face in variants.values():
                    new=tuple(v+x*z**h for x in face)
                    if all(compatible(p,new) for p in patch+acc):
                        yield from fans(left-a,(h+a)%20,acc+[new])
        for extra in fans(n,j,[]):
            search(patch+extra)
    search(seed)
    return visited


if __name__=='__main__':
    for i,case in enumerate(cases):
        for n in (5,1):
            print(i,n,proof(case,n),flush=True)
