# Independent review of the arbitrary-overhang side-cover exclusion

**Verdict: valid.** Thirteen of the fourteen frozen Smith pairs have no
plane tiling. The local test allows an arbitrary real overhang at either
end of a side. Only free-0-2743 passes; its status remains open under this
test. The [producer](../searches/arbitrary-overhang-side-cover-2026-12-01.py)
and [certificate](../certificates/arbitrary-overhang-side-cover-2026-12-01.json)
record the native side indices with no admissible local cover.

## Why the contact test is necessary

Each positive-length boundary segment of a root tile must meet a tile on
the other side. More precisely, local finiteness follows from disjoint
interiors, positive minimum tile area and bounded tile diameter. Away from
the finitely many native vertices on a root side, coverage supplies an
opposing collinear native side. No two opposite tiles can cover the same
positive-length segment. The root side therefore partitions into an ordered
finite chain of intervals of positive length. Convexity ensures that each
opposing tile contributes at most one interval.

- At an interior split two consecutive opposing edges have native corners
  at their meeting point. With the root providing a straight angle, all the
  native corners on the opposite side sum to π. Both indicated corners
  must participate in this half-star; additional corners are allowed.
- When a root endpoint is strictly inside a covering edge, the root's
  native corner belongs to some half-star. When the two endpoints coincide,
  both native corners belong to some allowed half- or full-star. In
  particular a third tile can have a straight angle there. Treating every
  endpoint coincidence as a full-star would invalidate the test.
- Each middle interval equals its opposing edge length. The first and last
  intervals are either whole edge lengths or strictly between zero and their
  respective lengths. With at least two intervals the strict lengths range
  independently in open intervals for this necessary one-dimensional test.
  The sum of those open intervals is open, explaining both strict comparisons.
  For a single opposing edge any proper overhang requires a longer edge. If
  both endpoints overhang, a longer edge allows both overhangs strictly
  positive. A zero overhang belongs to the coincident-endpoint case.

The local rules can accept geometrically incompatible placements at other
corners. This weakens the test while preserving the implication from a
failed side to impossibility for that species. Both species are compulsory
in each frozen pair if it tiles: the independent angle inventory finds a
native corner lacking any possible half- or full-star in each of the 28
single-species palettes. Thus failure of a side in just one member suffices.

## Independent calculation

The [independent checker](arbitrary-overhang-side-cover-hostile-2026-12-01.py)
models the coordinate of the next interior split as either a point or an
open interval. A whole middle edge translates this set by its exact length.
The last edge tests intersection with a point for endpoint coincidence,
or an open interval for overhang. Since each middle edge has positive length,
the maximum number of middle edges is bounded by the root length divided by
the minimum edge length. No offset grid, width tolerance or solver budget is
used. Lengths and comparisons use Sage's real algebraic field. The independent
star inventory uses exact octant bounds and Gaussian-integer products. Every
native corner in the test set is strictly greater than π/4, so arities two
through seven cover every potential half- or full-star.

The producer instead factors each length into an integer times the square
root of a squarefree integer. Distinct such radicals are linearly independent
over the rationals, as distinct monomials in the basis for the multiquadratic
field on the underlying primes. Thus equality after coefficient collection
is exact. For unequal sums the doubled-precision rational enclosures
ultimately separate zero. The open bounds used for partial edges and the
separate equal-length fallback for full edges agree with the independent
coordinate test.

Every failed-side index matched the certificate, including the five pairs
with a failed side in only one species. All four positive controls passed
on every side. No additional placement constraint or material defect was
found. A surviving pair need not realize its formal side covers together.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/arbitrary-overhang-side-cover-hostile-2026-12-01.py
```
