# A finite necessary test for covering one native side

Consider finitely many strictly convex polygonal prototiles and allow all
isometries and partial contacts. Fix a side AB of length L. Look just
outside its relative interior. Positive-length contacts subdivide AB
into a finite chain: all the relevant tiles are within a fixed bounded
distance and have disjoint interiors and a fixed minimum positive area.
Each chain interval belongs to one oriented native edge of the opposite
tile. A convex tile meets a straight boundary line in a single segment.
Tiles touching AB at a point can supply additional corners in the fan there.

Let T and H be the multisets of native corner angles (allowing arbitrary
repetitions) that sum to a full and a half turn, respectively. Their
arities are bounded by the minimum native angle. Consecutive covering
edges must have facing endpoint angles occurring together in a member
of H: the root tile occupies a flat angle. If a covering edge ends at A,
its angle there and the root angle A must occur together in T or H.
The latter possibility allows an additional flat host. If the covering
edge overruns A, its flat sector requires the root angle A to occur in
some member of H. The same conditions apply at B, and both native endpoint
orders are allowed for every covering edge.

Every edge strictly between the two extremal covering edges contributes
its whole length. A first or last edge with an overhang contributes any
length strictly between zero and its native length. Even two overhangs
on a single edge are allowed, provided its length exceeds L. For at
least two edges with a partial end, the possible total lengths thus form
the open interval between the sum of the mandatory full lengths and the
sum of all lengths. With no partial end the total is fixed. These rules
give a finite necessary test: there are at most two partial summands and
the number of remaining positive summands is bounded by L divided by the
shortest edge. There is no discretization of either overhang.

A side failing this test precludes any appearance of its species in a
plane tiling. A pass couples neither the endpoint fans to the rest of the
neighboring polygons nor the choices on adjacent sides. Hence a pass
alone provides no geometric extension.

## Fourteen fixed pairs

For the fourteen omission-resistant [Smith pairs](../discovery/smith-refinement-2026-12-01.md),
the [exact side-chain search](../searches/arbitrary-overhang-side-cover-2026-12-01.py)
finds at least one failing side for **13 pairs**. The previously checked
single-species angle exclusions then rule out a plane tiling entirely
for those 13. Only free-0-2743 passes on every side of both shapes.
The individual-side test leaves this pair undecided. The cyclic endpoint test below excludes it. The [certificate](../certificates/arbitrary-overhang-side-cover-2026-12-01.json)
lists zero-based failed indices. Four positive mixed periodic controls
pass the side test. The [corner-charge test](../searches/corner-charge-mixed-candidates-2026-12-01.md)
gives an independent obstruction for three of the thirteen.

For integer Cartesian vertices, lengths are represented as k√r with r
squarefree. Collecting like radicals decides equality. For any unequal
totals, refining integer square-root intervals decides their order. The
recursion carries the previous corner and the multiset of strictly
interior lengths. It stops extending a chain when full mandatory
summands already reach L. The facing pair is tested against *two
positions* in the angle multiset, preserving multiplicity.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/arbitrary-overhang-side-cover-2026-12-01.py
```

## Joining consecutive sides closes the last case

Retain the native angle of the opposite tile at each coincident end of a
side cover, recording a flat marker instead if the opposite edge overruns
the end. These two endpoint states are a *pair* for the same covering
chain. To join chains on consecutive sides at a root angle A, their two
extremal neighbors are distinct. A single convex neighbor sharing segments
of both root sides would overlap the root in positive area. With coincident
ends on both sides, the two ordered neighbor angles and A must fit into
three distinct slots of one half or full native star. With one overhang,
A and the opposite corner must fit in one half star. Two flat overhangs
are impossible since A is positive. Other corners between the two
neighbors are permitted in all tests. These necessary conditions apply
regardless of how far overhangs protrude.

The [cyclic checker](../searches/cyclic-side-cover-2026-12-01.py) propagates
possible split coordinates as exact points or open intervals, keeps the two
endpoint states, and closes the chain of state pairs around the root. For
free-0-2743 its six-sided species has respectively 3, 1, 4, 1, 1, 1 side
options. The five-sided species has 4, 1, 4, 4, 3. Neither list admits a
compatible circuit around the polygon. These obstructions complete the
geometric exclusion of the fourteen earlier Smith pairs. The four known
mixed controls all retain a circuit around both species. [Certificate](../certificates/cyclic-side-cover-2026-12-01.json)

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/cyclic-side-cover-2026-12-01.py
```
