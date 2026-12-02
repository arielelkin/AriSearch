# Transverse P4 tips in the Q6 seed-4 patch

The nine-face seed-4 patch and both ten-face completions admit all four
pairs of transverse P2 placements as exact packings. Each already has
a forbidden angular gap at both host P3s. The obstruction holds locally
for every positive metric realizing the anchored overhang. The
[independent hostile review](../reviews/slot-030-q6-transverse-contact-hostile.md)
also handles a tie or reversal of the parent overhang.

## Minimal conflict

Use native widths in 15-degree units. The pentagon has widths
(6,7,4,11,8), and the heptagon has (6,7,11,5,11,11,9).
Side j runs from corner j to j+1. At P4 of tile 3 or 7, the pentagon
shares its P4 side with Q4 of tile 0 or 8, respectively. The common
origin of the coincident rays is P0 = Q5. Let z be the host P4,
and write r = q4 - p4 for the remaining length to Q4. At the saved
metric r > 0. The host contributes width 8 at z and the heptagon
contributes a straight angle. The remaining sector starts on ray
a = 2 at tile 3 and a = 14 at tile 7. Only P2 can fill width 4.

| Host and heptagon | Direct P2 rotation | Reflected P2 rotation |
| --- | --- | --- |
| 3 and 0 | 13 | 19 |
| 7 and 8 | 1 | 7 |

The ray a from z reaches the heptagon's native Q4, width 11,
after length r. Ray a+4 reaches the host P3, also width 11,
after length p3. The new P2's side toward its P3 has length p2.
In the direct hand that flank lies along ray a. In the reflected
hand it lies along ray a+4. Thus each hand has a flank opposed by
another flank with width 11 at both far ends. At the shorter
endpoint the sectors occupy widths 11 and 12 if lengths differ,
or 11 and 11 if the endpoints tie. The sectors are contiguous
because they share the ray toward z. The remaining gap has width
1 or 2. A tiling by these fixed shapes is locally finite, and each
tile incident to the gap would need a sector of width at least 4.
This proves obstruction using just the two faces that force the
P2 and a two-face witness for either hand after placement.

## Unchanged metric and outgoing fans

At the sample, p3 < p1 < r and p3 < p2 < r. The [exact tip
certificate](../certificates/changed-angle-q6-transverse-tips.json)
gives the comparison differences in the basis
(1,g,g²,g³) for g = sqrt(2)+sqrt(3). At the host P3 the gap is
width 1 on ray 6 (tile 3) or ray 18 (tile 7) for either hand.
At the other outgoing contact the direct P2 is shorter than r,
so its P3 gives a second width-1 gap against the heptagon side.
The reflected P2's P1 is shorter than r and gives widths (7,12)
with gap 5. Its ordinary angular completion is (5), which is
rejected by the two-charge filter. This extra rejection has no
role in the geometric obstruction.

All 12 single placements and 12 paired placements were checked
against the three parents, including asymmetric hands. Each
passes exact nonoverlap. The certificate records each changed
fan, every ordered ordinary angle word and the charged subset.
Neither the compulsory width-4 gap nor the fatal width-1 gaps
admit a side-interior width-12 placement. Width-12 choices at
other, wider exposed fans are recorded as words with slide
parameters open. No extension through those fans can repair the
fatal gap.

The comparison signs themselves can change. Twelve exact
[witness metrics](../certificates/changed-angle-q6-transverse-metric.json)
realize all three signs individually for p1-p3, p2-p3, r-p1 and
r-p2. Each witness preserves the full nine-face vertex-on-edge
incidence set with endpoint versus side-interior status, and
packs without overlap. Both native closures and positive lengths
are imposed. The search uses the 79 linear contact constraints
and the four-dimensional equality subspace, without claiming a
classification of the whole metric cone. The two width-11
flanks give the same obstruction across these sign changes.

## Finite period attack

The paired packings supply new same-kind isometries. From the
native poses, take squared glides and differences of isometries
having the same linear part, retaining nonzero translations up
to sign. For each of the 12 packings, test every unordered basis
pair containing at least one translation absent from its parent.
The area filter uses every nonempty P/Q inventory bounded by
that packing. The 6,206 basis tests (counted across packings)
have zero area matches. All 226 tested straight bands folded
along a new shift also fail area equality. The attack found no
periodic cell in that finite domain. A periodic tiling containing
the actual transverse packings is already excluded by the local
gap. Periods of other motifs and plane tilability of the pair
remain open.

## Replay

SageMath 10.9. The computation is deterministic and terminates
after the fixed pose, comparison and motion domains above.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-transverse-tips-field.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-transverse-metric.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-transverse-tips-check.sage
```

The independent replay constructs poses from the native headings
using exact algebraic reals, clips the assembled polygons, and
checks the outgoing fans with ordinary words before applying
charge. It also checks the twelve metric witnesses and the
width-1 or width-2 endpoint gaps on both sides of each decisive
comparison. The separate hostile review verifies the local
obstruction when the original P/Q side lengths tie or reverse.
