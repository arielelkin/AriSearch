# Slot 022 hostile review of the compulsory hexagon center

**Verdict.** Valid exclusion of the locked pair. The constructive patch passes the endpoint test that killed slot 021. Its next compulsory fills exclude the entire one-parameter family. A separate corner-count argument classifies the predecessor for every metric with its two angle words.

## The predecessor with an equiangular pentagon

Use units of 18 degrees and native vertex indices starting at zero. Let the pentagon have five angles of size 6 and the hexagon have cyclic angles `8,6,6,7,4,9`. For *all* positive metrics realizing these words, the pair tiles the plane if and only if hexagon sides 2 and 5 have equal length. At equality the hexagon alone admits a doubly periodic tiling.

Give sizes `4,6,7,8,9,10` the respective weights `−1,1,−1,−2,2,0`, including an edge interior of size 10. The full multisets at a native vertex are
`(4,6,10), (4,7,9), (4,8,8), (6,6,8), (6,7,7), (4,4,4,8), (4,4,6,6), (4,4,4,4,4)`.
These are all the partitions of 20 over the listed sizes that contain a genuine corner. Every star has nonpositive weight, each hexagon has weight zero, and each pentagon has weight five. Sum over corner locations in a square of side R. Replacing the contributing corners by whole tiles costs O(R) because all boundary tiles lie in a bounded-width strip and their interiors have a common positive lower area bound. The pentagon count is O(R), uniformly in the square's center. If every fixed-radius disk met a pentagon, a grid separated by more than twice that radius plus a tile diameter would instead require quadratically many distinct pentagons. Hence there are pentagon-free disks of arbitrarily large radius. Translating their centers to the origin and taking a diagonal subsequence gives a hexagon-only plane tiling. On each bounded disk, uniformly bounded tile counts and compact orientation and bounded translation parameters give the subsequence. Coverage and interior disjointness pass to the limit. Sparse pentagons in the original tiling are allowed.

In a monohedral tiling by this strictly convex hexagon every native vertex meets at least three tiles, including at a partial-side contact. The monohedral hexagon classification therefore applies. Of the triples of *different native indices*, only `(0,1,2)` and `(3,4,5)` sum to 20. Both are consecutive, which excludes H2 under every cyclic or reflected labeling. H3 requires 120-degree angles. H1 consequently forces side 2 to equal side 5. Conversely those sides have opposite directions, and equality gives the two-orbit periodic strip construction for H1. This last assertion is about an admitted periodic tiling and suffices even if other tilings exist. [Zhu, Wang & Yan, Main Theorem and H1–H3 definitions](https://arxiv.org/html/2508.01404v2) · [Periodic strip construction](../searches/hexagon-five-four-nonresonant-support-2026-10-19.md)

The [slot 021 directed-flank verifier](row-three-changed-tip-q5-flanks.py) and [geometric assembly](../searches/row-three-changed-tip-patch.py) both replayed. Each of the eight hexagon stars leaves 36 degrees at the short-flank tip. All eight designated six-face mixed patches cover four disks and strand a 90-degree opening. The length-independent corner count also disposes of previously untested equiangular pentagon metrics outside those flank inequalities.

## Mixed pentagon and the actual patch

Let `z=exp(pi*i/10)`. The new pentagon has headings `0,4,8,12,15` and lengths `1/2,e,1/2,u,v`. The hexagon has headings `0,4,8,11,17,18` and lengths `x,y,1,1,1/2,1+e`. Closure determines the four unknown lengths uniquely. The new pentagon angles are `5,6,6,6,7`. One pentagon and one hexagon balance exactly the native sectors in `(4,6,10), (5,6,9), (6,6,8), (6,7,7)`.

At e=1/1000 put Q5D@0, Q4D@9 and Q3R@13 at zero, using the [native pose convention](../searches/mixed-angle-q5-center.py). The three first outer endpoints are 1, z^9/2 and z^13. Their gaps start on rays 14, 3 and 10 and have widths 6, 7 and 7. A direct P2 at 1 and either hand of P4 or Q3 at both other endpoints yield 16 packings. They cover radius-1/4000 disks at all four sites, and every exposed gap is an angular sum. I reconstructed the faces in the native coordinate checker and replayed the worker's geometry. The worker's completed geometric recursion retained two depth-three packings and exhausted the remaining branches at depth four. I replayed the independent certificate checks for the disk witnesses, the 34 terminal gaps and the 362 candidate vector pairs from the 16 tied-fill patches and the two depth-three packings. Every vector pair failed its area filter. [Geometric certificate](../certificates/mixed-angle-q5-center.json) The independent nonexistence proof below provides the stopping test.

The failure can be seen at z^13. Of the four possible seven-unit fills, P4D and P4R create a five-unit gap on opposite flanks. Both hands of the mandatory P0 there fail a further flank test. For P4D, in particular, P0D ends on its length-v side at its seven-unit P4 corner inside the opposing length-1/2 side, leaving three units. P0R instead ends at its P4 corner inside the residual length 1−v and leaves the same three units. The two Q3 hands create a four-unit gap that no Q4 can continue at both endpoints. These statements concern the fixed sample. Other host stars are addressed by the interval proof.

## Exact range and hostile test

Write X=x(0), so x(e)=X−e. Strict lengths give exactly 0<e<X; the replay intersects the real affine positivity inequalities and tests both extremes symbolically through their linear bounds. Positive lengths on these cyclic headings make strictly convex walks: against any directed side, successive signed height increments first increase the height and then decrease it back to zero, with all nonincident vertex heights positive.

Normalize a host Q5 directly at ray 0 by a plane isometry. Its eleven complementary units split only into 4+7 or 5+6 in either order. The 56 ordered native, handed stars include both species and permit unrestricted contacts. For a shared ray, stop at the closer endpoint. A shorter tile with terminal angle a leaves a gap 10−a against the continuing edge. At equality the gap is 20−a−b. Keep the two boundary flanks of that gap, shortening the continuing edge by the distance traversed. For each new gap, try all ordered corner fillings in both hands and apply the same necessary test on every new shared ray. The checker accepts any possible straight-sector word immediately. It also permits different extensions at different endpoints, even if they would overlap. A failed state is therefore an obstruction in every tiling. At radius zero in the recursion we merely ask whether the angle decomposes.

At the locked sample, 46 stars fail at the first endpoints, nine after one further fill and the last after two. On the full positive line the greatest required depth is three. Each comparison is of a real affine polynomial in e. On any interval where all queried signs agree, the entire deterministic execution follows the same branches, including short-circuit choices. Intersect the strict half-lines for a run, visit uncovered components and run every interior tie separately. The verifier checks exact coverage by seven open cells and six individual interior points. Both physical endpoints are degenerate. The number of cells depends on the order of tests.

Finally, in a pentagon-only tiling every 6 would meet two 7s. Each such star has exactly one 6. Each pentagon supplies three 6s and just one 7, so the necessary inequality six times the pentagon count ≤ the pentagon count plus O(R) contradicts area growth in side-R squares. This proof includes all edge-interior sectors and applies to the whole deformation.

The verifier below runs with SageMath 10.9 and assertions enabled. It constructs its own metric and uses no polygon-placement code. The exact-check commands from the repository root are

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; p=Path("research/reviews/slot-022-mixed-pentagon-q5-family-hostile-2026-12-02.md"); exec(p.read_text().split("\n```python\n",1)[1].split("\n```",1)[0])'
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/mixed-angle-q5-flanks.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/mixed-angle-q5-center.py
~~~

```python
from functools import cache
from itertools import product
from collections import Counter
from sage.all import AA,QQ,CyclotomicField,PolynomialRing
K=CyclotomicField(20); z=K.gen(); R=PolynomialRing(K,"e"); e=R.gen(); half=QQ(1)/2
P=(5,6,6,6,7); Q=(8,6,6,7,4,9); A=(P,Q)
H=((0,4,8,12,15),(0,4,8,11,17,18))
def conj(f):
    return R([x.conjugate() for x in R(f).list()])
def cross(f,g):
    return (conj(f)*g-f*conj(g))*K(1/(2*z**5))
def solve(a,b,w):
    den=cross(a,b)[0]
    return (cross(w,b)*K(1/den),cross(a,w)*K(1/den))
u,v=solve(z**12,z**15,-half-e*z**4-half*z**8)
x,y=solve(1,z**4,-z**8-z**11-half*z**17-(1+e)*z**18)
L=tuple(tuple(map(R,w)) for w in ((half,e,half,u,v),(x,y,1,1,half,1+e)))
for h,l in zip(H,L): assert sum(n*z**j for n,j in zip(l,h))==0
sample=QQ(1)/1000
cuts=set(); ties=set()
@cache
def sign(f):
    s=AA(f(sample)).sign()
    if not s and f: ties.add(f)
    if s: cuts.add(s*f)
    return s
for w in L:
    for l in w: assert sign(l)>0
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
def cutrange():
    roots=[(-f[0]/f[1], AA(f[1]).sign()) for f in cuts if f.degree()==1]
    lo=max((t for t,d in roots if d>0),key=AA)
    hi=min((t for t,d in roots if d<0),key=AA)
    return lo,hi
def census():
    host=(1,5,1)
    histogram=Counter()
    for word in words(11):
        assert 10 not in word
        for others in product(*(corners[b] for b in word)):
            star=(host,*others)
            ends=[joint(leg(a,True),leg(b)) for a,b in zip(star,star[1:]+star[:1])]
            loss=next((d for d in range(4) if not all(extend(j,d) for j in ends)),None)
            histogram[loss]+=1
    assert sum(histogram.values())==56 and None not in histogram
    return dict(histogram)
domain=cutrange()
assert domain==(0,L[1][0][0]) and L[1][0][1]==-1
assert census()=={0:46,1:9,2:1}
def run(value):
    global sample
    sample=value; cuts.clear(); ties.clear(); sign.cache_clear(); extend.cache_clear()
    for w in L:
        for l in w: assert sign(l)>0
    return census()
intervals=[domain]; points=set(); cells=[]
while intervals:
    a,b=intervals.pop()
    val=(a+b)/2
    hist=run(val)
    if ties:
        points.add(val); intervals.extend(((a,val),(val,b)));continue
    lo,hi=cutrange()
    lo=max((lo,a),key=AA); hi=min((hi,b),key=AA)
    if lo!=a: points.add(lo);intervals.append((a,lo))
    if hi!=b: points.add(hi);intervals.append((hi,b))
    cells.append((lo,hi,hist))

for a,b,h in sorted(cells,key=lambda t:AA(t[0])):
    print("open",round(float(AA(a)),7),round(float(AA(b)),7),dict(h))
for t in sorted(points,key=AA):
    h=run(t)
    print("tie",round(float(AA(t)),7),dict(h))

assert len(cells)==7 and len(points)==6
assert all(a<b for a,b in [(AA(s),AA(t)) for s,t,_ in cells])
partition=sorted({*domain,*points},key=AA)
assert {(s,t) for s,t,_ in cells}==set(zip(partition,partition[1:]))
print("exact cuts:",partition)
print("7 open cells, 6 interior ties, 56/56 eliminated in each")
```

## Decision record

| Branch | What was settled | Discriminator and disposition |
|---|---|---|
| Equiangular pentagon and changed-tip hexagon | The corner weights force a hexagon-only tiling in a translated limit. The monohedral classification reduces existence to side 2 equaling side 5. | Read the two lengths. Inequality precludes tiling and equality admits a period. Retire this angle-word pair at every metric. |
| Mixed-angle pentagon, fixed half-unit sides and variable overhang | The slot 022 patch survives its predecessor's first obstruction, but all 56 compulsory stars ultimately fail for every positive e. | Retire the entire line after the interval and tie replay. Further period searches on it cannot change the decision. |
| Free pentagon flank with the same angles | The length-v tip at the P4D/P0D continuation gives an explicit three-unit loss when it ends inside the opposite flank. | Hold for an exact metric making those endpoints coincide and a common packing that buries the repaired contact. A positive first patch alone would still require the other compulsory endpoints. |
| Older changed-word and two-host branches | Previous reviews classified the old symmetric and fixed exceptional lines, exhibited the matched-flank period on its proved interval, and excluded the prescribed automatic two-host bridge by positive-cone separation. | Keep their certified domains retired. Only a positive metric for a different contact and a simultaneous fill of its far endpoints would justify reopening. [Fixed hexagon](slot-020-fixed-exceptional-hexagon-hostile-2026-12-02.md) · [Bridge](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Pending allocation for a later reviewer.** At e=1/4 keep the hexagon and P sides 1 and 2, free P side 0 to a length a and impose v=a. Solve the two pentagon closure equations for a,u. At z^13 use P4D, then P0D at the resulting five-unit gap. The former v-against-1/2 contact becomes an equal a-against-a contact with endpoint angles 7 and 6, leaving seven units. Test positivity, both hands of that fill, its opposite flank and the other original joints simultaneously. This is a proposed experiment outside the excluded line, with no placement or extension claimed.

**Single 15-minute allocation, slot 022.** Primary Sol was assigned the mixed-angle pentagon at the redesigned compulsory hexagon center, with an independent all-star falsification. A viable interior triggered further compulsory fills and a competing-period screen. Exhaustion of the stars triggered closure. The opportunity cost was deferring the different two-host contact and free metrics of the older words. [Direction written before the worker started](convex-pair-overnight-allocations-2026-12-01.md#review-022)
