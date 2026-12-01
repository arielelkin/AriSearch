# A recurring charge-neutral Sturmian macro resists chord resections

The [source cut audit](../literature/sturmian-lattice-convex-cut-2026-11-21.md)
excludes whole-cell convex fusions and the two smallest resection
sizes. This gate chooses a single explicit four-cell source patch
and checks its boundary and decoder bars.

## Exact source occurrence and recurrence

Use the mechanical Sturmian lattice with κ = 1, α = √2 − 1 and
intercepts (ρ₀, ρ₁, ρ₂) = (1/7, 2/7, −3/7). Its line offsets are
$f_d(n) = n + ⌊nα + ρ_d⌋ + 1/2$.
The intercepts sum to zero and none belongs to ℤ + αℤ, so Theorem 2
supplies the continuous source. In the triangular coordinate plane
$x+y+z=0$, use the first two coordinates, multiplied by 3. The source §5 cell rules
give the following cells, indexed by the starting triple of sum
−1 and the fixed coordinate axis, counted from zero.
[Primary source, Theorem 2 and Section 5](https://arxiv.org/html/2506.19362v1)

| Cell | Source index | Scaled boundary coordinates in cyclic order |
| --- | --- | --- |
| S | (-2,0,1,2) | (-6,3), (-4,2), (-5,4), (-7,5) |
| S | (-1,0,0,0) | (-3,3), (-4,5), (-5,4), (-4,2) |
| M | (-1,0,0,1) | (-4,2), (0,0), (1,1), (-3,3) |
| L | (-1,-1,1,2) | (-2,-2), (2,-4), (0,0), (-4,2) |

The exact checker [constructs the four cells from source offsets](sturmian-four-cell-chord-gate-2026-11-21.sage),
verifies all interior separations and confirms the full-side
contacts form the path S–S–M–L.

The marked patch recurs under translations within this source.
For a shift (h=(m,n,-m-n)), choose m and n with both
signed errors `dα − round(dα)` small
for (d=m,n). Then the error for (d=-m-n) is the negative
sum and the three rounded integers sum to zero.
All floors in the finite source window are locally constant
in the intercepts, so sufficiently small errors make
(f_i(k+h_i)-f_i(k)) independent of k throughout that window.
These three constants sum to zero. Consequently the local
bars and centroid vertices translate by the same vector in
the triangular plane. Irrational rotation gives arbitrarily
large such shifts, and in fact bounded gaps for these choices
of m and n in the two index directions.

## Bar ports and charge

The six source bars crossing the macro boundary have the
following intersections in the same coordinates. A row gives
one bar and a sorted list of points along it. All intersections
are transverse, so each successive pair bounds the portion
inside the macro.

| Bar (axis,index) | Boundary intersections |
| --- | --- |
| (0,−1) | (−9/2,9/4), (−9/2,9/2) |
| (0,0) | (3/2,−15/4), (3/2,−3) |
| (1,0) | (−15/4,3/2), (0,3/2) |
| (1,1) | (−27/4,9/2), (−6,9/2), (−9/2,9/2), (−15/4,9/2) |
| (2,0) | (0,3/2), (3/4,3/4) |
| (2,1) | (−6,9/2), (3/2,−3) |

In the source count relation at α = √2 − 1, the
charge is −1 per S, 0 per M and +2 per L. This macro has
charge zero. Fractional counts extend additively across
cell-interior cuts by dividing the intersection area by
the associated source cell area. A decoder that forces
the Sturmian source and zero charge in every atom pose could
retain the irrational density relation. This patch itself
does not supply a decoder or a partition into such atoms.

## Boundary cut obstruction

After cancellation of the three original seams, the genuine
outer ring is

```text
(-7,5), (-6,3), (-4,2), (-2,-2), (2,-4),
(0,0), (1,1), (-3,3), (-4,5), (-5,4).
```

Its four reflex vertices have indices 2, 5, 7 and 9. In a
partition into m convex atoms by distinct noncrossing chords
from boundary to boundary, with no internal junctions, the
number of chords is m−1. Every reflex vertex must be a chord
endpoint. At most (2(m-1)-4) endpoints can add new boundary
subdivisions, and each chord contributes two side incidences.
The total number of genuine output sides is at most
(10+4(m-1)-4=4m+2). If every output has at least five,
then m≤2, for which the available endpoints cannot reach all
four reflex vertices. Any chord-only output therefore either
fails convexity or introduces a periodic triangle or
quadrilateral.

## Smallest internal-junction repair

For a seam forest in this disk, let F be the number of output
faces, E the number of seam edges, I inner seam nodes, B new
outer side-interior seam nodes, J original vertices carrying
seams and c components. Suppress straight degree-two inner
subdivision nodes. Every surviving inner node has degree at
least three. Disk Euler and the forest identity give
(E=I+F-1=I+B+J-c). Also (I≤B+J-2c) from the degrees,
and J≥4. Therefore the side total is bounded by

```text
sum n_i ≤ 10+B+2E ≤ 5F+1−c.
```

If every output has at least five sides, equality requires
one connected seam tree, original endpoints exactly the
four reflex vertices, all boundary seam nodes leaves, all
inner degrees three and all outputs pentagons. With B=0
there are four leaves, hence exactly two trivalent inner
nodes. These are joined by one seam, and each carries two
of the reflex leaves. The cyclic boundary arcs between
reflex vertices contain (3,2,2,3) edges. A face between two
leaves at the same inner node has two seam edges, and one
between leaves at different inner nodes has three. Each
length-three arc would need its leaves at the same node
for that face to be a pentagon. But the two length-three
arcs share one leaf, making that assignment impossible
at the two nodes. This rules out every feasible forest
with B=0. Trees introducing new side-interior leaves,
and graphs with cycles, are outside the exclusion.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/sturmian-four-cell-chord-gate-2026-11-21.sage
```
