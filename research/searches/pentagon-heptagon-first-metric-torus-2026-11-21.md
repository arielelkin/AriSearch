# Periodic carriers for the pentagon–heptagon candidate

Let P and Q be genuine convex polygons with the following native vertex
angles in tenths of a degree and native side lengths from each vertex to its
successor.

| Polygon | Angles in cyclic order | Lengths in cyclic order |
| --- | --- | --- |
| P | 1008, 1152, 1152, 1080, 1008 | X, R, Z, Y, W |
| Q | 1296, 1224, 1296, 1296, 1296, 1296, 1296 | Z, U, Y, L, W, V, X |

**For every closed strictly convex realization with positive lengths of
this system, the same two shapes tile periodically.** Equal symbols
denote equal lengths. The four-face certificate allows independent Q
lengths U and L and also allows any additional coincidences. An eight-face
certificate applies to the subfamily U=L.

## Exact seam certificate

For the first certificate take P faces 0–3 and Q faces 4–7. In each block
the first two retain the native orientation and the last two reverse it.
The second certificate uses P faces 0 and 1 in native orientation
and Q faces 2 and 3 in reversed orientation. The
[certificate checker](pentagon-heptagon-first-metric-torus-2026-11-21.py)
contains both maps. Each pair has two `(face, native edge)` darts,
with native edge i going from vertex i to i+1. Every dart occurs once.
When the face signs agree, the seam exchanges the two native ends.
When they differ, the seam identifies like native ends. Thus each gluing
reverses the directed boundary of the oriented faces. The length labels
on every seam agree.

Both face adjacency graphs are connected. Each corner incidence has two
links, one from each incident side. The checker finds 16 and eight
connected vertex links, respectively, with three corners each. The
angles of each link sum to 3600 tenths of a degree, making its
neighborhood a Euclidean disk. Edges also have Euclidean disk
neighborhoods because the paired sides have equal lengths, with one
tile interior on each side in the glued metric.

## Development and period

The result is a connected compact orientable Euclidean surface without
boundary. Its Euler characteristic is `16−24+8=0` or `8−12+4=0`,
respectively, so it is topologically a torus. Its locally Euclidean
metric is complete by compactness. The
lifted metric on the universal cover is complete, simply connected and
flat, so the cover is isometric to the Euclidean plane. Deck transformations
are orientation-preserving Euclidean isometries acting freely. A
nontrivial rotation would have a fixed point, so they are translations.
The quotient is compact, making their discrete translation group a
rank-two lattice. The lifts of the faces therefore cover the plane with
disjoint interiors and give a periodic tiling by the exact same P and Q.

This argument uses the full angular and metric aliases in the table. It
rules out the displayed family for the aperiodicity objective and provides
an affirmative plane-tiling construction for each genuine realization.
Other cyclic side orders are outside its scope.

## Changed native angle order

Moving the P 108° corner to the other inequivalent position puts an
angle of 100.8° on both sides of it. The cyclic angle words become

```text
P: (1008, 1152, 1152, 1008, 1080)
Q: (1296, 1296, 1296, 1224, 1296, 1296, 1296)
```

The native side labels stay as in the first table. Q's native side 3
now has the two angles needed to complete a 108° corner of P. Its own
ends can self-pair across two Q copies. Q sides 1 and 5 independently
self-pair to support the two P corners of 100.8°. This changes the
native local incidence and still admits the same four-face dart map.
The checker verifies the angle sums under the new words. The revised
certificate is again uniform over all strictly convex closed positive
metrics satisfying the displayed aliases.

An explicit member fixes `X=1, Z=19/20, Y=101/100, V=1/10`.
For each polygon use the complex direction 1 on its first edge and
successively change direction by the exterior turn at the next
vertex. All directions are powers of the principal root
`ζ = exp(2πi/50)`. Write the resulting direction lists as `p_i,q_i`.
The exact lengths are the real solutions of these two vector systems.

```text
R p1 + W p4 = −(X p0 + Z p2 + Y p3).
U q1 + L q3 = −(Z q0 + Y q2 + W q4 + V q5 + X q6).
```

The ordered vertices are the sums of the resulting edge vectors
starting from the origin. The checker solves both two-by-two systems in
Sage's exact real-algebraic field, confirms strict positivity and
closure, and checks each native edge's strict supporting half-plane at
every nonincident vertex. Thus an exact closed strictly convex pair
exists under the altered angle order, with the proved periodic escape.

## Reproduction

The first certificate was found by a finite search with four faces
of each species, two of each sign per species, one matching across each
named public side, same-sign P pairings along R, opposite-sign Q U1–U3
pairings, and all Q V pairings. There were 18,432 possible pairings under
these restrictions. The first passing map occurred at attempt 1,150.
For the second search, the q1–q2 seam of Q can itself supply the two
angles 122.4° and 129.6° around a 108° corner of P. This allows Q sides
1, 3 and 5 to each self-pair across two congruent copies, independently
of one another, and makes P and Q have opposite signs at all their
public matches. The four public pairings had two choices each, for 16
maps in the finite search. The retained positive certificates and their
checker verify the maps and all vertex links without a search solver.
The alternate metric reconstruction also uses the pinned SageMath
exact algebraic field.

```text
mise exec -- conda run --no-capture-output -n arisearch python research/searches/pentagon-heptagon-first-metric-torus-2026-11-21.py
```
