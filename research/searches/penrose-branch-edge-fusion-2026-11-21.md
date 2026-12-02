# Two-junction Penrose edge fusion with a common symmetric inset

Draw two interior junctions in each unit Penrose rhomb. Connect them by a
straight segment, and connect each junction to two consecutive native
corners. This produces opposing triangular sectors and opposing
quadrilateral sectors. Fuse the regions immediately adjacent to each
original edge. Every proposed atom crosses a source boundary.

## Complementary sectors

Call an edge short or long according as its sector is triangular or
quadrilateral. A short–short seam gives a polygon with at most four
sides if convex, and that class tiles periodically alone. Each rhomb
contributes two short and two long incidences. In a square window the
difference between the counts of short–short and long–long seams is
therefore a boundary error of order the window side length. For a local
repetitive cut choice, the presence of any long–long seam forces its
positive lower density and hence a short–short seam. The metric gate
below considers the complementary rule directly.

The source edge graph is bipartite because each finite cycle encloses
only quadrilateral faces. Color its vertices with two labels. An edge is
short on the side whose counterclockwise traversal goes from color 0
to color 1. Edge roles alternate around each rhomb, and opposite roles
meet across each edge. Conversely these roles determine both endpoint
colors of each edge, consistently around every corner and adjacent
face. There are exactly two global choices. A source reflection fixing
a vertex preserves its bipartite color and swaps the two choices by
reversing traversal order. This can obstruct a unique equivariant
compiler on a reflection-symmetric source. A global auxiliary color
choice still gives an assignment, and a decoder would have to recover
its phase up to swap.

## Exact obstruction for every common symmetric inset

Write a rhomb as `A,A+u,A+u+v,A+v`, with short edges parallel to u.
Its junctions are `A+u/2+d v` and `A+u/2+(1−d)v` for `0<d<1/2`.
At every fused seam the four exterior spokes, two from each rhomb,
have squared lengths `C±d cos θ₁` and `C±d cos θ₂`, with
`C=1/4+d²` and the corresponding rhomb angle θ. This follows by
squaring vectors of the form `±u/2+d v`. It holds for either sector
role because opposite junctions are related by a halfturn.
The fifth side is the central segment from the long sector.

For a genuine pentagon the sum of fourth powers of its side lengths is

```text
(1−2d)^4 + 4C² + 2d²(cos² θ₁ + cos² θ₂).
```

The retained 430-rhomb exact source patch has 60 thin–thin, 510 mixed
and 245 thick–thick complete edges. The checker reports witnesses for
all three types. Because `cos²36° ≠ cos²72°`, the three types give
three distinct invariants for every common d in the stated range and
either phase. A nonconvex fusion violates the target shape condition,
and a convex fusion with a lost corner supplies a periodic triangle
or quadrilateral. This excludes the common-inset symmetric rule on the
retained source in every case.

The exact replay separately tests the common value d=1/4. Both phases
produce convex pentagons on every paired edge in the patch, with five
distinct cyclic squared-length words among 25 near-center seams.
Three witnesses in both phases are the side pairs (24,3)–(26,3),
(25,0)–(328,2), and (25,1)–(374,1). Indices refer to zero-based rhombs
from the retained source generator and to sides after making their
vertex order counterclockwise.

## Exact obstruction for independent type-dependent insets

For type r with its own inset d_r, put
`H_r=2((1/4+d_r²)²+d_r² cos² θ_r)` and `K_r=(1−2d_r)^4`.
The necessary invariant for a seam with short type r and long type s
is `H_r+H_s+K_s`. Both mixed orders occur in the retained patch.
At most two values are therefore possible only if
`H_thin=H_thick` or `H_thin+K_thin=H_thick+K_thick`.
Neither relation alone establishes congruence. The full side multisets
exclude this case as well.

Represent a multiset of squared lengths by its multiplicity function.
Each of the four ordered contacts has multiset given by the sum of
one short contribution and one long contribution. Two distinct short
contributions and two distinct long contributions have at least three
distinct sums. To see this, order the finitely many length labels
and compare multiplicity vectors lexicographically. The least sum,
the sum of the least short and greatest long contributions, and the
greatest sum are strictly increasing.

The short contribution of type r is the pair `1/4+d_r²±d_r cos θ_r`.
Equality of the short multisets would force equal insets by summing
the two entries, and then distinct absolute cosines prevent equality.
The long contribution adds `(1−2d_r)²`. Equality of the long
multisets would force either equal insets or the relation
`d_thin+d_thick=2/3`, by summing all three entries. Equal insets
let the central contribution cancel and again leave unequal short
multisets. For the distinct-inset relation, the checker substitutes
`d_thick=2/3−d_thin` and tests all six bijections of the three
entries. The three difference polynomials for every bijection have
unit greatest common divisor over the exact field Q(sqrt(5)).
There is no root for any bijection. Thus the independent type-inset
construction also gives at least three distinct side multisets
whenever its outputs are genuine pentagons. More general junction
coordinates are outside this test.

## Periodic grid comparison

The same symmetric cut on a periodic grid of just one rhomb type yields
a single congruence class. At one shared edge the through-edge angle
at either endpoint is strictly below 180° by the positive determinant
`(d²+1/4)det(u,v)`; the junction angles are also strict. Grid
halfturns preserve the phase and exchange the two parallel edge
positions. A diagonal reflection followed by one grid step preserves
the phase and exchanges the edge directions. This gives a periodic
escape if the source output includes a corresponding parallel equal-type
contact. The retained patch has zero such contacts, so the metric
class-count argument is the obstruction used here.

```text
mise exec -- conda run --no-capture-output -n arisearch python research/searches/penrose-branch-edge-fusion-2026-11-21.py
```
