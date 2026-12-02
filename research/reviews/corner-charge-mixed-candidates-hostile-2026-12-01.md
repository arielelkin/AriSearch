# Independent review of the fourteen mixed-pair corner-charge tests

**Verdict: valid.** The exact native-angle charge criterion excludes a plane
tiling for free-0-578, free-0-1306 and free-0-2228. It gives no conclusion
about existence for the other eleven. The [producer](../searches/corner-charge-mixed-candidates-2026-12-01.py)
and [certificate](../certificates/corner-charge-mixed-candidates-2026-12-01.json)
use nonnegative star charges. Strict positivity of star charges is unnecessary.

## Independent finite test

The [checker](corner-charge-mixed-candidates-hostile-2026-12-01.py) reads
the frozen source polygons, rederives each native angle from its integer
dot and cross products, and checks that every angle is strictly between
π/4 and π. It enumerates **every angle multiset of arity two through seven**
with repetition. One angle cannot sum to π or 2π, and eight or more exceed
2π. Octant bounds give an interval of width less than 2π for each sum. The
real sign of an exactly real Gaussian-integer product then identifies its
unique multiple of π within the interval. This checks the winding and
endpoint cases independently of the producer's recursive traversal. The
Parma Polyhedra Library decides feasibility over the reals with exact rational
arithmetic. The checker verifies every saved rational charge directly against
its independently generated stars and two native words.

All fourteen star counts and decisions agree. The three winners have seven,
eleven and twelve possible star multisets in the order listed above. For
each winner all star sums are nonnegative and each tile total is at most −1.
The eleven infeasibility decisions concern this charge system only.

## Global inference and attempted counterexamples

An interior vertex with native corners may have at most one incident tile
whose edge interior contains the vertex. If that tile occurs, the native
angles sum to π; otherwise they sum to 2π. Place charge only at native
corners. A contact along overlapping edges with no native corner contributes
zero. Reflections preserve angles. Repeated corners, mixed or single-species
stars, and partial-side contacts are all allowed in the inventory.

Suppose a plane tiling exists, and select all tiles meeting the closed disk
of radius R. Write D for the maximum tile diameter, m for the minimum tile
area, M for the maximum tile area and K for the maximum absolute sum of the
individual corner-charge magnitudes of a tile. Disjoint interiors and these
bounds give local finiteness. At least πR²/M tiles are selected, so their
total charge is at most −πR²/M. At every corner in the disk all incident
tiles were selected and the star charge is nonnegative. Every selected tile
contributing any corner outside the disk lies entirely in the annulus from
R−D to R+D for R>D: use its point outside the disk for the inner bound,
and its point in the disk for the outer bound. Disjoint interiors bound
the number of such tiles by 4πRD/m. Their outside corners contribute at
least −K times that number. The conflicting bounds are impossible for
large R. This argument also treats stars with charge zero and arbitrarily
sparse occurrence of either species.

No material defect or missing tiling case was found. The calculation
classifies the frozen fourteen under this single necessary condition.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/corner-charge-mixed-candidates-hostile-2026-12-01.py
```
