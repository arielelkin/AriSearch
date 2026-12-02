# Two asymmetric-host seam metrics with prescribed endpoint caps

The experiment asks whether one P5 can reach two disjoint nonparallel Q7
host sides, with an irrational ratio of host lengths, and simultaneously
close all four host endpoints. The tested host splits are 90° + 90° and
75° + 105°. In the second split the two sides leaving the split into the
pentagons may now have unequal lengths. This changes the incidence at
the shorter seam tip.

## Finite construction domain

Use exact arithmetic in Q(sqrt(2),sqrt(3)) with a fixed positive real
embedding. Angles and headings are in units of 15°. The P vertices 0
and 2 have angles 6 and 5. The 7-angle partner is chosen at j=3,1,4, in
that order. The other P angles range from 5 through 10, with angle sum
36. Try either host arm at 0 and 2, using the reflection across the right
seam for the first pentagon companion. Try either arm at the 7-angle
partner for the second host. The orientation of this companion is fixed
by the two rays. Q host sides have native indices 0 and 3. Their
orientations follow from which side of the host line is occupied by the
pentagons. Reject parallel host lines.

Prescribe a P cap at each host endpoint. Enumerate its vertex and its
arm along the exposed pentagon side. The complementary angle to 360°
fixes the Q endpoint angle. The cap occupies the remaining sector
between the P and Q rays, so both signed pose and Q-side direction are
determined. Each cap arm along Q matches the whole Q flank side. Enumerate
the remaining Q angles from 5 through 10, with angle sum 60.

The unknowns are the five P lengths and the unused Q side 5. The P and
Q polygon closures are four homogeneous linear equations after
identifying equal lengths on prescribed full contacts. For each Sage
right-kernel basis test the Cartesian coefficient set {1,-1,2,-2}.
Retain positive vectors normalized to P side 0 of length 1. This is a
finite metric sampler even within these angle and cap words. In a
designated overhang, remove the corresponding equality, require unequal
lengths, and require the shorter side far corner to have a 180°
complement in the palette. Exact support-line tests check interior
separation. The two Q hosts themselves must have empty intersection.
The script stops at the stated distinct-system budget, counting repeated
trial placements separately from distinct five-tile seeds.

## Exact witness and structural failure

An overhang on the second seam and on cap flanks 0 and 2 (zero-based
endpoint order Q0, Q1, Q3, Q4) gave 216 five-tile trials, 103 distinct
seeds and 66 labeled four-cap completions in the first 28,000 systems.
The first completion has nine tiles and all four endpoint stars closed.
The [standalone checker](../reviews/two-host-overhang-caps-witness.sage)
reconstructs it directly from radicals and exact complex roots of
unity, independently of the search and area tests. It checks strict
convexity, pairwise interior separation, disjoint nonparallel hosts,
the irrational host length ratio, the seam overhang and all four
closures.

At the first seam tip the two reflected pentagons each contribute
150°. Their remaining sector is 60°, and every available native
corner is at least 75°. The checker independently finds that sector
at the common seam endpoint. This obstruction also excludes **every**
seed retaining that reflected 150° seam tip in the minimum-angle-75°
palette regardless of the other host, lengths or caps. All 103
enumerated seeds failed the angular gate. The host-endpoint caps alone
therefore overstate patch depth.

Two preceding 18,000-system runs gave 47 distinct seeds with all four
full cap flanks, and 14 with only flank 2 allowed to overhang. Neither
had an angular survivor or four simultaneous prescribed caps. A separate
26,000-system pass with a 550-system cap per angle/arm template and
overhangs at seam 2 and flanks 0 and 2 found no seed in that sampled
prefix. These bounds leave unsampled angular words, cap types, metrics
and incidence patterns open.

The two nonparallel host lines cannot be opposite rails of a straight
row. The period attack tries convex translational carriers among all
nonempty subsets of the first nine-tile witness. It also checks assemblies
of convex covered subsets with a half-turned or reflected copy across
each full hull edge. A pass requires a covered centrally symmetric
quadrilateral or hexagon. The triangle control passes by a halfturn
about a side midpoint. An exact finite failure only concerns these
specific assemblies.

## Periodic escape and changed split

The nine-tile witness has no immediate centrally symmetric subset.
The reversal attack succeeds after five joins, using just the shared
pentagon and its halfturn across the edge between 75° and 105°.
This closes every metric with adjacent supplementary P angles. Glue
a strictly convex pentagon to its halfturned copy about the midpoint
of that edge. The two interiors are on opposite sides. The boundary
turns at the joined endpoints are zero and the six other vertices
retain their strict convex turns. The union is a centrally symmetric
hexagon.

For a centered convex hexagon with cyclic vertices h0,...,h5, opposite
edges match by translations. The gluing has two vertex classes, the
even and odd indices. Each collects three angles summing to 360°,
because opposite angles are equal and the total is 720°. This gives
a closed flat torus, whose Euclidean development yields a periodic
tiling of the hexagon, hence of the pentagon. The standalone checker
also tests explicit lattice translates for one exact metric.

Changing the reflected seam tip from 150° to 135° removes the 60°
angular defect. With P=(90,135,75,105,135), the 16,000-system pass
gave 12 distinct seeds passing the angular gate and two labeled
nine-tile completions. All twelve compulsory-sector trees closed at
their roots because a compulsory gap had no compatible placement.
The halfturn period also kills this entire P angle word at every
positive metric. Any further split search must separate the 75° and
105° corners and exclude other neighboring supplementary P corners.

## Replay

SageMath 10.9, deterministic basis coefficient enumeration, assertions
enabled. Run from the repository root.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch env FLANK_OVERHANG=2 sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch env SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=28000 sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch env SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=26000 TEMPLATE_SYSTEMS=550 sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch env SAFE_FIRST_TIP=1 SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=16000 sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-overhang-caps-witness.sage
```

The 6,000-system separated-split pass reached an exact five-tile seed
passing the angular gap test with P=(90,120,75,150,105). A separate
eight-tile partial completion closed three prescribed host endpoints.
For the first angularly admissible seed the direct carrier test covered
31 subsets, and the reversal test covered 58 assemblies with no carrier.
The eight-tile partial patch has also passed the direct carrier test.
The replay emits exact lengths and poses. These are interim witness
results from the capped domain.

```text
mise exec -- conda run --no-capture-output -n arisearch env SEPARATED_SPLIT=1 SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=6000 sage research/searches/two-host-full-flank-inverse.sage
```
