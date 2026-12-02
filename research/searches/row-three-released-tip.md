# Released row-3 seam and its two 72° fillers

Both hands fit as finite six-face patches for the entire positive metric cone of
the released seam. Neither patch can occur in a plane tiling. The
[hostile review](../reviews/slot-014-row-three-shortened-seam-hostile-2026-12-01.md)
independently proves the contact obstruction and checks both hands at the
allocated sample. This companion specifies the cone and certifies separation
throughout it.

## Exact geometry

Use $z=e^{\pi i/10}$ and $\phi=z^2+z^{-2}=(1+\sqrt5)/2$.
A native polygon begins at 0 and its successive edge vectors are the positive
native lengths times $z^h$. The heading words are $0,4,8,12,16$ for P
and $0,1,2,4,10,15$ for Q. Vertices and sides are zero indexed. After
normalizing $p_0=l_0=1$, put $t=p_1$ and $\delta=1-p_3$. The retained
full seams set $l_3=l_0, l_2=p_2, l_1=l_5$, with a copy of $p_1$
on the remaining seam. The two length words are

$$
P=(1,t,g,1-\delta,d),\qquad Q=(1,b,g,1,c,b),
$$
$$
g=t+\phi\delta,\qquad d=\phi(t+\delta)+1-\phi,\qquad
b=\frac{\sin 72^\circ+g\sin 36^\circ}{1-\sin 18^\circ},\qquad
c=\phi^2+\phi g .
$$

The two real equations for each closure determine its two remaining lengths.
The P directions $z^8,z^{16}$ are linearly independent over the reals, as
are the Q directions $z+z^{15},-1$. These formulas satisfy the closures,
which the replay also verifies at three affinely independent parameter values.
They give $c-d=2\phi+\delta$ and $b>0$ when $g>0$. The normalized positive
cone is exactly
$$
t>0,\qquad 0<\delta<1,\qquad t+\delta>(\phi-1)/\phi .
$$
Every positive closed edge walk here is strictly convex. Relative to any side,
the signed heights increase and then decrease along the other edges because the
headings turn once, in steps strictly between $0^\circ$ and $180^\circ$.
The heights return to zero at closure and are positive at the nonincident
vertices.

Take face 0 to be native P. Rotate Q by $z^6$ for face 1, anchoring its vertex
3 at face 0 vertex 1. Rotate P by $z^{10}$ for face 2, anchoring vertex 2 at
the same site. Let R be the reversed conjugate vertex list of Q. Rotate R by
$z^2$ for face 3, anchoring its displayed vertex 5 at face 1 vertex 2. Rotate
P by $z^{16}$ for face 4, anchoring vertex 0 at face 1 vertex 1. The released
contact runs from $q_2=F_{23}=F_{35}$ along heading 2, with pentagon tip
$S=F_{24}=q_2+(1-\delta)z^2$ and hexagon tip $H=F_{34}=q_2+z^2$.
The earlier overhang is the contact between face 4 side 4 and face 3 side 0,
with lengths $d<c$.

At $S$, the face-2 corner occupies sectors 6–11 and face 3 occupies
12–19 and 0–1. Sector $j$ is the wedge from ray $z^j$ to ray $z^{j+1}$.
The remaining four sectors force the unique 72° corner Q4, anchored at $S$.
Test both choices. In the direct hand anchor Q4 and rotate by $z^{12}$.
In the reflected hand anchor R1 and rotate by $z^{16}$. Their flank lengths
from $S$ are respectively $(c,1)$ and $(1,c)$, in ray order 2, 6.

## Separation certificate and endpoint tests

Each pair of faces in each six-face patch has a particular separating edge
listed in the checker. For each vertex $w$ of the opposing face and edge
start $a$, the signed value $\det(z^h,w-a)$ is affine in $(t,\delta)$.
An edge with heading $h$ puts the interior of its own face strictly on the
positive side. Write $\alpha=(\phi-1)/\phi$. The closure of the parameter
region is the convex hull of $(\alpha,0),(0,\alpha),(0,1)$ plus the
nonnegative ray in the $t$ direction. All 20 listed pair separations hold
because every signed value is nonpositive at those three vertices and has a
nonpositive $t$-coefficient. The checker uses the edge's unit ray at the
boundary metrics, where some lengths vanish.

At $t=1,\delta=1/1000$, the original fan sites $F_{11},F_{12}$ have
closed disks of radius $1/10$. With either filler, $S$ has a closed disk
of radius $1/4000$. The checker compares squared distances to inactive
supporting lines and verifies the incident tangent sectors partition the disk.
The 18° obstruction lies at $H$, distinct from all three disk centers.

For either hand, write $L$ for its flank length along ray 2. The endpoint
cases are as follows.

| Comparison | Direct hand | Reflected hand |
|---|---|---|
| $\delta<L$ | $H$ is inside the filler edge. The two tiles leave sector 1. | Same. |
| $\delta=L$ | The filler ends at $H$. Its corner occupies 7–11, so the two corners leave sectors 1–6. | Its corner occupies 4–11, so the two corners leave sectors 1–3. |
| $\delta>L$ | The filler ends inside the host edge, and their local gap there is sectors 2–6. | Their local gap there is sectors 2–3. |

The last two rows give formal angle comparisons. The positive metric cone
satisfies $0<\delta<1<c$, so neither equality nor a longer residual can
occur. In the first row the host corner covers 12–19 and 0, and the filler
edge interior covers 2–11. The resulting 18° gap admits neither a corner
nor a straight sector. The only possible positive native corner widths in
sectors are 4, 5, 6, 8 and 9. A plane tiling by the two shapes is locally
finite, since tiles meeting a bounded disk fit in its fixed-diameter
enlargement and each has a uniformly positive area. Coverage would require
an additional incident tile at the gap. This rules out extension irrespective
of sliding, orientation or reflection elsewhere.

The allocated sample also tests the other endpoints in both assembled patches.
At the direct filler's ray-6 far endpoint there is a 36° gap beside face 2,
and at its ray-2 far endpoint there is an isolated 270° exterior sector.
At the reflected filler's respective endpoints the exterior sectors are
270° and 216°. The reflected hand leaves a 72° wedge at the far pentagon
endpoint on ray 6. Wherever a sector can contain a straight contributor,
these observations leave its slide free. All such sites are downstream of
the compulsory host-tip failure.

## Replay and scope

Run with assertions enabled in the locked SageMath 10.9 environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/row-three-released-tip-check.py
```

This deterministic certificate uses the fixed five poses and two filler poses,
20 affine pair separators, and exact real signs in the twentieth cyclotomic
field. There is no solver, random seed, or time cutoff. The bounded equal-pose
test compares all 15 unordered face pairs in each sample six-face patch,
including its reflected faces. It returns zero nonzero differences in each.
The angle obstruction excludes every plane extension of this contact,
including periodic extensions. Other incidences of these metrics
remain unclassified. The six-full-seam boundary $\delta=0$ retains the
[separate family of periods](../reviews/slot-013-row-three-deformation-periodic-escape-2026-12-01.md).
