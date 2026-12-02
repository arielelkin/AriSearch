# Periodic cell for the row-2 half-turn motif

The row-2 regular pentagon and hexagon admit a doubly periodic tiling.
The cell contains two copies of each prototile and includes the three
tiles of the replacement seed. This rules out aperiodicity for this
metric across all choices of seed.

## Native faces and lattice

Write \(z=\exp(2\pi i/20)\). All indices are zero-based. The positively
oriented native pentagon is
\((0,1,1+z^4,z^2+z^6,z^6)\). The positively oriented native hexagon \(Q\)
has vertices

```text
0
1
(6 + 3z² - 2z⁴ +  z⁶)/5
(6 + 3z² - 2z⁴ + 6z⁶)/5
(1 + 8z² - 7z⁴ + 11z⁶)/5
(1 - 2z² + 3z⁴ + z⁶)/5
```

Its edge headings in units of 18° are \((0,1,6,8,14,15)\).
The lengths are positive, with pattern \((1,B,1,1,C,B)\) and three
distinct values. The vectors \(z+z^{15}\) and \(z^{14}\) are linearly
independent over the reals, so closure uniquely determines \(B,C\).
Thus the hexagon realizes row 2 in the
[source certificate](../certificates/regular-pentagon-three-length-second-coronas.json).

Use the four faces in this order.

1. \(P\), the native pentagon.
2. \(q=1+z^2(Q-Q_3)\), so \(q_3=P_1\) and \(q_4=P_0\).
3. \(p'=P_1+P_2-P\), the half-turn across \(P_1P_2\).
4. \(q'=q_1+q_2-q\), the half-turn across edge 1 of the placed hexagon.

The lattice basis is
\(u=P_3-q_1=(-11+12z^2-3z^4+9z^6)/5\) and
\(v=P_4-q'_5=(-11+2z^2-8z^4+14z^6)/5\).
Their determinant is \(6z-2z^3+3z^5-4z^7>0\). The two native
areas are equal, and the determinant is four times either area.

## Exact checks

The independent replay reconstructs the native polygons from the
coordinates above and checks the angle and length words, strict
convexity, seed incidences and determinant. For each ordered pair of
representatives, the coordinate box in basis \(u,v\) bounds all integer
shifts at which the two closed polygons can meet. Checking the 34
nontrivial ordered shifts in those ranges by exact separating axes
gives disjoint interiors. The torus images form a closed packing.
Their total area equals the torus area. A nonempty complement would be
open and have positive area, so the images cover the torus and their
lattice translates cover the plane.

The replay also checks opposite directed edge coverage on the quotient.
Each of the 22 native edges has complete interval coverage from
translated edges. Edge 4 of each hexagon is split into
two pieces. Each of the other 20 edges has one covering interval.

For burial, enlarge the axis-aligned bounding rectangle of
\(P\cup q\cup p'\) by \(1/10\) in each of the four outward directions.
The replay bounds the shifts in lattice coordinates and keeps exactly
the closed polygons meeting the rectangle by exact separation. The
resulting 13-tile patch has 6 pentagons and 7 hexagons. Its union covers
the closed rectangle by the plane witness, placing the entire seed
and its seam endpoints in the interior.

## Search scope and replay

For each placement reached, the search domain was the unordered pairs
of distinct nonzero vertex differences of that motif, with signs identified. Certified interval rejection and
exact determinant equality screened for the mixed area. This includes
bases that induce partial-edge contacts. Both reached placements are
interior-disjoint before translation.

- Edge 0 has 15 distinct vertices and 68 differences up to sign. All
  2,278 pairs were tested. Six determinants matched and all six bases
  failed packing. Independently, the 108° gap at \(q_1\) starts on
  ray \(z^{17}\). It requires a pentagon and its unique pose overlaps
  \(p'\) in the interior. This excludes the four-face edge-0 motif.
- Edge 1 has 14 distinct vertices and 56 differences up to sign. The
  first 840 pairs, of 1,540, yielded one matching determinant and the
  verified cell above. The search stopped at that witness. Edges 2–5
  were outside the completed search prefix.

The exact [search certificate](../certificates/regular-pentagon-row-2-half-turn.json)
retains the finite domain counts and winning basis. The
[collar certificate](../certificates/regular-pentagon-row-2-half-turn-collar.json)
lists each face as its representative index and its two integer shifts.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-row-2-half-turn.py
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/regular-pentagon-row-2-half-turn-check.py
```
