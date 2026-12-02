# Mixed hexagon coronas with resonant angles

Let δ = 2 arctan(√3/20). Each hexagon A has three angles 120°−δ and three 120°+δ. Each B has three angles 120°−2δ and three 120°+2δ. The least angle exceeds 90°, so a straight-side junction is impossible, every vertex in a plane tiling is trivalent, and edges meet whole edges. The only triples summing to 360° have two A angles of the same sign and one B angle of the opposite sign. Thus every tiling uses both species.

Replace every hexagon in such a tiling with a unit regular hexagon, keeping the gluing. The resulting plane complex is flat even at the vertices. Its metric is complete because the change on each of the two compact prototiles has a uniform bi-Lipschitz bound, using a fan triangulation from each centroid. Its development is therefore the regular honeycomb. In its triangular dual, exactly one vertex of each elementary triangle is B. Across an edge, opposite triangle tips must have identical species because their triangle sums are both one. These steps generate an index-three sublattice and hence force the three-color species pattern, with B on one class.

For each native edge record its length class and the signs of its endpoints, reversing the sign convention for B. On the fixed species pattern, matching both endpoint signs and the length class across an edge is necessary and sufficient for the two faces to glue and for the three angles at every completed vertex to sum to 360°. A periodic assignment of these oriented faces to a honeycomb torus therefore defines a compact oriented flat torus for any strict convex realization with the indicated angles and side lengths. Its developed universal cover tiles doubly periodically.

## Obstruction for arbitrary side lengths

For every 0 < δ < 15°, and every choice of strictly convex hexagons with the angle multiplicities specified above, the existence of a plane tiling implies a periodic tiling. The argument above uses only the angle range. The following finite obstruction covers arbitrary positive real side lengths.

Each angle word has three dihedral representatives. For each of the nine pairs, the [seam certificate](../certificates/resonant-hexagon-all-metrics-2026-12-01.json) lists sets of equalities among the twelve native sides and an associated translation quotient. The [checker](../searches/resonant-hexagon-all-metrics-2026-12-01.py) first gives each equality component its own label and solves each specified torus. This verifies that any actual side lengths satisfying the listed equalities support that torus whenever the two polygons exist. Next the checker requires a B-centered disk of radius two and simultaneously breaks every listed torus by at least one disequality in its set. It treats all twelve side labels as free integers used only in equality comparisons. The residual problem is unsatisfiable in all nine cases. Both orientations of each native polygon are available. The B-centered disk gauge uses only dihedral symmetry of the combinatorial honeycomb.

Eight word pairs need no polygon closure information. For the case with both sign words alternating, the even edge headings of each polygon form a regular triple spaced 120° apart. The odd headings form another such triple, rotated from the first by 60°±δ or 60°±2δ. The two sets have no parallel directions in the stated open range. Within one triple the vector sum vanishes exactly when its three lengths coincide. If any two lengths coincide, the resultant points along the remaining heading or vanishes, by subtracting a common multiple of the sum of all three unit vectors. Closure makes the two parity resultants opposite. Consequently equal lengths across an entire parity triple force equality across the other, and a repeated length within each parity forces both triples constant. Those are the only metric constraints used.

```sh
mise exec -- conda run --no-capture-output -n arisearch env PYTHONPATH=. python research/searches/resonant-hexagon-all-metrics-2026-12-01.py
```

## Finite template

Number the six edges from 0 to 5. The even A edges have distinct length classes 0, 2, 4. The three odd A edges have arbitrary equalities amongst themselves and differ from the even classes. The six B edges are a permutation of 0, 0, 2, 2, 4, 4. All unspecified equalities are excluded. Both species may be reflected. Rotating A two steps preserves the edge roles up to renaming the even labels and rotating odd classes. Choosing the dihedral representative of the B angle word loses no cases because all B edge label orders are included.

The 8 A angle representatives, 3 B angle representatives, 5 partitions of the odd A slots, and 90 B edge orders give 10,800 enumerated profiles, with possible redundancy. A complete orientation search on B-centered honeycomb disks and on translation quotients gives the following counts.

| First decisive test | Profiles |
| --- | ---: |
| No radius-one disk | 10,558 |
| Radius one exists, radius two impossible | 126 |
| Radius two exists, index-three torus | 40 |
| Radius two exists, index-six torus after index three fails | 76 |

The disk search fixes the origin's native orientation by the dihedral symmetry of the honeycomb. Torus searches leave the origin free. Every profile in this finite template that can tile admits a period for every geometric realization. The counts include profiles for which positive closed polygons may not exist, since geometric feasibility is unnecessary for this implication.

## A concrete corona

Take A offsets in cyclic order (−1,−1,−1,1,1,1), B offsets (−2,−2,−2,2,2,2), and side labels (0,1,2,3,4,5) and (4,4,2,0,0,2). Assign classes 0 through 5 the respective lengths 35057305038/43691201879, 427603533/108414893, 170872000/108414893, 1, 2, 3. In coordinates (x,√3y), the unit rotation by δ is (397/403,40/403). Exact edge-vector addition verifies closure for both shapes. Developing the 19 faces in the B-centered radius-two disk and checking their polygon intersections and boundary gives seed depth two. The six-face torus contains four A and two B faces. Developing a lifted chart verifies two independent translation vectors and the exact equality of their parallelogram area to four A areas plus two B areas.

The [certificate](../certificates/resonant-hexagon-corona-2026-12-01.json) records the lengths, exact geometric patch audit, face orientations on the disk and torus, and the census. Replay the [search](../searches/resonant-hexagon-corona-2026-12-01.py) from the repository root.

```sh
mise exec -- conda run --no-capture-output -n arisearch env PYTHONPATH=. python research/searches/resonant-hexagon-corona-2026-12-01.py
```
