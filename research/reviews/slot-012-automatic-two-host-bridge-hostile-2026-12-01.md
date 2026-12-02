# Slot 012 independent review of the automatic two-host bridge

**Verdict. Valid exclusion for the entire specified bridge template.** No positive closed heptagon has the three native lengths required by the facing pentagons. Consequently neither bridge order can produce the seven-tile packing at any metric. The unrestricted convex-pair problem remains unresolved.

## What the two host sides would have to span

Use native indices from zero and directions in units of 15°. The root pentagon has angles $(6,8,5,10,7)$ and headings $(0,4,11,13,18)$. The facing sites are the companion vertex $N_0$ and root vertex $P_1$ on the same side of $P_2$. Along heading 16, their order and distances are

    P2 ---- l4 ---- N0 ---- (l1-l4) ---- P1.

The two bridge tiles use lengths $l_4$ and $q=l_1-2l_4$, in either order. The first heptagon host spans $F=l_0+l_4$ or $F=2l_0$ on native side zero. The other host spans $H=l_2+l_3$ on native side $h$ in $\{2,3,4,5\}$. The root angle at $P_1$ is 120°, so the 90° cap forces 150° at heptagon vertex zero. The separate angular replay recovered both facing placements, three first-seam variants, and 2,200 labelled attachments per bridge order. [Angular proof and replay](../searches/two-host-two-edge-bridge-exceptional.md)

Set $x=l_4, t=l_2$, and use $q$ as the third free variable. All three are strictly positive. For $c=\cos(15°), s=\sin(15°), b=\sin(60°)$, the two Cartesian pentagon closure equations give

    l1 = 2x + q
    R = (2b-1)/s,    S = b/s
    H = R x + S q + 2t
    l0 = c H - x - q/2.

Here $R>0$ and $S>1$, so $H>q$. If the bridge side $j$ is the second host side $h$, it cannot have both prescribed lengths. The 150° corner excludes $j=0,6$ since the bridge joins 75° and 90°. For the other choices set $a=1$ for the crossed first host and $a=2$ for the reflected first host. Then $F=a l_0+(2-a)x$.

## Exact separating projection

For each remaining heptagon, write $d_i$ for its native headings and put $w_i=-\cos((d_i-k)15^\circ)$. Projecting its vector closure gives

    0 = w0 F + wh H + wj q + sum(wi li over the other four sides).

The displayed right side is linear in $x,q,t$ and the other four positive lengths. The verifier chooses a direction $k$ with all seven coefficients nonnegative and at least one strictly positive. The contradiction survives removal of every flank-angle and right-overhang restriction.

The finite domain includes every strictly convex heptagon on the 15° grid with 150° at native vertex zero and a designated adjacent 75°/90° pair in either order. The other four angles sum to 39 units. The verifier considers every allowed positive angle up to 11, each second host side and both first-host lengths. Of 4,480 labelled length systems, 4,160 have maximum angle 165° and 320 have maximum 150°. In 896 systems $h=j$. For the other 3,584 the first successful $k-d_j$ in the order $0,1,-1,-3$ has multiplicities 3,416, 56, 56 and 56 respectively. These counts describe the relaxed domain before imposing the seed's remaining angular constraints. They do not count geometric packings.

Both hands and both orders of the installed bridge give the same *native length* conditions. We kept both orders of the native Q endpoint angles, separately enforced coincident side indices, and allowed arbitrary positive real metrics. The nonnegative coefficients were tested with exact real algebraic arithmetic, including zeros. The proof uses no LP, metric sample or timeout. No defect in the predecessor's bridge geometry required repair. The result only excludes tilings containing this incidence with these angles and host sums.

## Replay

SageMath 10.9, deterministic. Run the following block from the repository root with `mise exec -- conda run --no-capture-output -n arisearch python -B -` on standard input.

```python
from collections import Counter
from functools import lru_cache
from itertools import product
from sage.all import AA

c = (AA(6).sqrt() + AA(2).sqrt()) / 4
s = (AA(6).sqrt() - AA(2).sqrt()) / 4
b = AA(3).sqrt() / 2
R, S = (2*b-1)/s, b/s
assert R > 0 and S > 1
cosine = [AA(1), c]
for d in range(2, 24):
    cosine.append(2*c*cosine[-1]-cosine[-2])
assert cosine[6] == 0 and cosine[12] == -1
@lru_cache(None)
def sig(a, H, J, k):
    w, v, t = [-cosine[(d-k)%24] for d in (0,H,J)]
    rows = (w*(a*(c*R-1)+(2-a))+v*R,
            w*a*(c*S-AA(1)/2)+v*S+t,
            2*w*a*c+2*v)
    return min(rows) >= 0, max(rows) > 0

tally = Counter()
ceilings = Counter()
for j, ends, tail in product(range(1,6), ((5,6),(6,5)), product(range(1,12),repeat=4)):
    if sum(tail) != 39:
        continue
    it = iter(tail)
    word = [10] + [ends[i-j] if i in (j,j+1) else next(it) for i in range(1,7)]
    head = [0]
    for angle in word[1:]:
        head.append(head[-1]+12-angle)
    assert head[-1] == 22
    for h, a in product(range(2,6), (1,2)):
        ceilings[max(word)] += 1
        if h == j:
            tally["shared"] += 1
            continue
        free = [head[i] for i in range(7) if i not in (0,h,j)]
        for delta in (0,1,-1,-3):
            k = (head[j]+delta)%24
            weights = [-cosine[(d-k)%24] for d in free]
            nonnegative, pos = sig(a,head[h],head[j],k)
            if nonnegative and min(weights)>=0 and (pos or max(weights)>0):
                tally[delta] += 1
                break
        else:
            raise AssertionError((word,h,j,a))
assert tally == {0:3416, 1:56, -1:56, -3:56, 'shared':896}
print(dict(tally), dict(ceilings))
```

The [slot 011 native-star verifier](../searches/regular-pentagon-second-two-length-q1-stars.py) also replayed against its [saved certificate](../certificates/regular-pentagon-second-two-length-q1-stars.json). The unit-base traversal exhausted 19 nodes, including nine dead leaves. Both short-side stars fail at a 144° tip inside a unit edge. The five-tile patch does fill both seam endpoints while retaining the 36° gap and exposing root side midpoints 3 and 4. Thus the closed two-length metrics stay retired.

**Pending allocation for the next reviewer.** The row-3 eight-tile periodic cell supplies a different constructive starting point. Keep the two completed vertices $q_1,q_2$ in faces 0–4, fix the native headings, and free the eleven positive side lengths of the pentagon and hexagon. Encode those local contacts by their native vertex or edge-interior incidences. Compare the linear solution space with the projection of the old eight-face torus equations with both period vectors free. If a positive deformation preserves the two interior fans while breaking the old torus, assemble it and try alternative periodic cells. If every local deformation preserves the torus, retire this deformation of the seed. [Exact poses and torus](slot-007-row-three-periodic-cell-hostile-2026-12-01.md)

**Sole slot 012 allocation.** Primary Sol was assigned the automatic 165° bridge. A positive metric would trigger simultaneous placement of seven tiles and independent separation, followed by a period test for any surviving collar. The exact length contradiction meets the family-exhaustion stop. Verify and checkpoint this allocation. Its opportunity cost is a fresh contact incidence outside the two-side bridge. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-012)
