# Searching for deep patches while hunting periods

The label-blind mesh test ranked the Hat first out of 11 controls. Among 1,000 generated convex pairs, 22 received finite growth and period searches. Their strongest observed patch reached a depth of 0.428 tile diameters. No pair exhibited the deep growth or recurrent organization sought in this pilot. The shallow patches leave plane extension unresolved wherever the separate exact obstructions do not apply.

## What the Hat calibration measured

Only geometry enters the scoring routine. The control bank contains the Hat, the elementary kite and triangle, every inequivalent connected one-kite deletion from the Hat, and a deterministic sample of three one-kite additions. Shape identifiers are hashes. The generator uses the known Hat to assemble this bank, but the solver gets the occupied mesh cells alone. No substitution, known cluster, or preassembled patch enters its search. This is a deliberately related control bank and a single shape of known aperiodicity.

For each shape, exact cover tries to cover neighborhoods of mesh-cell adjacency radius 2, 4, 6, 8, 10 and 12 around a fixed cell. It allows all mesh rotations and reflections, and checks disjointness outside the target too. In a separate attack it checks every triangular-mesh period lattice in Hermite normal form that can hold an integer number of at most 12 tiles. All 391 attempted quotient solves resolved. A period witness retires a shape. The rest are sorted by the physical radius of the largest demonstrated disk about the seed, divided by the tile diameter. The radius is measured to every exposed boundary, including holes. Graph radius 12 is **not** 12 tile diameters.

| Shape | Best measured depth | Tiles in that patch | Period search |
| --- | ---: | ---: | --- |
| Hat | 2.006 | 49 | No witness within cap |
| One-kite addition 1b6320b51161 | 1.887 | 46 | 6-tile witness |
| One-kite addition 1ed0eefa1d6d | 1.561 | 48 | 4-tile witness |
| Highest remaining deletion | 1.055 | 16 | No witness within cap; radius-8 cover infeasible on this mesh |

Both additions filled the largest requested neighborhood. This is the reason to run both searches. The kite and triangle also grew deeply and were retired by exact period witnesses. The solver for the controls works on a known kite mesh. Its ranking measures the scoring idea under that representation. Transfer to freely placed convex polygons requires a separate test. [Blind patches](runs/smith-pilot-2026-12-01/blind-patches.png) · [All scores, poses and periods](runs/smith-pilot-2026-12-01/blind.json)

## Convex-pair pilot

The joint generator constructs pairs around two mixed junctions, one using two pentagon-or-larger copies of the first shape and one using two copies of the second. It fits hulls to exact incident rays, with a partial-side contact at each junction. The seed junctions are individually realizable. Their coexistence in a single tiling is an open condition. The free generator takes independent integer point hulls and keeps pairs with an exact mixed straight-angle sum and a mixed three-corner full turn. Both generators use Cartesian integer vertices, allow reflections and discard within-sample duplicates. The sample is restricted by these construction and angular choices.

The exact angle screen asks whether *every* corner could appear at some vertex. It permits sums of a straight angle at a side-interior contact and of a full turn at a native vertex. A failed corner removes its species, and the screen repeats on the remaining inventory. Each singleton is also tested. No inventory reached the 100,000-node cap.

| Generator | Sample | Both species pass together | Both pass together and neither passes alone |
| --- | ---: | ---: | ---: |
| Joint junctions | 500 | 4 | 1 |
| Independent hulls | 500 | 122 | 13 |

All 14 pairs in the final column and the first four proposals from each generator received the race. Keeping the eight baseline cases in the pilot exposes how growth behaves even on rejected or omission-prone geometries. Positive angle coverage grants only a local necessary condition. [Angle outcomes](runs/smith-pilot-2026-12-01/angle-screen.json)

- **Growth.** The Cartesian worker tries rational isometries, including reflection, and samples endpoint and midpoint alignments. It checks exact overlap and partial-edge coverage. Four initial attempts use a ten-tile limit and prioritize exposed segments near the seed. The first two starts are identical in kind across families, one singleton per species. Joint proposals have two additional planted starts. Each patch records exact coordinates, RNG seed, stopping reason, singleton clearance and final clearance. Cartesian depths use the largest diameter of either input species.
- **Periods.** A concurrent worker attacks both singletons and the mixed inventory. It tests full-edge joins, supplied junctions and a bounded collection of connected three- and four-copy motifs for a translating cell. It also tries integer translation lattices with square-lattice orientations. Each reported witness is checked for congruence, exact area and disjointness under all lattice translates. The initial determinant cap of 8 admitted **zero** area-compatible lattice domains across the 22 pairs. Only one promoted singleton had eligible domains at cap 32, all 72 infeasible. For most inventories the effective attack was the scale-independent motif search. A bounded miss is weak evidence here.
- **Diversity and recurrence.** The pilot promoted two geometries by singleton-start depth, giving distinct observed contact profiles priority. A profile records species at each end of a shared segment and whether each side is fully covered by that segment. This coarse diversity measure does not establish that one junction constrains another. For organization, the miner compares exact relative vertex coordinates of one- and two-shell positive-edge neighborhoods up to rigid motion and reflection, preserving species. It excludes centers or requisite neighbors touching any exposed segment, even at a point. It records repeat locations across different random seeds. Repeated finite clusters alone would also be compatible with periodicity.
- **Escalation.** The promoted pairs each received six greedy attempts and six beam-search attempts on the same six seeds and starts, with a 22-tile limit. Beam search keeps alternative placements, width six and at most 240 evaluated children per attempt. These are fresh growth runs. Retaining the best demonstrated depth across rounds preserves earlier witnesses.

The strongest depths across rounds were 0.428 for free-0-16 and 0.406 for free-0-3638. The longest generated patch had ten tiles. None of the 22 produced repeated complete geometric neighborhoods across seeds in the same round. The hunter found a periodic tiling using only species 1 of free-0-28. Of the 14 pairs with exact single-species exclusions, free-0-3638 received a second round. Its measurements do not justify promoting it as an aperiodicity candidate. [Convex patch gallery](runs/smith-pilot-2026-12-01/patches.png) · [Exact patches and attempt records](runs/smith-pilot-2026-12-01/candidates.json)

## Diagnostic controls and interpretation

On two known periodic house pentagons the Cartesian hunter found periodic omissions for each species. At the promoted budget the best greedy clearance was 0.467 diameters and beam search reached 0.880 on the same starts. Two one-shell motifs recurred with beam and greedy attempts pooled. Even this positive control stayed below depth one, so shallow growth is poor grounds for discarding an unclassified convex pair. [House control](runs/smith-pilot-2026-12-01/house-control.json)

The existing native hexagon solver rediscovered and independently verified all four historical eight-face torus witnesses. This calibrates that geometry-specific period solver. On the December seam fixture, a sector scan derived the unfillable 104° gap from exact placement coordinates in both reversed patches. It also rejected one of the two preserved patches. [Eight-face controls](runs/smith-pilot-2026-12-01/eight-face-controls.json) · [Seam control and replay](smith_cap_control.md)

The best next experiment is to improve Cartesian growth on periodic convex controls of comparable complexity, then rerun the 14 omission-resistant pairs with that measured improvement. The data also favor varying how the joint generator supplies *all* corners across a patch. Only four of its 500 pairs passed that initial requirement.

## Replay

From the repository root, use fresh output directories for the first two commands. The verifier reads the combined retained run and control files. It recomputes 128 convex-patch geometries and depths, the Cartesian period witnesses, all 11 mesh patch depths, all four mesh periods and the four historic eight-face certificates.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_pilot /tmp/arisearch-smith-new-run
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_pilot --controls /tmp/arisearch-smith-new-controls
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_verify research/discovery/runs/smith-pilot-2026-12-01
mise exec -- conda run --no-capture-output -n arisearch python research/discovery/smith_cap_control.py
mise exec -- conda run --no-capture-output -n arisearch python -m pytest -q research/discovery
```
