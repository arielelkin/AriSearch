# Full-seam Q2 star at the changed-angle sample

At $t=1,\ \delta=1/1000$, the prescribed full-seam star has simultaneous exact packings that cover its three outer joints and its center. Every plane extension containing the star is obstructed at or just beyond the outer unit joint.

## Exact poses and gaps

Let $z=\exp(\pi i/10)$, $\phi=z^2+z^{-2}$, and $[x,y]=\operatorname{Im}(\bar x y)$. Write $W(h,n)$ for the wedge of $n$ successive 18° sectors starting counterclockwise at $z^h$. Native walks start at zero and use the following headings and lengths.

| Walk | Headings as exponents of $z$ | Lengths |
|---|---|---|
| P | $(0,4,8,12,16)$ | $(1,1,g,1-\delta,d)$ |
| Q | $(0,4,5,7,13,15)$ | $(1,b,g,1,c,b)$ |

Here $g=d=1+\phi/1000$. For $a=1+gz^5+z^7,\ u=z^4+z^{15},\ v=z^{13}$, take $b=-[a,v]/[u,v]$ and $c=-[u,a]/[u,v]$. The native angles are 108° at every P corner and $(90°,108°,162°,144°,72°,144°)$ at Q0 through Q5. All lengths are positive and the closed walks turn once with turns strictly between 0° and 180°. Each nonincident vertex lies strictly to the left of each directed side because the signed heights along the other sides first increase and then decrease to zero.

For the sample comparisons put
$A=(\sqrt5-1)/4,\ D=(\sqrt5+1)/4,\ C=\sqrt{10-2\sqrt5}/4,\ E=1-\sqrt{10+2\sqrt5}/4$.
The determinant formulas give
$$
b=\frac{Cg+(2C-1)D}{AD+EC},\qquad
c=\frac{Ag+AD+E(1-C)}{AD+EC}.
$$
Squaring rational bounds gives $309<1000A<310$, $809<1000D<810$,
$587<1000C<589$, and $48<1000E<50$. With $1001<1000g<1002$,
substitution at the interval endpoints gives
$2<c<21/10<5/2<b<27/10<3<c+1$. In particular $1<g=d<2<c<b<c+1$.

Place the Q2 center at $O=0$. Apply each of the three maps below to every vertex $w$ of the corresponding native walk.

| Face | Pose | Sector at $O$ |
|---|---|---|
| Central Q | $w-Q_2$ | $W(5,9)$ |
| Reflected Q | $z^{19}\bar w$ | $W(14,5)$ |
| Reflected P | $z^{13}\overline{(w-P_2)}$ | $W(19,6)$ |

Each convex face lies in its closed sector at $O$, which gives pairwise interior separation. The three full shared rays terminate at $B=bz^{14}$, $G=gz^5$, and $U=z^{19}$. The exposed wedges and their bounding flanks, read from initial ray to terminal ray, come directly from the native walks.

| Joint | Wedge | First flank length and far corner | Last flank length and far corner |
|---|---|---|---|
| $B$ | $W(10,6)$ | $1$, central Q0 | $c$, reflected Q4 |
| $G$ | $W(1,6)$ | $1-\delta$, reflected P4 | $1$, central Q4 |
| $U$ | $W(15,8)$ | $b$, reflected Q2 | $1$, reflected P0 |

The wedges of size six each have 12 choices, namely five P corners and Q1 in both hands. The size-eight wedge admits Q3 or Q5 in both hands, or two successive Q4 corners in all four hands. These are exhaustive even with edge-interior contacts allowed because the smallest native sector is 72° and an incident edge interior spans 180°. Once the sectors are specified, the placement rotations follow from the bounding rays.

## Compulsory obstruction

At $U$, read the flanks of each single filler from ray 15 to ray 3. D denotes a direct placement and R a reflected placement. The table gives the first shared-ray gap against the corresponding seed face, including equal lengths.

| Filler at $U$ | Flank on ray 15 | Flank on ray 3 | First gap on ray 15 | First gap on ray 3 |
|---|---|---|---|---|
| Q3D | $1$ | $g$ | $W(15,6)$ | $W(3,4)$ |
| Q3R | $g$ | $1$ | $W(15,1)$ | $W(17,10)$ |
| Q5D | $b$ | $c$ | $W(14,6)$ | $W(3,4)$ |
| Q5R | $c$ | $b$ | $W(15,6)$ | $W(3,4)$ |

In the Q5D equality on ray 15 the two corners are 162° and 90°, so the gap is 108°. In the Q3R equality on ray 3 they are 72° and 108°. Q3R fails on ray 15 because the short flank of length $g$ ends in Q2 (162°) against a straight sector. For either hand of the first of two Q4 fillers, its ray-15 flank has length $c$ or $1$, both below $b$. It ends at a 144° corner against a straight sector, leaving $W(15,2)$. The internal seam of the double Q4 choice has exact equality in the two mixed hands and then leaves 72°, so the rejection uses ray 15 for all four choices.

For Q3D, Q5D and Q5R the overrun on ray 3 leaves $W(3,4)$ at $X=U+z^3$. The far reflected P0 sector is $W(7,6)$. The residual unit-filler flank starting at $X$ on ray 3 has length $g-1,\ c-1,\ b-1$, respectively. The reflected P0 flank on ray 7 has length $d$. There are exactly two possible Q4 fills at $X$. Their lengths on rays 3 and 7 are $(c,1)$ for Q4D and $(1,c)$ for Q4R. Each flank ends at a 144° corner.

| Filler at $U$ | Q4D obstruction | Q4R obstruction |
|---|---|---|
| Q3D | $W(2,1)$ at $X+(g-1)z^3$ | $W(2,1)$ at $X+(g-1)z^3$ |
| Q5D | $W(5,2)$ at $X+z^7$ | $W(3,2)$ at $X+z^3$ |
| Q5R | $W(5,2)$ at $X+z^7$ | $W(3,2)$ at $X+z^3$ |

For Q3D, $g-1<1<c$, so its far Q2 sector $W(13,9)$ meets a straight sector $W(3,10)$ and leaves 18° in either hand. For Q5D and Q5R the direct Q4 uses the short unit flank on ray 7, with $1<d$. Its far Q3 sector $W(17,8)$ meets the straight sector $W(7,10)$ and leaves 36°. The reflected Q4 uses the short unit flank on ray 3 because $1<c-1<b-1$. Its far Q3 sector $W(5,8)$ meets the straight sector $W(13,10)$ and leaves 36°. All comparisons at this second seam are strict.

At every terminal point counted here, the two sectors alone leave a single positive wedge below 72°. In a locally finite plane tiling the open wedge requires an incident tile. Local finiteness follows from the uniform positive area and bounded diameter of the two compact prototiles. An incident tile cannot fit its sector into the residual wedge. This excludes every extension of the seed independently of the choices at $B$ and $G$ or outside the prescribed star. If a proposed fill collides earlier, it already fails.

## Exact simultaneous search

The replay constructs the walks independently, checks strict convexity, puts all incident corners into the observed wedges, and uses signed supporting half-planes for every tested intersection. A disk passes when its center sectors partition the full circle and every inactive supporting line of each incident face lies at distance greater than its radius.

The Cartesian product of the three joint options has $12\times12\times8=1152$ labelled choices. Twelve have cross-joint interior overlaps. The remaining 1,140 cover radius-$1/4000$ disks at $O,B,G,U$ in the same packing. Of these, 720 fail a first shared-ray test. The 420 that pass have unit fillers Q3D, Q5D and Q5R in 144, 144 and 132 cases, respectively. All 420 have the $W(3,4)$ vacancy at $X$. The replay tests both Q4 hands for each and checks the terminal wedges in every extended candidate that packs.

For a reproducible positive six-face patch, use P0D at $B$ with exponent 10, P0D at $G$ with exponent 1, and Q3D at $U$ with exponent 8. The rotations act on the native walk translated so the indicated corner is the origin. Swapping the $U$ tile to Q5D with exponent 0 or Q5R with exponent 18 gives two competing six-face patches. All three cover the four specified disks.


The second round has 840 choices across the 420 surviving patches. Every reflected Q4 overlaps, and 60, 60 and 48 of the direct Q4 placements overlap for the respective Q3D, Q5D and Q5R unit fillers. The direct Q4 packs in exactly 84 cases for each unit filler. All 252 seven-face packings cover the additional radius-$1/4000$ disk at $X$ and retain the terminal gap in the obstruction table. The other 588 choices overlap.

## Competing translation cells

The bounded screen uses the three six-face witnesses above and their three seven-face extensions with Q4D at $X$ (exponent 10). All inventory positions and orientations are fixed. From each pair of oppositely directed parallel native sides, including pairs on one face, take the four endpoint differences. Discard zero and identify shifts up to sign. Check every unordered pair for covolume equal to the exact inventory area. For any match, closed bounding boxes in basis coordinates bound both integer shift indices. The replay would check the resulting meeting translates for separation, including self-translates, until a collision or full coverage by exact area. There were no covolume matches, so no bases reached those checks.

| Unit filler | Faces | Shifts up to sign | Basis pairs | Covolume matches |
|---|---:|---:|---:|---:|
| Q3D | 6 | 84 | 3,486 | 0 |
| Q5D | 6 | 69 | 2,346 | 0 |
| Q5R | 6 | 84 | 3,486 | 0 |
| Q3D | 7 | 107 | 5,671 | 0 |
| Q5D | 7 | 96 | 4,560 | 0 |
| Q5R | 7 | 111 | 6,105 | 0 |

The 25,654-basis result is restricted to these six inventories and endpoint-derived vectors. The compulsory gap proof excludes any plane tiling containing the exact seed, periodic or otherwise. Other full-seam stars, other incidences, and metric changes are outside the scope of this allocation.

## Replay

The [native verifier](../reviews/row-three-changed-angle-q2-star-check.py) ran to completion under SageMath 10.9. The encoding uses $\mathbf Q(z)$ and exact real-algebraic signs. The deterministic enumeration and lattice screen require no solver, random seed, tolerance, or internal timeout.

~~~
mise exec -- conda run --no-capture-output -n arisearch python -Bu research/reviews/row-three-changed-angle-q2-star-check.py
~~~
