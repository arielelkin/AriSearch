# December seam-cap negative control

The [December length repair](../searches/p5q7-dual-endpoint-metric-2026-12-01.md)
has an interior-disjoint finite four-tile patch in both seam orders. The
[completed-cross argument](../searches/p5q7-dual-endpoint-chain-2026-12-01.md)
rules out one order. The control checks whether a local screen sees that
failure from the four placed polygons.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-dual-endpoint-metric-2026-12-01.sage
mise exec -- conda run --no-capture-output -n arisearch python research/discovery/smith_cap_control.py
```

The check uses Python 3.12.16 and SageMath 10.9. It has no random seed or
solver. The source checker supplies exact cyclotomic polygon coordinates
and exhausts the two orders and their interior-disjoint double-cap placements.
The control sweeps the supporting rays of all incident tiles at each
distinct patch vertex, including a tile whose edge covers that vertex.
It checks each connected uncovered sector of angle strictly between zero
and a straight angle. Every corner in the coordinate-derived inventory
has angle at least a right angle, so at most one corner can fill such a
sector. A tile meeting the point along an edge would consume a straight
angle. The test compares doubled angle directions in
`CyclotomicField(360)`, where equality identifies the underlying angle
uniquely in the interval `(0, 180°)`. Labels in integral degrees are
assigned after the exact comparison.

| Order and placement | Unfillable sectors by tile and native corner |
| --- | --- |
| Preserved, first | Base Q corner 5, nonintegral. Mate Q corner 0, 107°. |
| Preserved, second | None within the screened angle range. |
| Reversed, first | Base Q corner 5, nonintegral. Mate Q corner 0, 104°. Mate Q corner 4, nonintegral. |
| Reversed, second | Mate Q corner 0, 104°. Mate Q corner 4, nonintegral. |

Both commands completed. The 104° sector occurs at the mate's native corner
0 in the chosen coordinate order. Each reversed patch is obstructed even
if further tiles can use any isometry and partial-edge contact. The
first preserved patch also has a local obstruction. The second preserved
patch needs a geometric extension argument. The finite domain consists
of the four accepted seam-cap placements for this exact metric.
