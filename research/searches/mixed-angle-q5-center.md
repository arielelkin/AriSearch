# Mixed-angle pentagon at the redesigned compulsory Q5 center

The locked sample has positive local packings. Every compulsory hexagon
center nevertheless reaches an impossible gap within four forced fills.
The short pentagon edge excludes a pentagon-only tiling of this sample.

## Exact sample and positive patch

Take \(z=\exp(\pi i/10)\), the designated root of
\(Z^8-Z^6+Z^4-Z^2+1\), and \(e=1/1000\). For a list of headings
and lengths, start at zero and walk counterclockwise by the vectors
\(\ell z^h\). The native vertex indexed \(i\) starts edge \(i\).

| Tile | Headings | Lengths | Vertex angles in units of 18° |
|---|---|---|---|
| P | 0, 4, 8, 12, 15 | \(1/2,e,1/2,u,v\) | 5, 6, 6, 6, 7 |
| Q | 0, 4, 8, 11, 17, 18 | \(x,y,1,1,1/2,1+e\) | 8, 6, 6, 7, 4, 9 |

Write \([a,b]=\operatorname{Im}(\overline a b)\). For
\(ar+bs+c=0\), use
\((r,s)=(-[c,b]/[a,b],-[a,c]/[a,b])\). The ordered input triples
are \((1,z^4,z^8+z^{11}+z^{17}/2+(1+e)z^{18})\) for \((x,y)\)
and \((z^{12},z^{15},(1+z^8)/2+ez^4)\) for \((u,v)\).
Both replays verify the lengths and strict support.

A label \(S_iD@h\) or \(S_iR@h\) puts native vertex \(i\) at the
specified point, using a rotation or a reflected isometry, respectively,
with the counterclockwise sector starting at ray \(h\). At zero the
prescribed star is \(Q_5D@0,Q_4D@9,Q_3R@13\).

| Ray from zero | Endpoints along ray | Gap at first endpoint (start, width) |
|---|---|---|
| 0 | \(A=1\) and \(1+e\) | (14, 6) |
| 9 | both \(B=z^9/2\) | (3, 7) |
| 13 | both \(C=z^{13}\) | (10, 7) |

\(P_2D@14\) at \(A\) matches flanks of length \(1/2\) on ray 14
and \(e\) on ray 0. Its remote endpoints at \(1+z^{14}/2\) and
\(1+e\) leave gaps (13, 5) and (16, 6). At \(B\) and \(C\), independently
choose \(P_4D,P_4R,Q_3D,Q_3R\), with start rays 3 and 10
respectively. All 16 choices give a six-tile packing with closed disks
of radius \(1/4000\) at \(0,A,B,C\) and pass the exposed-sector
equation at every patch vertex. All 16 analogous choices with
\(P_2R@14\) also cover the disks, but leave a width-2 gap at \(1+e\).

## Compulsory completions

Any tiling by the two shapes is locally finite. Tiles touching a bounded
set lie in a bounded enlargement by the maximum tile diameter, and each
uses at least the minimum prototile area there. Thus the local angular
sectors in a tiling cover a full turn. They have widths
\(4,5,6,7,8,9,10\), where 10 is a straight-edge sector and is allowed
throughout. The edges of the connected fan at a joint determine the
successive start rays from an exposed boundary ray. Convex support
determines each tile's exact sector at a patch vertex, including a
vertex inside another tile's edge. A gap without an ordered partition
into these widths is impossible in any extension.

Normalize a chosen \(Q_5\) to \(Q_5D@0\) at zero by a global
isometry. Its complement of width 11 has exactly four ordered
partitions. Taking every matching native corner and both hands gives
the following census.

| Ordered complement | Stars | Excluded at first check | Survive first check |
|---|---:|---:|---:|
| 4 + 7 | 8 | 2 | 6 |
| 5 + 6 | 20 | 18 | 2 |
| 6 + 5 | 20 | 18 | 2 |
| 7 + 4 | 8 | 8 | 0 |

For reference, the independently computed first endpoint widths are
\((4,7,5),(5,7,4),(4,7,9),(6,7,7),(4,6,5),(5,6,4)\) for the
six surviving 4 + 7 stars in replay order. The 5 + 6 survivors are
\((P_0D,P_1D),(P_0D,P_2R)\), and the 6 + 5 survivors are
\((P_1R,P_0R),(P_2D,P_0R)\), with the host at zero in all four cases.

At each surviving node choose a gap with only corner decompositions,
minimizing the number of placements and then breaking ties by width,
start ray, and the coordinate string. Enumerate all ordered
decompositions and all native labels. Gaps with a straight-sector
alternative are left open, including all slides they could involve.
An extension must complete the selected corner-only gap, so this
procedure gives necessary branches even with other gaps left open.
Both replays give the following census, with one step counting one
selected gap completion.

| Step | Impossible angular gap | Still eligible |
|---:|---:|---:|
| 0 | 46 | 10 |
| 1 | 18 | 4 |
| 2 | 6 | 4 |
| 3 | 6 | 2 |
| 4 | 4 | 0 |

The four new 5 + 6 or 6 + 5 stars die after the first forced
\(Q_4\) fill. Along the seam from the center, the side of length \(e\)
ends inside the side of length \(v\), forcing the width-4 filler.
The remaining native flank has length \(v-e<1/2\), and the
filler uses length \(1/2\) or \(1\). Either hand therefore overruns
\(P_4\), whose width 7 against a straight edge leaves width 3.
The deepest
eligible patches occur on the prescribed three-Q seed, with
\(Q_3R@3\) at \(B\). Their next seven-sector is at \(B+z^3\),
starting on ray 0. Two descendants reach six tiles and support
four closed disks in the same packing. Each of their two last
compulsory \(Q_4\) hands leaves a gap of width 1, 2, or 3. The
certificate records both six-tile packings with disk centers and
all 34 terminal growth branches. No state required a straight-sector
slide to be resolved.

In a P-only tiling a width-6 corner can only be completed by two
width-7 corners. Apply this at \(P_1\). Along edge \(P_1P_2\),
its width-7 neighbor uses a side of length \(u\) or \(v\), both
strictly greater than \(e\). At \(P_2\) the straight neighbor
and the native width-6 corner leave width 4, unavailable to P. This
excludes P-only tilings.

## Bounded period attack and replay

For the 16 simultaneous six-tile patches and two deepest eligible
growth patches, take relative pose maps between same-type faces.
Compose maps with the same linear part against each other's inverse,
and square each orientation-reversing relative map. These operations
give translation candidates. Identify vectors up to sign and test all
pairs within each patch. For a tentative cell made from translated
orbits of its faces, the covolume would be a nonzero sum of prototile
areas with counts bounded by the patch inventory. All 362 tested bases
fail this exact condition, so zero meeting-translate tests are reached.
The search is limited to these 18 patches and this motion rule. The
sample exclusion comes from compulsory angular gaps.

Replay with SageMath 10.9 using the following commands.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/mixed-angle-q5-center.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/mixed-angle-q5-flanks.py
```

The geometry replay can recreate the [retained certificate](../certificates/mixed-angle-q5-center.json)
with `--certificate` followed by a fresh path. The sector replay
independently constructs the polygons, checks the directed flank
census, and repeats growth using only exact tangent sectors at known
vertices as its rejection test. It also checks the retained positive
disk and terminal-gap witnesses and the bounded area calculation.
This scope covers the locked metric. Other metrics of these angle
words and the unrestricted convex-pair problem remain open here.
