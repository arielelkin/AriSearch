# Reopened three-length pentagon crowns

The first five anchored poses in each row of
[the original certificate](../certificates/regular-pentagon-three-length-second-coronas.json)
form the initial crown around the unit regular pentagon. We discarded all
fifteen prescribed outer poses and tested whether any first crown can
occur in a plane tiling at its exact metric. We then changed the row-4
premise to only its first anchored pose, retaining the base contact but
freeing the other four sides.

## Exact corner-fan domains

All computations use the twentieth cyclotomic field with its positive
18-degree embedding. The Q side classes, angle words, and closure metric
are as in the original certificate. At each known tile vertex, intersect
the active half-planes of each incident tile and unite their angular
sectors. This includes vertices interior to another tile's edge. An
unfilled wedge of width n can include a straight tile only if n-10 is a
sum of available corner sizes, in units of 18 degrees. The gaps where
that condition fails have a finite domain. Enumerate every ordered
partition into available corners and every rotation of each reflected
and unreflected native corner that aligns the first ray. Each corner
position is fixed, and exact convex separation filters overlap with the
patch and earlier fan tiles. Directions and geometry are exact. Certified
complex interval bounds accelerate strict comparisons and undecidable
signs fall back to exact algebraic comparison.

At each node the ring traversal picks the compulsory gap nearest the
root centroid, with deterministic ties. A plane extension, if one
exists, must contribute some enumerated fan there. Adding only an entire
fan preserves this implication. A gap with impossible angular sum or
empty geometric fan closes a node. A cap or a terminal patch with only
straight-compatible gaps is inconclusive.

| Row | First-ring tree nodes | Impossible angular sums | Maximum visited angularly admissible tile count | Outcome |
| --- | ---: | ---: | ---: | --- |
| 4 | 131 | 32 | 21 | Empty |
| 1 | 22 | 6 | 21 | Empty |
| 2 | 23 | 7 | 21 | Empty |
| 3 | 18 | 6 | 17 | Empty |

No tree reached its 300-node cap or a straight-compatible terminal
leaf. This excludes every occurrence of the four specified crowns
at their respective metrics. The large patch in the construction
below demonstrates the importance of the prescribed-ring hypothesis.
The row-3 count concerns this traversal and does not limit all finite
patches.

## Single-contact growth and period tests

For the single-contact experiment, choose the smallest compatible
fan domain among the five narrowest compulsory gaps. The
[retained growth certificate](../certificates/regular-pentagon-three-length-base-4.json)
records anchored poses, so each placement can be reconstructed without
numerical coordinates. The radius is derived by splitting all native
edges at incident vertices, canceling opposite intervals, and minimizing
point-to-segment distance from the P centroid over the exposed atoms.
The normalization is the larger prototile diameter. The radius and
coverage of the old failure wedge can be recomputed from the poses.

The period checker tries all 40 relative Q orientations for an inventory
of one P and one Q in the tested angle grid. Its directional boundary
balance is necessary independently of sliding or unequal-length overlaps.
For mixed subsets of sizes 2 through 4 in the first 32 growth poses
(including the root), it tests balance, the first 24 lexicographic
balanced subsets in each size order combined, and the 32 shortest
distinct unoriented vertex differences in each selected motif.
A candidate basis is checked by exact covolume and separating-axis
tests against every translate with potentially overlapping lattice
coordinate boxes. The verifier accepts a sheared mixed rectangle
control with T-junctions and rejects an equal-area overlapping control.

The short-period test concerns any extension containing the retained
patch. If a translation has length smaller than the patch's root
clearance, the translated root's centroid lies in the patch interior.
Some patch tile has interior intersection with the translated root,
so the translated root must itself be one of the recorded pentagons.
For every such candidate, the checker seeks a positive-area collision
between two unequal tiles from the patch and its translate. This test
assumes neither edge-to-edge contacts nor rank-two periodicity.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-three-length-crown-fans.py 4 1 2 3 --mode ring
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-three-length-crown-periods.py research/certificates/regular-pentagon-three-length-base-4.json
```

## Checkpoint outcome

The row-4 base traversal retained 161 tiles at node 200 with a root
clearance of approximately 3.946041347 times the larger tile diameter.
The prescribed six-tile core is absent. The contact-only tree was
interrupted after this checkpoint, so its exhaustion remains open.
The pose list reconstructs the exact state. The clearance recorded as
a decimal in the certificate is a display value.

The bounded cell attack on the first 32 placements found zero balanced
one-P/one-Q orientations among 40. Among 35,931 mixed subsets, 3,888
passed directional balance. The first 24 supplied 11,904 candidate
bases. None yielded a cell. Larger inventories, other motif poses,
and other bases remain open. The cell test runs separately with
`--cells-only`.

SageMath 10.9 and Python 3.12.16 were used. There is no random seed.
The exact saved branch can be resumed independently of the unexhausted
siblings using `--restart`. To regenerate the witness from the two
tiles, give `--budget 200` and a certificate output path. To search
beyond the saved leaf, use

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-three-length-crown-fans.py 4 --mode base --budget 100 --restart research/certificates/regular-pentagon-three-length-base-4.json
```

The two tests certify neither plane coverage nor shape-only forcing.

The separate patch audit verified 85 P and 76 Q, coverage of the old
failure wedge, and at least one individually compatible fan at each of
70 compulsory gaps. The five full-side neighbors are Q,Q,P,Q,Q.
All 26 signed short translations survive patch-overlap comparison.
The resulting candidate lattice should be tested on a mixed quotient.
