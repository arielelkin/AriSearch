# Six Hat spokes to an inner hexagon cannot give an aperiodic pair

The source is the thirteen-genuine-vertex outline of `Tile(1,b)`, with
`b>0`. This gate tests a convex inner hexagon with one radial seam at each
of its six vertices going to a distinct original Hat vertex. The seams and
hexagon are embedded inside the Hat with no crossings, and their cyclic
orders agree. The proposed atoms are the central hexagon and one convex
polygon in each of the six sectors between consecutive spokes. All pieces
must belong to at most two congruence classes. Isometries include reversal.

This graph has a cycle and an interior hexagonal child, unlike the
[original-vertex chord gate](hat-original-vertex-chord-gate.md) and
[four-spoke point junction](hat-four-spoke-junction.md). The inner hexagon
is completely free. The proof uses only the inherited outer arcs.

## Unique anchor set

Index the source from 0 to 12 in the [four-spoke outline](hat-four-spoke-junction.md).
In Cartesian coordinates, the tabulated integer `(X,Y)` points give
`(X/2, sqrt(3)Y/2)` at the reference Hat. Independently scale the sides of
length sqrt(3) by `b/sqrt(3)`, preserving the other sides. This is the
normalization in [An aperiodic monotile, Section 6](https://arxiv.org/html/2303.10798v3#S6).
Only positive scales are used, so both the edge directions and the signs of
the turns stay fixed. The four reflex corners, at 0, 4, 8 and 11, must each
have a spoke. Otherwise their sector is retained in one piece.

If consecutive anchors are separated by g source edges, that sector has
at most g+3 sides (the outline arc, two spokes and one inner hexagon side).
An arc with g=1 would give a triangle or quadrilateral, which already
admits a periodic monohedral tiling. To pass the aperiodicity gate, each
of the six gaps must therefore be at least two. They sum to 13, hence
exactly one is three and the other five are two. The compulsory anchors
divide the outline into gaps 4, 4, 3, 2. The two extra anchors must split
the two length-four gaps in half. The unique anchor set is
`0,2,4,6,8,11`.

The five length-two arcs must yield genuine pentagons. A loss of any
corner would again give a periodic monohedral atom. Since the central
hexagon is genuine and the proposed dissection has only two classes,
all five pentagons must be congruent. This necessity holds even if the
annular sector on the length-three arc loses a corner.

## Inconsistent pentagon for every aperiodic source ratio

At the middle vertex of each two-edge arc, both adjacent native lengths
and the intervening angle are inherited intact. The source directions
and lengths give the following signatures, where the two lengths are
unordered.

| Source vertex | Interior angle | Adjacent lengths |
| --- | --- | --- |
| 1 | 90° | 1, b |
| 3 | 120° | 1, 2 |
| 5 | 120° | b, b |
| 7 | 120° | 1, 1 |
| 12 | 90° | 1, b |

For b different from 1, the signatures in the first four rows are
distinct, even when b=2. Write A, C, L and D for these four corners in
that order. The fifth corner X has angle 90° by the pentagon angle sum.

First suppose b differs from 1 and 2. The 120° corner L has two
length-b edges and among the other identified corners only A contributes
a b-end. Thus X must contribute a b-end. The edge of length 2 at C
likewise has no possible other end among A, L, D, so X must contribute
a 2-end. The resulting pentagon, up to reversal, is L-X-C-D-A with side
sequence `b,2,1,1,b`. The native exterior turns are 60° at L, C and D
and 90° at A and X. Orient the first edge east and take the cyclic order
counterclockwise. The successive directions are `0,90,150,210,300` degrees.
Vector closure would imply both

```text
3b/2 − sqrt(3) = 0
2 − sqrt(3)b/2 = 0.
```

These require different positive values of b.

Now suppose b=2. The four identified corners contribute an even
number of ends of each length 1 and 2, so X must have equal adjacent
lengths. Each edge of X meets a different identified corner, hence its
common adjacent length is 1 or 2. In either case each length forms a
path from A to C. A path closed to itself would be a separate component
of the pentagon's boundary cycle, so no such pairing is possible. Start
at A and traverse the length-2 path to C. The two possible orders for
each choice of lengths at X give the entire table.

| Cyclic corner word | Side lengths | Directions in degrees | Horizontal sum |
| --- | --- | --- | --- |
| A-L-C-D-X | 2,2,1,1,1 | 0,60,120,180,270 | 3/2 |
| A-L-C-X-D | 2,2,1,1,1 | 0,60,120,210,270 | (5−sqrt(3))/2 |
| A-X-L-C-D | 2,2,2,1,1 | 0,90,150,210,270 | 2−3sqrt(3)/2 |
| A-L-X-C-D | 2,2,2,1,1 | 0,60,150,210,270 | 3−3sqrt(3)/2 |

None closes. This excludes a successful dissection by the prescribed
spokes for every positive b except 1 whenever a piece with at most four
sides is excluded.

## Periodic inheritance at the remaining source ratio

At b=1, the angle-length signatures above can coalesce. The source itself
has a periodic tiling as shown in Figure 6.2 of the authors' paper.
[An aperiodic monotile, Section 6](https://arxiv.org/html/2303.10798v3#S6)

If a fixed dissection of that source into the two atoms exists, choose a
positioning of it on one source tile per translation orbit of the periodic
source tiling. Translate the positioning on every other tile in that orbit.
The dissection is valid under the source poses, including reflected ones,
because reflections of the atoms are permitted. Each parent is completely
covered by its children and parent interiors are disjoint, so this gives a
periodic tiling by the same atoms. This excludes the remaining ratio for
the aperiodicity objective independently of whether the local dissection
exists.

## A repair with one new boundary endpoint

Keep the same inner hexagon, six spokes, and cyclic sector construction.
Allow one of the six spokes to end at a new point S in a source-side
interior, leaving five original anchors. This changes the inherited arc
lengths. For example, putting S on the edge from 6 to 7 moves the fixed
120° corner with lengths b,b into an annular hexagon and lets the
pentagon inheriting vertex 7 vary one arm continuously.

The four original reflex anchors are still compulsory. The source boundary
now has 14 subdivided edges, and all six gaps must still have length at
least two. Inserting S in an original length-four gap splits it into gaps
2 and 3, while the one available extra original anchor splits the other
length-four gap into 2 and 2. Each original length-four gap offers two
possible insertion sides. Inserting S in the original length-three gap
requires the middle side 9–10 and leaves one unchanged length-four gap.
The extra original anchor splits the other length-four gap into 2 and 2.
Inserting S in the original length-two gap is impossible. This lists
every case that avoids a sector with at most four sides. The first four
placements give four length-two arcs and the last two give five.
All their length-two sectors must again be genuine and congruent
pentagons because the center is a genuine hexagon.

Vertex 2 is a 120° corner of the Hat, with side lengths 1 and 2.
If the original midpoint anchor 2 remains, the faces meeting there are
both pentagons. Likewise, when original midpoint anchor 6 remains,
the two incident pieces are pentagons and split a 90° corner with
side lengths b and 1. Each of these pentagons has the maximum five
genuine corners available in its sector. In particular its entire spoke
and entire inherited outer arm are genuine native sides.

One elementary consequence applies whenever the common pentagon has two
120° corners and one right corner. Its two further angles sum to 210°,
so each is strictly greater than 30°. Splitting the 120° sector at
vertex 2 then requires the same unique 60° corner in both copies.
The two unknown angles cannot sum to 120°, and fitting a 90° corner
would require a 30° corner. Likewise, splitting the 90° sector at
vertex 6 would require the same unique 45° corner twice. In either
application, the length of the shared whole spoke is one arm of that
unique angle. If the two corners are congruent, removing the shared
length from the same unordered pair of arm lengths leaves the same
length on either side of the spoke. Here the source arms are unequal
(1 and 2, or b and 1 with b≠1), so the split is impossible.

Consider b≠1. Along an insertion side, t measures the distance from
the first named endpoint to S and lies strictly between zero and the
side length.

* On 1–2, the pentagons inherit `(90; b,t)`, `(90; b,1)`,
  `(120; b,b)` and `(120; 1,1)`. These distinct signatures leave a
  fifth angle of 120°, so the 90° sector at 6 cannot split.
* On 2–3, vertices 5, 7 and 12 still give two distinct 120° corners
  and a right corner. The unique-45° argument applies at 6.
* On 6–7, vertices 1, 3 and 7 give `(90;1,b)`, `(120;1,2)`
  and `(120;1,1−t)`. The last two differ, so the unique-60° argument
  applies at 2.
* On 5–6, vertices 1, 3 and 5 give `(90;1,b)`, `(120;1,2)`
  and `(120;b,t)`. The last two differ except at b=2,t=1.
  Outside that exception the unique-60° argument applies at 2.
* On 9–10, vertices 10 and 12 give distinct right signatures
  `(90;1,b−t)`, `(90;1,b)`. With the extra original anchor 2,
  vertex 3 supplies a 120° corner. With the extra anchor 6, vertex 5
  supplies a 120° corner. In both cases the two further angles sum
  to 240° and are strictly greater than 60°. All pentagon angles
  are then too large to split either indicated source sector.

It remains to handle insertion on 5–6 at b=2,t=1. The source fixes
one right corner with arms 1,2 and one 120° corner with arms 1,2.
The three unknown angles sum to 330°. The split of the 120° sector
at 2 cannot use two different unknown angles, since the third would
be 210°. Two occurrences of the same 60° corner fail by the unequal
source arm lengths. Two distinct native 60° corners would again leave
210°. Thus the split uses the known right corner together with a 30°
corner. The remaining two unknown angles sum to 300° and each is
strictly greater than 120°. In particular the right, 30° and 120°
corners are each unique.

Let P0 and P1 be the pentagons on arcs 0–1–2 and 2–3–4. Vertex 1 of
P0 is its right angle, so vertex 2 of P0 has angle 30° and vertex 2
of P1 is right. In P0 one neighbor of the native right corner is
therefore the 30° corner via length 1. In P1 the other neighbor of
the same native right corner is the 120° corner at vertex 3 via
length 2. Now consider the pentagon on arc 11–12–0. Its right
corner at 12 abuts a length-1 side to 11 and a length-2 side to 0.
Thus it has the unique 30° corner at 11. The Hat's reflex sector at
11 is 240°. The other piece there would have to supply 210°, which
is impossible for a convex polygon.

This eliminates the whole one-new-endpoint repair for b≠1. The periodic
inheritance argument also applies to this repair at b=1.

## A pentagonal core with a spoke landing inside one of its sides

The genuine central hexagon made the preceding two-class argument possible.
A central pentagon might instead share a class with some, but not all, of
the five surrounding pentagons. To test that change, return to six original
anchors and allow exactly one of the six inner endpoints to lie in the
relative interior of a side of a genuine convex central pentagon. The other
five inner endpoints are its genuine corners. The outer anchor count and
sector sizes are unchanged.

The nominal six-sided annular sector on the arc 8–9–10–11 must also
become a pentagon. If it remains a genuine hexagon, that hexagon uses
one class. All other faces, including the central pentagon and the five
two-edge sectors, must share the second class. The preceding
inherited-signature obstruction then applies to the five sectors.
If the nominal hexagon loses two or more of its six vertices, a periodic
monohedral atom is present. Thus it must lose exactly one vertex. Its
raw word is `[h8,h9,h10,h11,u5,u4]`. The inherited turns at h9 and h10
are genuine, so the four possible straight indices are 0, 3, 4 and 5.

The [replayable constraint check](hat-six-spoke-flat-core-gate-2026-11-21.py)
tests all 24 combinations of the six possible straight core endpoints
with the four possible straight annular vertices. It uses exact linear
real constraints and Z3 4.16.0, with a 30-second cap per branch. In each
branch the model assigns positive whole-spoke and core subsegment
lengths. Source side lengths, inherited source angles, and sector sums
are fixed as above. At active inner endpoints the adjacent sectors
sum to 360°. A straight corner counts as a 180° sector and the adjacent
subsegment lengths concatenate into one native side. All remaining
angles are between 0° and 180° and sum to 540° on each pentagon.
Each of the seven pentagons must match one of two representatives under
one of ten cyclic or reflected native angle-and-side correspondences.
Identical representatives are allowed, so this checks at most two classes.

All 24 branches returned **UNSAT** for b>0 and b≠1. The program imposes
necessary conditions only. In particular it does not impose vector
closure, source containment, or disjointness, so a positive assignment
would not certify a geometry. Infeasibility suffices for this finite
topology. The b=1 periodic inheritance argument is unchanged.

```text
mise exec -- conda run --no-capture-output -n arisearch python research/searches/hat-six-spoke-flat-core-gate-2026-11-21.py
```

## Scope

The exact gates cover every positive source ratio and six spokes to
distinct boundary anchors under the stated incidence. A genuine inner
hexagon permits zero or one new side-interior endpoint in the gate.
The flat-core repair permits no new outer endpoint. These gates exclude
the specified compilers before the need for source recognition.
Simultaneously moving an inner and an outer endpoint into side
interiors, adding multiple new outer endpoints, and using different
interior graphs or multiple Hats are outside the tested domains. The
unrestricted aperiodic convex pair problem remains unresolved.
