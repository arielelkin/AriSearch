# A complete cross selects one of the two Q seam orders

This argument applies to the [exact length repair](p5q7-dual-endpoint-metric-2026-12-01.sage)
with side words P = (a,c,c,d,a), Q = (c,d,d,v,c,v,c). Subscripts denote
native vertices, and side i joins vertices i and i+1 cyclically.
Both seam orders identify Q side 3 with side 5 of a second Q.
The order called *preserved* maps the second tile's Q5 to the first
tile's Q3. The *reversed* order maps its Q6 to the first tile's Q3.
All arguments allow reflected copies.

## Identify the tile on side 6 from its two ends

In degrees the P angles are (90,110,116,113,111) and the Q angles
are (140,131,138,247−k,244−k,k,k), with 122.5 < k < 123.
The only trivalent angle multisets, with indices retained, are

| P corners | Q corners |
| --- | --- |
| P1, P1 | Q0 |
| P2, P3 | Q1 |
| P4, P4 | Q2 |
| P2 | Q4, Q5 or Q4, Q6 |
| P3 | Q3, Q5 or Q3, Q6 |

This census follows by adding triples with repetition. Each sum has
the form b + nk with integer b and n. A nonconstant sum can equal
360 only when its two values at 122.5 and 123 strictly straddle 360.
All angles exceed 90° except P0. The four-right and full-side
conclusions follow from the [no-T argument](p5q7-four-right-cross-return-2026-11-21.md#common-no-t-gate-and-two-incidence-failures),
since P has two a arms, no side is 2a and no trivalent star uses P0.

At Q0 the tile along side 6 must have its P1 corner on Q0. Its
two incident sides have lengths a and c. Only P side 1 matches Q
side 6, whose length is c. Its other endpoint therefore puts P2 on Q6.
A reversed Q seam instead puts Q3 against Q6 and requires P3 there
because (247−k) + k + 113 = 360. The same side-6 neighbor would
have to place two different P angles, 116° and 113°, at Q6.

Equivalently, start with the P3 cap at the reversed seam. Its
c flank is side 2, which runs to P2, and lands P2 on Q0.
The remaining sector at Q0 is 360° − 140° − 116° = 104°.
No single corner has this angle and any two sum to at least 180°.
This obstructs completion of even a neighborhood of Q0. A finite
patch can leave that sector open at its outer boundary. Inside a
completed pair of neighboring crosses the reversed state has no
extension. Consequently the requested two-by-two patch cannot
exhibit both orders at completed ports for this metric.

## What becomes of the chain translation

The native directions of Q sides 3 and 5 are 24° + k and 140° + k.
Before the cross is completed, the reversed order maps side 5 to
the negative of side 3 by an orientation-preserving rotation
through 64°. Two such steps would turn through 128°. The preserved
order uses an orientation-reversing isometry g. These give distinct
two-step linear maps at the level of unconstrained isometries.

In a plane tiling the 104° obstruction selects the preserved order.
Only Q has length v, and the census excludes side 3 against side 3
and side 5 against side 5 in either order. The isometry g is unique:
the ordered endpoints and the exterior half-plane of the base tile
specify the neighboring copy. Its square is a translation. If its
square were the identity, g would exchange both native seam sides
between two copies. Their intersection would contain two nonparallel
segments and hence their positive-area convex hull, contrary to
disjoint interiors.

Thus every Q chain advances by the same nonzero translation length
after two steps. The [parallel-chain argument](p5q7-four-right-cross-return-2026-11-21.md#deterministic-q-chains-force-a-period-if-there-is-a-tiling)
applies directly. Connecting the two seam midpoints through the
interior of each tile gives a proper embedded line in a bounded strip
parallel to its two-step translation. Lines on different chains are
disjoint, which forces parallel strip directions. Taking a common
sign for their equal translation lengths gives a single translation
permuting all Q copies.

Every P1 belongs to a Q0 star. On either specified Q0 flank the
P neighbor uses side 1 with P1 at Q0. The side endpoints and exterior
half-plane determine that P copy even when reflections are allowed.
The common Q translation therefore permutes all P copies as well.
This excludes the repaired metric as an aperiodic pair regardless of
whether it has a plane tiling. The argument leaves other side words,
cross roles and polygon pairs open.
