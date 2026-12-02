"""Independent exact edge cancellation and multiplicity-one audit for four faces."""
from itertools import product
from sage.all import AA, CyclotomicField, QQ, ceil, floor

K = CyclotomicField(20)
z = K.gen()
unit = K(1)
b = (4*z-3*z**3+2*z**5-z**7)/5
c = 1+z**4-z**6
u = 2+z**4-z**6
v = (6-7*z**2-2*z**4-9*z**6)/5


def wedge(x,y):
    # Twice i times the ordinary oriented determinant.
    return x.conjugate()*y-y.conjugate()*x


def native(lengths, angles):
    vertices=[K(0)]
    heading=0
    for i, length in enumerate(lengths):
        if i:
            heading=(heading+10-angles[i])%20
        assert length==length.conjugate() and AA(length)>0
        vertices.append(vertices[-1]+length*z**heading)
    assert vertices[-1]==vertices[0] and (heading+10-angles[0])%20==0
    return vertices[:-1]


def edges(p):
    return zip(p,p[1:]+p[:1])


def intervals(poly):
    coords=[(AA(wedge(x,v)/wedge(u,v)),AA(wedge(u,x)/wedge(u,v))) for x in poly]
    return [tuple(f(s) for f in (min,max)) for s in zip(*coords)]


def seam_coverage():
    P=native([unit]*5,[6]*5)
    Q=native([unit,b,c,unit,unit,b],[7,7,7,4,8,7])
    poses=[(Q,10,unit),(P,18,(6-2*z**2-2*z**4-4*z**6)/5),
           (P,16,(6-7*z**2-2*z**4-4*z**6)/5),
           (Q,0,(2-9*z**2-4*z**4-8*z**6)/5)]
    tiles=[[h+z**j*x for x in p] for p,j,h in poses]
    det=wedge(u,v)
    assert det
    area_ratio=sum(wedge(x,y) for p in tiles for x,y in edges(p))/(2*det)
    assert abs(area_ratio)==1
    bounds=list(map(intervals,tiles))
    ledger=[]
    for i,p in enumerate(tiles):
        for slot,(a,bp) in enumerate(edges(p)):
            d=bp-a
            contributions=[]
            for j,q in enumerate(tiles):
                shifts=[range(ceil(lo-high), floor(hi-low)+1)
                        for (lo,hi),(low,high) in zip(bounds[i],bounds[j])]
                for m,n in product(*shifts):
                    if i==j and m==0 and n==0:
                        continue
                    t=m*u+n*v
                    for mate,(x,y) in enumerate(edges(q)):
                        ratio=(y-x)/d
                        start=(x+t-a)/d
                        if ratio!=ratio.conjugate() or start!=start.conjugate() or AA(ratio)>=0:
                            continue
                        lo=max(K(0),start+ratio,key=AA)
                        hi=min(K(1),start,key=AA)
                        if AA(lo)<AA(hi):
                            contributions.append((lo,hi,j,mate,m,n))
            contributions.sort(key=lambda t:AA(t[0]))
            end=K(0)
            for lo,hi,*_ in contributions:
                assert lo==end, (i,slot,lo,end)
                end=hi
            assert end==1,(i,slot,end)
            ledger.append((i,slot,contributions))
    print("All",len(ledger),"native sides matched;",
          sum(len(s) for _,_,s in ledger),"directed subsegments;",
          sum(len(s)>1 for _,_,s in ledger),"subdivided sides; quotient area ratio",area_ratio)
    return ledger


if __name__=="__main__":
    seam_coverage()
