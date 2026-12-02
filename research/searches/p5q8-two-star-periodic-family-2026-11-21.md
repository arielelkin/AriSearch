# A two-star P5/Q8 family has a three-face periodic escape

Date: 2026-11-21. This exact bounded construction is periodic; it is not an
aperiodic candidate.

## Angle gate

Let P have cyclic angles `(100°,110°,110°,110°,110°)` and Q have cyclic
angles `(140°,140°,130°,130°,140°,140°,130°,130°)`. Every angle is strictly
obtuse, so any plane tiling is edge-to-edge and trivalent. The complete
three-corner census is

| Star | Corner use |
| --- | --- |
| S | `P110 + P110 + Q140 = 360°` |
| T | `P100 + Q130 + Q130 = 360°` |

There is no P-only star (`3·110°<360°<4·100°`) and no Q-only star
(`3·130°>360°`), so either omitted species makes a plane tiling impossible.
The trivalent window/Euler identity gives `p=2q`. Corner counts then force
`4q` S stars and `2q` T stars: P100 occurs only in T, and Q140 occurs only
in S. These star frequencies exactly use all P and Q corners.

The local roles force P side-neighbor classes `[L,R,T,R,L]`: the two R sides
are P-P, the T side is P-Q, and the two L sides are P-Q. Q has the cyclic
side-role word `[T,L,V,L,T,L,V,L]`: six public P-Q sides and two private Q-Q
sides. The exact common-side requirements are the repeated symbols in these
words.

## Exact positive realization

Use the following side lengths:

```text
P: [1, 1, t, 1, 1]
Q: [t, 1, 1, 1, t, 1, 1, 1]
t = 2 cos(40°) - 2 cos(70°) > 0
```

The P edge directions are `0°,70°,140°,210°,280°`. Their vector sum is

```text
(e0 + e280) + (e70 + e210) + t e140
= 2 cos(40°) e(-40°) + (2 cos(70°) + t)e140° = 0.
```

The Q edge directions are `0°,40°,90°,140°,180°,220°,270°,320°`. Opposite
edge vectors cancel in pairs, so Q closes. The positive edge lengths and
strictly positive turns totaling 360° give convex polygons. The Sage checker
uses exact 36th roots of unity to verify closure, every signed support
inequality, and positivity; no decimal geometry test is used.

## Minimal torus and plane tiling

For any genuine convex P/Q realization with the displayed angle words and
side aliases, the same map works: P side lengths are `(L,R,T,R,L)` and Q
side lengths are `(T,L,V,L,T,L,V,L)`, so every seam joins equal lengths. The
specific lengths above are one exact member of this entire periodic family.

The indexed seam list is retained in
[`p5q8-two-star-periodic-family-2026-11-21.sage`](p5q8-two-star-periodic-family-2026-11-21.sage).
It glues two P faces and one Q face. The nine seams pair the two P-P edges,
the two Q-Q edges, and all six P-Q edges by equal length. The checker verifies
all 18 darts occur once, six three-corner links each sum to 360°, connected
face adjacency, and Euler characteristic `6−9+3=0`. All seams reverse the
oriented face boundaries, so the quotient is an orientable compact flat
torus. Its complete universal cover is the Euclidean plane; its deck group
is a rank-two translation lattice. The lifted faces give a periodic plane
tiling for this exact P/Q pair.

This closes the specified two-star P5/Q8 design family for the aperiodicity
goal. It proves neither a general impossibility theorem nor a classification
of other angle or side-incidence schemes.

Replay:

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q8-two-star-periodic-family-2026-11-21.sage
```
