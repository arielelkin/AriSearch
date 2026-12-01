# Three pentagon caps around a compulsory hosted junction

The [hosted resonance fixture](p5q7-hosted-resonance-cap-obstruction-2026-11-21.md)
could place each cap separately, but its heptagon cap at the end
of the perpendicular seam collided with every candidate at an
adjacent open vertex. The changed construction below makes all
three compulsory caps pentagons. This changes their geometry and
allows two different outward completion species at one site.

## Exact shapes

Angles and headings are in degrees. Index sides by their starting
vertex and put each initial vertex at 0.

| Species | Angles | Edge headings | Edge lengths |
| --- | --- | --- | --- |
| P | 90,105,110,110,125 | 0,75,145,215,270 | a,1,1,1,b |
| Q | 90,120,120,140,145,145,140 | −15,45,105,145,180,215,255 | s,1,1,1,2a,1,t |

Set `u_k=exp(iπk/180)` and define the lengths by

```text
a = −Re(u75 + u145 + u215)
b = Im(u75 + u145 + u215)
s u(-15) + t u255 = 2a − (u45 + u105 + u145 + u215).
```

All arithmetic is exact over the 72nd cyclotomic field. The
positive lengths satisfy `0<t<b<1<a<2a<s`. Values for reference
are a≈1.37949, b≈0.965926, s≈4.24744, t≈0.593953.

## Forced caps and two intended next states

A P-only plane tiling is impossible at its 105° corner.
Three corners including 105° total at most 355° and four total at
least 375°. A hosted split requires two native right corners.
Every tiling therefore includes Q. Q side 4 has length 2a and
ends of 145°. A full match can only use another Q side 4 and
leaves an unavailable 70° sector. Overrun at either endpoint is
also impossible. An interior subdivision requires two rights,
and two subdivisions would give an intervening tile two right
corners. The only sum of two right arms equal to 2a is a+a.
Thus every Q forces two P along side 4 with P vertex 0 at the
midpoint and a whole perpendicular P–P seam of length b.

At the outer host endpoints, 145° and 105° leave 110°. At
the far end of the perpendicular seam, 125° and 125° likewise
leave 110°. Both required native P110 corners (vertices 2 and 3)
have two unit arms. All six existing rays are unit with obtuse
far endpoints, so each cap occupies two entire unit sides. Each
native P110 corner permits two ray assignments. There are four
distinct geometric choices per site.

At the right P–P outward vertex the seed corner is 110°.
One cap choice puts its native P105 next to that corner, which
requires a Q145 completion. Another puts its native P125 there,
which requires a P125 completion. The fixed shapes, rather than a
change in metric between states, support these different local
transition demands.

## Exact depth-one placements for both states

Let the right seed P occupy its native position. Reflect it about
the vertical axis for the left seed P. Place Q so its native
vertex 4 is at a with no rotation. Write (z=u_5). For a
placement, optionally conjugate native coordinates, translate
the listed vertex to zero, multiply by (z^k), then translate
to the given target.

Both patches use a left cap P at its vertex 2, with k=64 and
target the left seed P's vertex 1. They also use a perpendicular
tip cap P at its vertex 2, with k=50 and target the right seed
P's vertex 4. Neither is reflected. The remaining placements are
as follows.

| Outward corner | Right cap at right seed P vertex 1 | Extra tile at right seed P vertex 2 |
| --- | --- | --- |
| Q145 | native P2, k=36 | native Q4, k=36 |
| P125 | reflected P3, k=58 | native P4, k=22 |

The [checker](p5q7-hosted-three-pentagon-cap-gate-2026-11-21.sage)
verifies both seven-tile patches with exact separating axes.
In the P125 state, the two b arms coincide and their right
endpoints meet. A full-plane completion of that pair would
require another Q host. A four-right completion would force
two additional P rights along the a arms and then try to
complete P105+P105 with unavailable 150°. A flat completion
must cover both a arms exactly, so it is the length-2a Q side.
In the Q145 state the extra Q already places its length-2a host
along one P a arm. These are local transition requirements in
the respective seven-tile states.

## All simultaneous outward completions fail

The exact finite gate enumerates four geometric placements at
each initial cap site and verifies all 64 combinations. It
then checks six further vertices, the outer ends of the two
matched unit rays of each cap. The checker tries every native
corner of the required remaining angle, both signs and both
ray assignments. The remaining sector at each tested vertex
is below 180° and the checker verifies that no third tile of
the existing patch already contains the vertex. Each vertex
therefore needs one new native corner. At a ray of unequal
lengths, a shorter arm can end inside a longer one only with
a native right angle. This necessary filter includes potential
partial contacts. Eligible placements must have disjoint
interiors from the entire existing patch.

Only eight states have a nonempty domain at all six outward
vertices. Site indices in the table are zero-based and ordered
as the right P-ray end, right Q-ray end, left P-ray end,
left Q-ray end, right perpendicular-tip ray end and left
perpendicular-tip ray end. State numbers are the product
order of the three exact checker domains.

| State | Sizes of the six domains | Site pairs with no compatible choices |
| --- | --- | --- |
| 4 | 2,4,2,4,4,2 | (2,5) |
| 5 | 2,4,2,4,2,4 | (0,4) |
| 9 | 2,4,2,4,2,2 | (0,4), (2,5) |
| 11 | 2,4,2,4,4,2 | (2,5) |
| 52 | 2,4,2,4,2,2 | (0,4), (2,5) |
| 54 | 2,4,2,4,2,4 | (0,4) |
| 58 | 2,4,2,4,2,2 | (0,4), (2,5) |
| 59 | 2,4,2,4,2,2 | (0,4), (2,5) |

For each pair the check treats identical geometric placements as
compatible, since a single tile could complete both vertices.
Otherwise it requires disjoint interiors by exact separating
axes. Each of the eight states has a pair for which neither
case is possible. This excludes simultaneous completion for
the fixed metric and consequently excludes any plane tiling.
The two displayed local states therefore cannot implement a
propagating bit in this construction.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-hosted-three-pentagon-cap-gate-2026-11-21.sage
```
