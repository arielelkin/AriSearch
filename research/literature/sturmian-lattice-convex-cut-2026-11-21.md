# Convex resection gates for a Sturmian-lattice source

Akiyama, Hamada and Ito construct aperiodic marked patch-tiles using
the three Voronoi-cell frequencies $(1-\alpha)^2$, $2\alpha(1-\alpha)$
and $\alpha^2$. Their quadratic-frequency obstruction applies with
Sturmian Ammann bars and edge-to-edge color matching. The source
distinguishes two classes by cell-count ratio from the number of
actual patch shapes. Its whole-cell Voronoi supports are parallelograms
in three common edge directions by Proposition 17. The gates here
test how far the same exact source can be used for unmarked convex
atoms. [Primary paper, Sections 5 and 6](https://arxiv.org/html/2506.19362v1#S5)

## Directional balance for convex whole-cell unions

Let K be a convex union of finitely many source cells. Split boundaries
where necessary at all contact endpoints. Each parallelogram has
equal positive and negative directed boundary lengths in each of
the three unoriented directions. Interior segments cancel with
their reversals. Thus the remaining outer boundary has equal length
in opposite directed headings, separately in each axis. In a convex
polygon there is at most one genuine side of each heading. Its
opposite sides therefore have equal lengths and opposite vectors,
giving central symmetry. There are at most six genuine sides.

Such a parallelogram or hexagon tiles periodically. In the hexagon
case, identify opposite sides by translations. The two vertex links
each consist of one parity of the six cyclic corners, and each angle
sum is 360° by central symmetry. The connected quotient is a flat
torus and its universal cover gives a periodic tiling. If one such
convex macro has a fixed partition into proposed atoms, applying the
partition to its translated copies gives a periodic tiling by those
same atoms. The source placement of that partition can have either
chirality, because reflected atoms are permitted. Thus a convex
whole-cell fusion, or a fixed resection of a convex whole-cell
macro, yields a periodic escape under the omission convention.

## One straight cut across a two-cell union

Take two original cells sharing a full common edge. Remove their
seam and allow a single new straight cut, including one that crosses
the old seam. The outer boundary has at most six genuine vertices
before the cut. If the union is convex, the preceding periodic
inheritance applies to the fixed new dissection.

If the union is nonconvex, each genuine reflex corner needs a new cut
endpoint. Otherwise one convex output would retain the reflex sector.
A reflex corner cannot be in the relative interior of an interface
segment between convex output pieces. At such a point each participant
would occupy its own local half-plane, making the union locally
interior. Thus at least one endpoint of the chord is an existing
boundary vertex. The other can add at most one boundary subdivision
and the chord contributes two side incidences. Both outputs together
have at most (6+1+2=9) genuine sides. At least one is a triangle
or quadrilateral, which tiles the plane periodically by itself.

## Two straight cuts in a three-cell disk

Take a simple polygonal disk made of three source cells, connected
by full shared sides. Suppose exactly two straight cuts partition
it into three positive-area convex atoms. The cuts are either two
chords or one chord with a second segment ending at its interior
to make a T. A transverse crossing of two whole chords would create
four regions and is outside this three-piece gate.

If the disk is convex, periodic inheritance again applies. In a
nonconvex disk let g count its genuine boundary vertices and r its
reflex vertices. The raw boundary has at most eight edges, counting
collinear subdivision points. If all three pairs of source cells
share a side, this improves to six. If exactly two pairs share a
side and the two shared sides have no common endpoint, then a
single reflex corner forces at least one flat endpoint. Indeed a
full join of two 60°/120° parallelograms is either flat at both ends
or has one 120° and one 240° combined sector.

For shared sides meeting at one corner, let μ be the middle-cell
angle there and let α and β be the two adjacent-cell angles,
all 60° or 120°. The three affected angular sums are
μ + α + β, 360° − μ − α and 360° − μ − β. When exactly one of these
is reflex and their common point is on the boundary, at least one of
the other sums is 180°. For μ = 60°, the only one-reflex case has
α = β = 120°. For μ = 120°, either both are 60° or they differ. If all three angles are 120°, the cells already
meet cyclically around an interior vertex. Their remaining incident
sides overlap along a ray. Equal lengths remove both sides from the
boundary, while unequal lengths leave only the longer side’s exposed
portion. Either way at most seven boundary edges survive. Consequently r=1
implies g≤7. For r≥2, g≤8 suffices.

In a two-chord dissection there are at most (4-r) newly
subdivided boundary points because every reflex vertex needs a cut
endpoint. The chords contribute at most four output-side incidences,
giving at most (g+8-r) total. In a T dissection only three
boundary endpoints are available. The planarized cuts contribute
six incidences, but one of the output angles at the T is straight,
giving at most (g+(3-r)+6-1=g+8-r) genuine sides. Both cases
therefore give at most 14 genuine sides across the three outputs.
One output has at most four and furnishes a periodic omission.

A nonflat Y with three segments is outside the two-cut gate.
At a one-reflex three-cell disk with seven genuine vertices its
boundary count can reach 15 output sides, which leaves a
three-pentagon possibility. Such a design would need an explicit
source patch cover and proof of at most two congruence classes.
The directional-balance statement covers whole-cell convex
macros, while the cut counts leave more complicated nonconvex
source groups and repartitions open.
