# Simultaneous flank equalities at shared side 1/4

The locked metric is untileable. The two length equalities do create new interior contacts in the prescribed packing. At the other end of the new pentagon, both handed completions of the remaining four-unit sector expose a one-unit gap. The complete compulsory-star census excludes other roots as well. This result concerns the single metric below.

## Exact tiles and poses

Let \(z=\exp(\pi i/10)\), the root of \(z^8-z^6+z^4-z^2+1\) of argument \(\pi/10\). A tile is the counterclockwise walk from zero with edges \(l_jz^{h_j}\). The headings, lengths and corner widths in units of 18 degrees are

| Tile | Headings | Lengths | Corner widths |
| :-- | :-- | :-- | :-- |
| P | 0,4,8,12,15 | \(a,e,b,a,a\) | 5,6,6,6,7 |
| Q | 0,4,8,11,17,18 | \(x,y,1,1,b,1+e\) | 8,6,6,7,4,9 |

Set \(b=1/4\) and solve
\[
(1+z^{12}+z^{15})a+z^4e=-bz^8,\qquad
x+z^4y=-z^8-z^{11}-bz^{17}-(1+e)z^{18}
\]
in the reals. Each coefficient pair has nonzero determinant. The exact verifiers check closure, positivity and all nonincident vertex supports. The approximate values \((a,e,x,y)=(0.353664,0.435932,0.202056,0.807003)\) serve only to identify the solution. A label such as `P2D@14(A)` puts native vertex 2 at \(A\), with the left boundary of its counterclockwise interior sector on ray 14. `D` means direct and `R` reflected.

Use \(O=0\), \(A=1\), \(B=bz^9\), \(C=z^{13}\), \(D=C-a\), \(E=D+az^{15}\), \(W=A+bz^{14}\), \(S=W+az^{13}\), and \(T=W+az^{18}\). The six-face seed is
`Q5D@0(O), Q4D@9(O), Q3R@13(O), P4D@10(C), P0D@10(D), P2D@14(A)`.
It covers closed disks of radius \(1/4000\) at \(O,A,C,D\). Its missing sectors at \(B,E,W\), recorded as (start, width), are \((3,7),(12,7),(13,5)\).

## Simultaneous closures and the remote obstruction

Enumerate both hands of P4 and Q3 independently at both \(B\) and \(E\). All four labels work at \(B\) together with either P4 hand at \(E\). The eight choices using a Q3 at \(E\) overlap. The eight packings cover disks at \(B,E\) in addition to the seed disks and pass all exposed angular checks. At \(W\), both P0 hands pack and cover a seventh disk in every case. The equality is on ray 18, where the length-\(a\) sides end together at \(T\). The ray-13 end \(S\) lies inside the longer flank.

| W filler | Exposed sector at S | Exposed sector at T | Consequence |
| :-- | :-- | :-- | :-- |
| P0R | (13,3) | (14,7) | All four native fills at T pack, closing its disk. The three-unit sector at S persists. |
| P0D | (13,4) | (15,6) | All ten native fills at T pack. Eight per parent pass every exposed-angle check. |

Thus 64 ten-face packings close both \(E\) and \(T\) and cover eight disks with permissible exposed sectors. The only possible fills at \(S\) on this branch are the two Q4 hands. Each packs with all eight nine-face parents and covers an eighth disk at \(S\). With Q4D the two native ends expose \((13,1)\) and \((14,13)\). The one-unit gap is at \(S+bz^{13}\). With Q4R the two native ends expose \((13,3)\) and \((16,1)\), the latter at \(S+bz^{17}\). Both one-unit gaps are exact. Among the 160 labeled combinations filling \(S\) and \(T\) concurrently on the direct branch, 136 pack and cover nine disks. All 136 have an impossible exposed sector. The other 24 overlap.

The geometry replay uses separating edge supports for each pair and exact tangent sectors at each placed vertex. At a covered center it verifies that the incident tangent sectors exhaust a full turn and that each nonincident support of an incident tile is farther than \(1/4000\). The patch is therefore a packing with the specified closed disks. The [certificate](../certificates/mixed-angle-quarter-side-two-seams.json) contains the poses, centers, exposed sectors and representative terminal gaps.

## Complete exclusion at the locked metric

Normalize any Q at its native angle-9 vertex, by applying an isometry to the entire putative tiling. The 11-unit complement must have ordered widths \((4,7),(7,4),(5,6),(6,5)\). Local finiteness follows from the maximum tile diameter and minimum tile area, since all tiles meeting a bounded region are contained in a bounded enlargement. Each incident tile contributes a native corner or a straight sector. The four words and every native handed corner give 56 stars.

Follow the opposing flanks of a shared ray to the nearer endpoint. If one ends first at a corner of width \(k\), the remaining angle is \(10-k\) and the other flank continues with its residual length. If the lengths tie and the terminal angles are \(k,j\), the angle is \(20-k-j\). The outgoing lengths then come from the corresponding native sides. With depth zero, accept any angular decomposition. At positive depth, accept any available decomposition with a straight sector unconditionally. This admits every slide along a tile edge. For each corner-only fan, enumerate all ordered handed native placements and recurse independently on its new adjacent flank pairs. A feasible tiling would survive the recursion by induction on depth. Recursing independently even allows mutually incompatible downstream choices, so a failed branch remains conclusive.

| Complement | Depth 0 loss | Depth 1 loss | Depth 2 loss | Depth 3 loss |
| :-- | --: | --: | --: | --: |
| 4,7 | 4 | 3 | 0 | 1 |
| 7,4 | 8 | 0 | 0 | 0 |
| 5,6 | 11 | 8 | 1 | 0 |
| 6,5 | 16 | 4 | 0 | 0 |
| Total | 39 | 15 | 1 | 1 |

The penultimate star is `Q5D,P0D,P1R`. The last is the prescribed `Q5D,Q4D,Q3R`. At the latter, the independent recursion rules out continuation via the ray-0 and ray-13 endpoint checks at depth three. A direct geometric recursion, using the smallest available forced fan and leaving other straight-sector possibilities open, also exhausts the 17 first-stage survivors. It reaches 36, 18, 12 and 4 packings after one through four fills, of which 28, 12, 10 and 4 have an impossible exposed sector.

A P-only tiling is also impossible. A width-6 corner needs exactly two width-7 corners, with no width-10 alternative, because the residual 14 has only the decomposition \(7+7\) over \(5,6,7,10\). The resulting star uses only one width-6 corner. Each tile supplies three width-6 corners and one width-7 corner. Tiles contained in a square of side \(L\) therefore require six times their count in distinct 7-corners, while tiles meeting the square supply at most their own count. The two tile counts differ by \(O(L)\) using the diameter bound and the disjoint areas in a constant-width boundary band. The interior count is \(\Omega(L^2)\) since it covers the square eroded by the diameter. This is a contradiction for large \(L\).

## Finite period domain and replay

The period attack uses the eight eight-face concurrent \((B,E)\) packings, the eight direct nine-face packings, the 64 direct ten-face packings that pass the angle test at \(T\), and the two deepest eligible six-face packings from geometric growth. For each, use rigid motions between every ordered pair of same-type faces with the native labels aligned. Take translation vectors from the differences of offsets with the same linear part and from squares of the reversing motions, modulo sign. Screen all distinct vector pairs against the exact areas of nonempty inventories bounded by the patch counts and screen every single vector as a straight strip with the whole patch's orbits. Both are finite searches. The exact support replay rejects all 17,613 vector pairs and all 1,606 strip trials by area. A matching area would require folding by the corresponding lattice or strip period and checking the finitely many potentially meeting translates before declaring a period.

Run from the repository root with SageMath 10.9 and assertions enabled. Supply a fresh path in place of `/tmp/quarter-side-two-seams.json` if it already exists.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/mixed-angle-quarter-side-two-seams.py /tmp/quarter-side-two-seams.json
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/mixed-angle-quarter-side-two-seams-check.py research/certificates/mixed-angle-quarter-side-two-seams.json
```

The searches use no random seeds. All geometric equality and order tests use exact cyclotomic field or real algebraic arithmetic. The exclusion of this sample rests on the local proof and count, independent of the bounded period results.
