# Periodic omission for the asymmetric two-host pentagon

The [asymmetric split experiment](../searches/two-host-asymmetric-split.sage)
uses a pentagon P with consecutive angles 75° and 105° at the ends of its
third side. This immediately supplies a rank-two periodic plane tiling using
P alone. It works with any partner, independently of the seeded assemblies.
This is a fixture-level application of the reviewed
[adjacent supplementary escape](../lemmas/pentagrid-pentagon-angular-reduction.md).

Let r=√3 and s=t√2, where the stored stretch is t=1. In native order put

    p0=(0,0), p1=(r/2,0), p2=((r+s)/2,s/2),
    p3=(s/2,(s+1)/2), p4=(0,1/2).

These are the prescribed heading/length coordinates for every t>0. Put
c=p2+p3 and reflect centrally by z↦c−z. The two pentagons lie on opposite
sides of p2p3, with opposite traversal of that seam. The combined boundary
is straight at both seam endpoints because 75°+105°=180°. After removing
these straight boundary points, the union is the convex centrally symmetric
hexagon with vertices

    p4, p0, p1, c−p4, c−p0, c−p1.

Its two independent translations can be taken as

    u=(r/2+s,s),  v=(s,s+1/2).

Indeed the translation across each of the first three sides is, respectively,
−u, −v and u−v. Opposite sides are their negatives. Pairwise identification
of the opposite hexagon edges gives a flat torus: the six corners form two
three-corner vertex classes, each containing one corner of each opposite
pair, with total 360°. Its universal cover is a plane hexagon tiling. The
listed translations generate its lattice because edge crossings generate
the developing translations, and det(u,v)=rs/2+r/4+s/2 is positive.
Subdivide each hexagon with its displayed seam to obtain the periodic P tiling.

The positive-area convex carrier consists of two copies of P in poses that
were not both selected in the previously searched nine- or five-tile motifs.
Searching subsets of a specified motif therefore does not detect this
omission. The original two-right incommensurate-host pentagon has angle word
(90,120,90,120,120) and is outside this counterexample.

The [exact stored-metric checker](../searches/two-host-asymmetric-pentagon-periods-2026-12-01.py)
develops both pentagons in lattice coordinates. All 34 ordered translate
pairs with intersecting closed bounding boxes have separated interiors,
and the two areas sum to one lattice fundamental cell. Local finiteness
and compactness of the quotient give complete coverage.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/two-host-asymmetric-pentagon-periods-2026-12-01.py
```
