# Periodic cell at the changed-angle seed-15 metric

The fixed pentagon and heptagon from growth seed 15, child 0 admit a
translation-periodic mixed tiling. This rules out this metric as a pair
forcing aperiodicity.

Take the prototiles with native headings
((0,5,13,14,18)) and ((0,5,6,13,14,15,18)), respectively, at
increments of 15°. Use the lengths at JSON path
`[15].children[0].patch.lengths` of the
[parent certificate](../certificates/changed-angle-q6-double-charge-growth.json).
The entries are ascending coefficients in (g=sqrt2+sqrt3).
Use the eight polygons and the ordered basis (u,v) in
`period_attack[2].period` of the
[cell certificate](../certificates/changed-angle-q6-seed15-collar.json).
Each polygon is a translated copy of an ordered native pose from the
eleven-face collar. If (b_i) is native vertex 0 of collar tile (i),
then (u=b_1+b_4-b_9-b_{10}) and (v=b_1+b_4-b_0-b_{10}).
These are differences of offsets of three native half-turns.
The signed determinant is
(-31/2-(473/12)g+(43/12)g^3).

For verification, send (u,v) to the standard basis vectors and take
all eight polygons modulo (mathbb Z^2). The exact sum of their
areas in these coordinates is 1. For each unordered representative
pair, including a representative with itself, let the projected
intervals on each coordinate axis be ([a,b]), ([c,d]).
A positive-area intersection requires an integer shift strictly
between (a-d) and (b-c) on each axis. Algebraic-real polygon
clipping checks all such shifts, omitting only the identical
representative at shift zero. Each intersection has zero area.
The projected pieces are closed and cover area 1, so a missing point
would give a nonempty open subset of the torus of positive area.
Consequently their integer translates cover the plane with disjoint
interiors. There are four pentagons and four heptagons per cell.

The [independent clipping replay](../reviews/changed-angle-q6-seed15-collar-check.sage)
rebuilds the native poses and checks the lattice image intersections
and area. The [experiment record](../searches/changed-angle-q6-seed15-collar.md)
gives the commands and the ordinary endpoint enumeration. The witness
is for the exact saved metric. A classification of metrics supporting
the same torus incidences remains open.
