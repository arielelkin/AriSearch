# Slot 008 hostile review of the exceptional two-host bridge

**Unresolved. The exceptional 165° bridge class is empty in the specified template.** No tuning of the twelve lengths can create an additional facing support line between sites 1 and 2. Positive metrics for the *automatic* alignments remain a separate question.

## The actual segment

Use zero-based indices, 15° angle units, and the five-tile seed in the [original bridge enumerator](../searches/two-host-two-edge-bridge.sage). Write P for the root pentagon, N for its companion at P2, and ℓᵢ for the native length of P side i. In each possible facing alignment the short cap is N0, the host cap is P1, and N4 coincides with P2. The native P headings are (0,4,11,13,18). N has rotation 22 and preserves handedness. Thus the vector from N4 to N0 has heading 22+18 ≡ 16, exactly the heading from P2 to P1. The strict short-arm choice is ℓ₄ < ℓ₁. Writing e₁₆ for the unit vector on ray 16 gives

    P2 ── ℓ₄ ── N0 ── (ℓ₁ − ℓ₄) ── P1     in direction e₁₆
    P1 − N0 = (ℓ₁ − ℓ₄)e₁₆.

Since the bridge uses P4 and a Q side of length q, both orders would require q = ℓ₁ − 2ℓ₄ > 0. This is a useful necessary condition on automatic alignments. It supplies neither a positive seed metric nor simultaneous disjointness of the placed tiles.

## Exhaustiveness and falsification

I used the original P-seed template iterator and derived the required Q0 angle before constructing either heptagon. At the endpoint indexed (i,j), the two known angles and the 90° gap exhaust 360°, so Q0 must have angle 18 − P[j] in 15° units. At Q0 the forward host edge starts its wedge. For a short-site gap starting at a and a host gap starting at b, a facing ray d must belong to {a,a+6} and its opposite to {b,b+6}, modulo 24. This necessary condition is independent of bridge order and of the other Q angles. Grouping by the four arm indices removes duplicates arising from the other right-tip or host-side choices.

| Arm indices | Short gap starts | Host gap starts | Facing ray |
|---|---:|---:|---:|
| (0,0,2,3) | 16 | 22 | 16 |
| (0,4,2,3) | 16 | 22 | 16 |
| (4,0,1,3) | 5 | 16 | none |
| (4,0,2,3) | 16 | 16 | none |
| (4,4,2,3) | 16 | 17 | none |

Both surviving rows have exactly the placements used above. Changing the other right tip, flipping a bridge tile, or exchanging the endpoint species cannot change the site displacement. An independent tally against the original native corner conventions gives 2,200 angular pose systems per bridge order in the 165° domain. All use the automatic alignment. The earlier dual exclusions cover 266 systems at 150° and a prefix of 70 at 165°. Neither the new angular count nor the perpendicular identity decides feasibility of the remaining automatic systems. The [worker's reconstruction](../searches/two-host-two-edge-bridge-exceptional.py) enumerates the words and reconstructs the native arms independently.

Exact replay of the five projected rows follows. It uses SageMath 10.9, the P template definitions, integer sectors and a primitive 24th root. There is no metric sampling, cap or LP.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import product
from pathlib import Path
from sage.all import CyclotomicField

def definitions(file, names):
    text = Path('research/searches', file).read_text()
    for name in names:
        start = text.index('def ' + name + '(')
        exec(text[start:].split('\ndef ', 1)[0].split('\ncontrol =', 1)[0], globals())

definitions('two-host-full-flank-inverse.sage', ('headings','arm','poses_of_host'))
definitions('two-host-compulsory-sites.sage', ('wedge','gap','templates'))
rows, survivors = set(), set()
for t in templates():
    ap,h,arms,rot,fwd,ends,_,_,_,_,short,sg,_ = t
    if ap != (6,8,5,10,7) or sg[1] != 6:
        continue
    i,j,k,s = ends[0]
    aq0 = 18-ap[j]
    if not 5 <= aq0 <= 11:
        continue
    g = gap(wedge(h,j,k,s), (fwd[0],(fwd[0]+aq0)%24))
    if g is None or g[1] != 6:
        continue
    rows.add((arms,sg[0],g[0]))
    for d in (sg[0],(sg[0]+6)%24):
        if (d+12)%24 not in (g[0],(g[0]+6)%24):
            continue
        assert (short,(i,j),rot[2:],d)==((2,0),(0,1),(22,1),16)
        assert h==(0,4,11,13,18) and t[6]==(4,1)
        survivors.add((arms,d))
assert rows=={((0,0,2,3),16,22),((0,4,2,3),16,22),
              ((4,0,1,3),5,16),((4,0,2,3),16,16),((4,4,2,3),16,17)}
assert survivors=={((0,0,2,3),16),((0,4,2,3),16)}
z=CyclotomicField(24).gen()
assert z**(22+18)==z**16==-z**4
print('five projected angular rows; both facing rays use the native P1-P2 side')
PY
```

## Decision and restart

The row-3 worker's four-face search replayed with 27 strict lattice collisions among the 6,568 trials. The [eight-face cell](slot-007-row-three-periodic-cell-hostile-2026-12-01.md) also replayed, including all 76 translate comparisons, 44 directed side covers and the 13-face collar of margin 1/10. The latter retires row 3 and completes the four listed three-length metrics. The square-hole dimer also has a [periodic cell](slot-004-square-hole-glide-period-hostile-2026-12-01.md).

**Pending allocation for the next reviewer.** The opportunity cost was a pentagon-partner angle word outside the four periodic rows. The [first two-length metric](regular-pentagon-two-length-crown-full-fans.md) has Q word (5,9,4,8,9,5). Its 33-node exclusion starts at native Q side 0. At its 144° vertex Q3, sides 2 and 3 are both unit. Seat one regular pentagon on each of those two sides to complete 144°+108°+108°. Test the two far endpoints Q2 and Q4 simultaneously with exact fans, including reflections and admissible straight contacts. A compatible pair of completed endpoints earns a burial and period test. An exact endpoint obstruction retires that seed. No work on this experiment was allocated in slot 008.

**Sole slot 008 allocation.** Primary Sol was assigned the exceptional 165° P4/Q bridge. A positive joint would have triggered burial of both endpoints and a competing-period test. Exhaustion of the exceptional angular domain met the failure stopping test before any metric solve. Checkpoint and retire that domain. Keep automatic bridges on hold pending a constructive positive metric satisfying the displayed length equation or a proof over their full remaining domain. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-008)
