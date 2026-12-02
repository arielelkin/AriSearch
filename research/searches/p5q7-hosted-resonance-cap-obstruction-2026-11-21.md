# A correlated cap obstruction for the hosted resonance pair

The [previous hosted fixture](p5q7-hosted-right-pair-2026-11-21.md)
failed because either the next angle or a length at an obtuse termination
was absent. This design removes that angle distinction. Its initial
patches exist, but two compulsory caps prevent a later vertex
completion from fitting.

## Exact geometry and forced contacts

Use a pentagon P with native angles `(90°,112.5°,112.5°,112.5°,112.5°)`
and a heptagon Q with angles `(90°,135°,135°,135°,135°,135°,135°)`.
Write `z=exp(2πi/16)`. Define

```text
a = Re(z) − Im(z) + sqrt(2)/2
s = 2a + sqrt(2)/2
t = 1 + sqrt(2)/2
P exponents = (0,3,6,9,12)       side lengths = (a,1,1,1,a)
Q exponents = (0,2,4,6,8,10,12)  side lengths = (s,1,1,1,2a,1,t)
```

For each species, starting at 0, add the side lengths times their
corresponding powers of z. The [Sage checker](p5q7-hosted-resonance-cap-obstruction-2026-11-21.sage)
verifies exact closure, strict supporting inequalities and
`1<a<t<2a<s`.

The nonflat angle stars are two P112.5 corners with one Q135
corner, or one right corner with two Q135 corners, or four right
corners. A hosted T uses two right corners and a straight sector.
A P-only covering cannot complete an obtuse corner. Three P
corners cannot reach 360°, and four P corners including an obtuse
corner exceed it. An obtuse corner cannot participate in a hosted
split since both nonflat sectors must be right. Thus Q must occur.

Every Q hosts a T on side 4. The ends of that side both have
angle 135°, so neither can lie in the interior of an opposing
side. Such a flat sector leaves only 45°. A full match would
be another Q side 4 by length, leaving 90° at each end, which
does give a candidate right corner. To rule out this full match,
at the endpoint containing Q vertex 4 its other edge is unit
long with far angle 135°. Matching the two opposite Q side-4
ends gives a required right corner with both outgoing sides
unit. This is unavailable: any P right corner has lengths
a,a, and a Q right corner has lengths s,t. Matching equal native
Q endpoints also requires a right corner with two unit arms.
A longer arm cannot overrun either unit ray's obtuse endpoint.
Therefore the Q side requires a subdivision. At most one
subdivision is possible because an intermediate opposing tile
would need two right angles. Among the right arms a, s and t,
only a+a spans this side of length 2a. The two P right
corners then meet on the Q midpoint and match their other a
sides along the perpendicular seam. Each P can place either
native a arm on its host half. Reflection in the bisector of
its right corner swaps these equal arms and preserves the
polygon, so the two choices occupy the same physical seat.
This gives a single normalized three-tile seed.

## Exhaustive first caps

The two Q host endpoints each leave a P112.5 corner. The far end
of the perpendicular P–P seam leaves a Q135 corner. Each of the
six emitted rays is a native unit side whose far end is obtuse.
No cap can have a shorter native arm because all side lengths are
at least one. It cannot extend a longer arm beyond one of the
emitted unit sides, since the shorter side's obtuse endpoint would
lie in the longer side's interior. Therefore each cap must match
two entire unit sides, even though unrestricted partial contacts are
allowed elsewhere.

Among the P corners only native vertices 2 and 3 have both arms
unit. The reflection across P's diagonal exchanges these vertices,
so they give two geometric P poses at each cap site. Among Q135
corners only native vertices 2 and 3 have both arms unit. They
give four distinct geometric Q poses at the perpendicular seam
tip. The checker deduplicates placed polygons by their exact
vertex sets, and confirms the 2×2×4 cap states all give valid
six-tile patches.

## The caps cannot coexist with the next vertex completion

At the far end of the right host P's unit ray to its P cap,
the two P corners both have angle 112.5°. Their remaining wedge
is 135°, requiring a single native Q135 corner. There is no
flat-sector completion there, and two nonflat sectors would
already require 180°. The point is outside all the other
prescribed tiles. The checker tries each native Q corner of
that angle, both isometry signs and both assignments of the
two rays. It permits unequal ray lengths at this open vertex
only when the shorter arm ends at a native right corner, so
partial contacts remain in the necessary filter.

With only the seed and either right P cap, four geometrically
distinct Q placements pass these endpoint and overlap checks.
For every one of the eight combinations of right P cap and
the Q cap at the perpendicular seam tip, none of the candidate
placements remains. The checker performs exact separating-axis
tests against the compulsory tiles. The other P cap is
unnecessary for this contradiction.

Thus a pair of independently compatible cap choices can prevent
the next completion even though all six initial tiles fit.
Every allowed occurrence of Q needs these caps, so this exact
metric admits no plane tiling. A different construction must
test the simultaneous clearance of a transverse cap and the
next neighbor around the same seed, in addition to angle and
metric matching at the separate endpoints.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-hosted-resonance-cap-obstruction-2026-11-21.sage
```
