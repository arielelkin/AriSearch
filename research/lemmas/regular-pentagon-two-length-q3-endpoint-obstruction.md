# Far endpoint obstruction for the case-0 native Q3 stars

The unit regular pentagon \(P\) and the case-0 hexagon \(Q\) cannot tile the plane. The proof uses the far endpoint of one unit seam for three ordered fans and the independently replayed double-pentagon obstruction for the fourth.

## Exact geometry and exhaustive fan domain

Use angle units of 18° and \(z=\exp(\pi i/10)\). Both native polygons start at 0 and have counterclockwise edge vectors \(\ell_i z^{h_i}\). For \(P\), the headings are \((0,4,8,12,16)\) and all lengths are 1. For \(Q\), the headings are \((0,1,7,9,10,15)\) and the lengths are \((1,L,1,1,1,L)\), where \(L=1+z^4-z^6=1+2\cos(72^\circ)>1\). These vectors close. Successive turns give the strict interior-angle words \((6,6,6,6,6)\) and \((5,9,4,8,9,5)\). All indices start at zero.

Any copy of \(Q\) in a plane tiling can be brought to the native pose by a global isometry. The finitely many tiles incident at its vertex \(Q_3\) must cover its residual sector exactly. Local finiteness follows from the uniform positive area and bounded diameter of the two tile types. Each incident tile contributes a native corner or a straight sector of size 10. A straight contribution would leave 2, below every native corner. The ordered sums of 12 from the native corner angles \(4,5,6,8,9\) are
\[
(4,4,4),\qquad (4,8),\qquad (6,6),\qquad (8,4).
\]
The sweep starts on heading 17, directed from \(Q_3\) toward \(Q_2\), and ends on heading 9, directed toward \(Q_4\). For each corner and each handedness the two rays of its sector fix the pose. Convexity contains each tile in its sector at \(Q_3\), so every such prescribed fan is a packing. The unique corner of \(Q\) with angle 4 is \(Q_2\), and the unique angle-8 corner is \(Q_3\). All handed tuples in the three all-\(Q\) orders give distinct stars. The two pentagons are fixed as geometric sets because the regular pentagon has the requisite corner symmetries.

## The common endpoint obstruction

The tile last in the sweep shares the root's unit side from \(Q_3\) to \(Q_4\). The root and that last tile are the only tiles of the star incident at \(Q_4\), since the common ray is outside the closed sectors of the other contributors. The root contributes 9 there.

| Ordered residual fan | Stars | Last tile's side along the seam | Last tile's sector at root \(Q_4\) | Unfilled angle | Status |
| --- | ---: | --- | ---: | ---: | --- |
| \(4,4,4\) | 8 | Native \(Q\) side 2 or 1 | 8 or 10 | 3 or 1 | All dead |
| \(4,8\) | 4 | Native \(Q\) side 2 or 3 | 4 or 9 | 7 or 2 | All dead |
| \(8,4\) | 4 | Native \(Q\) side 2 or 1 | 8 or 10 | 3 or 1 | All dead |

For last angle 4, side 2 has length 1 and brings the last tile's \(Q_3\) to root \(Q_4\). Side 1 has length \(L\) and instead places root \(Q_4\) in the relative interior of that side. The sector of size 10 in the table is thus an actual straight contribution in the patch. For last angle 8, both incident sides have length 1. Sides 2 and 3 bring the last tile's respective vertices \(Q_2\) and \(Q_4\) to the seam's far end. None of the four unfilled angles in the table is a native angle, each is below 10, and two native angles would sum to at least 8. This argument leaves all other gaps unrestricted, including every gap at root \(Q_2\).

The \((6,6)\) row forces the two whole unit contacts. With \(P_0=0\) the two placed pentagons are \(Q_3+z^{17}P\) and \(Q_4+z^{19}P\). The [predecessor proof](../reviews/slot-009-two-length-double-pentagon-hostile-2026-12-01.md) rules out this exact seed. It leaves downstream gaps permitting a straight sector unrestricted, in particular the gap of size 10 at root \(Q_2\). This exhausts every star at \(Q_3\), and hence excludes every occurrence of \(Q\) in a plane tiling. A pentagon-only tiling is also impossible. At a pentagon vertex it would need \(6k+10s=20\) with a positive integer \(k\) and a nonnegative integer \(s\), and there is no solution.

## Checks and reproducibility

The [exact replay](../searches/regular-pentagon-two-length-q3-stars.py) independently assembles the ordered fans from opposite bounding rays in two traversals. The forward sweep constructs poses from the two actual corner vectors and tests convex support lines. The reverse sweep uses the native edge indices and clips polygons to test whether the closed intersection has positive area. It compares all geometric star keys, checks both seam endpoints, and verifies the retained [per-star certificate](../certificates/regular-pentagon-two-length-q3-stars.json). Rotations and gap headings are in 18° units. A pose is encoded as species (0 for \(P\), 1 for \(Q\)), handedness, rotation, and translation in \(\mathbb Q(z)\). The map is translation plus \(z^{\mathrm{rotation}}\) times the native coordinate or its conjugate. All 16 new trees die at their root packing. There are no open or capped leaves, no collar, and consequently no periodicity search on a surviving patch.

SageMath 10.9, deterministic, no random seed. The new enumeration has 16 all-\(Q\) stars and one double-pentagon star. The predecessor replay has a 1,200-node limit per compulsory-fan subtree and finishes in 50 nodes total. A different predecessor traversal, with its own 1,200-node limit, finishes in 43 nodes including the seed.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/regular-pentagon-two-length-q3-stars.py --certificate research/certificates/regular-pentagon-two-length-q3-stars.json
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/regular-pentagon-two-length-double-contact-check.py
```

This closes the exact case-0 metric. The conclusion depends on the specified metric, the angular exhaustion, and the preceding proof for the double-pentagon seed.
