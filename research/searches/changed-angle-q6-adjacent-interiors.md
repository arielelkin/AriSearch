# Two adjacent interior pentagons in the doubly saturated Q6 collar

At the exact off-locus metric of growth seed 4, two new placements
enclose tile 4, which shares its entire P3 side with the already
enclosed tile 1. This is a finite nine-face patch.

## Metric and placements

Use the zero-based tile, corner and side indices of the [growth
certificate](../certificates/changed-angle-q6-double-charge-growth.json),
entry 4, direct Q4 child. Native side i runs from corner i to corner
i+1. The metric has positive native lengths in the real field generated
by g = sqrt(2)+sqrt(3), with g^4-10g^2+1=0 and 3<g<4. Coordinates
and lengths are given in the basis (1,g,g^2,g^3). Headings and turns
are in units of 15 degrees. Both native tile closures, all inherited
comparisons, and the three off-locus conditions are checked at the
recorded sample. Keep the original seven faces fixed.

At tile 2 Q4 = tile 4 P0, the existing (11,6) forces a single
width-7 corner beginning on ray 8. Native headings give four poses
with rotations 3 or 20. All four are packings at the sample. Their
exposed ends give the following exact directed comparisons.

| Pose | Sample comparison and outgoing star |
| --- | --- |
| Direct P1 | On ray 15, p0 < q4 gives (6,12) at the new P0. The width-6 complement would give (6,6,12), which violates the second inventory. |
| Reflected P1 | Ray 8 ends tie by p0 = p0. On ray 15, p1 < q4 gives (4,12) at the new P2. Both outgoing stars admit saturated angle completions. |
| Direct Q1 | On ray 8, q1 < p0 gives (11,12) at the new Q2. On ray 15, q4 < q0 gives (11,12) at tile 2 Q5. |
| Reflected Q1 | On ray 8, p0 < q0 gives (7,12) at tile 4 P1. On ray 15, q1 < q4 gives (11,12) at the new Q2. |

These failures are established at the recorded sample. No exclusion
across the whole inherited metric cone is claimed.

The reflected P1 is tile 7. At tile 4 P2 = tile 6 Q2, the
existing (4,11) leaves width 9 on ray 6. The ordered words are
(4,5), (5,4), and (9). Both hands for each native corner give
4, 4 and 2 trials, respectively. Five trials overlap, four are
packings with an exposed forbidden star, and one survives. It puts
direct Q6 at rotation 12, giving tile 8. Independently, at the other
end of side 4 P1, the (7,6) star leaves width 11 on ray 3.
All eight native poses were checked there. A direct P3 and direct Q5
survive the immediate angular and support tests. The Q5 is the
same tile 8 as the Q6 fill at the first end, by q5 = p1.
The P3 leaves part of side 4 P1 exposed.

The equality q6 = q1 also gives tile 8 Q0 = tile 6 Q1. The older
tie q3 = p4 keeps tile 6 Q4 = tile 1 P0 and tile 6 Q3 = tile 1 P4.
In the nine-face patch the new anchor has star (6,7,11), as does
tile 4 P1. The star at tile 4 P2 is (4,9,11). The farther end of
tile 8 Q4 continues beyond tile 7 P4, since q4 > p4, and the
intervening (8,12) at tile 7 P4 has a width-4 completion.
The restart patch has nine buried disks and all exposed stars
admit doubly saturated angular completions.

## Whole boundaries and periodicity

For each native side in each retained patch, the [exact
certificate](../certificates/changed-angle-q6-adjacent-interiors.json)
gives the supporting neighbor and its clipped interval in side
parameter t in [0,1]. For the interior pentagons, the five sides
have these neighbors in native side order. Every listed interval is
the full [0,1].

| Tile | Opposed sides in order |
| --- | --- |
| 1 | 3 P0, 0 Q5, 2 Q2, 4 P3, 6 Q3 |
| 4 | 7 P0, 8 Q5, 6 Q2, 1 P3, 2 Q3 |

On the open contact intervals the strict convexity and opposite supports
supply an interior neighborhood. At each subdivision endpoint a full
fan supplies a disk, independently checked with radius at least 10^-6.
Thus the entirety of each pentagon lies in the interior of the patch
union. The seed already contains the first whole interior tile.

The period search tested 144 relative orientations and hands for
two-tile motifs (P+P, P+Q, Q+Q). It retains 12 endpoint-anchored
contacts after directional balance and exact support checks. It also
checks all 511 nonempty subsets of the nine faces, retaining 23
directionally balanced subsets. In each retained motif, the lattice
basis candidates are pairs of differences of motif vertices. Exact
determinant-area equality and exact nonoverlap of all open-box meeting
translates are the cell criterion. If the area equals and interiors
are disjoint, the quotient torus is fully covered since any missed
point would be in a nonempty open set.

For the repeated-motion attack, take same-kind native isometries
between the nine faces, square the reflections and glides, and compose
pairs having the same linear part with the inverse of one member.
The 13 nonzero shifts up to sign give 78 ordered-by-index pairs and
13 straight bands obtained by translating the whole patch along each
shift and eliminating duplicate representatives. All 78 fail the
exact area of every inventory bounded by the patch counts. All 13
bands fail equality of folded tile area with shift length times band
width. No cell was found in the complete finite test. Plane extension,
other period vectors and larger motifs remain open.

## Replay and restart

The local experiment is exhaustive over the four poses at the prescribed
gap, then the 8 and 10 anchored fills at the two named outgoing
joints of the sole surviving eight-face patch. The certificate contains
every exact overlapping pair or forbidden fan, and all exposed fans
and side contacts in packing survivors. No slide occurs at the three
joints enumerated here. Any subsequent joint with an eligible width-12
complement needs its own continuous placement analysis.

SageMath 10.9, deterministic exact algebraic computation. The local
enumeration has a two-placement depth limit and the finite period domain
above. Both the local and period searches completed.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-adjacent-interiors.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-adjacent-interiors-check.sage
```

The exact restart is the stored nine-face patch. The first open
anchored joint across tile 8 Q6 is tile 6 Q1 = tile 8 Q0, with
(6,7) and a width-11 opening starting on ray 1. Filling it and
the remaining outer contacts was outside the stopping test.

The independent replay completed the four-pose and 18-trial checks,
boundary subdivisions, repeated-motion area tests and band area tests.
It also confirmed the count of directionally balanced subsets. The
complete motif-basis enumeration is from the exact search replay.
