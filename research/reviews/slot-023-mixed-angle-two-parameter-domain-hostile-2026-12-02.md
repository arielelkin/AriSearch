# The matched pentagon flank and the full two-parameter domain

**Verdict.** Valid exclusion. The repaired seam and both original joints close in one packing at the selected metric. An obstruction on another flank kills that packing. Every compulsory hexagon star fails throughout the positive two-parameter domain below, allowing reflections and unrestricted partial-edge contacts.

## What the assembly buys

Use the native vertex and ray conventions of the [sample search](../searches/mixed-angle-matched-pentagon-flank.py). Let `z=exp(pi*i/10)`. Specify each polygon by a counterclockwise walk, starting at zero, with edge vectors equal to the given lengths times `z` to the corresponding headings.

| Shape | Headings | Lengths | Angles in units of 18 degrees |
|---|---|---|---|
| P | 0,4,8,12,15 | a,e,1/2,u,v | 5,6,6,6,7 |
| Q | 0,4,8,11,17,18 | x,y,1,1,1/2,1+e | 8,6,6,7,4,9 |

Closure determines `u,v,x,y` uniquely from the real parameters `a,e`. The branch selected for slot 023 takes `e=1/4` and `v=a`. Its lengths satisfy `0<u<a<1/2`. Positive closed lengths on these strictly increasing headings give strict vertex support: the signed heights above each edge increase and then decrease to zero, with positive heights at every nonincident vertex.

Place Q5D@0, Q4D@9 and Q3R@13 at zero. Write A=1, B=z^9/2, C=z^13. At C place P4D@10. Its five-unit opening at D=C−a takes P0D@10. At E=D+a z^15 the two length-a flanks end together and leave a seven-unit gap starting on ray 12. The other P0 endpoint at D−a leaves four units. At B and E independently place a P4 or Q3 of either hand. Of the ten native handed six-unit fillers at A, P1R and P2D both let all exposed sectors pass. Thus the repair extends to 32 simultaneous eight-tile packings with a closed radius-1/4000 disk at each of 0,A,B,C,D,E. I checked the separating supports, disk supports and sector unions independently on all 160 choices. The other 128 cover the same six disks but have an impossible exposed gap. The [certificate](../certificates/mixed-angle-matched-pentagon-flank.json) records the poses and endpoint checks.

The other flank explains why the repair stops. With P2D@14 at A, the opposite end W=A+z^14/2 has a five-unit gap starting on ray 13. Only P0 fits. In either hand its side of length a runs past the neighboring side of length u. At W+u z^18 the terminal P4 has angle 7 against a straight edge, leaving 3 units. The minimum corner size is 4. In a representative packing both hands fit at W and this same 54-degree gap is exposed in both resulting placements. This gives a direct failure away from the newly repaired E. The representative alone would leave other center stars open.

At the selected metric the independent directed-length replay eliminates the 56 normalized Q5 stars, with 44 first losses at depth zero, ten at depth one and two at depth two. I checked the geometry certificate's 46 retained terminal gaps in exact tangent sectors. For the 32 all-angle-eligible eight-face choices I also replayed the same-type repeated-motion area test. All 1,424 vector pairs failed covolume against the positive inventories bounded by the faces of their respective patch. This count covers only those patches and that motion rule. [Directed-flank replay](mixed-angle-matched-pentagon-flank-check.py) · [Period rule](mixed-angle-q5-flanks.py)

The predecessor replays recovered all 16 six-face tied-joint packings and the 362 failed area tests on its 18 specified inventories. Its one-parameter proof also replayed on all seven open intervals and all six interior ties. [Predecessor review](slot-022-mixed-pentagon-q5-family-hostile-2026-12-02.md)

## Exclusion over all admissible a and e

Keep every entry of the displayed table except that `a,e` now vary independently. In particular `v=a` is no longer required. No positive metric in this entire family tiles the plane.

The real coordinates (e,a) enter all lengths affinely. Write X=x(0), so x=X−e. The admissible set is the open quadrilateral bounded by e=0, e=X, u=0 and v=0. The coefficient of a in u is positive and its coefficient in v is negative. At each of e=0,X the two bounds define a nonempty interval. The remaining lengths a and y are strictly positive at all four corners. The verifier checks these claims exactly. Hence the four outer edges are degenerate and every interior point represents positive lengths.

Normalize any Q at its native angle 9 with direct hand. Its eleven-unit complement must be 4+7, 7+4, 5+6 or 6+5. These words and all native handed corners yield 56 stars. For two incident tile flanks, walk from the joint to the first endpoint. If one side continues and the other ends with angle k, the remaining gap has width 10−k. If both end with angles k and j, its width is 20−k−j. At a shorter endpoint carry the residual length of the continuing flank to the next test. At a tied endpoint use both new native flanks. At depth zero require only that the gap be an angular sum. At positive depth, accept any word containing a straight sector without resolving its slide. For a corner-only word enumerate all ordered handed native placements. To pass, each of its new flank pairs must pass separately. This permits even inconsistent choices at different joints. Failure is a necessary local obstruction. Local finiteness follows from the uniform diameter bound and positive minimum tile area.

All sign tests along such a recursion are comparisons of affine real functions of (e,a). Evaluate the complete census at the vertex average of a convex cell. If every queried affine form has constant sign on its relative interior, the same branches and failures occur throughout. A form changes sign there exactly when it takes both strict signs at vertices. In that case clip into two relatively open halves and their relatively open common section. Process all three, even when the section is a single point. Applied first to the open admissible quadrilateral, this partitions its entire interior, including all induced ties. A test identically zero on a cell follows the tied-endpoint rule there. The code stores the coefficient vector (constant,e,a) in the three slots of a univariate polynomial. Substitution uses those slots independently. Only scalar multiplications occur in the affine geometry.

The replay terminates after 123 cuts, with 72 open planar regions, 123 relatively open line segments and 52 points. All 56 stars fail everywhere by depth three. Reversing the choice of cutting forms gives a different subdivision with 71 regions, 124 segments and 54 points, with the same maximum depth and exclusion. The proof covers arbitrary real metrics in the stated domain because each accepted leaf has a constant sign trace.

In a P-only tiling each angle 6 requires two angle-7 neighbors. No straight-sector alternative exists and each resulting star uses exactly one 6. Each P supplies three corners of size 6 and just one of size 7. Counting in a square forces six required 7s per tile against one supplied, up to O(perimeter) boundary error. The number of tiles grows quadratically with side length. This rules out P-only tilings for every metric. Q-only tilings are already among those subjected to the Q5 test.

## Exact replay

Run from the repository root with SageMath 10.9 and assertions enabled.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; p=Path("research/reviews/slot-023-mixed-angle-two-parameter-domain-hostile-2026-12-02.md"); exec(p.read_text().split("\n```python\n",1)[1].split("\n```",1)[0])'
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/mixed-angle-matched-pentagon-flank-check.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/mixed-angle-matched-pentagon-flank.py
~~~

```python
from functools import cache
from itertools import product
from collections import Counter
from sage.all import AA, QQ, CyclotomicField, PolynomialRing
K=CyclotomicField(20); z=K.gen(); R=PolynomialRing(K,"t"); t=R.gen()
e=t; a=t**2; half=QQ(1)/2
P=(5,6,6,6,7); Q=(8,6,6,7,4,9); A=(P,Q)
H=((0,4,8,12,15),(0,4,8,11,17,18))
def conj(f):
    return R([x.conjugate() for x in R(f).list()])
def cross(f,g):
    return (conj(f)*g-f*conj(g))*K(1/(2*z**5))
def solve(a,b,w):
    den=cross(a,b)[0]
    return (cross(w,b)*K(1/den),cross(a,w)*K(1/den))
u,v=solve(z**12,z**15,-a-e*z**4-half*z**8)
x,y=solve(1,z**4,-z**8-z**11-half*z**17-(1+e)*z**18)
L=tuple(tuple(map(R,w)) for w in ((a,e,half,u,v),(x,y,1,1,half,1+e)))
for h,l,w in zip(H,L,A):
    assert tuple(10-(j-h[i-1])%20 for i,j in enumerate(h))==w
    assert sum(n*z**j for n,j in zip(l,h))==0
    assert all(f.degree()<=2 and all(c==c.conjugate() for c in f) for f in l)
@cache
def sg(x): return AA(x).sign()
@cache
def ev(f,p): return f[0]+p[0]*f[1]+p[1]*f[2]
def sign(f):
    cuts.add(f)
    return sg(ev(f,mid))
def domain():
    assert x[1]==-1 and x[2]==0 and sg(x[0])>0
    assert sg(u[2])==1 and sg(v[2])==-1
    def vertex(j,b):
        return (b,-(j[0]+b*j[1])/j[2])
    poly=[vertex(u,K(0)),vertex(u,x[0]),vertex(v,x[0]),vertex(v,K(0))]
    for p in poly:
        assert sg(ev(a,p))==1 and sg(ev(y,p))==1
        assert all(sg(ev(f,p))>=0 for l in L for f in l)
    assert all(sg(ev(v,p))>0 for p in poly[:2])
    assert all(sg(ev(u,p))>0 for p in poly[2:])
    return poly
corners={a: [(k,i,d) for k,w in enumerate(A) for i in range(len(w)) if w[i]==a for d in (1,-1)] for a in range(4,10)}
@cache
def words(a):
    if a==0: return ((),)
    return tuple((b,)+tail for b in (*corners,10) if b<=a for tail in words(a-b))
def leg(c,reverse=False):
    k,i,d=c
    if reverse:d=-d
    j=(i+d)%len(A[k])
    return L[k][i if d==1 else j],(k,j,d)
def angle(c): return A[c[0]][c[1]]
def joint(l,r):
    a,p=l; b,q=r; t=sign(a-b)
    if t<0:return 10-angle(p),leg(p),(b-a,q)
    if t>0:return 10-angle(q),(a-b,p),leg(q)
    return 20-angle(p)-angle(q),leg(p),leg(q)
@cache
def extend(state,depth):
    n,left,right=state
    if n==0 or depth==0:return bool(words(n))
    if any(10 in w for w in words(n)):return True
    for w in words(n):
        for chain in product(*(corners[b] for b in w)):
            rays=zip((left,*(leg(c,True) for c in chain)),(*(leg(c) for c in chain),right))
            if all(extend(joint(l,r),depth-1) for l,r in rays):return True
    return False
def census():
    host=(1,5,1)
    hist=Counter()
    for word in words(11):
        for others in product(*(corners[b] for b in word)):
            star=(host,*others)
            ends=[joint(leg(p,True),leg(q)) for p,q in zip(star,star[1:]+star[:1])]
            d=next((d for d in range(5) if not all(extend(j,d) for j in ends)),None)
            hist[d]+=1
            assert d is not None, (mid,others)
    assert sum(hist.values())==56
    return max(hist)

def split(poly,vs):
    left=[]; right=[]; ties=[]
    for i,(p,w) in enumerate(zip(poly,vs)):
        s=sg(w)
        if s<=0: left.append(p)
        if s>=0: right.append(p)
        if s==0: ties.append(p)
        if len(poly)==2 and i==1: break
        j=(i+1)%len(poly); q=poly[j]
        if s*sg(vs[j])<0:
            b=w/(w-vs[j]); r=tuple(h+b*(k-h) for h,k in zip(p,q))
            left.append(r); right.append(r); ties.append(r)
    assert len(ties)==(1 if len(poly)==2 else 2)
    return (left,right,ties)
def scan():
    global mid,cuts
    stack=[domain()]; counts=Counter(); visited=0; deepest=0
    while stack:
        poly=stack.pop()
        mid=tuple(sum(row)/len(row) for row in zip(*poly))
        cuts=set(); extend.cache_clear()
        depth=census()
        signs=sorted(cuts,key=lambda f:(f.degree(),str(f)))
        for f in signs:
            vals=[ev(f,p) for p in poly]; s=[sg(v) for v in vals]
            if -1 in s and 1 in s:
                stack.extend(split(poly,vals)); break
        else:
            counts[min(2,len(poly)-1)]+=1
            deepest=max(deepest,depth)
        visited+=1
    assert counts=={2:72,1:123,0:52} and visited==370 and deepest==3
    print("cells by dimension",dict(counts),"maximum exclusion depth",deepest)
scan()
```

## Disposition for the next reviewer

| Branch | Uncertainty removed | Cheapest decision test and disposition |
|---|---|---|
| Fixed shared half-unit side, including the free pentagon flank | Allowing a and e to vary independently might have rescued another compulsory star. All 56 fail on the full open quadrilateral and its interior ties. | Check membership in the displayed family. Retire the entire domain, including the two previously examined lines. |
| A variable shared side | The equality v=a repairs E. The opposite flank at W fails for u<a, in either hand. The two conditions concern different sides. | Pending allocation only. Set P side 2 and Q side 4 to b=1/4. Impose u=v=a. Solve (1+z^12+z^15)a+z^4 e=−b z^8, then close Q with lengths (x,y,1,1,b,1+e). Check positivity and assemble the same center, with B=b z^9 and W=1+b z^14. Try P0D in the W gap and both endpoint continuations together with the E repair. A common buried interior earns growth and a competing-period attack. An impossible gap or loss of the seed incidences kills this proposed assembly. |
| Equiangular predecessor and older two-host contacts | The equiangular predecessor has a periodic hexagon-only escape at opposite-side equality and is otherwise untileable. The old automatic bridge has no positive metric in its audited template. | Retire the classified domains. Hold other host incidences until there is an exact positive closure with both far joints available. [Equiangular argument](slot-022-mixed-pentagon-q5-family-hostile-2026-12-02.md) · [Two-host exclusion](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Sole 15-minute allocation, slot 023.** Primary Sol was assigned the matched-flank assembly at e=1/4, deferring the different two-host contact and older free metrics. Closing the repaired seam together with the original joints triggered forced growth and a competing-period check. Exhaustion of all compulsory stars triggered closure. The independent family proof retires this whole metric domain. The unrestricted problem remains unresolved. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-023)
