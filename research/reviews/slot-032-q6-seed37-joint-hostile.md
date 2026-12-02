# Seed-37 Q3/Q2 joint and enclosure

**Verdict.** At the saved metric the seven-face patch forces the reflected P4
at the width-8 joint after checking ordinary angles at the far tips. The
reflected P4 extends to a thirteen-face packing with tile 7 fully enclosed.
The packing avoids the slot-030 aligned incidence and has positive charge
defects. The bounded period attack found no cell. Plane tilability and
translational periods of the metric remain open.

## Six compulsory placements

The input is growth seed 37, child 0. Native corners and sides start at zero.
Widths and headings use units of 15 degrees. The stored positive side lengths
use the basis (1, g, g², g³), g = √2 + √3. Native edge headings are
P = (0,5,13,14,18) and Q = (0,5,6,13,14,15,18). They give widths
(6,7,4,11,8) and (6,7,11,5,11,11,9). A pose is (kind, anchor, rotation, hand),
with P = 0 and Q = 1. At tile 5 Q3 = tile 6 Q2 the opening runs from ray 17
through ray 21 to ray 1. The minimum corner width is 4 and a side interior
uses 12. The only words in the gap are (8) and (4,4). The native corner
choices and hands give exactly six placements.

All six pack against the complete parent and against one another within
each assembly. The first rejection for each discarded pose can be taken
at the ray-1 tip. The internal ray and the other outer ray were also
checked. In the table, left and right are the order of the P2s from ray 17.

| Joint fill | Ray 17 nearer tip or tie | Ray 21 nearer tip or tie | Ray 1 nearer tip or tie |
| --- | --- | --- | --- |
| Direct P4, rotation 23 | Q1 against P side 4, gap 5 | | P3 against Q side 3, gap 1 from ray 0 |
| Reflected P4, rotation 19 | Q1 = P3, gap 6 from ray 12 | | Q4 = P0, gap 7 from ray 19 |
| Direct P2, direct P2 | Q1 against P side 2, gap 5 | right P3 against left side 1, gap 1 from ray 21 | Q4 against right side 1, gap 1 from ray 1 |
| Direct P2, reflected P2 | Q1 against P side 2, gap 5 | P1 = P1, gap 10 from ray 16 | Q4 against right side 2, gap 1 from ray 1 |
| Reflected P2, direct P2 | Q1 against P side 1, gap 5 | P3 = P3, gap 2 from ray 20 | Q4 against right side 1, gap 1 from ray 1 |
| Reflected P2, reflected P2 | Q1 against P side 1, gap 5 | left P3 against right side 1, gap 1 from ray 20 | Q4 against right side 2, gap 1 from ray 1 |

Tile 6 supplies Q1 and tile 5 supplies Q4. The exact length order is
q1 = p3 < p4 = q3 < p2 < p1. For each rejection the two participants at
the ray-1 site suffice. A width-11 corner on a continuing side leaves
width 1. Extra incident pieces cannot fill a remaining sector smaller
than 4. Local finiteness follows from positive minimum tile area and
finite maximum diameter.

For the same oriented host incidence at other positive lengths, direct
P4 and a reflected right-hand P2 give width 11 at both far tips on
ray 1. The gap is 1 in either strict order and 2 at equality. With a
direct right-hand P2 the host tip is forbidden when q3 < p1. A reflected
left-hand P2 with direct right-hand P2 always gives the tied width-11
pair on ray 21. For two direct P2s, p2 < p1 also suffices to exclude
the fill on ray 21. The reflected P4 avoids the small-angle obstruction
on its two outer rays only if p3 ≥ q1 and p4 ≤ q3. At equality the two
gaps are 6 and 7. These comparisons concern the indicated rays.

## Enclosure and conditional charge

All sixteen endpoint products were reconstructed independently.
Three of four width-6 poses at P3 and both pentagon width-7 poses at
P0 give six ordinary-angle ten-face packings. The heptagon width-7
poses fail width-1 checks. Reflected Q0 at width 6 leaves width 3
at Q6 against tile 6 side 0.

| Added tile | Pose | Anchor |
| --- | --- | --- |
| 7 | (0,4,19,−1) | tile 5 Q3 |
| 8 | (0,0,18,−1) | tile 7 P3 |
| 9 | (0,1,7,−1) | tile 7 P0 |
| 10 | (0,2,7,−1) | tile 7 P1 |
| 11 | (0,1,6,−1) | tile 7 P1 |
| 12 | (0,0,13,+1) | tile 7 P2 |

In native order, the opposing sides at tile 7 are
((9,0),(10,1),(8,0),(6,1),(5,3)). Each match is a whole side.
There are no interior cuts. The five distinct cut points have full
fans and certified radius-10⁻⁶ disks. In the twelve-face prefix all
intervals already have support but tile 7 P2 still has widths (4,7,7)
and a gap of 6 from ray 13. Tile 12 supplies the missing disk sector.

At P1 the initial widths (6,7) leave 11. The ordinary word (4,7)
used here fails double saturation, which allows only (11) there.
P1 and P2 end with full widths (4,6,7,7). Each has combined charge
4d + e = 7 for d = #5 + #7 + #9 − #11 and e = #6 − #7.
One additional boundary fan, tile 12 P1 against tile 8 side 1,
has widths (7,12) with an ordinary Q3 completion that fails the
charge test. These are conditional exclusions for unrestricted
tilings. Doubly periodic tilings do force combined charge zero at
each star. The sum over the quotient is zero by the native tile
inventories and every complete star has nonnegative combined charge.
Consequently no doubly periodic tiling can contain this collar.
Other incidences and rank-one periods remain open.

The parent and the enclosure avoid the slot-030 incidence. The
metric breaks all five seed-15 period equalities. In particular
p2 ≠ q3 although p4 = q3. The physical enclosure establishes local
geometry outside that earlier locus.

## Bounded attack and replay

After the joint and endpoint stages, the deterministic search
tries anchored ordinary completions at open disks at the target
boundary, preferring fewer placements and retaining unsupported
intervals. It reaches the first enclosure after 15 attempted bundles,
with a cap of depth 5 and a shared budget of 180. Width-12 additions
would leave slides pending. This is a first-witness search.

For the thirteen-face collar, same-kind native-order isometries
Mx + b generate the nonzero differences of offsets at equal M and
nonzero squares of orientation-reversing motions. Up to sign there
are 68 shifts and 2,278 unordered bases. Of these, 30 determinants
match inventories of at most nine pentagons and four heptagons.
All 30 fail folded-motif area equality. The 68 folded straight
bands all fail the band area test required for the perpendicular
period construction. The independent algebraic-real implementation
agreed with each count. Other source motifs, periods and general
rank-one extensions lie outside this domain.

Both commands completed with SageMath 10.9. The first uses exact
arithmetic in Q(g). The second independently rebuilds the native
poses in the real algebraic numbers and checks contacts, intersections,
disks, charge tests and motion statistics. Neither uses a random seed.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-seed37-joint.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-seed37-joint-check.sage
```

[Exact joint and enclosure certificate](../certificates/changed-angle-q6-seed37-joint.json) ·
[Slot-030 obstruction](slot-030-q6-transverse-contact-hostile.md) ·
[Slot-031 period family](slot-031-q6-seed15-periodic-torus-hostile.md) ·
[Charge argument](../searches/changed-angle-q6-double-charge.md)
