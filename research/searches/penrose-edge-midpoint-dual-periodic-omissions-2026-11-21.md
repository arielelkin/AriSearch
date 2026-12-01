# Two Penrose edge-site dual rules have periodic omissions

Date: 2026-11-21. Status: exact finite witnesses with exact infinite-tail
clearance. Both tested intrinsic Voronoi rules fail the periodic-omission
gate. No two-shape candidate or forcing result is produced.

## Source and continuation

The checker regenerates the exact Robinson/Penrose substitution patch used by
the retained [Penrose center-site gate](penrose-center-voronoi-quadrilateral-2026-10-19.md).
It applies the red/blue Robinson recurrence over `Q(zeta_10)`, verifies that
the level-one seed is contained in level five, and pairs 860 of the 890 level-five
triangles into 430 complete unit-edge rhombs. The remaining 30 triangles
have unpaired bases on the outer decagon. The nested-seed construction
extends these occurrences into a whole-plane Penrose source; the proof scope
and primary source reference are as in the linked gate. The checker works
from that exact source patch, not an approximate point cloud.

For a site `c`, a competitor `q` cuts its Voronoi cell only if some point in
the cell violates

`2 (q-c) dot (x-c) <= |q-c|^2`.

The exact check clips against every site in the finite patch, verifies all
resulting vertices against every retained half-plane, and confirms one
supporting source edge for each cell side. The cell vertices lie strictly
inside the exact source patch. A source-edge site omitted beyond the patch
cannot cut the cell when the certified boundary clearance exceeds twice the
cell radius. For the displaced rule, the bound also allows the maximum
`1/20` shift of an unknown boundary-edge site.

## Rule A: one site at every edge midpoint

Give each distinct source edge one site at its midpoint. In the exact sorted
edge list, site 40 is the midpoint of the edge with endpoints

`zeta^3 - 4*zeta^2 - 3*zeta - 5` and
`zeta^3 - 4*zeta^2 - 2*zeta - 5`.

Its exact Voronoi cell is a convex quadrilateral. Relative to the site, the
cyclic vertices have coefficient vectors in the basis
`1,zeta,zeta^2,zeta^3`:

```text
(0, 1/2, 0, 0)
(-1/2, 1/2, -1/2, 1/2)
(0, -1/2, 0, 0)
(0, 0, 0, -1/2)
```

Each vertex has squared radius `1/4`; the exact squared distance from the
site to the source-patch boundary is

`15/16 + (5/16)(zeta^2 - zeta^3) > 1`.

Thus the cell is complete against every edge midpoint in the infinite source.
Its four supporting edges are listed in the checker output. Since every
convex quadrilateral tiles periodically by half-turn copies, this source rule
has a periodic omission.

## Rule B: one local thin/thick offset

A single justified asymmetric repair moves a mixed thin/thick edge site one
tenth of the vector from the edge midpoint toward the adjacent thick-rhomb
center. Same-type edges remain at their midpoint. This rule is intrinsic and
commutes with rotations and reflections; it uses only the two adjacent
unmarked rhomb types. At site 43, the mixed edge has endpoints

`2*zeta^3 - 5*zeta^2 - zeta - 6` and
`2*zeta^3 - 5*zeta^2 - zeta - 5`.

Its exact Voronoi cell is again a convex quadrilateral. Its squared radius is

`115741/435600 + (5647/217800)(zeta^2 - zeta^3)`,

and the squared distance from its site to the source-patch boundary is

`1381/800 + (1019/1600)(zeta^2 - zeta^3)`.

The checker proves exactly that the boundary distance is greater than twice
the cell radius plus `1/20`. A mixed-edge site is displaced by at most
`1/20`, since a unit rhomb center is at most `1/2` from an edge midpoint.
Consequently no omitted source edge, including one whose type is not known at
the finite-patch boundary, can cut this cell. Its four support edges are
listed in the checker output. This repaired source rule also admits a
periodic omission by the convex-quadrilateral tiling theorem.

The result closes this exact midpoint rule and the one declared local offset
repair only. It does not classify other sites, weights, or Penrose-derived
convex pairs. No further coordinate nudge is justified by this gate.

## Replay

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/penrose-edge-midpoint-dual-periodic-omissions-2026-11-21.sage
```
