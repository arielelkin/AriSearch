# Both double-collision pentagon pairs are untileable

**Claim.** Take either of the first two exact P/Q pairs in the
[resonant dimer certificate](../certificates/voronoi-resonant-dimer-2026-12-01.json),
given by b=a/√3 with a=15/2−√21 or a=6−√21. Neither pair tiles the
plane, allowing unrestricted isometries, partial contacts and omission of a species.
The argument establishes this only for the two specified metrics.

## Compulsory geometry

The [native reciprocal-contact calculation](../searches/voronoi-resonant-dimer-2026-12-01.py)
forces each P side 1 to mate Q side 3 in reversed endpoint order and
conversely. Two given endpoint images determine precisely one placement
whose interior lies on the opposite side. All tiles are therefore partitioned
into congruent P/Q dimers. Neither constituent can be omitted. The dimer
is a simple heptagon with interior angles 90°,120°,120°,90°,240°,120°,120°.
Its seven boundary headings are integral multiples of 30°.

At every dimer's reflex corner, a 120° sector remains to be filled.
No side-interior sector and no two native angles can fit. Its unique
neighbor must supply a single 120° corner, with the two exposed rays
matched exactly; the remote ends of the matched sides need not coincide.
Testing four possible native 120° tips and both chiralities against these
rays, then excluding interior overlaps, gives seven immediate poses.
This covers all Euclidean placements because one prescribed directed ray
fixes the rotation once the native edge and chirality are selected.

The [exact replay](../searches/resonant-dimer-single-notch-obstructions-2026-12-01.py)
roots each possible two-dimer patch. At every native vertex of the
patch it measures the union of occupied sectors, including 180° for
a vertex strictly inside another dimer side. Integer angular sectors
of 30° suffice because each successive added tile has an anchored ray.
Connected gaps of 30°, 60° and 150° are impossible with this native
angle inventory. A gap of 90° or 120° requires a single native corner;
every corner and reflected pose fitting both rays and maintaining interior
separation is tested. For overlap the algorithm uses the four convex
P/Q constituent pairs. It chooses the smallest compulsory domain
and branches over all of its placements. No conclusion is drawn from
a depth limit, a node limit or running out of small gaps.

| Relative placement (rotation/30°, reflection, native corner) | First metric | Second metric |
| --- | ---: | ---: |
| (2,1,6) | excluded, 1 node | excluded, 1 node |
| (4,0,6) | retained | retained |
| (6,0,5) | excluded, 1 node | excluded, 1 node |
| (7,1,1) | excluded, 3 nodes | excluded, 4 nodes |
| (9,0,2) | excluded, 4 nodes | excluded, 4 nodes |
| (9,1,2) | excluded, 1 node | excluded, 1 node |
| (11,0,1) | excluded, 1 node | excluded, 1 node |

Every branch of every excluded row ends with an impossible angle
or an empty compulsory domain. The search caps of four added tiles
and 100 nodes were not reached in these rejections.

## The forced group of three

Every dimer in a tiling would have the same relative notch mate, a direct
120° rotation fixing a point. Normalize the root pose by any isometry,
including a reflection. Successive mate poses are the root, its image
under this rotation and its image under the square. The cube is the identity.
This is a three-cycle. Mate cycles partition the tiling because each
dimer belongs to its own cycle. A dimer has a unique pose in this
normalization: its single reflex corner and its distinctly sized incident
edges for these metrics fix its indexing.

The checker verifies congruences, nonoverlap and the exact boundary of
each three-dimer group. After straight runs are merged the group is a
convex equiangular hexagon with alternating side lengths. Its area equals
the sum of the three dimers' areas, ensuring coverage of the entire
hexagon. In the field with u=√3+√7, the two squared side lengths are

| a | First squared length | Second squared length |
| --- | --- | --- |
| 15/2−√21 | −30u²+609 | −87u³−90u²+1752u+2163 |
| 6−√21 | −24u²+468 | −51u³−48u²+1032u+1536 |

The lengths in each row are unequal. Each putative plane tiling coarsens
to a monohedral tiling by that hexagon. No vertex can be hosted on the
interior of a side, since no sum of 120° corners equals 180°. Each vertex
therefore has three full seams and three corners. At every corner the
length switches between the two distinct values. Three switches cannot
close a cycle. Thus the supposed coarsened tiling is impossible.

## What the long-strip experiment established

For each metric the glide (7,1,1) can be iterated in both directions
as an infinite, interior-disjoint strip. Its square is a nonzero
translation. The checker verifies separation for every possible axial
translate by bounding the projection intervals, using exact ordered
algebraic arithmetic. Nonetheless two consecutive strip members already
force an angular obstruction in at most four search nodes. This separates
the existence of the strip from its extension in the plane.

**Decision.** Retire these two metrics. The cheapest discriminator for a
changed metric with the same dimer is simultaneous completion of the
small sectors on a single notch-mate patch. Its answer depends on the
metric and must be retested after any change. An additional surviving
notch mate would invalidate the particular three-cycle forcing step
and justify a new assembly test.

Status at extraction: internally verified; independent hostile review
pending.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/resonant-dimer-single-notch-obstructions-2026-12-01.py
```
