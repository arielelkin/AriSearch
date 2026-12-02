# Slot 031 falsification review of the seed-15 collar and periodic cell

**Verdict.** Valid at the saved metric. The eleven-face collar encloses
the newly inserted pentagon and avoids the seed-4 aligned P0/Q5
incidence. Its eight-representative cell tiles the plane periodically.
This retires the saved metric as an aperiodicity candidate.

The [independent replay](changed-angle-q6-seed15-collar-check.sage)
rebuilds the native polygons from the saved lengths and 24th roots of
unity embedded in the algebraic reals. It checks all seven original
poses and both P2 hands by clipping. The direct endpoints are exactly
tile 0 Q3 and tile 3 Q5, with only two incident faces at each before
filling. Its (6	imes4) Cartesian product supplies two survivors.
Each of the five rejected first-endpoint placements already conflicts
with tile 0 alone, and each reflected second-endpoint placement already
conflicts with tile 3 alone. At each decisive point, the two faces leave
a width-1 sector. No supplementary filter is needed. The ordinary
alphabet includes width 12 throughout.

A whole supported tile in the P0 completion initially looked like a
pass, but it contains the forbidden directed contact ((9,3)).
Exact coordinate and orientation tests distinguish it from the Q0
completion. The latter, with the direct Q3 cap, has all five
opposing full edges and disks of radius (10^{-6}) at their
endpoints, with no side subdivisions. The certificate separately
records the two charge conditions along the frontier. The placement
and coverage proof uses ordinary geometry.

Off the tie locus, the reflected hand's two opposed width-11 tips
give a gap of width 1 at the nearer tip or width 2 when tied, provided
the directed contact is preserved. For the direct hand on ray 1,
if (p_2<q_3) the nearer P3 leaves 1, but if (q_3<p_2) the
nearer Q3 leaves 7. On ray 5, if (q_5<p_1) the nearer Q5 leaves
1, but if (p_1<q_5) the nearer P1 leaves 5. These comparisons
use only the two faces on the relevant ray. The metric closure,
packing, other contributors, and periodicity away from the sample
remain unclassified. The direct tied completion cannot be used to
decide those cases.

The [periodic witness](../counterexamples/changed-angle-q6-seed15-periodic-cell.md)
uses all eleven collar faces modulo its two shifts. The independent
verifier checks native translations into the eight classes
((0,9),(1),(2,3),(4),(5,7),(6),(8),(10)), exact area equality
and all 113 possible lattice-image intersections with positive-area
bounding-box intersection. All clips have zero area. Equality of
areas gives full coverage because the complement of the finite
closed union on the torus is open. This test catches both a missed
overlap and a fold with a gap. The period is an existence
counterexample to forcing at this metric.
