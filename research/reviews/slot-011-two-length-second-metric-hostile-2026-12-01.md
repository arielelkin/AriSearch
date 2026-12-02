# Slot 011 hostile review of the second two-length metric

**Verdict.** Valid exclusion. The unit regular pentagon and the exact case-1 hexagon admit no plane tiling under the unrestricted contact rules. This independently closes the remaining metric from the two-row shortlist. The scope of the earlier metric sampling is given in the [original enumeration](../searches/regular-pentagon-two-length-hexagon-coronas.md).

## Assemble the missing star

Write angles and directions in units of 18°, with zero-based native indices and \(z=\exp(\pi i/10)\). The pentagon \(P\) starts at 0, with unit sides in directions \(0,4,8,12,16\). The hexagon \(Q\) starts at 0, with directions \((0,1,7,8,13,15)\) and lengths \((1,b,b,1,b,b)\), where \(b=(2z+z^3+z^5-3z^7)/5\) satisfies \(0<b<1\). Its angle word is \((5,9,4,9,5,8)\). The replay verifies exact closure and the length inequality.

Any tiling using a hexagon can be moved by an isometry to put that hexagon in its native pose. The uncovered sector at \(v=Q_1=1\) runs counterclockwise from heading 10 to heading 1, through 11 units. The finite set of incident tiles must partition this sector. Local finiteness follows from the uniform diameter bound and positive minimum tile area. A straight side leaves one unit. The only ordered sums of 11 from the corner set \(\{4,5,6,8,9\}\) are \((6,5)\) and \((5,6)\).

* In order \((6,5)\), the pentagon occupies \(v+z^{10}P=1-P\). The isometry \(x\mapsto1-x\) takes this pentagon to native \(P\) and root \(Q\) to the predecessor's prescribed single-base copy. The [complete-fan verifier](regular-pentagon-two-length-crown-full-fans.py) again exhausts this two-tile seed in 19 nodes, in either coordinate frame. It imposes a corner fan only at a connected gap that cannot include a straight sector. At such a gap its first ray fixes each trial corner in either hand. Each compatible complete fan leads to a recursive child. Every leaf contradicts completion, with no open leaf and a 1,200-node limit.
* In order \((5,6)\), the pentagon is \(A=v+z^{15}P\). The right-angled neighbor occupies the wedge with bounding headings 10 and 15. Both boundary rays carry a **unit edge starting at \(v\)**, respectively from root \(Q\) and from \(A\). At either right corner of the neighbor, one bounding edge runs directly to its native \(Q_5\), has length \(b\), and ends at an angle of 8. This places \(Q_5\) strictly inside one of the two unit edges. The edge owner contributes 10 units and the neighbor contributes 8. The 2 units remaining are less than the minimum corner 4. No other tile can fill them. This is a contradiction even with arbitrary partial-edge contacts.

| Neighbor's native corner | Hand | Rotation | Heading from \(v\) to its \(Q_5\) | Unit edge containing the tip |
|---|---|---:|---:|---|
| 0 | direct | 10 | 15 | pentagon |
| 0 | reflected | 15 | 10 | root hexagon |
| 4 | direct | 17 | 10 | root hexagon |
| 4 | reflected | 8 | 15 | pentagon |

Native reflection symmetry pairs the four labels into two geometrically distinct neighbors. The check constructs all four before comparing their vertex sets. Both distinct patches pack and saturate the central vertex. Neither admits a collar. Every possible hexagon in a tiling would have such a vertex. A pentagon-only tiling would require \(6k+10s=20\) at a pentagon vertex with integers \(k\ge1,s\ge0\), which is impossible. This establishes whole-metric exhaustion.

## Hostile replay

I tried reversing the fan order, swapping the native right corners, both reflected poses, and the overhang along either unit edge. Placement follows from the two rays, so orientations at these forced corners are exhausted. The exact half-plane checks below verify pairwise packing, identify the containing edge as a segment, and count the sectors at the short tip. No defect or repair was required. This audit used SageMath 10.9 in the repository environment and no randomness.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import combinations
from runpy import run_path
g = run_path("research/reviews/regular-pentagon-two-length-crown-full-fans.py")
z = g["z"]
w, codes, b = g["cases"][1]
P = g["polygon"]((6,)*5, (1,)*5)
Q = g["polygon"](w, tuple(b if c else 1 for c in codes))
v = Q[1]
assert 0 < g["AA"](b) < 1 and v == 1
def mask(h, n):
    return sum(1 << ((h+i) % 20) for i in range(n))
def oriented(j, hand, r):
    raw = tuple(v + z**r * (x-Q[j] if hand == 1 else (x-Q[j]).conjugate())
                for x in Q)
    return raw[5], raw if hand == 1 else raw[::-1]
Pshort = tuple(v + z**15*x for x in P)
Pbase = tuple(v + z**10*x for x in P)
assert frozenset(Pbase) == frozenset(1-x for x in P)
assert (g["occupied"](Q,v),g["occupied"](Pshort,v)) == (mask(1,9),mask(15,6))
sets = {}
for j in (0,4):
    for hand in (1,-1):
        fits = []
        for r in range(20):
            tip, S = oriented(j,hand,r)
            if g["occupied"](S,v) != mask(10,5):
                continue
            assert all(g["compatible"](a,d) for a,d in combinations((Q,Pshort,S),2))
            h, = (k for k in (10,15) if tip == v + b*z**k)
            assert v+z**h in (Q if h==10 else Pshort)
            owner, other = (Q,Pshort) if h==10 else (Pshort,Q)
            a,d = g["occupied"](owner,tip), g["occupied"](S,tip)
            assert a.bit_count()==10 and d.bit_count()==8 and not (a & d)
            assert g["occupied"](other,tip)==0
            assert (a|d).bit_count()==18
            fits.append((r,h))
            sets[j,hand]=frozenset(S)
        assert fits == [{(0,1):(10,15),(0,-1):(15,10),
                         (4,1):(17,10),(4,-1):(8,15)}[j,hand]]
assert sets[0,1]==sets[4,-1] and sets[0,-1]==sets[4,1] and len(set(sets.values()))==2
assert g["exhaust_fans"]((P,Q),[Q,Pbase],1200) == 19
assert g["proof"](g["cases"][1],1)==19
print("base in predecessor coordinates: 19; all four labels audited")
PY
```

The [case-0 endpoint certificate](../certificates/regular-pentagon-two-length-q3-stars.json) also replayed against both sweeps of the [Q3 verifier](../searches/regular-pentagon-two-length-q3-stars.py). The [separate double-contact replay](regular-pentagon-two-length-double-contact-check.py) returned subtree sizes 29, 8, 8 and 5. Retain the two exact exclusions. The four three-length metrics and the square-hole dimer retain their previously verified periods.

**Pending allocation for the next reviewer.** The exceptional 165° angular branch is exhausted. For the [automatic two-host bridge](../searches/two-host-two-edge-bridge-exceptional.md), the 70 metric exclusions cover only a prefix. A concrete experiment is to eliminate the free heptagon lengths before testing actual seven-tile placements. Substitute the two prescribed host lengths and \(q=\ell_1-2\ell_4>0\) in heptagon vector closure. If prescribed indices coincide, enforce both length equations at that index. The negative sum of the fixed edge vectors must be a strictly positive combination of the remaining headings. In two dimensions that is relative-interior membership in their generated cone. Test against the remaining pentagon equalities and strict inequalities. For a feasible class recover exact lengths and assemble all seven tiles together. A seven-tile packing warrants testing both endpoints. A family-wide exact cone contradiction would retire that template. A failed representative or longer negative prefix leaves it open.

**Sole slot-011 allocation.** Primary Sol was assigned the second metric's missing star. A common collar would trigger a competing-period search. Exhaustion of both orders triggered the early-stop checkpoint. Automatic bridge construction was deferred. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-011)
