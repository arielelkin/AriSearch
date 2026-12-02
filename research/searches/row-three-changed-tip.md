# Row-three changed tip at the locked asymmetric metric

The altered tip can be buried at both requested sites in a single packing.
The locked pair fails the compulsory Q5 star at the first endpoint in
every case. The patch and the exclusion answer different local questions.

## Metric and pose convention

Put \(z=e^{\pi i/10}\), the root of \(\Phi_{20}\) of argument \(\pi/10\),
and \(\phi=z^2+z^{-2}\). Native vertex 0 is the origin. Side \(i\) goes
from vertex \(i\) to \(i+1\) along the listed heading in units of \(18^\circ\).

| Tile | Headings | Lengths |
| --- | --- | --- |
| \(P\) | \(0,4,8,12,16\) | \(1,t,g,1+(t-g)/\phi,g+(t-1)/\phi\) |
| \(Q\) | \(0,4,8,11,17,18\) | \(1,b,g,1,1,b\) |

Here \(t=1001/1000\). For \(a=1+z^{11}+z^{17}\), \(u=z^4+z^{18}\),
and \(v=z^8\), the closure equation is \(a+bu+gv=0\). The determinant
\(det(u,v)\) is nonzero and the real solution is
\[
 b=-\frac{det(a,v)}{det(u,v)}
   =-z^7+z^6-z^4+z^3,qquad
 g=-\frac{det(u,a)}{det(u,v)}=1+b .
\]
The replay verifies \(0<b<1\), \(1<t<g\), positivity of every length,
both closures, and strict support of every directed side against all
nonincident vertices. The angle words are \(P=(6,6,6,6,6)\) and
\(Q=(8,6,6,7,4,9)\).

A pose \(Q_iD@h\) at \(x\) takes native vertex \(i\) to \(x\) and its
counterclockwise forward ray to \(z^h\). For \(R\), reflect the native
polygon first, then use its forward ray in counterclockwise order.
These poses and the field expressions below specify all retained patches.

## Simultaneous mixed patch

At zero use \(Q_2D@8,Q_0R@14,P_2R@2\). Put
\[
 U=z^2,\quad B=bz^{14},\quad G=gz^8,\quad
 A=U+bz^{18},\quad E=tU.
\]
Write gaps as (starting ray, angular width). The seed gaps at \(U,B,G\)
are \((18,4),(10,5),(4,7)\). Either hand of \(Q_4@18\) at \(U\)
leaves \((14,4)\) at \(A\) and \((2,4)\) at \(E\). Insert both
\(Q_4@14\) at \(A\) and \(Q_4@2\) at \(E\). All eight ordered hand
triples produce distinct packings with six distinct faces, no
interior overlaps, and closed radius-\(1/4000\) disks at \(0,U,A,E\).
For instance, take the three direct hands.

The exact remote-end gaps in the six-face packings are as follows.
Entries for one fill are independent of the other two hands.

| Fill | Remote ends in order | Direct | Reflected |
| --- | --- | --- | --- |
| \(U\) | \(U+z^{18},2U\) | ((18,1),(19,3)) | ((18,3),(1,1)) |
| \(A\) | \(A+z^{14},A+z^{18}\) | ((14,1),(15,13)) | ((14,3),(17,11)) |
| \(E\) | \(E+z^2,E+z^6\) | ((12,11),(3,7)) | ((12,13),(5,5)) |

The angular scan tests every face vertex, including vertices in the
interior of another face's edge. The original 90-degree gap at \(B\)
already prevents extension. Width 5 is absent from the allowable
single sectors, and even two minimum sectors require width 8.
The remote endpoints also supply widths 1 or 3 for both \(U\) hands.

## Compulsory corner obstruction for the pair

In a tiling, the sectors at any tile vertex partition a full circle.
Local finiteness follows from the uniform positive inradius and finite
diameter bound for copies of these two fixed tiles. At a vertex of \(Q\)
of angle 9, the remaining 11 units can only be \(4+7\) or \(7+4\).
The sector list includes width 10 for an edge interior. A straight
sector at the center would leave width 1 and has no allowed placement.

By a global isometry normalize \(Q_5D@0\) at zero. Its forward flank has
length \(b\) and ends at \(Q_0\). The last complementary corner is a
\(Q_4\) or \(Q_3\) in either hand. Its backward flank along ray 0 has
length 1 or \(g\), both strictly greater than \(b\). This forces a
straight sector of width 10 at the point \(b\) on the other tile.
The \(Q_0\) angle uses width 8, leaving width 2 from ray 0. No corner
or straight sector fits. Thus the loss holds for all eight normalized
labeled stars, including contacts that end partway along an edge.
The directed-length replay also evaluates the first endpoint on the
other two rays. The geometric replay constructs all eight three-face
stars, covers a disk at their common center and verifies the width-2
gap directly. A further slide has no viable angular sector at this
endpoint.

A pentagon-only tiling is also impossible. At a pentagon vertex,
\(6m+10n=20\) would be required with \(m\ge1\) and \(n\ge0\), which
has no solutions. Hence the locked sample admits no plane tiling
and no period search is needed. The compulsory loss depends only on
the two angle words and the strict flank comparison, so varying
the pentagon lengths alone while preserving its angle word cannot fix it.

## Replays

Both deterministic enumerations completed in SageMath 10.9 using
cyclotomic field arithmetic and exact real-algebraic comparisons.
The geometric computation reused the exact supporting-line and
tangent-cone checks in the earlier full-seam replay. It exhausts the
eight specified mixed hand triples and the eight normalized \(Q_5\)
stars. The directed-flank verifier builds its own metric and uses
only corner angles and side lengths. There was no timeout and no
search of another metric or angle word.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/row-three-changed-tip-patch.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/row-three-changed-tip-q5-flanks.py
```
