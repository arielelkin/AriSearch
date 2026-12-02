# Changing the high-angle corner inventory in a hexagon pair

Fix δ = 2 arctan(√3/20). Around 120°, let A have three offsets +δ and three −δ; let B have offsets −2δ, −2δ, −δ, +δ, +2δ, +2δ in any cyclic order. For any strictly convex realization with positive side lengths, **if the pair admits a plane tiling then it also admits a doubly periodic tiling**. This statement concerns the specified value of δ.

The lower bound of 90° on the interior angles is strict. Hence every vertex has three corners, every whole side meets a whole side, and the face complex has the ordinary honeycomb combinatorics by the regular-hexagon flattening argument in the [resonant hexagon note](resonant-hexagon-corona-periods.md). Its vertices must have exactly one corner of magnitude 2δ with sign opposite the other two. Honeycomb disks have twice as many vertices as faces up to an error proportional to the boundary. Since every B supplies four such corners and every A supplies zero, both species have asymptotic face-count fraction one half in large combinatorial disks. The search leaves the individual species positions free.

The 3 A and 16 B dihedral angle words give 48 ordered pairs. For each, the checker imposes exact polygon closure on twelve independent positive real lengths. Common scaling lets each length be at least one. On a radius-two disk, 24 states per face encode species, rotation and reflection. Adjacent edges have equal lengths. Each complete vertex has exactly one large corner and the required signs; along the boundary a partial vertex has at most one large corner. A B-centered disk can fix the central native pose by dihedral coordinate symmetry.

The [certificate](../certificates/mixed-magnitude-hexagon-coronas-2026-12-01.json) records oriented four- or eight-face tori. For each torus the checker reads the native slots on opposite edges, computes its required side equalities, and checks all vertex sums directly. Any metric satisfying those equalities therefore has this periodic realization, because its Euclidean polygons glue to an oriented compact flat torus. To look for a tiling outside the list, the checker breaks at least one required equality of every supplied torus and asks for a radius-two disk. All 48 residual queries are unsatisfiable, including the angle words with no torus in the certificate. No bounded failure to find a torus contributes a negative result.

One example has A angles in offset units (−1,−1,−1,+1,+1,+1), B (−2,+1,−2,+2,−1,+2), and lengths in the certificate. Both shapes close exactly. The 37-tile radius-three patch was developed in (x,√3y) coordinates and verified for congruence, intersections, boundary and seed depth. A four-face torus has area divided by √3 equal to 20579577468303/497426285200. The independent lifted-period calculation agrees with the sum of its tile areas.

Replay from the repository root with the [checker](../searches/mixed-magnitude-hexagon-coronas-2026-12-01.py).

```sh
mise exec -- conda run --no-capture-output -n arisearch env PYTHONPATH=. python research/searches/mixed-magnitude-hexagon-coronas-2026-12-01.py
```
