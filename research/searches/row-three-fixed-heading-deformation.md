# Row-three fixed-heading deformation and reflected periodic cell

**Verified periodic escape at the tested deformed metric.** The five-face
two-fan patch has a one-dimensional normalized metric space near the old
metric. Its deformation leaves the old marked torus, and the sample
$P_1=1001/1000$ tiles by a different eight-face torus containing the marked
five-face patch. Other normalized parameter values remain unclassified.

## Native geometry and metric comparison

Let $z=\exp(\pi i/10)$, $[x,y]=\operatorname{Im}(\overline{x}y)$ and
$V=1+z^4-z^6$. The native directed edge headings in units of $18^\circ$ are
$(0,4,8,12,16)$ for P and $(0,1,2,4,10,15)$ for Q. Vertices start at zero
and are the partial sums of the length-weighted directed unit vectors.
Use the face numbering and reverse-and-conjugate reflection convention of
the [slot 007 review](../reviews/slot-007-row-three-periodic-cell-hostile-2026-12-01.md).
The length words with $P_0=1$, $P_1=1+e$ are

\[
P=(1,1+e,1+e,1,1+eV),\qquad Q=(1,b,1+e,1,c,b),
\]
\[
R=1+(1+e)z^2+z^4,\quad L=z+z^{15},\quad T=z^{10},\quad
b=-[R,T]/[L,T],\qquad c=-[L,R]/[L,T].
\]

The local replay anchors only the four tile translations determined by
the contacts with face 0 or face 1. It reconstructs 13 unordered
coincident-vertex pairings and one strict vertex-in-edge contact, face 4
vertex 4 in face 3 side 0. There are seven undirected seams, including
that partial edge. With both polygon closures, the resulting real linear
system has rank 9 on the eleven lengths. Each complex equation is split
into its real and imaginary rows. The rank over the real coefficient
field is unchanged upon extending scalars to the cyclotomic field used
by the replay. The displayed metric line is the normalized kernel.

The old eight faces, lifted with the original periods, recover 44
directed side covers and 48 positive opposite intervals. The old
closed-box filter makes 76 ordered nonidentity comparisons. In the
linear incidence system each interval contributes support-line
coincidence and each tied pair of endpoints contributes vector
equality. Eight independent two-coordinate tile translations and both
two-coordinate periods are variables, with overall translation gauged
by face 0. A split point is an actual vertex of the opposite interval,
so its position moves with that endpoint. No split fraction or period
coordinate is prescribed. The system has nullity one, and its metric
projection has dimension one including scale.

The lost equation also follows by reconstructing native endpoints
without the matrix. Face 3 side 1 lies exactly opposite face 6 side 4
in the old cell, so $Q_3=P_4$. Reflection maps face 3 side 1 to
native Q side 3. Face 0 side 0 lies exactly opposite face 1 side 3,
so $Q_3=P_0$. Thus the old marked cell requires $P_4=P_0$,
which on the local metric line forces $e=0$.

At $e=1/1000$ both native polygons close with positive lengths and
strict convexity. The independent replay verifies the affine segment
from $e=0$ to $1/1000$ using common separation witnesses and constant
contact signs with unit heading vectors. Both interior junctions at
face 1 vertices 1 and 2 have a closed disk of radius $1/10$ covered by
their incident faces throughout the segment. This follows from full
angular coverage and clearance greater than $1/10$ to the inactive
supporting lines of incident faces at each endpoint. With fixed
headings the signed clearances interpolate affinely.

## Growth and alternative cell

The first exposed compulsory corner is at face 4 vertex 4. Its remaining
sector starts at heading 18 and has width 4. The two exact completions
use Q's 72° corner, in both hands. The unreflected one exposes a 36°
gap at its vertex 3 and cannot extend. The reflected one grows. On the
witness branch six additions give eleven faces. The integer anchors
and headings, and the chosen representatives 0, 1, 2, 3, 4, 5, 7, 10,
are in the [cell certificate](../certificates/row-three-fixed-heading-deformation-cell.json).
The representatives include a reflected pentagon and two reflected
hexagons.

The exact periods of the alternate cell are
\[
u=2z^6+\frac{1001}{1000}z^4+2z^2,
\qquad
v=\frac{-26014z^6+17013z^4-8012z^2+34026}{5000}.
\]
In the independent replay all 60 potentially meeting ordered
nonidentity translates have separating supports, including self-shifts.
Closed bounding boxes in the period coordinates exhaust possible
meetings. The determinant satisfies
\[
-[u,v]=4\,\operatorname{area}(P)+4\,\operatorname{area}(Q)
=\frac{-112094014z^7+69058013z^5-26022012z^3+138116026z}{5000000}>0.
\]
The compact union on the translation torus therefore has disjoint
interiors and full area. Its open complement must be empty. A separate
side-cover pass recovers 44 directed covers with 48 intervals. In the
original growth numbering the split sides are $(1,4),(3,0),(5,0),(7,4)$.
The old full-side pairing that required $Q_3=P_4$ is absent.

## Exact replay and finite scope

Run under SageMath 10.9 using the positive twentieth-root embedding.
No random seed or solver is used.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/searches/row-three-fixed-heading-deformation.py
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/reviews/row-three-fixed-heading-deformation-check.py
```

The search follows exact compulsory fans at exposed vertices whose
remaining sector cannot admit a straight contributor. It tests native
corners in both hands with exact separating-axis tests. Its domain
is at most twelve successive fans per branch and a 64-node expansion
budget. For each visited grown patch it folds unordered independent
pairs of observed equal-pose differences up to signs, using any
subset of observed representatives containing faces 0–4. The covolume
test precedes exact overlap checks. It visited 25 grown patches and
examined 46 independent vector pairs and 205 area-matched subsets
before stopping at the first positive cell. These counts include
repeated proposals in different patches. The successful fold does not
require exhaustive growth or an exhaustive search over period lattices.

The independent verifier uses the explicit length formulas, native
endpoint reconstruction and a support-line test from the supplied
poses. It verifies the first fan dichotomy, all additions on the
witness path, and the new lattice without running the discovery
search. The old marked incidence is excluded along the normalized
line away from zero. The alternative periodic witness settles the
one tested positive perturbation. Extension and periodicity elsewhere
on the line remain open.
