# The two Smith control angle-word pairs force a periodic escape

**Finite, computer-assisted lemma (2026-12-01).** Fix either of the
following pairs of *cyclic angle words*. Take exactly the words of the
octagon/pentagon in `_VORONOI` of the
[first control](../discovery/smith_refinement_controls.py), or of the two
hexagons in `_POLYGONS` of the [transfer control](../discovery/smith_transfer_control.py).
Use any closed strictly convex realizations of these two words, with arbitrary
positive real side lengths and scaling. If the polygons tile the plane
under the unrestricted rules, they also admit a doubly periodic tiling.
The conclusion includes realizations using a different arrangement of
contacts from the reference tiling. The two fixed pairs of angle words
are the domain of the lemma.

## From native angles to finite side constraints

Index the corners of each polygon counterclockwise, taking side i from
corner i to the next. In the certificate the second polygon's indices are
offset by the number of corners of the first. The exact integer dot and
cross products of the rays at each corner encode its interior angle.
Multiplication of these complex integers adds angles. Counting crossings
of the positive real axis keeps track of winding number. Five copies of
each individual angle exceed a complete turn, so at most four native
corners can occur at a point. The enumeration permits repetitions.

No sum of native corners is a straight angle for either pair. An endpoint
in the interior of a native side would require such a sum in its
complementary half-plane. Thus all positive contacts are whole native
edges of both tiles in any plane tiling. All admitted native vertex angle
multisets are triples, and every triple mixes species. Both species
therefore appear and every native corner must occur at some star.

Represent the exact equality relation among all native side lengths by
a partition of side indices. Each oriented star is a cyclic list of three
corner indices and one chirality sign per corner. Its flanking native
side pairs must be equal. The algorithm branches on a corner whose
possible stars each require a new equality. It adds the equations of one
such star at a time. Every extension of a partial partition arising in
a real tiling satisfies at least one branch. When all corners have an
available star, it enumerates all coarsenings of the resulting partition,
thereby including accidental equalities as well. This gives a finite
superset of all realizable equality partitions.

## Two neighboring junctions have to coexist

In a surviving star, suppose the sectors for tiles X,Y meet along a
whole edge, in that counterclockwise order at the first endpoint. At
the far endpoint, the sectors Y,X occur consecutively in opposite
order. Their chirality signs stay the same, and each corner index moves
to the far tip of its incident side. Remove a star if any of its three
required far pairs has no occurrence in any remaining star. Iterate to
stability. No star appearing in an actual tiling is removed, by induction
on the deletion round. At stability discard a partition if any native
corner has no star.

The reference torus is recovered independently of the star elimination:
each translated side common to two faces is identified by its endpoint
residue and displacement vector, permitting opposite traversal. The exact
area, congruence and overlap verifier also establishes the original
periodic cell. Its nontrivial seam equalities are part of the certificate.

| Word sizes | Indexed star multisets | Partitions covering all corners | Far-end survivors | Survivors missing any reference equality |
| --- | ---: | ---: | ---: | ---: |
| 8 and 5 | 8 | 1,024 | 877 | 674, all missing only sides 0=4 |
| 6 and 6 | 4 | 4,352 | 4,140 | 0 |

For the octagon, its native edge directions come in antiparallel opposite
pairs, as seen directly from the reference coordinates. All surviving
partitions make opposite sides i and i+4 equal for i=1,2,3 through the
reference seam equations. In vector closure the six associated vectors
cancel, leaving the two antiparallel sides 0 and 4 equal in length.
Thus the octagon exception in the table cannot actually miss 0=4.

Each potentially plane-tiling metric consequently supports all reference
seam equalities. Glue the deformed polygons by the same native edge
identifications and face orientations as in the reference torus.
Matched edges have equal lengths. The cyclic vertex links are unchanged
and each sums to a complete turn by the fixed angle words. This produces
a compact orientable flat surface with the original torus topology.
Its universal cover is the Euclidean plane; the deck lattice consists
of two independent translations. The lifted polygons therefore provide a
periodic plane tiling for each such metric.

The [enumerator](../searches/neighbor-star-metric-closure-2026-12-01.py)
uses only integer computations and set operations for the star test and
the existing exact verifier for the source periodic cells. Replay at the
repository root and compare the emitted [certificate](../certificates/neighbor-star-metric-closure-2026-12-01.json).

```sh
mise exec -- conda run --no-capture-output -n arisearch env PYTHONPATH=. python research/searches/neighbor-star-metric-closure-2026-12-01.py
```

An independent clockwise-wedge SAT computation reproduces the partition consequences and checks the geometric implications. [Hostile review](../reviews/voronoi-angle-word-pair-neighbor-hostile-2026-12-01.md)
