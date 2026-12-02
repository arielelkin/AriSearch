# Independent review of periodic escape for two fixed angle-word pairs

**Verdict: valid.** The [fixed-angle theorem](../lemmas/voronoi-angle-word-pair-neighbor-closure.md)
allows arbitrary strictly convex realizations of the cyclic angle words
of each of the two Voronoi controls. Conditional on the existence of an
unrestricted plane tiling, those shapes admit a rank-two periodic tiling.
The local input is a plane tiling, with no reference corona assumed.

## Independent finite checks

The [independent checker](voronoi-angle-word-pair-neighbor-hostile-2026-12-01.py)
uses the original integer coordinates. The dot and cross products at each
corner put its angle strictly between π/4 and π. The finite domain includes
all unordered indexed multisets of arities 2 through 7 with repetition.
Computing their integer complex products and separating possible windings
with exact octant bounds gives no straight-angle sum. It gives eight full
stars for the octagon/pentagon and four for the two hexagons. Each is a
mixed triple. This checks completeness independently of the producer's
tighter arity bound and its angle-crossing code.

The independent solver assigns a Boolean to each possible clockwise star,
with one reflection sign per incident sector. At least one active star must
cover each native corner. An active star enforces equality of its mating
native side lengths and demands an active witness for each of its three
opposite endpoint pairs. The integer variables denote arbitrary equality
classes. This formulation expresses a necessary condition directly and
does not enumerate partitions or iterate eliminations. The sole inequalities
submitted to the solver are individual proposed violations of reference
seam equalities. Those targets were independently identified as exact
reversed segment pairs in the nine translates of each fundamental cell.

| Angle words | Reference seam inequalities rejected | Reference seam inequalities locally feasible |
| --- | ---: | --- |
| 8 and 5 | 6 | Octagon sides 0 and 4 unequal |
| 6 and 6 | 4 | None |

The checker separately verifies that octagon sides 1 and 5, 2 and 6, and
3 and 7 are forced equal. In every realization of this word the opposite
edge directions are antiparallel. Indeed its reference octagon is centrally
symmetric and a fixed cyclic angle word determines all relative edge
directions. Vector closure then forces the remaining sides 0 and 4 equal.
The [original partition audit](../searches/neighbor-star-metric-closure-2026-12-01.py)
also replayed byte-for-byte against the retained certificate.

## Geometric attacks

- **Partial contact.** The finite set of compact prototiles has bounded
  diameter and positive minimum area, so every bounded region meets finitely
  many tiles. A native vertex in the interior of a host side needs native
  corner angles summing to π. Two flat sectors cannot share that point with
  a positive native angle. The absence of a straight sum therefore eliminates
  native endpoints inside edges. Convexity, coverage and local finiteness
  consequently give a reversed whole-edge mate on each side.
- **Omission.** Every possible vertex star mixes species. Both polygons
  must occur in a tiling, so requiring every native corner to participate
  is legitimate. A reflection may reverse the cyclic word. The sign of
  each tile is included independently.
- **Opposite endpoint.** Moving across the shared side reverses the order
  of the two sectors in a clockwise star. A tile with positive chirality
  leaves its wedge on its outgoing native edge in clockwise traversal.
  The far tip is the successor corner on an outgoing side and predecessor
  on an incoming side. Reflection interchanges the choices; the same tile
  retains its chirality. Therefore every witnessed far-end order required
  by the solver occurs in the actual tiling.
- **Native gluing.** The reference tiling gives a closed orientable square
  torus. The length equations identify the same native edges isometrically
  on every deformed face, with their original endpoint bijections. The links
  of the quotient vertices stay circles and their incident angles remain
  those of the reference word. Thus the metric is flat at vertices as well
  as along seams. Completeness follows from compactness. Its simply connected
  complete flat cover is isometric to the Euclidean plane. The deck group
  acts freely, discretely, cocompactly and orientation-preservingly, hence
  by a rank-two translation lattice. No requirement about the original
  tiling being recognizable or periodic enters the construction.

No omitted reflection, partial-side case or additional metric condition
was found. This argument concerns precisely the two tested pairs of angle
words.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/voronoi-angle-word-pair-neighbor-hostile-2026-12-01.py
```
