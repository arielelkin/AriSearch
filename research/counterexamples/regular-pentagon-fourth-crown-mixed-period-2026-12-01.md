# Exact four-tile periodic cell for the fourth crown

The fourth three-length crown, row 4 of the [stored crown catalogue](../certificates/regular-pentagon-three-length-second-coronas.json),
admits a doubly periodic tiling by two regular pentagons and two of its
companion hexagons per fundamental cell. This closes the fourth pair for
aperiodicity. It also gives plane existence, including legal partial contacts.

## Tiles, positions and lattice

Write z=exp(πi/10), and identify the plane with the complex plane. Native
vertex 0 is the origin and the outgoing side lies on the positive real axis.
P is a counterclockwise regular pentagon of side 1. Q is the counterclockwise
hexagon whose cyclic angles, in units of π/10, are (7,7,7,4,8,7). In the
same order the lengths, with side i outgoing from corner i, are (1,b,c,1,1,b),
where

    b=(4z−3z³+2z⁵−z⁷)/5,
    c=1+z⁴−z⁶.

The [standalone checker](../searches/regular-pentagon-fourth-crown-periodic-cell-2026-12-01.py)
verifies exact closure and positivity. Every angle is strictly between zero
and π. Use the four indicated copies, with w a point on the native polygon.

| Species | Copy |
| --- | --- |
| Q | 1 + z¹⁰w |
| P | (6−2z²−2z⁴−4z⁶)/5 + z¹⁸w |
| P | (6−7z²−2z⁴−4z⁶)/5 + z¹⁶w |
| Q | (2−9z²−4z⁴−8z⁶)/5 + w |

Translate these four pentagons and hexagons by every integer combination of

    u=2+z⁴−z⁶,
    v=(6−7z²−2z⁴−9z⁶)/5.

The four tiles are indices 0 through 3 in the [101-tile deep branch](../certificates/regular-pentagon-three-length-fourth-deep-base.json).
The branch contains 50 distinct displacement vectors between identically
oriented copies, up to sign. The [extraction program](../searches/regular-pentagon-deep-patch-periods-2026-12-01.py)
tested 1,225 pairs of those vectors, of which 1,113 had an exact mixed
inventory area. Its first ranked lattice passed the [geometric nonoverlap
and area verifier](../searches/regular-pentagon-three-length-crown-periods.py).
The strongest witnessed displacement had 79 repeated pairs. The search
permitted reflected patch copies. The four selected poses are rotations.

## Exact covering proof

Work in Q(z). The checker verifies the determinant of u,v is nonzero and the
sum of the four face areas equals the absolute lattice covolume. All tile
boundaries are oriented counterclockwise.

For each of the 22 native sides, bound possible translates of all candidate
opposite sides by intersecting the two tiles' exact bounding boxes in
lattice coordinates, retaining endpoints. For each translated side compute
both its direction and its start in coordinates in which the current side
runs from 0 to 1. Require both coordinates real and the direction negative.
Intersect the resulting interval with [0,1] and keep positive lengths.
The consecutive intervals partition [0,1] exactly, including both ends.
There are 24 directed subsegments in total, and two native sides are split.
All field equalities and interval orders are exact.

On the flat torus the interiors therefore have constant multiplicity away
from their boundaries. Indeed crossing any small open boundary interval
away from vertices gives opposite changes from the paired sides, so the
total change is zero. Any two points in the complementary faces can be
joined by a path transverse to the boundaries and avoiding the finitely
many vertices. The area equality makes the constant multiplicity one.
No two interiors overlap, since such an overlap would contain an open
disk. The covering extends over every seam and vertex by closedness of
the finite union on the torus. Lifting gives the claimed periodic tiling.

The deep branch provided the witness; the covering proof needs only the
four coordinates and periods above. Independent hostile review pending
at extraction.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-fourth-crown-periodic-cell-2026-12-01.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-deep-patch-periods-2026-12-01.py research/certificates/regular-pentagon-three-length-fourth-deep-base.json
```
