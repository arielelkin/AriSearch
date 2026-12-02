# Singleton Q–Q contact in an all-distinct equiangular pair

This construction gate sought to break the compulsory Q-only chains
in the [crossing-height examples](p5q8-asymmetric-crossing-height-2026-11-21.md).
It tests a six-sided 120° species Q with only one possible Q–Q side.

## An exact pair fails a native seam

Take the cyclic length words

```text
P = (6,8,4,5,9,3)
Q = (7,4,9,3,8,5).
```

Use directions `exp(i kπ/3)` in cyclic order, starting at the
origin. For an equiangular hexagon the equalities
`s0−s3 = s2−s5 = s4−s1` imply vector closure. Both words obey
them, with differences respectively 1 and 4. All lengths are
positive and the directions turn by 60° once around, which
gives strict support at every nonincident vertex. For example,
relative to any edge, the remaining directed side vectors have
positive cross products until its opposite heading and negative
cross products thereafter. The cumulative sums at nonincident
vertices are strictly positive by closure and positivity.

All tilings by these polygons must be edge-to-edge and trivalent
because all angles are 120°. A star's three native corner pairs
of side labels must form a triangle. Each species' corner graph
is a six-cycle, so neither species has a monohedral star.
Across any native edge, its two flanking edge lengths on each
incident polygon specify the two required corner pairs of the
third tiles at the seam endpoints. Both endpoint pairings must
be considered.

The side of length 9 has flanks (5,3) in P and (4,3) in Q.
P–P either requires a repeated-length corner or requires a
(5,3) corner. P–Q either requires a (3,3) corner or requires
a (5,3) corner. None of these exists. Thus the displayed polygons
admit no mixed tiling and, by the star observation, no plane tiling
with omission. This test needs no periodic quotient.

For this Q word, the flanks of a side of length y=7 are (5,4),
adjacent in P. At all other Q sides the flanks fail adjacency
in either species. Since a Q–Q seam must join the two occurrences
of the very same native side index, the only possible Q–Q seam
uses length 7. Their opposite endpoint order passes both native
corner tests. This gave the requested degree constraint but
the remaining seams failed.

## A counting obstruction to repairing the distinct words

Let P and Q be strictly convex equiangular hexagons, with six
distinct lengths in each species and exactly five shared lengths.
Assume that in any tiling by them, each Q can meet another Q
only across its private side. Then no plane tiling exists.

Indeed, monohedral stars are impossible by the six-cycle
argument. Every Q must use its one private side in a Q–Q seam
and all its other sides in P–Q seams. There are two kinds of
trivalent corners, PPQ and PQQ. Each Q provides four PPQ corner
incidences and two PQQ corner incidences. The total P corner
incidences therefore give

```text
6 p = 2·(4 q) + (2 q)/2 + O(R) = 9 q + O(R),
```

where p and q count copies with centers in a square of side R.
Every relevant incidence lies within a bounded distance of
its center. The number of centers in a bounded-width
boundary neighborhood is O(R): each tile contains an interior
disk of a fixed positive minimum radius, with disjoint
interiors for the disks. Hence the boundary error accounts for
all incomplete incidences.

Consider either shared length l adjacent to P's private side x.
At a P–P crossing of l with reversed native ends, the third
corner at an endpoint would need flanks x and the other neighbor
of l. Q lacks x, and that pair is absent from P's six-cycle of
distinct labels because those two labels are distance two
through l. Preserving native endpoint order would require an
(x,x) corner instead, also absent. Therefore every P l side
must meet Q. By hypothesis every Q l side must meet P. Each
tile has exactly one l side, so `p=q+O(R)`.
Together the two identities give p and q both O(R), incompatible
with the Ω(R²) tiles needed to cover the interior square with
bounded tile area. No positive-density or density-limit
assumption about either species is needed.

## A forced repeat fails the pointwise degree rule

One way to reconcile the two counts is to repeat a public
length. If length l is compulsory cross-species on both sides,
the multiplicities must satisfy `3 m_P(l)=2 m_Q(l)`, so the
smallest nontrivial ratio has two P occurrences and three Q
occurrences. Suppose a noncentral equiangular Q has a private
length y appearing once and a public length a occurring
exactly three times. Put y in slot 0. No pair of opposite
slots can both be a, since then the three opposite
differences would all vanish and y would repeat opposite
itself. Thus a occupies slot 3 and one slot of each of the
pairs (1,4), (2,5).

The possible triples are (1,2,3), (1,3,5), (2,3,4), and
(3,4,5). For (1,2,3) the opposite differences give y equal
to slot 4, and (3,4,5) is its reversal. For (1,3,5),
the three non-a lengths are equal. The remaining (2,3,4)
gives Q word `(y,b,a,a,a,b)` and `y=2a−b`. This
exhausts the specified multiplicity class. Its middle a side
can meet a reflected Q copy and both required endpoint corner
pairs are (a,a), which Q possesses. Thus the intended
singleton rule fails at the two individual endpoint tests.
The two tests do not establish simultaneous completion or plane
tiling. This repair would need a stronger exclusion of the extra
Q–Q seam or a vertex palette with a different counting identity.
