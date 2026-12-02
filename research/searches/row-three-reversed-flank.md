# Reversed row-three flank at the original metric

**Scoped obstruction.** At (t=1, delta=-1/1000) the pair is
untileable. The exact length-and-angle proof also excludes
(lambda<delta<0) at (t=1), where
[
lambda=-4z^7+4z^6+z^5-4z^4+2z^3+2z-3
       simeq -0.04331140865,qquad z=exp(pi i/10).
]
The geometric patch enumeration concerns the locked sample. The exclusion of
the interval endpoints and the rest of the negative parameter range is outside
this certificate.

## Exact tiles and poses

Write (phi=z^2+z^{-2}), (g=1+phidelta), and (s=1-delta).
Each native polygon starts at zero and walks counterclockwise.

| Tile | Edge headings in units of (18^circ) | Edge lengths | Corner sizes in the same angular units |
|---|---|---|---|
| (P) | (0,4,8,12,16) | (1,1,g,s,g) | (6,6,6,6,6) |
| (Q) | (0,4,5,7,13,15) | (1,b,g,1,c,b) | (5,6,9,8,4,8) |

For (u=z^4+z^{15}), (v=z^{13}), (a=1+gz^5+z^7), set
[
 b=-rac{det(a,v)}{det(u,v)},qquad
 c=-rac{det(u,a)}{det(u,v)},qquad
 det(p,q)=rac{ar p q-par q}{2z^5}.
]
This is the original length word of the compulsory-(Q_2) experiment
with (Q[3]=1). Both walks close by substitution. The replay verifies
strict positivity of the affine side lengths at both chamber endpoints,
hence throughout. For each edge, the next side vectors in order have
positive perpendicular projections followed by negative ones, with a possible
zero at the transition. Since they sum to zero and the first and last
projections are strict, every intermediate vertex lies strictly on the
interior side of the edge. Thus the closed walks bound strictly convex
polygons and have the listed corner angles.

A pose (Q_iR@h) places native vertex (i) at its anchor, reflects the
tile, and rotates it so its corner starts on ray (h) and runs
counterclockwise. (D) uses the direct hand. The first test uses
(Q_2D@5,Q_0R@14,P_2R@19) at (O=0),
(Q_5D@15) at (U=z^{19}), and (Q_4D@3) at (X=U+z^3).
Set
[
Y=X+gz^7,quad B=bz^{14},quad G=gz^5,quad Z=U+cz^3.
]
The ten pairwise separation checks all pass. Closed disks of radius
(1/4000) are covered at (O,U,X) in this packing. Every vertex
gap has an angle composition from the native corners and the straight angle.
The four specified open joints have gaps ((7,4),(10,6),(1,6),(17,6))
at (Y,B,G,Z), respectively, with each pair giving its starting ray
and size.

## First geometric loss

The only (72^circ) corner is (Q_4), and a gap this small admits
one corner and no straight or multi-corner fill. Its two hands at (Y)
are geometrically distinct. Both strictly overlap the central (Q_2D@5),
as certified by an explicit common interior point strictly inside every
support of both tiles in each case. The replay stores the point and the
twelve signed support determinants.

The following table gives both far endpoints on each flank and the gap
forced by the two flanking faces at their first endpoint.

| Filler at (Y) | Ray | Original flank end | Filler flank end | First endpoint gap |
|---|---:|---|---|---|
| (Q_4D@7) | 7 | (X+z^7) | (Y+cz^7) | ((5,2)) |
| (Q_4D@7) | 11 | (G=Y+sz^{11}) | (Y+z^{11}) | ((9,2)) |
| (Q_4R@7) | 7 | (X+z^7) | (Y+z^7) | ((5,2)) |
| (Q_4R@7) | 11 | (G=Y+sz^{11}) | (Y+cz^{11}) | ((11,4)) |

In particular (0<1-g<1<c), so on ray 7 both hands overrun
the remaining (1-g) of the original flank. Its (144^circ)
corner against a filler edge leaves (36^circ). No native sector can
cover any part of that single gap without overlap. The direct hand
meets none of (B,G,Z). The reflected hand contributes sectors
(1,ldots,10) at (G) and meets neither (B) nor (Z). This
contribution overlaps sectors of (Q_2D@5) already incident at (G).

The simultaneous test before adding a filler at (Y) considers all
12 native (108^circ) corner labels at each of (B,G,Z).
Their individually admissible pools have sizes (12,9,12).
All 1,296 labeled combinations pack, giving 245 after identifying poses
by their vertex sets. Every geometric packing covers the six closed disks at
(O,U,X,B,G,Z) with radius (1/4000). Testing the connected gaps at
every vertex leaves 63 geometric packings, in nine groups of seven
indexed by the geometric choices at (G,Z).
All 63 retain exactly the same (72^circ) gap at (Y).
For example, the additions (P_0D@10) at (B), (P_0R@1) at (G),
and (P_0D@17) at (Z) give one such packing. The strict overlap at
(Y) is independent of every companion choice. The geometric test
therefore reaches no packing beyond (Y) for the prescribed seed.

## Exhaustion independently of the chosen patch

A tiling is locally finite. A tile meeting a bounded disk lies in
its enlargement by the maximum tile diameter, and tile interiors are
disjoint and have a fixed positive lower bound on area. At a boundary
point the incident sectors therefore form a finite fan. The allowable
sector sizes are (4,5,6,8,9,10), with (10) contributed by a
side interior. No tile interior can coexist with a boundary sector
of another tile at that point.

A (Q_2) sector of size (9) leaves (11), whose only ordered
compositions are (5+6) and (6+5). Normalize (Q_2) by an isometry.
For each order there are two hands of (Q_0) and two hands of each of the
six native (108^circ) corners. Hence every tiling containing (Q)
has one of 48 labeled stars.

The coordinate-free verifier uses the following rule at any shared
ray. Let the two flanks have lengths (L,S) and far corner sizes
(alpha,eta). The first endpoint gives a gap of (10-alpha)
for (L<S), (10-eta) for (L>S), or (20-alpha-eta) for
(L=S). For the next recursion state, advance each flank that reaches
its native endpoint to its following side in the same walking
direction. A flank whose endpoint is farther away contributes its
remaining length on the current side. The two sectors lie on opposite
sides of the contact line, so the one remaining gap is bounded by the
resulting flanks.

For a positive gap every possible ordered composition is considered.
Any composition containing a straight sector is kept viable, giving
it every possible slide. For a corner-only composition, the angles
determine the directions and all hands and corner labels are tested.
Each shared ray between consecutive sectors gives a required child
joint. A gap is rejected only if it has no composition, or every
fill has some rejected child. A zero gap is always retained.
Other contacts and compatibility between child choices are ignored,
so rejection is a necessary-condition proof for arbitrary tilings.

| First depth of rejection, with depth 0 testing the first endpoint angles | Labeled stars |
|---|---:|
| 0 | 40 |
| 1 | 6 |
| 2 | 0 |
| 3 | 2 |

The last two labels are (Q_2D,Q_0R,P_0D) and (Q_2D,Q_0R,P_2R).
They represent the same geometric star because the native pentagon
reflects by vertex map (imapsto 2-imod 5). The computation uses
only exact signs in (mathbb Q(z)). It records 25 distinct queried
strict signed affine expressions and verifies that all queried ties are
polynomial identities. The intersection of their positive intervals
with the positive-(g), (s>0) parameter domain is ((lambda,0)).
The same finite rejection tree thus holds for every parameter there.

A tiling using only (P) would require (6m+10n=20) at a
pentagon vertex for integers (mge1,nge0), which is impossible.
Together the two arguments exclude a plane tiling in the stated
chamber, including reflections and partial contacts. The allocation's
extension and competing-period test has no surviving input.

## Replay

Run the two computations in the locked environment. The second command
can emit a fresh certificate with the flag shown.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/row-three-reversed-flank-recursion.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/row-three-reversed-flank.py
~~~

[Exact poses, support determinants, endpoint data, and representative packing](../certificates/row-three-reversed-flank.json).
