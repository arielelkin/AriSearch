# A reversed heptagon seam cannot join both prescribed cross ports

The [four-right construction](p5q7-four-right-cross-return-2026-11-21.md)
uses edge-to-edge contacts. Number vertices and sides from zero, with
side i running from vertex i to its successor. P has angle word
`(90°, A, B, D, C)` and side word `(a, c, m, d, a)`. Each four-P
cross uses the right corners at P0. The outer tips of its arms use
P1 and P4. A heptagon has side word `(c, d, d, v, m, v, c)`.
Its prescribed ports Q0 and Q2 cap the two-P arm tips P1 and P4,
respectively. All angles other than P0 are strictly obtuse. Write
X, Y, Z, W for the angles at Q3, Q4, Q5, Q6.

## Near endpoints

Read a join between side 3 of the first Q and side 5 of the second Q
along side 3. Completing its endpoints with one P each gives these
requirements. Each pair of flank lengths is unordered, so reflected P
placements are included.

| Endpoint order | First angle sum and flanks | Second angle sum and flanks |
| --- | --- | --- |
| Preserved | X + Z, (d,m) | Y + W, (m,c) |
| Reversed | X + W, (d,c) | Y + Z, (m,m) |

With distinct length labels, neither species has a corner between two
m sides. This excludes the reversed join at its second endpoint
independently of the angle values.

As a repair, identify m with c and retain distinct a, c, d and v.
The (d,c) flanks now select P3 and the (c,c) flanks select P2.
All four endpoint angle sums close exactly when Z = W,
X + Z = 360° − D, and Y + Z = 360° − B. For B = 116° and
D = 113°, the four angles are therefore
`(247° − k, 244° − k, k, k)`. These equations account for the two
local alignment choices at their shared seam. Whether either choice
continues to the two crosses requires the neighboring endpoints too.

## One side beyond the join

Consider the reversed pair at its outer endpoint Q3–Q6. Two strictly
obtuse Q corners leave less than 180° and every tile corner is at least
90°. The remaining sector therefore has exactly one genuine tile corner
in an edge-to-edge tiling. Denote the two heptagons by L and R, with L3
meeting R6. The two sides of the filler there must reach L2 along
side 2 of L and R0 along side 6 of R. Full-side mating makes the far
ends coincide. The cross at L2 prescribes a P4 tip with its non-arm
side 3 running to L3. The cross at R0 prescribes a P1 tip with its
non-arm side 1 running to R6. Thus one P corner would have to be
incident to both side 3 (vertices 3 and 4) and side 1 (vertices 1 and
2). They are disjoint. Reflection preserves the incidence contradiction.

This proof works for arbitrary positive lengths and angles preserving the
stated edge-to-edge and cross-port roles, including additional equalities
between c, m and d. For the m=c repair there is also a direct check:
the filler at L3–R6 is P3. Its flank toward R0 is side 2, which ends
at P2. The R0 cross requires P1 at that location. Even if angles are
varied to make P1 and P2 equal in size, only P1 has the required
adjacent right arm.

The reversed state consequently fails any coupled patch that includes
both of those prescribed cross ports. This local conclusion also
applies if the rest of the patch boundary is left open. To exclude
a reversed seam everywhere in a particular unrestricted tiling,
one additionally needs a metric or incidence argument forcing L2 and
R0 to perform these roles there. The incidence argument above does
not assert that every heptagon in every design must cap two crosses.
