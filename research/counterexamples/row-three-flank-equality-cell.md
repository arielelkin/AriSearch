# Periodic cell at the row-three flank equality

At \(t=1,\ \delta=1/1000\) the changed-angle pair with \(Q[3]=g\)
admits a doubly periodic tiling. The cell contains four pentagons and
four hexagons. Its lift contains the prescribed \(Q_2\) star, the two
additional hexagons, and simultaneous closures at \(B,G,Y,Z\).

## Exact geometry

Use \(z=\exp(\pi i/10)\), \([a,b]=\operatorname{Im}(\overline a b)\),
\(g=1+\(z^2+z^{18}\)/1000\), and \(s=999/1000\). The counterclockwise
walks start at zero and use length times \(z^h\) on an edge of heading
\(h\).

| Tile | Headings | Lengths |
| --- | --- | --- |
| \(P\) | \(0,4,8,12,16\) | \(1,1,g,s,g\) |
| \(Q\) | \(0,4,5,7,13,15\) | \(1,b,g,g,c,b\) |

Set \(a=1+g\(z^5+z^7\)\), \(L=z^4+z^{15}\), \(M=z^{13}\).
Then \(b=-[a,M]/[L,M]\), \(c=-[L,a]/[L,M]\).
The replay checks closure, positive lengths and strict support of
every edge on both walks. A pose \(Q_iR@h\) means a reflected \(Q\) with
native corner \(i\) at its anchor and its interior sector starting
counterclockwise on ray \(h\). Use \(D\) for the direct hand.

Writing \(U=z^{19}\), \(X=U+z^3\), \(Y=X+gz^7\), \(Z=U+cz^3\),
\(B=bz^{14}\), \(G=gz^5\), the starting five faces are
\(Q_2D@5,Q_0R@14,P_2R@19\) at zero, \(Q_5D@15\) at \(U\),
and \(Q_4D@3\) at \(X\). At \(Y\) the pentagon and the added
\(Q_4\) end together with sectors 6 and 8. At \(Z\), the
\(Q_5\) tile's corner of size 4 meets the length-\(c\) edge
of \(Q_4D@3\) at strict displacement \(\(c-1\)z^3\) from \(X\).
The other incident sector is straight. Each leaves a gap of size 6.
The four gaps at \(B,G,Y,Z\) start on rays \(10,1,5,17\).

## Local experiment and finite period screen

Each of the four gaps has exactly twelve labeled native fills, since
a straight sector or a pair of corners is too large. Against the five
faces the pools have sizes \(12,2,2,12\). Every legal \(G\) label
and every legal \(Y\) label describe the *same* pentagon. Indeed
\(Y-G=sz\), and its short side \(P[3]\) joins those two anchors.
Counting that face once gives 576 labeled simultaneous packings
(49 geometries) of eight tiles. Exact tangent sectors and strict
clearance of inactive supports certify closed disks of radius
\(1/4000\) at the origin and at \(U,X,B,G,Y,Z\). There are 288
labeled packings (21 geometries) with no noncomposable gap at any
vertex. Six \(Z\) labels have a terminal \(36^\circ\) gap
including the direct hexagon, which also leaves a \(126^\circ\) gap.
The other six \(Z\) labels are pentagons.

The deepest retained growth path first attacks a \(72^\circ\) gap
on ray 12. Both hands pack and only \(Q_4R@12\) passes the next
angle test. The next three sites have angles \(90^\circ,144^\circ,108^\circ\). The replay places only all-corner compositions at sites
without a possible straight sector, comparing all supports and
rechecking every vertex after each fill. Of 37 distinct visited
packings, 23 die at the chosen gap, 11 expand and three reach the
four-round depth cap. One reaches 12 tiles and covers twelve
radius-\(1/4000\) disks. The fixed 12-tile inventory has 205 nonzero
opposing-edge endpoint shifts modulo sign and zero area matches
among their 20,910 unordered pairs. The eight-tile cell below uses
a different inventory and generator.

## Rigid motions and cell

The independent flank recursion checks all 48 labeled compulsory \(Q_2\)
seeds. It removes 16, 28 and two labels in the first three tests,
then no additional labels through depth four. The two labels left
are one physical seed, with \(P_0D@19\) or \(P_2R@19\) at zero.
The recursion accepts every composition containing a straight sector
conservatively.
Further flank tests on this seed force \(P_1D@10\) at \(B\),
\(P_3D@1\) at \(G\), \(Q_5D@15\) at \(U\), \(Q_4D@3\) at \(X\),
and \(P_0R@17\) at \(Z\), up to equivalent labels.

Let \(W=U+bz^{15}\) and \(J=X+g\(z^5+z^7\)\). The isometries
\(F\(w\)=W+z^{19}\overline w\) and \(H\(w\)=J-w\) carry the central
hexagon to the reflected partner at the origin and to the direct
hexagon at \(X\). The tile at \(U\) is the central hexagon translated
by \(u=U-g\(z^5+z^7\)-cz^{13}\). The second period \(v\) is the
translation of \((H\circ F)^2\),
\[
v=J-W-z^{19}\overline{\(J-W\)}.
\]
Fold copies of the cluster under the identity, \(F,H,F\circ H\)
modulo \(\mathbb Z u+\mathbb Z v\). Representatives are

| Pose | Anchor |
| --- | --- |
| \(Q_2D@5\), \(Q_0R@14\), \(P_2R@19\) | \(0\) |
| \(Q_4D@3\) | \(X\) |
| \(P_1D@10\) | \(B\) |
| \(P_3D@1\) | \(G\) |
| \(Q_4R@12\) | \(F\(X\)\) |
| \(P_3R@12\) | \(F\(G\)\) |

Two exact replays independently compute
\([u,v]=4\,\mathrm{area}\(P\)+4\,\mathrm{area}\(Q\)>0\).
A meeting pair of polygons must have overlapping closed coordinate
boxes in the basis \(\(u,v\)\). Across all ordered pairs of
representatives, including self-shifts other than shift zero,
this gives 48 comparisons. All have a separating axis permitting
boundary contact. The compact union on the torus thus has full
area and disjoint interiors. Its complement is open, so full
area makes it empty. The plane lift is a tiling with nonzero
translations \(u,v\). The verifier also matches every prescribed
cluster face modulo the lattice.

## Replays and scope

SageMath 10.9, deterministic exact arithmetic in \(\mathbb Q\(z\)\)
and exact real algebraic comparisons, with assertions enabled.
The geometric search budgets four growth rounds and 48 visited
nodes. The period construction folds only the four displayed
copies. The independent cell check is exhaustive for meeting
translates of the explicit lattice.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/searches/row-three-flank-equality.py
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/reviews/row-three-flank-equality-recursion.py
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/searches/row-three-flank-equality-forced.py
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/reviews/row-three-flank-equality-cell-check.py
~~~

[Cell certificate](../certificates/row-three-flank-equality-cell.json) ·
[Growth certificate](../certificates/row-three-flank-equality.json) ·
[Replay audit](../reviews/row-three-flank-equality-cell-review.md)

The periodic escape settles this metric as an aperiodicity candidate.
The certificates concern the stated sample.
