# Compulsory Q2 vertex of the changed-angle pair

**Scoped decision.** The changed-angle pair is untileable at
\(t=1,\ \delta=1/1000\). The obstruction applies on the normalized
line \(t=1\) for \(0<\delta<z^3-z^7-1\), where \(z=\exp(\pi i/10)\).
The geometric packing and period screens concern the sample.

## Native geometry and exhaustive angle rule

Index vertices and edges starting at zero, with edge \(j\) between
vertices \(j\) and \(j+1\) modulo the number of vertices. Set
\[
 \phi=z^2+z^{-2},\qquad g=1+\phi\delta,\qquad s=1-\delta .
\]
The counterclockwise walks start at zero. Headings and angles use
units of \(18^\circ\).

| Tile | Headings | Edge lengths | Corner sizes |
| --- | --- | --- | --- |
| \(P\) | \(0,4,8,12,16\) | \(1,1,g,s,g\) | \(6,6,6,6,6\) |
| \(Q\) | \(0,4,5,7,13,15\) | \(1,b,g,1,c,b\) | \(5,6,9,8,4,8\) |

The complex closure of \(Q\) is
\((z^4+z^{15})b+z^{13}c=-(1+gz^5+z^7)\). Solving with this equation
and its conjugate gives the real lengths \(b,c\). The walk of \(P\)
closes by substitution. The inequalities \(b>c>2\), \(c>g\) and
\(0<s<1<g\) give positivity for \(0<\delta<1\). For any edge,
the other edge vectors first have positive and then negative
perpendicular projection relative to that heading as the walk
goes around. The cumulative heights stay strictly positive
between the endpoints of that edge, so its line strictly supports
the walk. [Affine length checks](../reviews/slot-016-changed-angle-q2-star-hostile-2026-12-02.md)

A tiling by these polygons is locally finite. A tile meeting a
bounded disk lies in the disk enlarged by the maximum tile diameter,
and all interiors have an area bounded below. Thus every point on a
tile boundary has a finite fan of incident sectors. Their sizes come
from corners \(4,5,6,8,9\) or from a straight side \(10\). An interior
sector of size \(20\) would overlap any incident tile of positive
angle. A \(Q_2\) corner leaves \(11\), whose only ordered compositions
are \(5+6\) and \(6+5\). Put \(Q_2\) at zero by an isometry, with its
wedge starting on ray 5 and ending on ray 14. There are exactly
\(2\cdot6\cdot2^2=48\) labeled completions of the fan. They include
both hands of \(Q_0\), both hands of each \(108^\circ\) corner,
and both orders. At the sample, separating supports and inactive
support clearances certify all 48 labeled packings with a
radius-\(1/4000\) center disk.

## First endpoints and the second flank test

The independent replay uses lengths, corner sizes, and the previous
or next native side. At a shared ray, let the clockwise and
counterclockwise flanks have lengths \(L,R\) and far corner sizes
\(\alpha,\beta\). The first endpoint and its remaining two flanks
are determined by the row below. An advanced flank continues from
the far corner along the next side in the same native walking
direction. [Independent flank replay](../reviews/row-three-compulsory-q2-flanks.py)

| Comparison | Missing sector size | Clockwise flank | Counterclockwise flank |
| --- | --- | --- | --- |
| \(L<R\) | \(10-\alpha\) | Advanced | Residual \(R-L\) |
| \(L=R\) | \(20-\alpha-\beta\) | Advanced | Advanced |
| \(L>R\) | \(10-\beta\) | Residual \(L-R\) | Advanced |

These rules include strict partial contacts because the longer flank
contributes a straight angle at the first endpoint. The two
bounding tiles lie on opposite sides of the shared ray's line, so
their sectors at the endpoint enclose a single open gap and its two
bounding rays. Other tiles already present can supply part of an
angular composition of this gap.

For every first gap, enumerate all ordered angle compositions. For
each all-corner composition, place each native corner and hand in the
induced direction. Test every shared ray between successive sectors,
including the two original flanks, by the same table. A gap of size
zero is retained, and any composition with a straight sector is kept
as potentially viable with its full range of slides. A branch is
rejected only if a required gap admits no composition, or if all its
possible fills have a rejected child. Allowing independent choices
at different sites even when fills overlap makes the test necessary
for plane extension.

| Earliest obstruction, counting rounds of fills at first joints | Labeled center stars |
| --- | ---: |
| 0, an impossible first gap | 16 |
| 1, every fill at a required first joint has an impossible child | 28 |
| 2, the same test at the next joint | 4 |

The replay samples all comparisons at \(\delta=1/1000\) and records
the signed affine expressions it evaluated to complete this finite
rejection proof. It verifies all zero comparisons as polynomial
identities. The 26 distinct positive expressions stay positive on
\(0<\delta<z^3-z^7-1\), as computed by intersecting their open exact
sign intervals with \((0,1)\). This proves the same rejection tree
on that interval. The upper endpoint and larger values are outside
this certificate.

## Exact positive patches and the new incidence

The geometric replay uses the sample native polygons in
\(\mathbb Q(z)\), exact real algebraic signs, and edge supports of
both polygons in each pair. The first 16 rejected seeds contain a
gap of \(36^\circ\) or \(54^\circ\). For each of the 32 others all
first gaps have sizes \(4,5,6,8\), so no straight angle fits. At
each joint the replay places all corner fills separately and tests
their simultaneous products. It certifies 3,808 labeled packings,
each with a closed disk of radius \(1/4000\) at the center and at
all three first joints. Checking every vertex leaves 1,128 labeled
packings that pass the angle composition test. All have reflected
\(Q_0\) on ray 14 and one of the following pentagon poses at ray
19. [Geometric replay](row-three-compulsory-q2.py)

| Pentagon corner and hand | First middle gap | Middle fills still viable | Four-disk packings after the composition test |
| --- | --- | --- | ---: |
| \(P_0\) direct | \(144^\circ\) at \(U=z^{19}\) | \(Q_3\) direct, \(Q_5\) both hands | 420 |
| \(P_2\) reflected | \(144^\circ\) at \(U\) | same three fills | 420 |
| \(P_3\) direct | \(72^\circ\) at \(S=sz^{19}\) | \(Q_4\) reflected | 144 |
| \(P_4\) reflected | \(72^\circ\) at \(S\) | \(Q_4\) reflected | 144 |

Reflection of the native pentagon maps vertex \(i\) to \(2-i\)
modulo five, since edge \(j\) and edge \(1-j\) have equal lengths
and all turns are equal. The first two rows give the same physical
pentagon, as do the last two. The first pair has the flanks around
\(U\) and \(U+z^3\) of the
[full unit-seam obstruction](../reviews/slot-016-changed-angle-q2-star-hostile-2026-12-02.md).

For the last two rows the pentagon's \(s\)-flank ends at \(S\)
before the unit flank of reflected \(Q_0\) reaches \(U\). The
\(72^\circ\) gap starts on ray 19. A direct \(Q_4\) uses the unit
flank against the pentagon's length \(g\) on ray 3 and leaves a
\(36^\circ\) gap at its far corner. A reflected \(Q_4\) uses \(c>g\)
on ray 3 and a unit flank on ray 19. The latter overruns the
residual \(\delta\) to \(U\). This removes the slot 016
\(144^\circ\) sector at \(U\) and produces a \(72^\circ\) gap there
from ray 15 to ray 19. Either hand of its compulsory \(Q_4\)
then has a flank of \(1\) or \(c\) against \(b\) on ray 15.
Both end at a \(144^\circ\) corner against the straight edge,
leaving \(36^\circ\).

The exact geometric replay tests 2,256 compulsory continuations,
two \(Q_4\) hands for each of the 1,128 packings. There are 1,176
overlaps and 1,080 labeled seven-face packings. Each such packing
covers a fifth disk of the same radius and leaves an \(18^\circ\)
or \(36^\circ\) gap at a vertex. The positive patches include 576
labeled seven-face packings in the strict partial incidence.

## Bounded period attack

The certificate retains one six-face inventory per surviving
labeled middle fill and one seven-face inventory per successful
next hand. Each pose specifies the native corner, hand,
counterclockwise starting ray and exact anchor coefficients in
increasing powers of \(z\). The 18 labeled inventories give nine
geometric inventories. For each inventory the replay generates
nonzero endpoint differences between oppositely directed parallel
edges, modulo sign, and tries every unordered pair as a lattice
basis. Of 75,632 pairs in the labeled inventories, zero absolute
determinants match the exact inventory area. The replay would
check each area match against all meeting lattice translates
using exact bounds in lattice coordinates. Zero bases reached
that check. This finite screen concerns the retained inventory
geometries and the stated basis generator. [Exact poses and period statistics](../certificates/row-three-compulsory-q2-poses.json)

## Whole-pair conclusion

A plane tiling containing \(Q\) would have a \(Q_2\) vertex with
one of the 48 central fans. The exhaustive local obstruction
excludes all of them. A tiling using only \(P\) would require
\(6m+10n=20\) at one of its vertices with \(m\ge1,\ n\ge0\), which
has no solution. Thus the whole sample pair and the certified open
parameter interval are untileable with arbitrary partial contacts
and reflections.

## Replay

Run each with SageMath 10.9 in the repository environment. The
replays use exact arithmetic, with no solver, random seed or
internal timeout.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/row-three-compulsory-q2-flanks.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/row-three-compulsory-q2.py
~~~
