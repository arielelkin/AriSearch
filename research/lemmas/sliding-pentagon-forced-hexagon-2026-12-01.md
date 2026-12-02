# The sliding double-parent pentagons cannot tile the plane

Take exactly the two rational pentagon outlines in the
[sliding-macro certificate](../certificates/voronoi-sliding-macro-seam-2026-12-01.json),
in the Euclidean metric x²+3y². They do not tile the plane with unrestricted
contacts, rotations and reflections. A prospective tiling would have to
partition into six-pentagon groups, all congruent to the same untileable hexagon.

## Finite local contact calculation

Index P corners and their outgoing sides 0–4, then Q corners and sides 5–9.
The [standalone checker](../searches/sliding-pentagon-reciprocal-covers-2026-12-01.py)
uses integer complex products in the form a+i√3 b for the angle sums. Every
native angle is strictly between π/4 and π, as checked by exact dot and cross
products. Enumerate multisets with repetitions of arities 2–7. The octant of
each input angle confines the total to a half-open interval of width less than
2π. Its phase identifies a sum of π or 2π exactly. A non-native sector at a
vertex with native corners must be the one flat angle of a hosting side.

A side profile records, in order, the native edges across it. Each opposing
edge is specified by its own side index and by its start and end native corner
in the direction of traversal along the root. Either endpoint of the root can
be properly overhung. At a proper overhang its angle must appear in some π
sum; at a flush endpoint its own angle and the opposing tip must occur in a
common π or 2π sum. At an interior split the two flanking native angles must
jointly occur in a π sum. At such a split additional native corners may
separate the two sectors. These tests are necessary in either chirality.

The local cover is exhaustive. Finite prototile diameters and positive minimum
area give local finiteness. Along each root edge the positive contacts on the
other side give a finite interval partition. Every interior opposing edge is
entirely used. Only P side 0 can have a π-participating corner at both tips,
and twice its length exceeds every root edge length. Thus there are at most
three opposing edges, including any truncated ends. For one opposite edge
the lengths must agree if both endpoints are flush, and the opposing edge
must be longer otherwise. For two or more, subtract the lengths of all
whole edges. If at least one tip is truncated, the remaining length must
be strictly between zero and the sum of the truncated edges' native
lengths. These comparisons retain the full continuous ranges of overhangs.
The code enumerates ordered edge chains and uses exact real algebraic comparisons.

For each positive contact also record the endpoints of its overlap interval.
At each endpoint list the native corner of the root and of the neighbor, using
an empty entry for a point strictly inside that side. A usable profile must
satisfy two further necessary conditions.

1. For each of its overlaps, some profile for the opposing native side must
   contain the same interval incidence with the root and neighbor interchanged.
   Sorting the two endpoint records removes any choice of traversing direction.
2. On each immediately adjacent side of the root tile there must be a profile
   compatible at the shared corner. With no proper overhang, the root and two
   flanking native corners must occur with their multiplicities in one π or
   2π sum. With one overhang, the other flanking corner and the root must occur
   together in a π sum. With two overhangs there is no room for the root.
   The two flanking neighbors are distinct by convexity: a single tile sharing
   positive segments on the two noncollinear root edges would overlap the root.

Remove all profiles failing these tests and repeat. Every actual profile
remains by induction. The consecutive sizes are **134, 56, 34, 27**; the
set of 27 is stable. The following native side profiles are unique at
stability, and all four are full reversed seams. Indices below are local
to each species. Each arrow gives the root side followed by the neighbor side.

| Root | Unique mate | Opposing corners in root traversal |
| --- | --- | --- |
| P1 | Q3 | Q4, Q3 |
| P2 | P3 | P4, P3 |
| Q2 | P4 | P0, P4 |
| Q3 | P1 | P2, P1 |

## The forced group

Fix one P pose. The two endpoints of a full reversed seam prescribe the
images of two distinct neighbor points. Of the two Euclidean isometries
with those images, exactly one places the interior in the opposite half-plane.
Since the two native boundary edges traverse oppositely relative to their
respective interiors in this correspondence, the forced neighbor has the
same chirality as the root. This argument also applies after globally
reflecting the selected root.

Across P2 its forced P neighbor has its corner 3 at the root's corner 3.
It is the rotation by one third of a full turn around that point, in the
sense dictated by the root chirality. Equivalently verify the three poses
directly in the first six faces of the certificate: the neighbor map there
is 0→1→2→0, and a matched directed side determines the neighbor uniquely.
As a result all P occurrences belong to disjoint three-cycles. Across P1
each of these three copies forces a separate Q. In the retained indexing
their numbers are respectively 4,5,3. Conversely every Q belongs to its
unique P via Q3. The P-to-Q attachment and its inverse are full reversed
matches of the same two side slots, so these groups partition all tiles.
Neither species can tile alone under these restrictions.

The checker verifies congruence with the native indices, interior separation
of all six faces, containment in the listed convex hexagon, and exact area
equality. Thus the group fills the closed hexagon. The parent angles are all
120°, and the side lengths alternate 6 and 101/17. Any putative tiling by
these parents must be full-edge: no positive number of 120° native angles
sums to the 180° available at a side-interior contact. Exactly three parents
meet per vertex. Every parent switches from one length to the other at its
corner. Around three full seams at a vertex that would require three switches
between two lengths and a return to the starting length, which is impossible.
Coarsening the supposed pentagon tiling gives that contradiction.

The statement concerns these exact outlines. It is compatible with the
verified twelve-tile patch. A new metric that creates additional seam
matches must be checked afresh. The [independent hostile review](../reviews/sliding-pentagon-reciprocal-hostile-review.md) reproduced the contact and regrouping proof.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/sliding-pentagon-reciprocal-covers-2026-12-01.py
```
