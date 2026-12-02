# Saturated Q6 corona for the changed pentagon/heptagon

The 32 normalized saturated Q6 stars all fail to close their three outer
seams at certificate metrics 6 and 3. Releasing the host equations produced
a seven-face simultaneous collar, then an eight-face patch on a necessary
tie. The tied labeled collar branch is excluded by an empty next joint.
Other free-length collar branches remain open.

## Domain and exact representation

Use the native angle words and headings in [the changed-angle experiment](two-host-changed-angle.md).
A pose is (kind, native anchor, rotation, hand), with kinds P=0 and Q=1
and the native order retained under reflection. Coordinates and lengths are
coefficient lists in the basis (1,g,g²,g³) where g=sqrt(2)+sqrt(3).
The direct Q6 anchor is the origin. Its 9 in a saturated star forces a
4 and an 11, and 4 is P2. The two orders, two P2 hands, and eight native
11 hands exhaust the 32 cases up to isometry.

On each of the three shared rays, the nearer endpoint has widths (a,12)
if the first side is short, (a,b) if tied, or (12,b) if the first side is
long. Complete the remaining angle by ordered compositions of native widths
and 12, requiring exactly as many charged corners (5,7,9) as 11s. For fixed
metrics every root already fails this test on at least one of the three
rays. The compact certificate stores the native side labels and sign of
the first failure per root. Algebraic-real replay independently constructs
all 64 packings and checks the angle failures including all 12-sector choices.

For free lengths, exact Fourier–Motzkin elimination on the real closure
kernel tests strict inequalities and native equalities over an ordered
algebraic field. The initial ray table retains the feasible comparison
vectors for all 32 stars, with 44 regions on 14 stars. Successive local checks test the three endpoint
fills together and their outgoing ray comparisons. A new 12 is kept as
a slide alternative with unspecified position. The geometric sample search
stops at the first successful labeled collar. It does not exhaust other
free comparison regions, positions of slides, or support inequalities.

## Positive patches and obstruction of the selected branch

The selected root is Q6 direct, P2 at (20,−), P3 at (17,+) in that
cyclic order. Its three ray comparisons are q5=p1, p2=p3 and p2<q6.
The respective fill lists are P0 at (2,+), Q3 at (17,+), and two P2s
at (21,+) and (1,+). The retained outgoing comparisons add p4=q2,
p1=p2, q6=p1+p2, p0=q4, q3>p3 and p0>p4. No host equations
were imposed. The certificates retain exact vertices, every exposed gap,
and the complete fans. Each complete fan contains a closed disk of
radius 10^-6.

At tile 1 P4 (tiles numbered from zero), a width-8 corner against the
interior of tile 4 Q3's outgoing side leaves width 4 from ray 2 to ray 6.
Both placements of P2 pack at the first free sample. The reflected hand
puts its P3 (11) on the continued ray 6 opposite tile 4 Q4 (11).
A strict difference leaves width 1 at the shorter tip and equality
leaves width 2. The direct hand puts P1 (7) there and requires
p1=q3−p3. If p1 is shorter, widths (7,12) leave 5 and violate
saturation at any completion. If longer, widths (11,12) leave 1.

The native closure and selected comparison equalities have rank 10
in the twelve lengths. Adding q3=p1+p3 raises the rank to 11,
so the positive tied metric is unique up to common scaling in this
branch. The direct hand at that tie gives an exact nonoverlapping
eight-face patch with five buried disks and all exposed fans
angle-eligible. At tile 1 P0, widths (6,12) leave the sector (20,6).
The four native hands of P0 or Q0 all overlap an existing face.
This closes the stated labeled incidence with its retained comparisons.
It leaves other endpoint fills or outgoing comparison branches, even
at the same root, for a separate allocation. The all-root comparison
certificate is the restart table. At the same root the first alternatives include p2=q6 or p2>q6 under p2=p3, and p2>p3 with q5=p1.

The finite periodic attack at both free samples tested the P+P, P+Q
and Q+Q endpoint-anchored inventories, 144 relative poses and 12 balanced
contacts per sample. It tested 127 and 255 nonempty patch subsets,
respectively, with one directionally balanced subset at the tie.
The repeated-motion tests used 6 and 28 lattice-vector pairs and
4 and 8 strip shifts. None returned a period. Any accepted cell would
require exact determinant-area equality and checks of all lattice
translates with intersecting open coordinate boxes. Larger motifs and
general rank-one periods remain outside the finite attack.

## Large defect-free disks and the P-only case

The complete complements to 11 are (4,9), (5,8), (6,7), (4,4,5),
up to order. Each tile supplies equal counts of 11 and 5/7/9, so the
number of unspent 5/7/9 corners in the radius-R disk is O(R), by the
fixed-width boundary strip and bounded tile areas and diameters.
For any fixed r, centers within r of these defects exclude only
O(R r²) area in a radius-R disk, while the allowable area before
those exclusions grows quadratically in R. Taking r to infinity
gives arbitrarily large translated good disks. Local compactness
follows by extracting convergent subsequences of the finitely many
poses meeting each fixed disk, using positive tile areas and bounded
diameters, and taking a diagonal subsequence. Coverage and interior
disjointness persist. A completed limit star can lose a corner to the
interior of a side only if an endpoint approaches it. At a limit
defect, consider a small disk catching the full local fan and no
other limit vertices. Conservation of charge in this small disk in
the approximants excludes a limit defect. In making this argument,
count native corners inside the small disk, rather than assuming
incidences are individually stable.

Q can disappear in this limit, so a separate P-only test uses the
project's [audited Rao Table 2 transcription](../literature/pentagrid-monohedral-source-audit.md).
The 150 family/relabeling angle tests leave exactly two Type 2
relabelings, requiring p2=p4 or p1=p3, and one Type 5, requiring
p3=p4 and p1=p2. Both free samples satisfy p1=p3 and thus meet
the reflected Type 2 criterion. The finite period attack did not
construct the corresponding P-only lattice cell. An atlas follow-up
constructed a four-pentagon cell shared by the free and tied samples.
A reflected pentagon joins side 3 to side 1, and a half-turn about
the midpoint of side 0 completes the four-face motif. Its period
parallelogram has the combined area of the four faces. The
[exact replay](../reviews/changed-angle-q6-type2-cell.sage) checks every
translate whose bounding box can meet another face. The free patch branch result
concerns only the displayed labeled incidence.

## Replay

SageMath 10.9. The searches are deterministic. Growth selects a
smallest domain among single-gap anchored joints incident to at
least two faces. Any straight-side alternative defers that joint.
The cap was 200 nodes and four growth steps in each run, with no
cap reached in the displayed results.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-corona.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-corona-free.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-corona-growth.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-corona-tie.sage
mise exec -- conda run --no-capture-output -n arisearch env Q6_TIED=1 sage research/searches/changed-angle-q6-corona-growth.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-corona-check.sage
```

[Fixed root failures](../certificates/changed-angle-q6-corona.json) ·
[Free comparison table](../certificates/changed-angle-q6-free-roots.json) ·
[Seven-face collar](../certificates/changed-angle-q6-free-collar.json) ·
[Eight-face tied patch](../certificates/changed-angle-q6-tied-collar.json) ·
[Tied obstruction coordinates](../certificates/changed-angle-q6-tied-growth.json)
