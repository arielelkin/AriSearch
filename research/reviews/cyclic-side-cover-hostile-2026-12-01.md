# Independent review and one-corner proof for free-0-2743

**Verdict: valid.** The [cyclic-side test](../searches/cyclic-side-cover-2026-12-01.py)
correctly excludes free-0-2743. Its entire cyclic search can be replaced
by a contradiction at corner 3 of its hexagon, followed by exclusion of
the pentagon alone. Combined with the [independently reviewed thirteen
earlier exclusions](arbitrary-overhang-side-cover-hostile-2026-12-01.md),
this resolves all fourteen frozen pairs as untileable.

## Single-corner certificate

Use the stored coordinates and index sides from zero, with side i running
from corner i to its successor. A is the hexagon, B the pentagon. Represent
an angle by the primitive integer ray (dot, cross) of its cosine and sine.

| Tile | Native length squares in order | Native angle rays in order |
| --- | --- | --- |
| A | 20, 25, 20, 49, 10, 64 | (1,2), (−11,2), (−2,1), (1,2), (−3,1), (−1,3) |
| B | 5, 61, 25, 25, 36 | (−1,2), (−4,17), (−9,38), (0,1), (−3,4) |

All native corners exceed π/4. The [independent checker](cyclic-side-cover-hostile-2026-12-01.py)
enumerates all multisets of two through seven corners and tests their phase
and winding exactly. The only sums of π are the pairs {(−1,2),(1,2)} and
{(0,1),(0,1)}. A root corner can be overhung by a neighboring straight side
only when it belongs to a sum of π. When two native tips coincide they must
share either a π or 2π star.

1. **Side A2 must be overhung at corner 3.** Its starting corner (−2,1)
   belongs to no π star, so that endpoint is flush. If its other endpoint
   were flush, all contributing edges would be whole and sum to 2√5. The
   only possibilities are one edge A0 or A2, or two copies of B0. Neither
   tip of A0 or A2 can share a star with (−2,1), as the finite angle inventory
   verifies. For two B0 edges their tips at the split would both be chosen
   from {(−1,2),(−4,17)}. No π star contains two such occurrences. Thus all
   covers require a proper overhang at the end of A2.
2. **Side A3 must also be overhung at corner 3.** Its ending corner (−3,1)
   occurs in no π star. If both endpoints were flush then whole edges sum
   to 7. The squarefree parts of all lengths are drawn from {1,5,10,61}.
   Their square roots are rationally linearly independent. Positive terms
   summing to 7 must all be integer lengths. These have minimum 5, so the
   unique possibility is A3 itself. At its ending corner (−3,1) neither
   tip of A3 can be the neighbor. The only non-root corner rays that can
   accompany (−3,1) are (−1,3) and (0,1).
3. **Corner 3 cannot have both overhangs.** A neighbor covering positive
   segments of both noncollinear root edges would contain, by convexity,
   a positive-area triangle inside the root. Thus the two neighbors are
   distinct. Each overhang gives a straight angle at the root corner, and
   their combined angles plus the positive root corner exceed 2π.
4. **B alone cannot tile.** Every π or 2π star containing its native
   corner (−4,17) includes an angle absent from B. Every occurrence of B
   requires that corner to be completed.

## Hostile check of the cyclic criterion

At a root corner two flush endpoint states specify two occurrences of native
neighbor angles. They must occur with the root angle in a half- or full-star.
For a single overhang the opposite native neighbor and the root angle must
occur in a half-star. The convexity argument in step 3 prevents accidentally
counting the same tile twice. The necessary test allows other incident
corners. It includes both orientations of each edge and never restricts
the amount of overhang to discrete samples.

The independent checker enumerates finite ordered chains, subtracts exact
lengths of entire edges, and compares any residual against the sum of the
strictly partial endpoint lengths. At most two edges of a chain are partial,
and every full edge is at least √5. This gives a finite enumeration for
every root side. It recovers the eleven published side-option counts and
finds four single-corner failures on A (0,3,4,5) and two on B (0,3).
For instance, B corner 0 has root angle (−1,2), a compulsory outgoing
overhang and incoming state either overhang or (−3,4). Its only possible
half-star partner is (1,2), excluding both alternatives.

No material defect was found. The proof does not prohibit either flat
junctions or reflections and makes no wider assertion about other polygons.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/cyclic-side-cover-hostile-2026-12-01.py
```
