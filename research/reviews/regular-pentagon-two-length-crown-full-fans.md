# Independent complete-fan check of two prescribed crowns

For each of the two supplied exact hexagons, the fivefold prescribed crown is impossible in a plane tiling. For each shape, even attaching just one of these hexagons in its prescribed base pose across a regular pentagon edge leads to a finite contradiction. These exclusions concern the indicated placements.

The [independent checker](regular-pentagon-two-length-crown-full-fans.py) rebuilds the two polygons in the twentieth cyclotomic field. A closed half-plane test at each vertex gives the occupied subset of the twenty open 18° directional intervals. The checker selects a remaining gap for which a 180° straight-through tile is impossible, enumerates every complete ordered fan of native corners, and rejects intersections by exact convex separation. Unit rotations and both reflected poses are included. For any legal extension, all incoming corners that fill this sector occur in one enumerated fan. The checker asserts that every leaf closes and its 1,200-node limit remains unspent.

| Angle word | Prescribed pentagon with five hexagons | Prescribed pentagon with one hexagon |
| --- | ---: | ---: |
| 5,9,4,8,9,5 | 9 nodes | 33 nodes |
| 5,9,4,9,5,8 | 11 nodes | 19 nodes |

Changing how the four other central edges are filled cannot rescue this particular base pose. Changing outer lengths or the chosen base can alter the obstruction. The underlying [search](../searches/regular-pentagon-two-length-hexagon-coronas.md) also considers other metrics and records its sampling scope.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/regular-pentagon-two-length-crown-full-fans.py
```
