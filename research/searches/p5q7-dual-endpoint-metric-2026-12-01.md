# A four-tile witness for each endpoint order

One side-length identification realizes both native endpoint orders across sides 3 and 5 of the heptagon. Each order admits two interior-disjoint four-tile patches, with a pentagon completing each seam endpoint. Extending one order to the adjacent 140° corner of the heptagon is impossible.

## Exact repair

Index corners and sides from zero, with side i running from corner i to its successor. Keep the [November pentagon](p5q7-four-right-cross-return-2026-11-21.md) and its two arm lengths equal, and identify its former c and m lengths. Angles below are in degrees.

| Tile | Native angles | Native side lengths |
| --- | --- | --- |
| P | 90, 110, 116, 113, 111 | a, c, c, 1, a |
| Q | 140, 131, 138, 247−k, 244−k, k, k | c, 1, 1, v, c, v, c |

Across Q3–Q5, the two corners of the neighboring v side both have angle k and their outer flanks both have length c. At vertex 3 of the first Q the residual angle is 113° and the two flanks have lengths 1 and c. At vertex 4 it is 116° and the flanks have lengths c and c. These data allow P corners 3 and 2, respectively, in either seam order.

The pentagon closes with positive lengths a ≈ 1.28232 and c ≈ 0.98894. Its first side points along the positive real axis. To fix the heptagon, write z for exp(2πi/360), t for exp(ikπ/180) and define

```text
C = c(1 + z^320) + z^49 + z^91
D = z^24 + z^140
E = c z^(−40).
```

The heptagon closure equation is C + vtD + Et² = 0. The coefficient D has direction 82°. Put R = C/z^82 and S = E/z^82. After rotation by −82° and division by t, the imaginary part of closure gives

```text
Im(R+S) cos(k) + Re(S−R) sin(k) = 0.
```

Select the ray of −Re(S−R) + i Im(R+S), or its negative, with positive imaginary part. Its direction satisfies 122.8° < k < 122.9°. If w is a vector on this ray, t² = w/conjugate(w), and vt = −(C+Et²)/D points along w. All edge vectors lie in the 360th cyclotomic field. The checker verifies both positive closures, strict convexity, four distinct side lengths and absence of length 2a. Both polygons satisfy the [no-T criterion](p5q7-four-right-cross-return-2026-11-21.md#common-no-t-gate-and-two-incidence-failures): every corner other than P0 is obtuse, and the complete angle census contains no trivalent star using P0.

## Local patch and extension

For each order, glue the two v sides and place P at each endpoint in all isometries matching both whole flanks, allowing reflections. Exact separating-axis tests for all six tile pairs leave two four-tile placements in each order. The choice at the 116° corner accounts for the multiplicity because its two flanks both have length c.

Follow side 6 from Q6 to Q0 on the neighboring heptagon. In the reversed order, Q6 coincides with Q3 of the first Q. Thus P3 (113°) caps that endpoint and its incident c side must run to Q0. On P, the c side incident to P3 is side 2, whose far corner P2 is 116°. The complete angle census at Q0 (140°) allows only two 110° pentagon corners. The reversed seam therefore fails as soon as its endpoint caps and the far end of side 6 all require completion.

The [exact checker](p5q7-dual-endpoint-metric-2026-12-01.sage) reconstructs the metric and the four local placements from its angle and length equations. Run from the repository root.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-dual-endpoint-metric-2026-12-01.sage
```
