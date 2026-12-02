# Short-flank obstruction at the second two-length hexagon's Q1

The unit regular pentagon (P) and the second two-length hexagon (Q)
cannot tile the plane. Every occurrence of (Q) would require one of
four geometric stars at its native vertex (Q_1). Two contain the
previously excluded unit base contact. Each of the other two forces a
36° gap beside a short flank of the neighboring hexagon.

## Exact tiles and the star domain

Let (z=exp(pi i/10)) and measure angles in units of 18°. The native
vertices start at 0 and are obtained from edge vectors (ell_i z^{h_i}),
listed counterclockwise. For (P), the headings are ((0,4,8,12,16))
and the lengths are all 1. For (Q), the data are
[
 h=(0,1,7,8,13,15),qquad ell=(1,b,b,1,b,b),qquad
 b=(2z+z^3+z^5-3z^7)/5 .
]
The edge vectors close and (0<b<1). The angle words are
((6,6,6,6,6)) and ((5,9,4,9,5,8)). All subscripts start at zero.

Normalize any occurrence of (Q) by a global isometry. At (Q_1=1)
the vacant sector runs from heading 10 through heading 1 and has size 11.
In a tiling, the incident tiles cover this sector by corners or straight
edge sectors. Local finiteness follows from the positive tile areas and
bounded diameters. A straight sector of size 10 would leave 1, below
every corner. The only ordered corner partitions of 11 are ((5,6))
and ((6,5)) since the available corner sizes are (4,5,6,8,9).
Thus the contributors are a right corner of (Q) and a corner of (P).
The incident rays and chosen native corner fix each pose. Reflections
of (P) produce the same tile set for a fixed pair of rays. The
right corners are (Q_0,Q_4), and each is tried in both hands.
The reflection (vmapsto Q_4+z^{18}ar v) sends (Q_i) to
(Q_{4-imod 6}). Thus the four labelled choices in each order
give two geometric stars. Convexity confines each contributor to its
closed sector at (Q_1), so the stars pack.

## The pentagon on short side 1

In the order ((5,6)), the pentagon is (P'=1+z^{15}P).
Its edge on heading 1 continues past (Q_2=1+bz) to
(T=1+z). Representatives for the neighboring hexagon (N) are
(1-Q) and (1+z^{15}ar Q).

| Native corner and hand of (N) | Short flank from (1) | Flank tip (N_5) | Tile containing the tip in a relative edge interior | Vacant sector |
| --- | --- | --- | --- | --- |
| (0,+) or (4,-) | Heading 15 toward (P') | (1+bz^{15}) | (P') | Heading 13, size 2 |
| (0,-) or (4,+) | Heading 10 toward the root | (1-b) | (Q) | Heading 10, size 2 |

The endpoint subscript (N_5) denotes the image of native (Q_5);
the two labelled descriptions in each row give the same geometric
point. The indicated relative interior incidence holds because the
neighboring edge has length 1 and the flank length is (b<1).
At that point (N) contributes its corner of size 8 and the other
tile contributes an actual straight sector of size 10. The third
tile of the star is absent there by its sector at (Q_1). The
remaining size 2 is below the smallest possible contributor, so
neither geometric star extends.

The first row has the additional packing
[
 igl(Q, 1-Q, 1+z^{15}P, z^5P, Q_2+zPigr).
]
The last two pentagons fill the single size-6 gaps at (Q_0) and
(Q_2) in the same patch. In particular the sector at (Q_2)
includes the straight contribution from (P'). The patch leaves
a size-4 gap at (T), still contains the size-2 obstruction at
(1+bz^{15}), and exposes root side midpoints. The packing
therefore supplies simultaneous endpoint fills without a collar.

## The pentagon on unit side 0

In the order ((6,5)), the pentagon is (1-P), so both geometric
stars contain the same two-tile seed ((Q,1-P)).
The earlier checker uses ((P,1-Q)). The half-turn (vmapsto1-v)
takes one seed to the other as an equality of geometric tile sets.
The [predecessor proof](../reviews/regular-pentagon-two-length-crown-full-fans.md)
excludes this seed in 19 nodes. A separate exact traversal in the
native frame also takes 19 nodes and terminates at nine size-2
angular obstructions. There are no empty-fan, open, or capped leaves.

At each search node, a gap at a placed vertex is selected only when
a straight contributor is impossible, as certified by checking that
its size minus 10 is no sum of corners. Every ordered sum of its
size is expanded using both hands of each indicated native corner.
The installed patch is retained in every branch, and new poses must
pack with it and with one another. Each terminal gap allows neither
an ordered corner sum nor a straight angle with a corner sum.
This gives a finite contradiction to any plane extension of the
seed. Gaps that allow a straight contributor are left unrestricted.

There is consequently no occurrence of (Q) in any plane tiling
by this pair. A pentagon-only tiling is also impossible. At a pentagon
vertex the integers (kge1,sge0) would have to satisfy (6k+10s=20),
which has no solution. This retires the second two-length metric
under unrestricted contacts and either handedness.

## Replay and scope

The [exact experiment](../searches/regular-pentagon-second-two-length-q1-stars.py)
assembles every labelled initial star and each selected compulsory fan
from both bounding rays. One sweep derives headings from adjacent
vertices and uses separating support lines. The other constructs
backward from native edge indices and uses projection interval
separation. It compares all accepted geometric fans. The two
incidence calculations use active half-planes and explicit native
vertices or relative edge interiors, respectively. All angular dead
leaves are compared with an independent multiset sum over at most
five native corners. The [certificate](../certificates/regular-pentagon-second-two-length-q1-stars.json)
retains the poses, endpoint checks, positive five-tile patch, and one
exact dead gap for each terminal patch. Pose records encode species
(0 for (P), 1 for (Q)), hand, rotation and shift in (mathbb Q(z)).

SageMath 10.9 and Python 3.12.16, deterministic with no random seed.
The native traversal uses a limit of 1,200 nodes per seed and 32 tiles
per patch. Each short-side branch terminates at its three-tile star.
The unit-side traversal reaches at most 12 tiles. All three native
searches finish exhaustively within the limits. No extendible collar
survives to a period test.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/regular-pentagon-second-two-length-q1-stars.py --certificate research/certificates/regular-pentagon-second-two-length-q1-stars.json
```
