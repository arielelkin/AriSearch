# Slot 018 hostile review of the matched hexagon flank

**Valid.** With normalized $t=1$ and hexagon side 3 set equal to $g=1+\phi\delta$, an explicit four-pentagon, four-hexagon cell tiles the plane by two independent translations for every $0\leq\delta<1$. At $\delta=0$ it also settles the held equality case of slot 017 because the old and new polygons coincide there. This is a counterexample to aperiodicity of the specified pairs. The unrestricted problem is open.

## What was independently replayed

Slot 017 advanced from a chosen seam to every possible compulsory 162° corner of its hexagon. I replayed both the native assembly and the independent flank recursion. The native run reproduced the 3,808 simultaneous first-round packings and the 2,256 later trials, of which 1,176 overlap and 1,080 have an impossible terminal gap. Its regenerated 18 labeled inventories, poses and lattice-screen results agreed entry for entry with the retained certificate. Its zero area matches apply to 75,632 candidate bases of those inventories. I also ran the independent interval proof, which exhausts the original 48 centered stars at every metric on $t=1,\ 0<\delta<1$, including the split-point ties. The worker's shorter interval was a correct subset. The modified flank changes that conclusion. [Original sample and commands](../searches/row-three-compulsory-q2.md) · [Retained poses](../certificates/row-three-compulsory-q2-poses.json) · [Original interval proof](slot-017-compulsory-q2-family-hostile-2026-12-02.md)

## From the actual patch to a translation cell

Let $z=\exp(\pi i/10)$, $\phi=z^2+z^{-2}$. Start both counterclockwise walks at zero. For $P$ take headings $(0,4,8,12,16)$ in powers of $z$ with lengths $(1,1,g,1-\delta,g)$. For $Q$ take $(0,4,5,7,13,15)$ with lengths $(1,b,g,g,c,b)$. The real $b,c$ are the unique solution of $b(z^4+z^{15})+cz^{13}=-1-g(z^5+z^7)$. The verifier gives the determinant formulas. Every length is affine in $\delta$ and positive for $0\le\delta<1$, by the endpoint checks, with only $1-\delta$ vanishing at 1. Both walks close. Their edge headings turn once with turns strictly between zero and $\pi$. Along a circuit from each side the signed heights above that side rise and then fall back to zero, proving strict supporting inequalities at every nonincident vertex. Vertices have native zero-based indices.

Use the native frame of $Q$. Put $O=Q_2$, $U=z^{19}$ and $X=U+z^3$. The points $U,X$ are offsets from $O$. The pentagon filling the central 108° sector is $p=O+z^{13}\overline{(P-P_2)}$. At the allocated sample, the direct $Q_4$ filler has a flank of length $g$ meeting the far end of the pentagon at $O+X+gz^7$. Their 144° and 108° corners leave 108°. The other 108° vacancy lies at $O+U+cz^3$. Both close. In fact the replay checks radius-$1/4000$ disks in a single packing at all seven points $O,\ O+bz^{14},\ O+gz^5,\ O+U,\ O+X$ and these two endpoints. This overcomes the original terminal 36° vacancy.

The reflected hexagon at $O$ is the image of the native $Q$ under the glide reflection $F$. The direct $Q_4$ at $O+X$ is its image under the half-turn $H$, where
\[
 F(w)=O+z^{19}\bar w,\qquad H(w)=O+X+Q_4-w.
\]
The next direct $Q_5$ at $O+U$ is $F^2 Q$, since $Q_5=-bz^{15}$ and $F(O)=O+U+bz^{15}$. This identifies a period from the placement of successive native corners. Set $J=H\circ F$, $V=F^2(0)$ and $W=J^2(0)$. Both squares are translations. Apply $I,F,H,J$ to **both** $Q$ and $p$. Repeat the resulting eight faces by $\mathbb ZV+\mathbb ZW$.

The primary Sol's simultaneous placement certificate records the same pentagon filling both the original joint at $O+gz^5$ and the repaired joint at $O+X+gz^7$. Its 576 labeled simultaneous successes include that coincidence. I also replayed Sol's independent 48-center check at the new sample. The 16, 28 and 2 rejections in the first three tests leave the reflection-equivalent P0D and P2R labels. In the retained geometry the unit joint forces direct Q5, and the next 72° vacancy forces direct Q4. Those two physical placements identify the isometries used above. [Simultaneous assembly certificate](../certificates/row-three-flank-equality.json) · [Independent flank test](row-three-flank-equality-recursion.py)

## Hostile tests for overlap and holes

The verifier uses the native walks and these four explicit maps. All vertices and period vectors are affine in $\delta$. It checks the signed motif area equals the positive lattice determinant. Both sides are polynomials of degree at most two, and equality is checked at $0,1/2,1$. The endpoints of each period vector are positive multiples of one another, so each vector has a fixed direction and stays nonzero. Their determinant stays positive.

To cover every lattice translate, express each vertex in the $(V,W)$ basis. Each coordinate is the quotient of affine functions of $\delta$ with denominator of fixed positive sign after normalizing the corresponding basis direction. Its extreme values over $[0,1]$ occur at the endpoints. Hence the endpoint boxes in basis coordinates enclose every intermediate face. Two boxes that meet bound both integer shift indices by subtraction of their projected intervals. The verifier checks the resulting ordered face, face, shift triples, including a face against its own nonzero translates. For each triple it finds a supporting edge that separates at both $\delta=0$ and $1$. Its direction is taken at $1/2$ and remains fixed, so the signed projections of the vertices of either translated tile are affine. The same edge separates throughout. At the endpoint 1 a zero edge length is allowed for this bounding calculation only.

There are 48 such ordered comparisons at $\delta=1/1000$ alone and 68 in the enclosure for the whole interval. Every one has a separating support. On the quotient torus their interiors are therefore disjoint and their total area is the torus area. Their union is compact, so a nonempty open complement would have positive area. This gives a covering of the torus and its plane lift with both period vectors. No conjecture about what a tiling forces, or about completeness of a candidate period generator, enters that argument.

I checked reflections, reversed vertex order, overlapping copies from different cells, self-translates, and gaps of positive area or along tile edges. A fixed finite box of neighboring cells alone would leave the translation range unproved. The integer bounds above supply that range. The last disk check uses a supplied finite subpatch of the certified covering. No defect remains in the periodic witness. Plane tilability or aperiodicity of other metrics is outside its scope.

## Exact replay

Run from the repository root with SageMath 10.9. Assertions are enabled. The period and whole-interval verification below is independent of the slot 017 routines. Only the supplementary seven-disk check imports the earlier native support checker. The run is deterministic, uses exact arithmetic, and has no solver or internal timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; s=Path("research/reviews/slot-018-matched-flank-periodic-cell-hostile-2026-12-02.md").read_text(); exec(s.split("\n```python\n",1)[1].split("\n```",1)[0])'
```

```python
from functools import cache
from itertools import product
from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**-2
def det(u,v):
    a = u.conjugate()*v
    return (a-a.conjugate())/(2*z**5)
@cache
def sign(x):
    return AA(x).sign()
def walk(lengths, headings):
    pts = [K(0)]
    for l,h in zip(lengths,headings):
        assert sign(l)>=0
        pts.append(pts[-1]+l*z**h)
    assert pts.pop()==0
    return tuple(pts)
def edges(f):
    return zip(f,f[1:]+f[:1])
def area(f):
    return sum(det(p,q) for p,q in edges(f))/2

@cache
def cell(d):
    g = 1+phi*d
    a,u,v = 1+g*(z**5+z**7),z**4+z**15,z**13
    b,c = -det(a,v)/det(u,v),-det(u,a)/det(u,v)
    assert min(sign(x) for x in (b,c,g))==1
    Q = walk((1,b,g,g,c,b),(0,4,5,7,13,15))
    P = walk((1,1,g,1-d,g),(0,4,8,12,16))
    O,U,X = Q[2],z**19,z**19+z**3
    F = lambda w: O+z**19*w.conjugate()
    H = lambda w: O+X+Q[4]-w
    J = lambda w: H(F(w))
    V,W = F(F(K(0))),J(J(K(0)))
    assert F(F(z))==z+V and J(J(z))==z+W
    assert sign(det(V,W))==1
    p = tuple(O+z**13*(w-P[2]).conjugate() for w in reversed(P))
    tile = (Q,p)
    motif = tuple(tuple(fn(w) for w in (f[::-1] if rev else f))
                  for fn,rev in ((lambda x:x,False),(F,True),(H,False),(J,True))
                  for f in tile)
    assert sum(map(area,motif))==det(V,W)
    return motif,V,W

def box(f,V,W):
    den=det(V,W)
    xs=[AA(det(p,W)/den) for p in f]
    ys=[AA(det(V,p)/den) for p in f]
    return (min(xs),max(xs),min(ys),max(ys))

def verify(lo,hi):
    A,V0,W0=cell(lo)
    B,V1,W1=cell(hi)
    M,_,_=cell((lo+hi)/2)
    assert V1/V0==(V1/V0).conjugate() and sign(V1/V0)>0
    assert W1/W0==(W1/W0).conjugate() and sign(W1/W0)>0
    boxes=[]
    for f,h in zip(A,B):
        x,y=box(f,V0,W0),box(h,V1,W1)
        boxes.append(tuple((min if i%2==0 else max)(x[i],y[i]) for i in range(4)))
    dirs=[tuple(q-p for p,q in edges(f)) for f in M]
    def support(i,j,sh0,sh1):
        for k,r in enumerate(dirs[i]):
            if all(sign(det(r,p+sh0-A[i][k]))<=0 for p in A[j]) and all(
                    sign(det(r,p+sh1-B[i][k]))<=0 for p in B[j]):
                return True
        return False
    count=0
    for i,j in product(range(8),repeat=2):
        a,b,c,d=boxes[i]
        e,f,g,h=boxes[j]
        for m in range((a-f).ceil(),(b-e).floor()+1):
            for n in range((c-h).ceil(),(d-g).floor()+1):
                if i==j and m==0 and n==0:continue
                sh0,sh1=m*V0+n*W0,m*V1+n*W1
                assert support(i,j,sh0,sh1) or support(j,i,-sh0,-sh1),(lo,hi,i,j,m,n)
                count+=1
    return count

print("sample comparisons",verify(QQ(1)/1000,QQ(1)/1000))
print("whole interval comparisons",verify(QQ(0),QQ(1)))

from runpy import run_path
native=run_path("research/reviews/row-three-changed-angle-q2-star-check.py")
d=QQ(1)/1000
fs,V,W=cell(d)
Q=fs[0]
O=Q[2]
g=1+phi*d
b,c=(Q[2]-Q[1])/z**4,(Q[5]-Q[4])/z**13
U=z**19
X=U+z**3
centers=[O,O+b*z**14,O+g*z**5,O+U,O+X,O+X+g*z**7,O+U+c*z**3]
neighbors=tuple(tuple(w+i*V+j*W for w in f) for f in fs for i,j in product((-1,0,1),repeat=2))
for site in centers:
    native["disk"](neighbors,site,QQ(1)/4000)
print("seven disks on the allocated seam verified")
```

## Branch decisions at closure

| Branch | Uncertainty removed and basis | Cheapest discriminator and disposition |
|---|---|---|
| Matched flank, $t=1,\ 0\le\delta<1$ | The two repaired tips close simultaneously and the resulting native placements give the eight-face period above. | The exact area and all-translate test passed. Retire this interval, including the shared equality. |
| Original flank, $t=1,\ 0<\delta<1$ | The replayed slot 017 proof excludes every compulsory hexagon star. P alone cannot complete a vertex. | Retire the entire interval. A new search would need a changed metric or angle hypothesis. |
| Original flank, $t=1,\ \delta<0$ | The new cell settles the boundary $\delta=0$. Reversing the inequality at its repaired tip changes which polygon ends first. | In the full unit-seam patch at $\delta=-1/1000$, the P flank $g<1$ ends inside the original unit Q flank. Its 108° corner leaves 72°. Try the two hands of $Q_4$ and inspect both far endpoints. A simultaneous legal continuation earns a period attack. A forced loss retires this incidence. Held. |
| Free $t$ in the changed angle word | All of the preceding full-line conclusions use $t=1$. At free $t$, the P flanks $g=t+\phi\delta$ and $d=\phi(t+\delta)+1-\phi$ can differ. | A compulsory $Q_2$ test at an exact unequal-flank sample can distinguish loss of all centers from a genuinely different simultaneous packing. Hold until an incidence justifies the metric. |
| Older angle word and two-host bridge | Earlier reviews found a periodic six-seam chamber, impossible prescribed strict orders, and impossible closure for the automatic 165° bridge. The present repair uses a different word. | Hold for a genuinely different contact with compatible far endpoints. Repeating the certified old contacts cannot help. [Old word](slot-014-row-three-shortened-seam-hostile-2026-12-01.md) · [Bridge](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Pending allocation for the next reviewer.** The reverse-original-flank experiment in the third row has a specific 72° vacancy where the sign-reversed contact can accept a new tile. Check both hands at that vacancy against the existing patch.

**Single 15-minute allocation, slot 018.** Primary Sol was assigned the $Q[3]=g$ repair, with a simultaneous interior triggering a competing-period attack and a compulsory failure triggering scoped closure. The opportunity cost was deferring the reverse order, equality and free $t$. The verified eight-face periodic tiling meets the positive stopping test and settles equality as well. This closes the original allocation. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-018)
