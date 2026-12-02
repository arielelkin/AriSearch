"""Verify area and all overlapping-bounding-box translations of the stored fixture."""
from itertools import product
from sage.all import AA, ceil, floor, matrix, vector


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def edges(p):
    return zip(p,p[1:]+p[:1])


def separate(p,q):
    for left,right in ((p,q),(q,p)):
        for u,v in edges(left):
            if all(det(v-u,z-u) <= 0 for z in right):
                return True
    return False


r, s = AA(3).sqrt(), AA(2).sqrt()
V = lambda x,y: vector(AA,(x,y))
p=(V(0,0),V(r/2,0),V((r+s)/2,s/2),V(s/2,(s+1)/2),V(0,AA(1)/2))
c=p[2]+p[3]
u,v=V(r/2+s,s),V(s,s+AA(1)/2)
basis=matrix([u,v]).transpose()
inverse=basis.inverse()
polys=[tuple(inverse*z for z in q) for q in (p,tuple(c-z for z in p))]
assert sum(det(a,b) for q in polys for a,b in edges(q)) == 2
tested=0
for i,P in enumerate(polys):
    for j,Q in enumerate(polys):
        shifts=[]
        for k in (0,1):
            lo=ceil(min(z[k] for z in P)-max(z[k] for z in Q))
            hi=floor(max(z[k] for z in P)-min(z[k] for z in Q))
            shifts.append(range(lo,hi+1))
        for a,b in product(*shifts):
            if i==j and a==b==0:
                continue
            assert separate(P,tuple(z+V(a,b) for z in Q))
            tested+=1
print(f"Verified the two P poses, {tested} ordered box-overlap tests and unit quotient area.")
