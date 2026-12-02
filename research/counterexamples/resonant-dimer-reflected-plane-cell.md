# Four-dimer periodic cell at the square-hole metric

The resonant pentagon pair at (a=(15-5\sqrt3)/2) has a doubly periodic
tiling using four copies of each pentagon per cell. The tiling contains
the reflected notch seed (B=(7,1,1)). This retires this exact pair as
an aperiodic candidate for every choice of seed. It resolves the
square-hole metric only.

## Exact coordinates

Put (r=\sqrt3), (b=a/r), and (c=15r/2). Starting at the origin,
take successive partial sums of these two closed edge walks, omitting the
repeated endpoint:

| Polygon | Directed edge vectors |
| --- | --- |
| (P) | ((-3-6b,0), (3,-5r), (3b,-a), (3b,a), (0,5r)) |
| (Q_0) | ((-a,ar),(-15+2a,0),(0,-5r),(9,-r),(6-a,(6-a)r)) |

Number vertices from zero. Rotate (Q_0) through (120^\circ) and translate
so that (Q_3=P_2). Then (Q_4=P_1) and the interiors are opposite
across this seam. Use the resulting fixed (P,Q) pair as the base
dimer. For each pose ((k,f,t)), reflect across the horizontal axis if
(f=1), rotate through (30k^\circ), then translate by (t). Apply
that pose to both pentagons of the base dimer.

| (k) | (f) | (t) |
| ---: | ---: | --- |
| 0 | 0 | ((0,0)) |
| 7 | 1 | ((c,-15/2)) |
| 6 | 0 | ((c+45/2,c-45/2)) |
| 1 | 1 | ((45/2,c-15)) |

Repeat these poses over the integer lattice on
[
U=(c-15/2,-c-15/2),\qquad V=(2c+15,2c-15).
]
The seed mate is the second pose translated by (-V). Its native vertex
1 falls at the root dimer reflex vertex 4 in the outline
((P_0,Q_0,Q_1,Q_2,P_2,P_3,P_4)), where the (Q_j) here denote
vertices of the placed pentagon (Q). Squaring the seed isometry gives
the translation (U).

## Exact coverage check

The [standalone verifier](../reviews/resonant-dimer-reflected-plane-cell-check.py)
reconstructs the native walks and poses over (mathbb Q(\sqrt3)).
It verifies strict convexity, the dimer seam and the seed isometry.
For each of the eight pentagon representatives both projected lattice
coordinates lie in ([-1,2]). A shift outside ([-3,3]^2) is therefore
separated in at least one lattice coordinate. Of the remaining ordered
pairs and shifts, 48 survive the projected interval separation test.
Each has an exact supporting-side separation. Thus the images of the
eight closed pentagons on the lattice torus have disjoint interiors.
Their areas sum to (900=det(U,V)), so the complement has zero area.
It is open because the images are compact, and every nonempty open
subset of this torus has positive area. The complement is empty.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/resonant-dimer-reflected-plane-cell-check.py
```

## How the cell was found

The [exact fan search](../searches/resonant-dimer-reflected-two-bank.py)
enumerates the seven permissible immediate notch mates of the seed
mate, reusing an existing pose if required. None of the seven gives
such a return for this seed. At an exposed corner gap the dimer angles
are (90^\circ,120^\circ,240^\circ); a side interior contributes
(180^\circ). It enumerates complete ordered corner fans only where
a straight contributor cannot fit. An anchored ray fixes rotation once
chirality and native corner are chosen. Angles and collisions are exact.
The search prioritizes gaps on either original dimer and independently
checks exposed edge intervals. Its domain uses caps of 550 nodes and 22
dimers. Neither cap was reached in the retained run. The two successful
successor branches stop at their first burial witnesses.

| Successor | Search nodes | Retained outcome |
| --- | ---: | --- |
| (2,1,6) | 1 | Angular obstruction |
| (4,0,6) | 27 | 20 terminal angular obstructions |
| (6,0,5) | 1 | Angular obstruction |
| (7,1,1) | 15 | 10 dimers bury both original dimers |
| (9,0,2) | 18 | 11 dimers bury both original dimers |
| (9,1,2) | 1 | Angular obstruction |
| (11,0,1) | 1 | Angular obstruction |

The [retained search certificate](../certificates/resonant-dimer-reflected-two-bank.json)
lists both positive patches and terminal sectors. A separate
[burial and period audit](../reviews/resonant-dimer-reflected-two-bank-check.py)
checks the two patches with convex projection overlap, interval coverage
and exact tangent-sector tests at all native vertices and side
breakpoints of the original dimers, including seam endpoints. The
10-dimer patch has six distinct axial orbits. Its 74 ordered axial
translate checks give zero conflicts after identical poses are merged.
Its transverse fold merges those six orbits to four dimer representatives.
A dimer-level lattice audit checked 24 potentially incident ordered
dimer pairs and shifts. The 11-dimer direct-successor patch has 18
ordered axial conflicts among 102 tests. The plane witness uses the
first patch.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/resonant-dimer-reflected-two-bank.py --nodes 550 --dimers 22 --root-first --out research/certificates/resonant-dimer-reflected-two-bank.json
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/resonant-dimer-reflected-two-bank-check.py
```
