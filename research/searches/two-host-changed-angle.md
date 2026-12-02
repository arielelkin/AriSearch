# Changed-angle two-host pentagon/heptagon packing

The old site-5 collision can be removed in two reflected hands while
retaining the two compulsory fillers. The resulting incidence still
cannot occur in any plane tiling. The obstruction is at the other
endpoint of host edge Q0 and holds for every positive metric realizing
the fixed incidence.

## Exact incidence and experiment

Use angle units of 15 degrees and native headings
P=(0,5,13,14,18), Q=(0,5,6,13,14,15,18). The angle words are
P=(6,7,4,11,8), Q=(6,7,11,5,11,11,9). Turn signs (+) and (-)
act on native points by rotation, with prior reflection across the
horizontal axis for (-). Number vertices, lengths and tiles from zero.

| Tile | Native anchor | World anchor | Rotation, sign |
|---|---|---|---|
| 0 | P0 | origin | 0,+ |
| 1 | P0 | origin | 18,+ |
| 2 | P4 | tile 0 P2 | 7,− |
| 3 | Q0 | tile 1 P1 | 6,+ |
| 4 | Q3 | tile 2 P3 | 4,+ |
| 5 | P0 | tile 2 P0 (site 1) | 7,+ |
| 6 | Q2 | tile 3 Q0 (site 2) | 6,+ |

Write (p_i,q_j) for native side lengths. Besides vector closure
require (q_0=p_4+p_0, q_3=p_1+p_3, p_4<p_2, p_4<p_0).
The old certificate is recovered vertex-for-vertex and site-for-site
using the old Q word and its headings before changing the metric.
Site 5 is tile 0 P1 and tile 4 Q4. The four inserted corners there
are P0 or Q0 with poses 12,+ or 18,−. Two single-tile site-3
poses at Q6, 5,− and 8,+, are also tried for every far-cap pose.

The support scout imposes all pairwise disjunctions over oriented
supporting edges. The relevant support vertex is determined by the
headings because lengths are positive. Each of 12 labeled pose
systems is allocated at most 160 HiGHS branch nodes per pass.
The second pass adds necessary directed length comparisons at
identical anchored rays, or rejects a forbidden mismatch there.
The normalization is total side length 1. Floating-point scout
failures carry no continuum infeasibility claim. Successful length
tuples are recovered in (mathbb Q(sqrt2+sqrt3)) and all pairs
are checked exactly, including strict disjointness of hosts 3 and 4.

The two reflected far caps each give an eight-tile packing covering
sites 1, 2 and 5, and two nine-tile packings covering site 3 as well.
The directed pass gives one additional reflected-P metric. All seven
packings have forbidden exposed gaps. The directed metric retains
one-unit sectors at tile 4 Q5 and tile 6 Q1, on rays 18 and 10
respectively. Every covered site contains a closed disk of radius
(10^{-6}) in its patch. The certificate stores all exact coordinates
and metric entries as ascending rational coefficients of
(g=sqrt2+sqrt3), satisfying (g^4-10g^2+1=0).

Both direct far caps also have a metric-free collision argument.
At the origin, tile 1 has the sector between rays 18 and 0. The direct
P0 cap has a horizontal side from ((p_0,0)) back to the origin and
covers that sector at its P1 tip. The direct Q0 cap has a horizontal
side of length (p_0+p_4) on the same ray and covers the origin from
below. The reflected Q0 cap has length (q_6) back along the horizontal
ray. If (q_6ge p_0) it overlaps tile 1 near the origin, also in
the equality case where its Q6 tip opens below the positive
horizontal ray. If (q_6<p_0), its width-9 tip against the interior
of tile 0 side P0 leaves three units. The reflected P0 hand is the
remaining hand at the local site-5 test, before the site-3 obstruction.

## Site 3 closes the fixed incidence

Site 3 is tile 0 P4 and tile 3 Q1. They leave the open sector from
ray 2 to ray 11, bounded by P3 and Q2 at the far ends of their
respective incident sides. Both of these tips have width 11.

Two abutting flanks along one ray that terminate at width-11 tips
cannot occur in a plane tiling. If one flank is shorter, its tip and
the straight side of the other tile use 23 angle units there and leave
one. If both lengths are equal, the tips leave two units. In either
case some sector has fewer than four units, the smallest available
corner. That argument covers other tiles that might meet the endpoint
and requires no whole-edge assumption.

The only ordered completions of the site-3 sector are (9), (4,5),
and (5,4). The width-9 corner is Q6 and has a width-11 neighbor Q5
on one of its flanks. Whichever hand is used, that flank meets a
width-11 boundary tip. In either two-corner order, the width-5
corner Q3 meets a boundary flank, and both its native neighboring
corners Q2 and Q4 have width 11. Thus every completion is impossible.
This argument applies already to the five-tile seed. It resolves
the entire fixed incidence, including metrics or hands where site 5
admits a positive packing.

## Saturation and bounded period attack

The complete unordered list of complements to width 11, with the
straight sector 12 retained in the alphabet, is (4,9), (5,8), (6,7),
(4,4,5). Each 11 therefore spends exactly one corner from 5,7,9.
Every tile supplies precisely as many such corners as 11s. A
rank-two quotient has no unspent corner. In a plane tiling the number
of unspent corners in a disk of radius (R) is (O(R)). Count the
two corner inventories on tiles fully within the disk and account for
crossings in a strip of fixed width around its boundary. Tile areas
have a positive lower bound and diameters an upper bound. This gives
zero areal density, leaving a single defect or a line of defects
consistent with the counting estimate.

The completed fans at sites 1, 2 and 5 are (6,6,12), (6,7,11),
and (6,7,11). The designated single-corner site-0 and site-4 completions give
(4,8,12) and (5,8,11). Site 3 would spend two charged corners
without an 11, in either of its composition types. Hence the charge
bound alone already excludes this incidence in a rank-two quotient.
In a Q-only tiling no 9 can accompany an 11, and there are only two
5/7 corners per Q for three 11s. The same boundary estimate excludes
Q-only tilings throughout the angle family. This count leaves
P-only tilings and mixed tilings with other incidences undecided.

At certificate indices 3 and 6 separately, the exact period attack
checks all 384 normalized handed native assignments for the three
words (4,9,11), (5,8,11), (6,7,11). Both cyclic orders about the 11
are tried, fixing its starting ray. All pack, and zero one-star motifs
or subsets of the eight-tile patches (255 per metric) are directionally
balanced. For the inventories P+P, Q+Q, and P+Q, the inherited attack
checks 144 relative rotation/reflection poses per metric. Twelve
balanced nonoverlapping endpoint-anchored contacts per metric enter
its vertex-difference basis check. For each patch, 11 translations
are made from squares of relative reflections and quotients of
same-linear-part relative motions, modulo reversal. Their 55 basis
pairs and 11 full-patch straight strips per metric all fail exact area
tests. No trial reaches meeting translates. The cell checker accepts a
rectangle control and rejects an equal-area lattice that overlaps it.
These are finite attacks. Larger inventories, sliding contacts outside
the basis construction, and general rank-one periods remain open.

## Replay

SageMath 10.9, SciPy 1.18.1, NumPy 2.5.2. The scout and exact searches
are deterministic and use no random seed. The two scout passes
completed their stated pose lists. The exact proofs cover the stated
incidence continuously in the lengths.

```text
mise exec -- conda run --no-capture-output -n arisearch env CHANGED_SCOUT=1 CHANGED_DIRECTED=1 sage research/searches/two-host-changed-angle.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-changed-angle-check.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-changed-angle-period.sage
```

[Exact patch certificate](../certificates/two-host-changed-angle.json) ·
[Independent algebraic replay](../reviews/two-host-changed-angle-check.sage)
