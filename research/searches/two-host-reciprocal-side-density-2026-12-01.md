# Reciprocal side counts exclude 13 two-host metrics

The earlier [two-host incommensurate pentagon sweep](two-host-incommensurate-pentagon.md)
gave 112 five-tile seeds. Keeping the native indexing and deduplicating
identical pairs of angle/length words gives 28 pairs. For 13 of these no
unrestricted plane tiling exists, conditional on the same external
monohedral pentagon classification used in the repository's
[reviewed Rao filter](../lemmas/pentagrid-pentagon-monohedral-filter.md).
The other fifteen pass the necessary test here. The result concerns the
entire shape pairs and makes no seed assumption.

| x | Indexed metric pairs | Excluded |
| --- | ---: | ---: |
| 1/2 | 10 | 5 |
| 3/4 | 7 | 2 |
| 1 | 8 | 5 |
| 5/4 | 3 | 1 |

The [checker](two-host-reciprocal-side-density-2026-12-01.py) uses the
original seed generator with a callback immediately after its five-tile
nonoverlap check. This leaves its default replay intact. Each
[certificate row](../certificates/two-host-reciprocal-side-density-2026-12-01.json)
gives the native angle in units of π/6 and each exact length as a pair
of rational coefficients (a,b) representing a+b√3.

## Necessary conditions

There are exactly four native vertex multisets in the 90°,120°,150° palette:
a half-vertex of two 90° corners, and the full vertices 90°⁴, 120°³ and
{90°,120°,150°}. An interior split along a native side therefore requires
two opposing P corners of 90°. No native edge has right angles at both
endpoints, so there is no edge lying between two interior splits of a root
side. Each root side has either one or two opposing edges of positive contact.
Convexity and local finiteness justify the partition described in the
[continuous cover review](../reviews/arbitrary-overhang-side-cover-hostile-2026-12-01.md).

Enumerate all ordered choices of these edges in either native traversal.
Flags distinguish flush root endpoints and arbitrary strict overhangs.
At flush endpoints require angle co-occurrence in any half- or full-star,
and at an overhang require a 90° root angle. The two endpoints of a split
must contribute 90° each. With two opposing edges the sum of whole-edge
lengths equals the root length if both endpoints are flush. Otherwise
the root length lies strictly between the sum of the obligatory full
lengths and the sum of both native lengths. With just one opposing edge
at least one overhang demands a strictly longer opposing edge. Every real
contact must survive these comparisons, which use exact algebraic numbers.

Attach a nonnegative rate to each retained profile. Let p and q be the
species rates, normalized to p+q=1. The certificate tests q>0. Impose
all of the following necessary linear equations.

- Rates over profiles of each native side sum to its species rate.
- Each contact has a root side index, opposing side index, and the
  incidence pair at each end of its overlap interval. Each component
  of an incidence pair is either the corresponding native corner
  index or a side-interior indication. Forget the order of the two ends.
  The occurrence rate of each such record equals the rate of its reverse
  seen from the neighbor, obtained by interchanging the sides and both
  per-end entries. Native traversal and reflected placements are all allowed.
- At each native corner introduce rates for compatible transitions from
  incoming to outgoing flank. Their two marginal sums must agree with the
  incoming and outgoing side-profile totals for each neighboring angle
  or overhang. Two flush flanks require three distinct sector occurrences
  in an allowed star; one flat flank requires a compatible half-star.
  Two overhangs cannot fit a positive root angle.
- The total number of two-edge profiles is the half-star rate. The native
  corner count of each angle, obtained from p and q, equals its count in
  the half- and full-star rate variables, including multiplicity.

In a large disk select all tiles meeting the disk. Count profile, star and
transition occurrences exactly, and divide by the number of selected
tiles. Boundary errors in reciprocal or star counts are O(R): all affected
tiles lie in an annulus of bounded width, tile area has a positive lower
bound, and the number of corners and contacts per tile is bounded. The
number of selected tiles is bounded below by a positive multiple of R².
A convergent subsequence of this finite vector of normalized counts
therefore satisfies all the displayed equations in the limit.

If a plane tiling by the pair exists, Q must be relatively dense. Otherwise
there are arbitrarily large disks meeting only P. Translating these disks
to the origin and taking a locally convergent subsequence gives a plane
tiling using P only. For compact polygonal tiles this compactness step can
be obtained by taking Hausdorff limits of their center/orientation sets in
bounded windows and diagonalizing. Inradius and diameter bounds ensure
local finiteness, and covering and interior separation pass to the limit.
The exact ten dihedral relabelings of the fifteen Rao families exclude each
of the four displayed P metrics, as tested against the existing family
table. Relative density of Q gives a positive lower Q frequency: pack
disjoint fixed-radius disks meeting Q with gaps larger than twice the tile
diameter. Hence every plane tiling gives feasible rates with q>0.

The exact rational solver finds the indicated 13 systems infeasible,
already after the neighboring-corner rate equations; the last angle
count equations are unnecessary for those failures. This establishes
the restricted exclusion assuming the reviewed external classification.
The use of rational arithmetic concerns the incidence rates. The native
lengths were tested over the reals in Q(√3). No finite patch or periodicity
assumption is needed. Independent hostile review pending at extraction.

```sh
mise exec -- conda run --no-capture-output -n arisearch sh -c 'python research/searches/two-host-reciprocal-side-density-2026-12-01.py > /tmp/arisearch-twohost-density.json'
mise exec -- conda run --no-capture-output -n arisearch python -c 'import json;from pathlib import Path; a=Path("/tmp/arisearch-twohost-density.json");b=Path("research/certificates/two-host-reciprocal-side-density-2026-12-01.json");assert json.loads(a.read_text()) == json.loads(b.read_text())'
```
