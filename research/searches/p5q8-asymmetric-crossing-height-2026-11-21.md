# A nonparallel exclusive-contact chain still forces a period

Change the [crossing-height pair](p5q8-intrinsic-crossing-height-2026-11-21.md)
so that its Q–Q edges are nonparallel. P retains angles
`(100,110,110,110,110)` and Q takes cyclic angles
`(140,130,130,140,140,140,130,130)`, in degrees. Their respective
headings relative to the height axis are
`(−70,0,70,140,210)` and `(−70,−20,30,70,110,150,200,250)`.
An indexed edge goes from vertex i to i+1.

The exact native length words and values are

```text
P = (S,H,S,R,L)                  Q = (S,V,L,S,S,L,V,S)
S = csc(70°), R = csc(40°), L = 2, V = csc(20°)
H = cot(40°) + sqrt(3) − 2 cot(70°).
```

The lengths satisfy `0<S<R<L<H<V`. Vertical increments are
`(−1,0,1,1,−1)` and `(−1,−1,1,1,1,1,−1,−1)`. The
[exact check](p5q8-asymmetric-crossing-height-2026-11-21.sage)
verifies vector closure, positive support inequalities and all
listed metric facts in the 36th cyclotomic field.

## Contacts and height axis

The two trivalent stars remain `P110+P110+Q140` and
`P100+Q130+Q130`. P edges 0 and 4 have an endpoint of each
P angle, so they meet Q edges with one corner of each Q angle.
Length and these roles give `P0–Q0/Q7` and `P4–Q2/Q5`.
The two P–P lengths H and R each occur at one native P edge,
indices 1 and 3 respectively. Thus its remaining edge 2
meets Q's edges 3 and 4. Although P0 and P2 have equal lengths,
their endpoint angles exclude an interchange of their roles.

At Q0 (both adjacent sides short S with Q130 at the far end),
the two P corners must both be P vertex 1 and share their H
edge. At Q3 and Q5 (one L and one side between Q140 vertices),
one P corner is P vertex 4, so their common edge is R and the
other P corner is vertex 3. At Q4 the T-side partners use P
vertex 2 at both ends of their common H edge. Here T denotes
the S edge having two Q140 ends, rather than a new length.
These endpoint rules force equal native endpoint order on the
H seam and reversed native endpoint order on the R seam.
They also force reversed native ends on P2–Q3 and equal native
ends on P2–Q4.

Each Q V edge has one short-S and one long-L exposed
flank at its two endpoints. At the third corner of the star
the P100 corner has one edge of each length. Consequently the
V mates must exchange the short and long flank roles.
Equal native V indices require reversed endpoint order, and
different V indices require equal endpoint order. The exact
check verifies axis alignment for all these contacts, using
both orientations. Connectivity then makes the height axis
common to every tile in any admitted tiling, with all vertex
heights integral after fixing one origin as in the earlier
crossing-height construction.

## Plane existence and forced translation

The checker verifies a connected orientable flat torus with
4 P and 2 Q faces, 18 seams and 12 trivalent flat vertex
links. The universal cover is Euclidean and its deck group
is a rank-two translation lattice. This certifies at least
one plane tiling by the fixed shapes.

A stronger periodicity property holds in every tiling by
this pair. Q is symmetric in the horizontal axis, sending
vertex i to −i mod 8. This exchanges its two V edges, while
preserving the short and long flank roles at the endpoints.
Across either V side there is just one geometric placement
of the neighboring Q. Up to the symmetry it mates the same
native V edge with reverse endpoints, by a halfturn about
the midpoint of that side.

Continue across the other V edge of that neighbor. The
composition of the two halfturns in an aligned copy of Q
is translation by `q1+q2−q6−q7=(0,−6)`, or its inverse,
depending on the first edge. Every Q is in such a two-sided
chain, with this same vertical translation preserving all
copies. The P on each Q side between two Q140 corners is
unique because the endpoint near Q's long side takes P3 and
the other takes P2. Every P has one of these sides, so the same
vertical period also preserves all P copies.

The construction thus supports an intrinsic affine height
with nonparallel exclusive Q edges. Their compulsory
two-step return still defeats the aperiodicity objective.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q8-asymmetric-crossing-height-2026-11-21.sage
```
