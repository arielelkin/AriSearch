# A shared pentagon at two incommensurate flat hosts

The [earlier hosted gate](p5q7-hosted-three-pentagon-cap-gate-2026-11-21.md)
used one right corner per pentagon and sought caps around a single
compulsory split. Here a single pentagon supplies corners at two
nonparallel host sides on disjoint heptagons. No row, period or seam
length equality inherited from a torus is imposed.

## Exact geometry and search domain

With (r=sqrt3>0), (a=r-x/2), and (b=rx/2), the common pentagon is

[
(0,0),quad(a,0),quad(r,b),quad(r/2,b+1/2),quad(0,b).
]

Its angles are ((90,120,90,120,120)) degrees and side lengths are
((a,x,1,1,b)), starting at vertex 0. Put a host on the outgoing side
of vertex 2. At vertex 0 try either its outgoing or incoming side.
Reflect the shared pentagon in the perpendicular arm at each right
corner to obtain the two companions. The host sides each cover one
arm of the shared pentagon and its reflected image. The side lengths
are (2) and (2a) or (2b). Their ratios are irrational for each
tested (xin{1/2,3/4,1,5/4}).

The Q angle word has two 150° entries and five 120° entries. Sweep all
21 choices of the 150° indices, both orientations independently at
the two hosts, and the four values of (x). Q native sides 0 and 3
are the first and second host respectively. On each of the four
flanking Q sides, choose a length from a native P corner that can
take its adjacent sector, with a full contact along the Q ray.
Along the P ray the shorter edge may end inside the longer when
its far corner is 90°. This is a finite design rule for the chosen
flank lengths. The caps subsequently placed can include either
species. The length of Q side 5 is determined by exact two-component
closure and must be positive. No floating-point choices or random
seeds enter the sweep.

## Patch growth and its exact limit

| First P arm | Flank words | Positive closures and five-tile seeds | Nine-tile prescribed completions | Growth nodes | Largest angularly checked patch |
| --- | ---: | ---: | ---: | ---: | ---: |
| Outgoing | 17,556 | 56 | 56 | 192 | 7 |
| Incoming | 8,124 | 56 | 55 | 524 | 8 |

A prescribed completion fills four selected corner sectors and has
pairwise disjoint interiors. The first example in each variant has
nine tiles. The independent polyhedral checker verifies one nine-tile
example and the seven- and eight-tile growth witnesses, including both
host splits and disjointness of the host polygons.

For extension, all native angles are in ({90,120,150}). At a
patch vertex, include any tile containing that point in the relative
interior of a side as an occupied 180° sector. A connected gap
smaller than 90° makes extension impossible. A gap of 90°, 120° or
150° must be filled by exactly one corner. Its two rays fix its
orientation up to the native vertex and reflection. In particular,
irregular translations or orientations outside the enumerated poses
cannot fill such a gap. The growth search uses these gaps when at
least two tiles already meet at the vertex. It chooses the smallest
domain, checks interior separation exactly, and explores every
surviving placement. A gap of at least 180° is left for later.

All 112 seed trees close. Every leaf either has a sector smaller than
90° or has an empty placement domain at a compulsory one-corner gap.
The caps of 35 nodes per seed and 22 tiles per patch were never
binding, and no leaf ran out of testable gaps. This excludes every
plane extension **containing any enumerated five-tile seed**. The
same shape pair can have other seed geometries, including different
companion or flank contacts. The finite result does not exclude
those geometries or all choices of the continuous metric.

## Period attack and restart

The intended two host lines are nonparallel, so those two lines
cannot bound a straight reflection strip. The exact period attack
also checks every nonempty subset of each of the two first
nine-tile patches and of the seven- and eight-tile growth witnesses.
A subset passes if its hull is a centrally symmetric quadrilateral
or hexagon and the hull area equals the sum of tile areas. This
tests 1,404 subsets, with a partitioned rectangle as a positive
control. No tested subset passes. This tests one specific periodic
assembly mechanism, with no inference about periodicity of other
assemblies. The closed growth trees already retire these seeds.

At the incoming-arm variant's common perpendicular-seam endpoint,
the shared P and its two reflections contribute three copies of
the same angle (alpha). For all-native-angle-at-least-90°
designs, if this topology is retained then (alpha>120°)
overlaps, and (90°<alpha<120°) leaves a positive gap
smaller than 90°. The two remaining possibilities are 90° and
120°. A next experiment can change one companion to a distinct
angle which complements the shared P corner at its host. For
example, retain one 90° + 90° host and change the other to
75° + 105°. This adds a native acute corner and changes the reflected-equal-angle premise and can enlarge the
local angular domains. Mere resampling of the four original
flank lengths is unnecessary.

SageMath 10.9, exact ordered quadratic field, deterministic loops.
Replay with assertions enabled.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-incommensurate-pentagon.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-incommensurate-pentagon-witness.sage
```
