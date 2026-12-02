# Two hosts assembled from the short seam and Q0 cap

The two disjoint Q hosts use Q side 0 and a second prescribed side.
Three pentagons form the five-tile seed. In advance of metric selection,
place one native corner at the short asymmetric seam and one at the first
endpoint of Q0. Extend through the right seam tip and the other three host
endpoints by prescribing one native corner per site. The targets in the
coordinate certificate are ordered as right seam tip, asymmetric seam tip,
then the two Q0 endpoints and the two second-host endpoints.

[Search](two-host-compulsory-sites.sage) ·
[Geometry audit](../reviews/two-host-compulsory-sites-witness.sage) ·
[Period attack](two-host-compulsory-period.sage)

## Exact witnesses

| Short asymmetric arm | P angles in units of 15° | Q angles in units of 15° | Sites closed | Tiles | Root disk radius / larger tile diameter |
| --- | --- | --- | --- | ---: | ---: |
| Companion | (6,7,4,11,8) | (6,5,11,7,9,11,11) | All six | 11 | 0.238758 |
| Primary | (6,11,4,7,8) | (4,5,11,9,9,11,11) | 0 through 4 | 10 | 0.106361 |

[Six-site coordinates](../certificates/two-host-compulsory-sites.json) ·
[Six-site drawing](../certificates/two-host-compulsory-sites.svg) ·
[Primary-short coordinates](../certificates/two-host-primary-short-sites.json) ·
[Primary-short drawing](../certificates/two-host-primary-short-sites.svg)

Each coordinate and length is given by ascending rational coefficients in
g = sqrt(2)+sqrt(3). The verifier uses the AA embedding of this radical,
QQbar rays, exact polyhedral intersections and congruence by squared
distances. It checks that the two compulsory sites already close in
the first seven tiles. The root disk is centered at the mean of the five
root vertices. Its squared radius is the minimum squared distance to the
external boundary segments after splitting contacts at incident vertices.
Four root corners are buried in each witness.

The 11-tile witness has a 15° gap at tile 3 vertex 6, starting at ray 11.
The 10-tile witness has a 15° gap at tile 6 vertex 2, starting at ray 10.
Tile and vertex indices start at zero. The least native angle is 60°,
and a side interior contributes 180°. Each of these exact patches is
therefore excluded from every plane tiling. This rules out occurrences
of the retained patches. Other realizations of the angle words remain open.
The coincident-host variant with both root arms ending at P1 is excluded
for all lengths by the shared endpoint, under the strictly disjoint-host
requirement.

## Finite search scope

The named pentagon words are (6,a,b,18-a,12-b) with a=7..11 and b=4..8,
excluding adjacent supplementary corners. Retain the native right corner
0, the separated asymmetric corners 2 and 4, both right-companion
isometries specified by the arms, both strict overhang orders, and Q
second host side 3, 2, 4 or 5. The Q word has entries 4..11 summing to
60. Initial topology requires distinct designated sites, single-corner
fans, and opposite sides of the host and seam rays. All candidate fill
poses use the two isometry signs. The length search has twelve positive
variables, two host-sum equations and four polygon-closure equations.
Each nonoverlap branch adds one separating edge inequality.

SageMath 10.9, SciPy 1.18.1 and NumPy 2.5.2. The deterministic HiGHS
scout uses floating point with fixed node and pose budgets. Exact recovery
solves selected active rows over Q(g) and rechecks geometry. The scout
does not exhaust metric continua or certify infeasibility. The unrestricted
arm-order run stopped at the first six-site witness, after 5 angle cases,
102 pose systems and 377 LP nodes. The primary-short run reached the
1,800-system cap after 13 angle cases and 18,119 LP nodes. Its largest
retained exact witness covered five sites.

## Periodicity attack

The exact attack uses all 48 relative rotation/reflection poses for each
two-tile inventory P+P, Q+Q and P+Q, with positive shared edge intervals
anchored at a pair of endpoints. Equal full edges and unequal partial
contacts are included. A finite translational quotient requires zero net
directed length in each direction class since the boundaries cancel on
the torus, even when subdivided. Neither metric has a balanced P+Q
orientation. Each has five P+P and seven Q+Q endpoint-anchored poses
after balance and deduplication. A separate inventory test covers all
2,047 and 1,023 nonempty subsets of the corresponding witnesses. Exactly
one subset in each passes the direction balance. No periods occur among
the tested bases, which join pairs of motif vertices. The exact cell
checker tests determinant versus motif area and every lattice translate
whose affine bounding box can overlap. It recognizes singleton and
mixed rectangle controls. This scope leaves larger inventories,
unanchored sliding contacts and rank-one periods open.

```text
mise exec -- conda run --no-capture-output -n arisearch env COMPULSORY_POSES=6000 COMPULSORY_LP=14 sage research/searches/two-host-compulsory-sites.sage
mise exec -- conda run --no-capture-output -n arisearch env COMPULSORY_SHORT=0 COMPULSORY_POSES=1800 COMPULSORY_LP=18 sage research/searches/two-host-compulsory-sites.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-compulsory-sites-witness.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-compulsory-sites-witness.sage research/certificates/two-host-primary-short-sites.json
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-compulsory-period.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-compulsory-period.sage research/certificates/two-host-primary-short-sites.json
```
