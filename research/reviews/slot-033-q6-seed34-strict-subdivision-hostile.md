# Seed-34 strict side subdivision has no extension at the saved metric

**Verdict.** Certified local obstruction for the seven-face seed-34 child-1 packing. All six compulsory fills at the strict cut pack. Five leave a forbidden opening. The reflected P4 survives as an eight-face packing with support along the first four sides of tile 2, including both parts of its subdivided side. Neither compulsory cap at tile 2 P4 packs. This rules out extension of the specified parent under the ordinary angle rules. Plane tilability at this metric and other occurrences of strict subdivisions remain open. [Parent](../certificates/changed-angle-q6-double-charge-growth.json) · [Certificate](../certificates/changed-angle-q6-seed34-subdivision.json)

## Cut and full-parent audit

Let \(u_h=(\cos(h\pi/12),\sin(h\pi/12))\), and use native side numbers that start at their same-numbered corner. The P and Q angle words are \((6,7,4,11,8)\) and \((6,7,11,5,11,11,9)\). Write \(p_j,q_j\) for the corresponding native lengths. The verifier reconstructs each face from the native lengths over the algebraic reals, and checks strict convexity, the recorded pose and positive lengths. At the saved metric \(p_4<p_2<p_1<p_3\) and \(p_3\ne q_1\).

Write \(z=5\mathrm{P}2\), \(A=2\mathrm{P}3=5\mathrm{P}1\), \(E=2\mathrm{P}4\) and \(B=2\mathrm{P}0=4\mathrm{P}1\). The coordinates satisfy
\[
 A=z+p_1u_5,\qquad E=z+(p_3-p_1)u_{17},\qquad B=E+p_4u_{13}.
\]
Thus \(z\) lies strictly inside side 3 of tile 2. At \(z\), the width-4 corner of tile 5 and the width-12 side interior leave width 8 on ray 17. A tiling by finitely many compact prototiles is locally finite by the positive minimum tile area and finite maximum diameter. Its local sectors must partition the gap. A side interior requires width 12, and the corner words summing to 8 are exactly \((8)\) and \((4,4)\). The rays fix the rotation for each hand. The verifier reconstructs all six poses, checks them against the entire parent and against one another, and independently recomputes every fan at all vertices, both host endpoints and all collinear vertices on the outside and middle rays.

| Fill in angular order | Gap at tile 5 P3 on the ray-1 flank | Width at first tip on ray 21 | Gap at host endpoint \(E\) |
| --- | --- | --- | --- |
| P2 direct, P2 direct | (1,1) | 1 | (13,4) |
| P2 direct, P2 reflected | (0,2) | 10 | (13,4) |
| P2 reflected, P2 direct | (1,1) | 2 | (13,4) |
| P2 reflected, P2 reflected | (0,2) | 1 | (13,4) |
| P4 direct, rotation 23 | (1,1) | — | (13,16) |
| P4 reflected, rotation 19 | (13,13) | — | (13,4) |

A gap pair gives its starting ray and width. In the last row the two faces on ray 1 have a terminal fan at \(z+p_4u_1=7\mathrm{P}0\). Its sectors \((6,12)\) leave width 6 on ray 19. The only ordinary completion is a width-6 corner. The resulting \((6,6,12)\) star fails the double-charge test, so this is a conditional exclusion at that site. The unconditional obstruction below uses the opposite flank. The disk at \(A\) is full in all six trials. Exact ray coordinates and all ordinary terminal compositions are in the certificate.

## Minimal ordinary obstruction and comparison boundary

On ray 1, tile 5 has length \(p_2\) and tip P3 of width 11. Direct P4 meets it with another width-11 P3, at distance \(p_3\). The shorter tip against a side interior leaves width 1 in either strict order. Equality gives two width-11 tips and leaves width 2. The second P2 in a split meets the same flank with P1 of width 7 at distance \(p_1\) for the direct hand, or with P3 of width 11 at distance \(p_2\) for the reflected hand. The direct hand leaves width 1 when \(p_1>p_2\), width 6 when equal, and width 5 when \(p_1<p_2\). The reflected hand leaves width 2 identically. These two-face witnesses suffice for all five first-stage losses at the saved order.

For the reflected P4, tile 7 side 3 extends a distance \(p_3\) along ray 17. It passes through \(E\) because \(p_3>p_3-p_1>0\). This forces a width-4 search at \(E\), where the two occupied widths are 8 and 12 and the remaining wedge is from ray 13 to ray 17. Only P2 fits it, in the direct hand at rotation 0 or the reflected hand at rotation 6. The flank on ray 13 has length \(p_2\) in the direct cap and \(p_1\) in the reflected cap. In both cases \(B=E+p_4u_{13}\) lies strictly inside that cap side. At \(B\), the cap occupies the open half-plane between rays 13 and 1 counterclockwise, and tile 4 occupies the angle between rays 7 and 14. Their common open sector between rays 13 and 14 gives an interior intersection of two faces. Independent exact clipping also gives positive intersection area and a point strictly inside both faces for each cap. The overlap list contains only tile 4 for each cap.

At equality between a cap flank length and \(p_4\), the local endpoint is instead a full \((6,7,11)\) disk for the direct cap or a width-4 gap on ray 14 against \((6,7,7)\) for the reflected cap. These are local fan checks. Whole-patch feasibility at equality remains open. The strict comparison proof applies to the specified aligned incidences whenever \(p_4<p_2<p_1<p_3\).

The reflected survivor supports tile 2 on sides 0, 1 and 2 by faces/sides \((4,0),(1,4),(0,6)\), and on the two intervals of side 3 by \((5,1),(7,3)\). The verifier checks the orientation of every opposing interval and a positive-radius disk at each full corner and at the cut \(z\), whose widths are \((4,8,12)\). Side 4 is wholly exposed from \(E\) to \(B\). Both endpoint fills at \(E\) are compulsory alternatives, so the broader width-11 fan at \(B\) cannot save the branch. Neither compulsory joint contains a slide.

## Bounded periodicity attack and handoff

The eight-face survivor is the only eligible first-stage sibling. It supplies 25 candidate translations from differences of offsets of same-kind motions with equal linear part and from squares of glide reflections, identifying a vector with its negative. Over those vectors there are 300 unordered bases and 25 straight bands. No determinant matches a positive inventory bounded by six P tiles and two Q tiles. No folded band matches its area either. The independent algebraic-real replay counts all tests. These bounds neither classify periods of the metric nor test unrelated assemblies. No enclosure or other eligible sibling was reached.

The search is deterministic SageMath in the locked repository environment. It planned up to 240 anchored placements with depth 7, and consumed two placements after the six joint trials. Both commands completed. No randomized choices or timeout were used.

    mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-seed34-subdivision.sage
    mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-seed34-subdivision-check.sage

Closure retires this strict-cut occurrence at seed 34. Any future allocation seeking a related cut must change the opposed \(4\mathrm{P}1\) incidence or leave the strict length region in the comparison proof. Seed 37's four-equality locus, including its ten-face continuation, is retired by the previously verified torus. [Seed-37 torus review](slot-032-q6-seed37-four-equality-torus-hostile.md)
