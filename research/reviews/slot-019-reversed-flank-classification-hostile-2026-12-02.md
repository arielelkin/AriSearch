# Slot 019 hostile review of the reversed original flank

**Verdict.** For the original changed-angle word with $t=1$ and strictly positive native edge lengths, exactly two metrics tile the plane. At $\delta=0$ and at the unique negative $\delta_*$ where $c=1$, the shapes admit a doubly periodic tiling. At every other admissible $\delta$ they admit no plane tiling. This retires the whole normalized one-parameter family. The unrestricted problem remains open.

## Geometry and the predecessor's result

Use $z=e^{\pi i/10}$, $\phi=z^2+z^{-2}$ and angles in units of $18^\circ$. The pentagon has headings $(0,4,8,12,16)$ and side lengths $(1,1,g,1-\delta,g)$ with $g=1+\phi\delta$. The original hexagon has headings $(0,4,5,7,13,15)$ and side lengths $(1,b,g,1,c,b)$. Number edges and vertices from zero, beginning both walks at zero. The real lengths $b,c$ are the unique solution of
\[
 b(z^4+z^{15})+cz^{13}=-(1+gz^5+z^7).
\]
They are affine in $\delta$ and positive at both endpoints of $[-1/\phi,1]$, as checked below. Thus the admissible open interval is exactly $(-1/\phi,1)$. The headings turn once with all turns in $(0,\pi)$. Along the other edges the signed height over any fixed edge first increases and then decreases to zero, proving strict convexity. At $\delta_*=(1-c(0))/(c(1)-c(0))$, about $-0.600848$, the fourth and fifth hexagon edges both have length one.

The preceding worker settled a different family, in which hexagon edge 3 has length $g$. I replayed its native cell certificate, the independent parameter-interval check and the labeled flank recursion. The same pentagon fills two endpoint gaps. The seven covered disks persist in the sample torus lift. Exact area and 48 sample translate comparisons certify the period there, and 68 common comparisons certify it throughout $0\le\delta<1$. At zero the two families agree. Slot 017 had already excluded the positive interval for the original family. [Sample proof and verifier](../counterexamples/row-three-flank-equality-cell.md) · [Matched-flank interval review](slot-018-matched-flank-periodic-cell-hostile-2026-12-02.md) · [Original positive interval proof](slot-017-compulsory-q2-family-hostile-2026-12-02.md)

## What happens at the reversed joint

At $\delta=-1/1000$, take the allocated $Q_2D,Q_0R,P_2R$ center and add $Q_5D$ at $U=z^{19}$ and $Q_4D$ at $X=U+z^3$. All five faces pack. Closed disks of radius $1/4000$ are covered at $0,U,X$. At $Y=X+gz^7$ the pentagon ends inside the unit hexagon edge. This exposes exactly the 72° vacancy starting at ray 7. Both native hands of $Q_4$ fit its angle. **Both strictly contain vertex 4 of the central hexagon in their interiors.** That strict inclusion certifies positive-area overlap, even before trying any of the fills at $B=bz^{14}$, $G=gz^5$ and $Z=U+cz^3$. The five-face failure alone would leave other stars open.

I also replayed the primary Sol's native calculation and compared its complete in-memory result with the retained certificate. Before filling $Y$, 245 distinct packings close $B,G,Z$ simultaneously and 63 pass the angular frontier test. Every such packing inherits the same two collisions at $Y$. Sol's separate recursion reproduced the 40 immediate losses, six losses at depth one and two losses at depth three. Its corrected exact sign interval around the sample agrees with the interval subdivision below. [Native assembly](../searches/row-three-reversed-flank.py) · [Retained poses and strict overlap certificates](../certificates/row-three-reversed-flank.json) · [Worker's sample recursion](row-three-reversed-flank-recursion.py)

Every hexagon has a 162° corner. Its missing 198° can only be $90^\circ+108^\circ$ in either order. The 108° corner has six native labels, its two neighbors can each be reflected, and the host can be normalized by a plane isometry. This gives 48 centered stars. The flank test follows each shared ray to its first endpoint, advances each terminating side, and carries the exact residual length of any continuing side. At a tie both far corner angles enter. It tries every ordered native corner composition for the remaining gap and accepts any composition with a straight sector conservatively. All tilings are locally finite by the bounded tile diameter and positive minimum tile area, so failure of this necessary test rules out a plane extension. A pentagon-only tiling is impossible because $6m+10n=20$ has no nonnegative integer solution with $m\ge1$ at a pentagon vertex. At the sample, 8, 2, 2 and 0 of the 48 stars survive tests at depths 0, 1, 2 and 3.

For the parameter proof, split an open interval at every interior root of an affine comparison queried in its midpoint run. Repeat on each subinterval and check every subdivision point separately. A leaf without an interior root follows the exact same comparison branches throughout, including identically tied lengths. All 15 open leaves exhaust the stars by depth three. Of the 14 interior cut points, twelve exhaust them by depth three and one by depth five. The only other point is $\delta_*$. Its two surviving labels at depth five are consistent with the cell below. This is a finite decision certificate for a continuum, with every exceptional comparison point checked directly.

## Assembly at the exceptional metric

In the native frame of $Q$, let $p=Q_2+z^{13}\overline{(P-P_2)}$ be the pentagon from the surviving center. Put another pentagon with its direct corner 3 at $Q_3$ on ray 1. Its corner 2 then lies at
\[
 T=Q_3+z^9(P_2-P_3).
\]
The 72° vacancy there admits a direct corner 4 of a hexagon on ray 3. It puts a half-turned hexagon against the outer pentagon. Define the following maps on points
\[
 F(w)=Q_2+z^{19}\bar w,\qquad H(w)=T+Q_4-w,\qquad J=H\circ F.
\]
Use the images of both $Q$ and $p$ under $I,F,H,J$. Take lattice generators $V=F^2(0)$ and $W=J^2(0)$, reversing the sign of $W$ if needed. The replay verifies that the squares are translations and the lattice has positive covolume equal to the total area of these eight faces.

For each ordered pair of faces, closed coordinate bounds in the $(V,W)$ basis give every integer shift that could meet the first face. These bounds yield 56 comparisons including nonzero self-shifts. For each, the exact projection intervals separate on a normal of an edge from one of the polygons. Thus the interiors in the quotient torus are disjoint. The finite compact union has full torus area. Any nonempty complement would be open and have positive area, so the lifted polygons cover the plane. This explicit periodic tiling closes the exceptional point regardless of the possible continuations of other patches.

## Reproducibility and hostile checks

The replay below uses the slot 017 independent directed-flank engine. Its cell verification reconstructs all faces from the two native walks and checks projections directly. Only the supplementary five-face sample test imports the slot 016 placement and support routines. It covers both hands, strictly interior collisions, equal endpoints, and lattice self-shifts. The result uses exact SageMath 10.9 arithmetic with assertions enabled, no solver, seed or internal timeout. The predecessor's fixed-inventory period misses had no bearing on the explicit cell. Extending an open sign chamber through one of its endpoints without checking equality would have incorrectly classified the tileable exception. No repair to the previous matched-flank period was needed.

Run from the repository root.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -Bu -c 'from pathlib import Path; s=Path("research/reviews/slot-019-reversed-flank-classification-hostile-2026-12-02.md").read_text(); exec(s.split("\n~~~python\n",1)[1].split("\n~~~",1)[0])'
~~~

~~~python
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from runpy import run_path
source = Path("research/reviews/slot-017-compulsory-q2-family-hostile-2026-12-02.md")
old = source.read_text().split("\n```python\n", 1)[1]
exec(old.split("\nordinary = ", 1)[0])  # native flank definitions through run()

def census(x, y, at):
    run(x, y, at)
    left = seeds
    sizes = []
    for depth in range(6):
        left = [s for s in left if passing(s, depth)]
        sizes.append(len(left))
        if not left:
            break
    return tuple(sizes)

lower, upper = -1/phi, K(0)
tie = (1-c.constant)/c.slope
assert sign(tie-lower) > 0 and sign(-tie) > 0
for f in (b,c):
    assert all(sign(f.constant+d*f.slope) > 0 for d in (lower,K(1)))
sample = -QQ(1)/1000
assert census(sample,sample,sample) == (8,2,2,0)
todo, points, totals = [(lower,upper)], set(), []
while todo:
    x,y = todo.pop()
    r = census(x,y,(x+y)/2)
    if cuts:
        ends = [x]+sorted(cuts,key=AA)+[y]
        points.update(cuts)
        todo.extend(zip(ends,ends[1:]))
    else:
        totals.append(r)
assert Counter(totals) == {(8,2,2,0):7, (6,2,2,0):5, (4,2,2,0):3}
ties = {x:census(x,x,x) for x in points}
assert len(ties)==14 and [x for x in ties if ties[x][-1]] == [tie]
assert ties[tie] == (4,2,2,2,2,2)
assert sorted((len(r)-1 for x,r in ties.items() if x != tie)) == [3]*12+[5]
assert not any(6*i+10*j==20 for i in range(1,4) for j in range(3))
print("15 open intervals, 14 ties, unique surviving metric c=1")

# Fresh reconstruction of the actual periodic cell at c=1.
def cycle(f):
    return zip(f,f[1:]+f[:1])

def walk(ls, hs):
    vertices = [K(0)]
    for l,h in zip(ls,hs):
        assert sign(l)>0
        vertices.append(vertices[-1]+l*z**h)
    assert vertices.pop()==0
    f=tuple(vertices)
    assert all(sign(det(v-u,w-u))>0 for u,v in cycle(f) for w in f if w not in (u,v))
    return f

g0=1+phi*tie
b0,c0=closure(g0)
assert c0==1
Q=walk((1,b0,g0,1,1,b0),(0,4,5,7,13,15))
P=walk((1,1,g0,1-tie,g0),(0,4,8,12,16))
# Direct P3@1 at Q3 rotates by 1-12. Its vertex P2 is the Q4 anchor.
T=Q[3]+z**9*(P[2]-P[3])
F=lambda w:Q[2]+z**19*w.conjugate()
H=lambda w:T+Q[4]-w
J=lambda w:H(F(w))
V,W=F(F(K(0))),J(J(K(0)))
assert F(F(z))==z+V and J(J(z))==z+W
if sign(det(V,W))<0:
    W=-W
vol=det(V,W)
assert sign(vol)>0
p=tuple(Q[2]+z**13*(w-P[2]).conjugate() for w in P[::-1])
faces=tuple(tuple(fn(w) for w in (f[::-1] if rev else f))
            for fn,rev in ((lambda x:x,False),(F,True),(H,False),(J,True)) for f in (Q,p))
assert sum(det(x,y) for f in faces for x,y in cycle(f))/2==vol

def bounds(f):
    xs=[AA(det(w,W)/vol) for w in f]
    ys=[AA(det(V,w)/vol) for w in f]
    return min(xs),max(xs),min(ys),max(ys)

def disjoint(f,h):
    for a,b_ in (*cycle(f),*cycle(h)):
        axis=b_-a
        x=[AA(det(axis,w)) for w in f]
        y=[AA(det(axis,w)) for w in h]
        if max(x)<=min(y) or max(y)<=min(x):
            return True
    return False

boxes=list(map(bounds,faces))
count=0
for i,j in product(range(8),repeat=2):
    a0,a1,b0,b1=boxes[i]
    c0,c1,d0,d1=boxes[j]
    for m in range((a0-c1).ceil(),(a1-c0).floor()+1):
        for k in range((b0-d1).ceil(),(b1-d0).floor()+1):
            if i==j and m==k==0:
                continue
            assert disjoint(faces[i],tuple(w+m*V+k*W for w in faces[j]))
            count+=1
assert count==56
print("c=1 eight representatives; meeting translates",count)

from runpy import run_path
from itertools import combinations
n=run_path("research/reviews/row-three-changed-angle-q2-star-check.py")
from sage.all import QQ
K,z=n["K"],n["z"]
d=-QQ(1)/1000
g=1+(z**2+z**-2)*d
det=n["det"]
a,u,v=1+g*z**5+z**7,z**4+z**15,z**13
b,c=-det(a,v)/det(u,v),-det(u,a)/det(u,v)
for key,ls in (("P",(1,1,g,1-d,g)),("Q",(1,b,g,1,c,b))):
    n["NATIVE"][key]=n["walk"](ls,n["headings"][key])
base,_,j=n["seed"]()
U=z**19
X=U+z**3
Y=X+g*z**7
E=X+z**7
Z=U+c*z**3
B,G=b*z**14,g*z**5
pose=lambda k,hand,h,pt:n["place"]("Q",k,hand,h,pt)[0]
faces=base+(pose(5,False,15,U),pose(4,False,3,X))
sep=n["separate"]
gap=lambda fs,p:n["repr_gaps"](n["vacancies"](fs,p))
assert all(sep(i,j) for i,j in combinations(faces,2))
for p in (K(0),U,X):n["disk"](faces,p,QQ(1)/4000)
assert gap(faces,Y)==((7,4),)
assert [gap(faces,p) for p in (B,G,Z)]==[((10,6),),((1,6),),((17,6),)]
fills=list(n["options"](Y,7,4))
assert [op[0] for op in fills]==["Q4D","Q4R"]
for _,f,_,_ in fills:
    point=faces[0][4]
    assert all(n["sign"](n["det"](y-x,point-x))>0 for x,y in n["edges"](f))
print("three sample disks; both reversed hands strictly contain host Q4")
~~~

## Branch decisions

| Branch | Uncertainty removed | Cheapest discriminator and disposition |
|---|---|---|
| Original changed word, $t=1$ | The reversed sample fails at the compulsory fill, and the whole remaining negative line now has an exhaustive exclusion or an eight-face period. Together with the positive line and zero, its full admissible domain is classified. | Retire this family. More seeds, deeper growth or larger period inventories here cannot supply an aperiodic pair. |
| Matched flank | Slot 018's cell realized its two repaired tips with one pentagon. The interval replay confirms a period on $0\le\delta<1$. | Retire that interval. Any proposed extension of that particular cell outside it should first check native positivity, lattice area and common supporting edges at its new endpoints. Hold other metrics absent such an incidence. |
| Free $t$, original word | The exception supplies an actual complete parent tiling with $c=1$. Fixing $g=g_*$ preserves its hexagon exactly while varying $t$ breaks the pentagon reflection and the full central unit contact. | Hold for the concrete experiment below. A legal joint in a common packing justifies an immediate competing-period test. Exhaustion of the compulsory centers excludes that sample. |
| Older angle word and two-host bridge | The older six-seam chamber has a period, the prescribed strict seam orders fail, and the automatic 165° bridge fails its closure test. Changing the present pentagon metric leaves these obstructions intact. | Hold until a different contact passes a simultaneous test at its two far endpoints. Retire repeated searches over the certified contacts. [Older seam](slot-014-row-three-shortened-seam-hostile-2026-12-01.md) · [Bridge review](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Pending allocation for the next reviewer.** Keep the exceptional hexagon fixed and set $t=1001/1000$, $g_*=1+\phi\delta_*$, $\delta=(g_*-t)/\phi$. Use $P=(1,t,g_*,1-\delta,g_*+(t-1)/\phi)$ in the same headings. Assemble the old central $Q_2D,Q_0R,P_2R$ star. Two original full seams remain; on the third ray the pentagon overruns $U$ by $1/1000$. Test both hands of the 72° filler there against the center and both far endpoints. If a simultaneous interior survives, attack it with the old glide and half-turn period formulas using the new pentagon. If every compulsory center fails, retire the sample. This experiment has not been run.

**Single 15-minute allocation, slot 019.** Primary Sol was assigned the reversed original flank. An exact simultaneous interior passing the frontier test would trigger a competing-period search. Exhaustion of all compulsory centers would trigger verification and closure. The independent census reaches that stop at the allocated sample, and the exceptional periodic cell completes the negative-interval audit. Free-$t$ asymmetry and other contact mechanisms were deferred. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-019)
