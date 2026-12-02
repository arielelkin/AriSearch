# Changed-angle row-three two-fan contact

At $t=1$ and $\delta=1/1000$, all four choices of two successive
72° fillers give seven-face packings. Each covers both new tip disks
and both old fan disks. An outward side of the second filler then
forces a gap smaller than 72° in every strict shortened realization
of the prescribed contact, including exact endpoint equality on that
outward side.

## Native shapes and five contacts

Let $z=\exp(\pi i/10)$, $[u,v]=\operatorname{Im}(\overline u v)$ and
$\phi=z^2+z^{-2}$. Native polygons start at zero and follow the edge
directions $z^h$ in the words below. Indices start at zero.

| Shape | Headings | Lengths | Interior angles |
|---|---|---|---|
| P | $(0,4,8,12,16)$ | $(1,t,g,1-\delta,d)$ | $(108,108,108,108,108)$ |
| Q | $(0,4,5,7,13,15)$ | $(1,b,g,1,c,b)$ | $(90,108,162,144,72,144)$ |

The P closure gives $g=t+\phi\delta$ and
$d=\phi(t+\delta)+1-\phi$. For Q put $a=1+gz^5+z^7$,
$u=z^4+z^{15}$ and $v=z^{13}$. The unique solution is
$b=-[a,v]/[u,v]$ and $c=-[u,a]/[u,v]$. Equivalently, set
$A=\cos72^\circ$, $B=1-\sin72^\circ$, $C=\sin36^\circ$,
$D=\cos36^\circ$. Then $u=A-iB$, $v=-C-iD$,
$a=(1-C)+i(g+D)$, and
$$
b=\frac{Cg+(2C-1)D}{AD+BC},\qquad
c=\frac{Ag+AD+B(1-C)}{AD+BC}.
$$
The constant term of $c$ is positive and its $g$ coefficient is
greater than one. The latter follows from $A(1-D)>BC$, for example
using the rational bounds $A>3/10$, $D<82/100$, $B<1/20$ and
$C<3/5$, all exact comparisons in the real subfield of
$\mathbf Q(z)$. The replay checks the coefficient inequality
directly. Thus $c>g>\delta$ whenever $t>0$ and $0<\delta<1$.
Positive lengths and turns strictly between 0° and 180° give
strictly convex walks. The same convexity follows from the strict
signed height of every nonincident vertex above any side: the
signed heights along the other sides increase then decrease to
zero because the headings turn once.

Write R for the reversed conjugate vertex list of Q. A placed face
with native walk $N$, anchor index $k$, rotation $h$, and anchor
point $p$ has vertices $p+z^h(N_j-N_k)$.

| Face | Native walk | Anchor index | Rotation | Anchor point |
|---|---|---:|---:|---|
| 0 | P | 0 | 0 | 0 |
| 1 | Q | 3 | 3 | Face 0 vertex 1 |
| 2 | P | 2 | 10 | Face 0 vertex 1 |
| 3 | R | 5 | 2 | Face 1 vertex 2 |
| 4 | P | 0 | 13 | Face 1 vertex 1 |

The five full seams, in face-side notation, are $00/13$, $01/21$,
$10/40$, $11/35$, and $12/22$. Face 4 vertex 0 equals face 3
vertex 0, and their sides 4 and 0 share ray 19 from this point
with lengths $d$ and $c$. The old strict order is $0<d<c$. At the
other changed seam, from face 1 vertex 2 along ray 2, the pentagon
tip $S$ is at distance $1-\delta$ and the host tip $H$ is at
distance 1. In displayed indices they are face 2 vertex 4 and
face 3 vertex 4.

## Forced outward endpoint

Sector $j$ extends counterclockwise from ray $z^j$ to ray $z^{j+1}$.
At $S$ the pentagon corner starts at ray 6 and spans six sectors.
The host edge interior starts at ray 12 and spans ten sectors.
The remaining four sectors start at ray 2. At every such open
72° wedge the only fitting native sector is Q4, in either hand.
Rotations are determined by the wedge rays. Its outgoing and
other flank lengths are $(c,1)$ for the direct hand and $(1,c)$
for the reflected hand, read from the initial wedge ray to the
terminal wedge ray. The other end of either flank is a 144° Q
corner, since Q3 and Q5 both have that angle.

The point $H$ lies strictly inside the first filler's ray-2 edge:
the host residual is $\delta<\min(1,c)$. The host corner Q1
covers sectors 12–17, and the filler edge covers 2–11. The
remaining wedge consists of sectors 18, 19, 0, 1, forcing a
second Q4. The first and second fillers use direct/reflected
rotations $(9,19)$ at $S$ and $(5,15)$ at $H$ in the native
convention above.

The host and second filler now share **ray 18** from $H$. The
host follows native side Q1 to face 3 vertex 3 (native Q2). Its flank has length $b$ and
ends in a 162° corner. The filler flank has length $L=c$ in the
direct hand or $L=1$ in the reflected hand, and ends in a
144° corner. At the first end on their common ray, the following
angle counts exhaust the possible orders.

| Order | Incident sectors counted by angle | Total still vacant |
|---|---|---:|
| $L<b$ | Filler corner 144° and host edge interior 180° | 36° |
| $L=b$ | Filler corner 144° and host corner 162° | 54° |
| $L>b$ | Host corner 162° and filler edge interior 180° | 18° |

All three residuals are strictly positive and smaller than the
least native angle 72°. A plane tiling by these shapes is locally
finite, since the shapes have a uniform positive lower area bound
and a uniform finite diameter bound. At the tip, filling any
remaining open sector requires a tile incident to the tip. Such a
tile contributes a corner or a 180° sector and inevitably overlaps.
The argument permits arbitrary orientations and partial sides.
An earlier collision in any placement would already rule out
that placement.

On ray 2 from $H$, the two fillers independently force an endpoint
obstruction when the remaining first flank differs in length
from the second flank: a 144° corner then meets a straight sector,
leaving 36°. Equal lengths leave 72° there, and the ray-18 table
still applies. The strict-shortening proof uses $0<\delta<1$.
The changed-angle contact at $\delta=0$, a reverse order, and all
other contacts of the shape pair are outside its scope.

## Positive sample and competing translation cells

The native replay constructs both polygons, the five anchored
faces and all four hand combinations. It checks every face pair
of each seven-face patch by exact separating supports. It
independently recovers sectors from active side half-planes and
tests every inactive supporting line of each incident face for
disk clearance. The old two fan disks have radius $1/10$ and
both successive tip disks have radius $1/4000$ in each of the
four packings. The sample satisfies $1<d<c<b$. The first
far endpoint on ray 18 has gap $\{18,19\}$ in all four cases.
The first far endpoint on the other ray from $H$ has gap
$\{0,1\}$ for two direct fillers and $\{2,3\}$ in the other
three cases.

The bounded period test takes each of the four reflection
choices as a seven-face inventory in fixed relative positions.
For each pair of parallel, oppositely directed native sides
among the inventory faces, including pairs on one face, take
the four endpoint differences. Discard zero and identify a
shift with its negative. Test every unordered pair of remaining
vectors for covolume equal to the inventory area. Any area
match would be checked against meeting translates, including
self-translates, up to the first overlap. Closed bounding boxes
in the basis coordinates bound both integer shift indices.
No basis reaches that stage.

| Hands | Shifts up to sign | Basis pairs tested | Covolume matches |
|---|---:|---:|---:|
| Direct, direct | 98 | 4,753 | 0 |
| Direct, reflected | 93 | 4,278 | 0 |
| Reflected, direct | 93 | 4,278 | 0 |
| Reflected, reflected | 90 | 4,005 | 0 |

This finite lattice screen is restricted to the specified vectors
and inventories. The compulsory ray-18 gap excludes every plane
extension containing the prescribed contact, and hence all period
cells that lift to an extension containing it. The finite positive
patches and the local obstruction leave plane tilability from
other contacts unresolved.

## Replay

The deterministic SageMath 10.9 replay uses exact cyclotomic-field
operations and exact real signs, with no numerical tolerances,
solver, random seed, or internal timeout. The native checker imports
no prior research code. The run exhausted the four branches and all
17,314 indicated basis pairs within the allocation.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/reviews/row-three-changed-angle-two-fan-check.py
```
