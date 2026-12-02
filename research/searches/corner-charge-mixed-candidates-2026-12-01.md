# Three angle-supported pairs cannot tile

The fourteen [Smith survivors](../discovery/smith-refinement-2026-12-01.md)
were selected for individual corner coverage: every native angle can
participate in some mixed full or half star. There is a stronger necessary
condition tying together the usages of *all* corners of a single polygon.
It excludes free-0-578, free-0-1306 and free-0-2228 from any plane tiling.
The calculation found no charge of the following kind for the other eleven.

Assign each distinct native angle a rational charge. Require the total
charge at each angular multiset summing to 180° or 360° to be nonnegative.
Allow repeats, rotations, reflections and both species. A vertex lying
inside a host side has one additional flat sector, so the 180° case covers
all partial contacts there. Charge only native corners. If both polygon
totals are strictly negative, the pair cannot tile the plane.

Indeed, take the tiles meeting a square of side R. Their number is bounded
below by the area of the square divided by the largest tile area. Their
total charge is therefore at most −cR² for some fixed c>0. Every vertex
strictly inside the square contributes a complete nonnegative star.
All remaining native corners of the selected tiles belong to tiles within
a fixed-width collar of the square boundary. There are O(R) such tiles by
disjoint interiors, bounded diameter and a fixed positive minimum tile area.
Their total possible negative charge is O(R), a contradiction for large R.
No limiting frequencies, density of either species or edge-to-edge
restriction is required.

The [enumerator](corner-charge-mixed-candidates-2026-12-01.py) encodes
each strictly convex angle as a primitive integer pair proportional to its
cosine and sine. Ordinary complex multiplication adds angles. Multiplying
a running product by a native angle advances by less than half a turn;
crossing from the lower semicircle (including the negative real ray) to
the upper semicircle ends enumeration at or beyond a complete turn.
A product on the real axis before or at that crossing supplies a half or
full star. Nondecreasing indices exhaust multisets without permutations.
An exact rational linear solver looks for charges with polygon totals at
most −1. Its witnesses are rechecked directly with rational arithmetic.

For example, free-0-578 assigns −1 to the angle represented by (−3,1)
and +1 to the angle represented by (1,7); all other charges vanish.
All seven possible star multisets are nonnegative although each tile
carries negative charge. The [certificate](../certificates/corner-charge-mixed-candidates-2026-12-01.json)
gives the other two witnesses and all 14 search outcomes. This test can
be applied before spending effort growing a patch.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/corner-charge-mixed-candidates-2026-12-01.py
```
