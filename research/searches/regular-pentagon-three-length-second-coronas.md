# Four second coronas around a regular pentagon

Four strictly convex three-length hexagons can each surround a unit regular pentagon with five copies, then close a second layer containing both species. The resulting 21-tile disks each contain 11 pentagons and 10 hexagons, with the central pentagon and its five immediate hexagon neighbors buried. Every one of these four **specific second coronas** then fails a forced extension. The fourth pair has the four-tile periodic cell verified below.

The earlier two-length models failed as soon as one prescribed base was attached to the pentagon. The redesign changes both the hexagon angle order and the metric on its three outer edges. Let the Q base have unit length, its two flanks have common length B, and one outer edge have a new length C; the remaining two outer edges are unit. Write angles in units of 18°, starting at the tail of the base. The row-specific headings determine the three edge-vector sums U, V, W for the unit, B and C classes. The exact equation U + B V + C W = 0 uniquely gives the cited metric. The [checker](regular-pentagon-three-length-second-coronas.py) solves it in the twentieth cyclotomic field and verifies strict convexity and three distinct positive lengths.

| Q angle word | Side classes from the base | B, C approximately | Q corner impossible in Q alone | Stable side profiles | Nodes to exclude this second corona |
| --- | --- | --- | ---: | ---: | ---: |
| 5,9,5,4,8,9 | 1,B,C,1,1,B | 0.851, 2.236 | 162° | 134 | 2 |
| 5,9,5,8,4,9 | 1,B,1,1,C,B | 0.526, 1.236 | 162° | 134 | 3 |
| 5,9,9,8,4,5 | 1,B,1,1,C,B | 2.227, 4.236 | 162° | 308 | 2 |
| 7,7,7,4,8,7 | 1,B,C,1,1,B | 0.526, 1.618 | 126° | 138 | 2 |

The regular pentagon cannot tile alone because its sole angle is 108°. For each Q, the listed angle occurs in neither a 180° nor a 360° sum of Q corners. The [reciprocal side-cover filter](sliding-pentagon-reciprocal-covers-2026-12-01.py) leaves profiles at every one of the eleven indexed sides in every case, allowing continuous partial contacts.

The [anchored-pose certificate](../certificates/regular-pentagon-three-length-second-coronas.json) gives exact placements as rotations through multiples of 18°, reflections and displacements aligning specified earlier vertices. Pairwise convex separation verifies disjoint interiors. The outer boundary is a single simple circuit of 35 atomic intervals. Exact sectors at every vertex of the six buried tiles establish their interior status; the audit includes vertices of other tiles falling inside a native edge. Every exterior angular gap still admits a sum of available native angles, possibly together with a straight angle.

The decisive next test is to fill one whole exposed angular gap by geometrically compatible copies. The [complete-fan checker](../reviews/regular-pentagon-two-length-crown-full-fans.py) selects gaps that cannot contain a straight angle, tries all ordered sequences of native corners, includes reflections and rejects overlapping interiors. Starting with the chosen 21-tile disks it exhausts all four trees well below the 1,200-node bound. The obstruction uses the specific placements of the outer fifteen tiles. Even the five-hexagon first corona might have another second layer.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-three-length-second-coronas.py
```

## Fourth metric periodic escape

Starting from one prescribed P–Q base with the other four P sides free produces a different first corona. Its central pentagon touches one pentagon and four hexagons. A [101-tile certificate](../certificates/regular-pentagon-three-length-fourth-deep-base.json) has 59 P and 42 Q. With all point contacts included in adjacency, the central P has graph distance four from tiles touching the exterior. There are 54 buried tiles, 27 of each species. Both a P and a Q attain depth four. Exact directional counts give 44 outer gaps of 126°, 10 of 144° and 43 of 252°.

The first four recorded poses cover a translation torus with two copies of each tile. For z = exp(πi/10), the independent periods are 2 + z⁴ − z⁶ and (6 − 7z² − 2z⁴ − 9z⁶)/5. The [independent checker](regular-pentagon-three-length-deep-base-check.py) reconstructs the fourth metric from its native edge-vector equations, checks the cell area against the lattice determinant and tests disjoint interiors for every lattice translate whose coordinate bounds can meet, including translates of each tile against itself. This retires the fourth metric for the aperiodicity problem. The [first independent extraction](../reviews/slot-003-crown-and-dimer-hostile-2026-12-01.md) gives another root-indexed certificate. The earlier conclusion that all four global cases remained open applied before this test.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-three-length-deep-base-check.py
```
