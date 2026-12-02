# Matched pentagon flank at e = 1/4

At this metric the prescribed seam closes, but the pair has no plane
tiling. The decisive obstruction for the prescribed star has moved to
the companion joint at 1. The conclusion concerns this fixed metric.

## Exact geometry

Let \(z=\exp(\pi i/10)\), the designated root of
\(Z^8-Z^6+Z^4-Z^2+1\), and \(e=1/4\). Starting at zero, add
\(\ell_i z^{h_i}\) in cyclic order. Vertex \(i\) starts edge \(i\).
The headings and lengths are

| Tile | Headings | Lengths | Angles in units of \(18^\circ\) |
|---|---|---|---|
| P | 0, 4, 8, 12, 15 | \(a,e,1/2,u,a\) | 5, 6, 6, 6, 7 |
| Q | 0, 4, 8, 11, 17, 18 | \(x,y,1,1,1/2,1+e\) | 8, 6, 6, 7, 4, 9 |

Write \([p,q]=\operatorname{Im}(\overline p q)\). The unique real
solution of \(pr+qs+c=0\) is
\((r,s)=(-[c,q]/[p,q],-[p,c]/[p,q])\).
Use \((p,q,c)=(1+z^{15},z^{12},ez^4+z^8/2)\) for \((a,u)\), and
\((1,z^4,z^8+z^{11}+z^{17}/2+(1+e)z^{18})\) for \((x,y)\).
The denominators are nonzero. The replay verifies positivity,
closure, and strict support of every nonincident vertex. Its field
elements use rational coefficients in ascending powers of \(z\).

A label \(S_iD@h\) or \(S_iR@h\) puts vertex \(i\) at the named
point by a direct or reflected isometry, with its interior cone
starting counterclockwise from ray \(z^h\). Put
\(Q_5D@0,Q_4D@9,Q_3R@13\) at zero. The first joints are
\(A=1,B=z^9/2,C=z^{13}\) with gaps
((14,6),(3,7),(10,7)), as (start, width).
Put \(P_4D@10\) at \(C\), then \(P_0D@10\) at
\(D=C+az^{10}\). The seam from \(D\) to \(E=D+az^{15}\)
has length \(a\) on both sides. At \(D\) the angle is fully
covered. At \(E\) the terminal angles 7 and 6 leave gap (12,7).
The other endpoints of these two pentagons are
\(D+az^{10}\), with gap (10,4), and \(C+uz^{17}\), with
gap (13,4).

| Filler at E, start 12 | Gaps at its forward and backward vertices |
|---|---|
| P4D | (2,15), (15,4) |
| P4R | (8,8), (14,15) |
| Q3D | (2,16), (15,14) |
| Q3R | (2,14), (13,16) |

These are measurements in the six-face patch before the fills at
\(A,B\). For each row, all ten native width-6 choices at \(A\)
and all four native width-7 choices at \(B\) give disjoint interiors
and cover closed disks of radius \(1/4000\) at \(0,A,B,C,D,E\).
Only \(P_1R\) and \(P_2D\) at \(A\) pass the exposed-sector
equation at every vertex, for eight packings per row. Each of these
32 eight-face packings has a compulsory five-unit sector on the
ray from \(A\) in direction 14. Both hands of \(P_0\) fail there. All 64 nine-face children still pack and cover the
six preceding disks and one additional disk, but each has an
impossible angular sector.

## Why this fixed sample fails

In any tiling, finitely many tiles meet a bounded disk, since they
lie in its enlargement by the maximum diameter and have a positive
common lower bound on area. Each vacancy at an incident point is
filled by a cyclic sequence of sectors of widths 4 through 10,
with 10 representing an edge interior. A vacancy between two
incident tiles is a consecutive subsequence of this cyclic list.
At the first end on their common ray, a strict overhang leaves
width \(10-\alpha\) for the shorter tile's terminal angle
\(alpha\). A tie leaves width (20-alpha-eta). The recursion
keeps the first outward side from each terminal corner, or the
untraversed portion of the longer side, as its new flanks.
Zero widths require no completion. For a positive width, try all
ordered sector partitions and all native labels in both hands.
If any partition has a straight sector the checker accepts the
whole state at that depth. Success at separate endpoints may use
incompatible placements. Thus failure of this relaxed recursion
is a necessary obstruction. Induct on the depth, with depth zero
testing just the sector equation.

For the prescribed Q5 star the only joint that fails this test
through depth two is \(A\). The pairs below are the first gap
widths on the rays 14 and 0 after its fill. For the two viable
first-level hands, the last column gives the two successive ray
widths for each hand of the compulsory five-unit filler on the
ray-14 side.

| Fill at A | First widths | Widths after P0D and P0R at the width-5 gap |
|---|---|---|
| P1D | 4,2 | |
| P1R | 5,6 | (1,6), (1,7) |
| P2D | 5,6 | (4,3), (3,3) |
| P2R | 4,2 | |
| P3D | 3,2 | |
| P3R | 5,3 | |
| Q1D | 1,2 | |
| Q1R | 2,2 | |
| Q2D | 1,2 | |
| Q2R | 1,2 | |

For P1R the five-unit vacancy has directed lengths \(1/2-a,a\)
and terminal labels \(Q_5,P_4\). Both P0 hands overrun the first
flank because \(1/2-a<a\), leaving one unit at \(Q_5\).
For P2D the corresponding lengths are \(5/4,u\), ending at
\(Q_0,P_4\). Both P0 hands overrun the second flank because
\(u<a\), leaving three units at \(P_4\). These comparisons
identify the contacts that would have to change to preserve
either companion fill in a related construction.

An arbitrary tiling containing a hexagon has a native Q5 point.
Normalize its host to \(Q_5D@0\) at zero by a global isometry.
The complement to its width 9 has exactly the ordered partitions
\(4+7,5+6,6+5,7+4\). Their labeled counts are 8, 20, 20, 8.
The directed-length replay excludes 44, 10, and 2 of these
56 normalized stars at first losing depths zero, one and two.
The separate polygon search finds no frontier through four fills.
Its counts of terminal children at the four fill depths are
14, 22, 6, and 4 after discarding the 44 initially impossible
stars. The depth measures in the two replays differ because the
geometry search fills one chosen site at a time, and the length
recursion relaxes each endpoint independently.

For P alone, \(6+7+7\) is the only full star containing 6 when
the allowed sizes are \(5,6,7,10\). Every size-6 corner needs two
size-7 corners at its site. Sum over sites in a square of side
\(R\). All tiles except those within bounded distance of the
boundary contribute either all corners or none. There are
(O\(R\)) boundary tiles by disjoint interiors and common positive
area. The number \(N\) of wholly included pentagons is
\(\Omega(R^2)\), since they cover a square inset by the diameter.
The angular demand gives (6N\le N+O\(R\)), a contradiction.
This argument is independent of the metric.

## Exact search domain and replay

SageMath 10.9, deterministic exact cyclotomic arithmetic and real
algebraic comparisons, with no numerical tolerance or random seed.
The prescribed domain tests \(4\times10\times4\) simultaneous
fillings and both P0 hands of each angularly viable parent.
The complete exclusion is the directed-length check of 56 root
stars through depth two. The polygon search independently follows
a minimum finite branching gap through at most four fills, retaining
possible straight-edge sectors wherever applicable.

The period screen uses the 32 angularly viable eight-face patches and
the two deepest angularly viable six-face packs from the all-star
growth. For each of these 34 packs, form every relative isometry
between same-species faces. Translations are offset differences for
isometries with the same linear part and squares of reflected
relative isometries. Identify signs of a translation, and test every
pair as a candidate lattice basis. The 1,544 pairs all fail the
necessary area test over every nonempty inventory bounded by the
patch counts. For each of the 326 single translations, fold all
patch faces into orbit representatives. A full straight strip from
these representatives needs area \(\max[u,p]-\min[u,p]\) per
translation \(u\), where the extrema run over patch vertices \(p\).
Every strip trial fails this equality. These are bounded domain
checks. The local obstruction supplies the tiling exclusion.

From the repository root, with assertions enabled, run

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/mixed-angle-matched-pentagon-flank.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/mixed-angle-matched-pentagon-flank-check.py
```

The optional `--certificate PATH` of the first command writes to a
previously absent path. No wider metric family is evaluated here.
