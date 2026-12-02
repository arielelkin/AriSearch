# Integral tile-crossing heights in a periodic pentagon–octagon family

This construction tests a row state carried by a global affine height.
The integer levels lie through vertices, and levels between consecutive
integers cross the interiors of whole atoms.

## Height range needed for strict convexity

Let a nonconstant affine height on a strictly convex polygon give
integer values at the vertices. Along its two boundary chains between
the height extrema, the height is monotone. If the increments are
0 or ±1 and the height range is k, there are 2k nonzero increments.
Zero increments occur only on supporting faces at the two extrema,
so the polygon has at most 2k+2 sides. In particular a range of two
permits at most six sides. This obstructs that proposed affine height
for a heptagon or octagon. A nonlinear assignment on a face does not
necessarily have the same bound.

## Exact geometry with range three

Use the angle words and side aliases of the
[two-star P5/Q8 family](p5q8-two-star-periodic-family-2026-11-21.md).
Take side lengths

```text
P: [L,R,T,R,L]
Q: [T,L,V,L,T,L,V,L]
L = csc(40°), R = csc(70°), V = 1
T = 2(cot(40°) − cot(70°)).
```

Use initial vertex 0 and choose P to have successive edge headings
40°, 110°, 180°, 250°, 320°. The headings of Q are 0°, 40°, 90°, 140°,
180°, 220°, 270°, 320°. The lengths have strict order `V<R<L<T`.
The [exact check](p5q8-intrinsic-crossing-height-2026-11-21.sage) uses a
primitive 36th root of unity to verify closure and all strict support
inequalities. The vertical edge increments are respectively

```text
P: (1,1,0,−1,−1)
Q: (0,1,1,1,0,−1,−1,−1).
```

The known three-face flat torus works for these shared side lengths.
For this metric it gives a fixed positive plane-existence witness.

## The height is intrinsic in every admitted tiling

All angles are strictly obtuse, so any tiling by the pair is trivalent
and edge-to-edge. Its only corner stars are
`P110+P110+Q140` and `P100+Q130+Q130`. At the P100 corner, the
two P L sides contact Q. The distinct side lengths force P R to
contact P, and at the opposite end of each R, the remaining P edge
is T and must contact Q. The Q V sides contact Q and the Q T sides
contact P. At each R seam endpoint, the other edges of the two P
corners have different labels L and T, because the Q140 corner
contains one edge of each label.

Choose the direction of a T side as the candidate common horizontal
axis. A T seam preserves this axis immediately. A Q–Q V seam
preserves it because each incident Q axis is perpendicular to V.
For P–P R, the two native R headings make offsets of opposite signs
from the P axis. The L-to-T endpoint requirement gives reversed
native endpoints for the same R index, and coincident native endpoints
for opposite R indices. The latter relative placement reflects and
reverses the offset sign. Thus both possibilities align the axes.
At a P–Q L seam the P100 endpoint must meet Q130 and the P110
endpoint must meet Q140. For the L headings in the displayed words,
the offset to the T axis agrees when native endpoints reverse, and
negates when native endpoints preserve their order. Again the permitted
relative placement aligns the axes. The exact check tests every listed
incident pair, including the reflected placements.

The tile adjacency graph is connected. A segment between two interior
points can be perturbed to avoid the locally finite set of vertices,
and then crosses only shared edges. Thus all T axes are parallel.
Choose a unit normal and set a tile vertex to height zero. Every edge
has increment 0 or ±1 by the verified shape increments, and the
connected edge graph places every vertex at integer height. The
choice of a different vertex or normal changes the labeling by
an integer offset or reversal. Straight half-integer level lines
therefore cross atoms intrinsically, and cannot branch. The affine
height supplies a consistent signed increment on every edge,
including zero increments, without selecting a local sign label
for a zero edge.

## An enforced transverse period

The Q polygon has horizontal and vertical reflection symmetries. Its
two V sides are its left and right supports, at the same relative
vertical interval. Since only Q has side length V, following either
V seam gives a translated Q copy displaced horizontally by
`W=T+2L cos(40°)`. Its other V side continues in that direction.
The opposite seam gives the same chain in reverse, so every Q belongs
to a whole horizontal chain with period W. Translating by W
preserves the union of these chains as a tiled set, even if their
relative horizontal offsets vary.

Every P meets a Q across its only T side. Its support side and the
half-plane of its interior determine a unique P placement because P
has a reflection symmetry exchanging the endpoints of T. Thus the
translation preserving all Q copies also preserves all P copies.
Every admitted tiling in this fixture has the nonzero horizontal
period W. Intrinsic crossing levels alone therefore leave a
periodic carrier. A different construction needs contacts that
preserve an axis without propagating a forced parallel-plane chain
of Q copies.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q8-intrinsic-crossing-height-2026-11-21.sage
```
