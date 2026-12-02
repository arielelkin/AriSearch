# Tied-endpoint collar at the seed-15 metric

The input is element 15, child 0, of
[changed-angle-q6-double-charge-growth.json](../certificates/changed-angle-q6-double-charge-growth.json).
Use the stored lengths and face order. Native vertices and sides are
numbered from zero, side (j) running from vertex (j) to (j+1).
Headings are in units of 15°. The field is
(mathbb Q[g]) with (g=sqrt2+sqrt3). Coordinates are encoded by
four rational coefficients in ascending powers of (g).

Both P2 hands pack at tile 0 Q4 = tile 3 Q6. The reflected P2 leaves
a one-unit gap at its P3 against tile 3 side 5. The direct P2 is
((P,2,12,+1)). Its P3 equals tile 0 Q3 because (p_2=q_3=1).
Its P1 equals tile 3 Q5 because (p_1=q_5). The complete occupied
widths at those two points are ((5,11)) and ((7,11)). Over the
ordinary alphabet ({4,5,6,7,8,9,11,12}), the ordered words are
((4,4),(8)) on ray 18 and ((6)) on ray 0. Both charge filters
retain every word. None has a straight-side slide.

All six first-endpoint placements pack. Five put a covering side
interior at tile 0 Q2 and leave a 15° sector. Only direct P4 at
rotation 0 remains. At the second endpoint, both reflected width-6
placements put a side interior at tile 3 Q4 and leave a 15° sector.
This gives two ordinary completions of the joint, ending with direct
P0 or direct Q0 at rotation 0. The independent enumeration tests
all (6	imes4) joint choices against each other and the parent.

The P0 finish contains the slot-030 forbidden contact between its
new P0 and tile 3 Q5. The Q0 finish lacks that contact. Tile 7 then
has just its native side 4 exposed. At tile 7 P4 = tile 8 P3 the
angular opening is width 5 on ray 1. Direct Q3 at rotation 12
closes it and matches tile 7 P0 at its other endpoint. This first
collar trial succeeds. The final patch has opposing full sides
((9,0),(3,5),(0,3),(8,3),(10,2)) for tile 7 sides 0–4.
Its five endpoints have covered disks. The old aligned P0/Q5
incidence is absent throughout this surviving branch.

The [certificate](../certificates/changed-angle-q6-seed15-collar.json)
records the ordinary and charge-filtered words separately, incident
native corners and side interiors, all explored placements, and the
interval checks. The directed collar search caps recursion at four
joints and 160 anchored trials and stops at the first positive
enclosure avoiding the slot-030 incidence. Only one collar trial was
needed after the two endpoint fans. No scope off the sampled metric is
claimed for the surviving sequence. In particular, reversing the length
comparisons can change the ordinary gap at the nearer far tip.

The period search compares same-kind native isometries, forms all
differences of offsets for each shared linear part, adds squares of
opposite-hand motions, and quotients nonzero shifts by sign. It tests
two-shift cells and perpendicular straight-band repeats using the
folded patch inventory. The two ten-face patches exhausted 153 and 28
basis tests and 18 and 8 band tests, respectively. Their scoped failures
are superseded by the first basis of the eleven-face patch, which
passes exact coverage. See the [periodic witness](../counterexamples/changed-angle-q6-seed15-periodic-cell.md).

Deterministic replay uses SageMath 10.9 in the locked environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-seed15-collar.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-seed15-collar-check.sage
```
