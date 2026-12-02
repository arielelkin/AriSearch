# Does the Smith ranking transfer to convex polygons?

## Decision rule fixed before the holdout runs

The November/December work left 14 convex pairs that pass the joint corner
test and fail both singleton tests. Freeze this set. A mesh-specific Hat
ranking motivates the following transfer test.

Three held-out Cartesian pairs have a mixed periodic tiling. The growth
worker receives just the two independently posed native outlines, a seed
species, and an RNG seed. Reference cells, patch poses, and period vectors
are reserved for verification and diagnosis. House pentagons are available
for development. Use both seed species, with RNG seeds 11 and 29 per species,
and the same growth budgets on every held-out pair. Independently search
for mixed periods from the outlines.

A growth success is a verified patch covering a disk of radius at least
1.5 maximum prototile diameters about its seed point, with a whole tile of
each species strictly inside that disk. Require success on all four starts
on at least two of the three held-out pairs, plus verified recovery of
the mixed control periods. Record absolute clearance and gain over the
seed alone. The 1.5 threshold is a practical test of sensitivity.

If the calibration succeeds, run all 14 frozen pairs with the same starts
and growth budgets. If it fails, stop this configuration and diagnose the
failure using the withheld positive tilings. Failure on a known tiler
undercuts the use of shallow growth to eliminate a candidate. It does
not resolve the convex-pair question.

## Conditional follow-up decision

The frozen period hunter missed the genuinely mixed positive. Keep that
failure on the record. Astra advised testing a separate diagnostic: use
repeated tile placements in the actual blind-grown patches to propose a
lattice, then verify coverage and nonoverlap exactly. A larger search after
revealing a reference cannot change the first benchmark's score.

Permit one follow-up configuration only if the supplementary detector
certifies the missed period from a solver-grown patch. Freeze its algorithm
and budgets, then release one fresh mixed periodic control whose individual
species cannot tile. On that control require the unchanged growth criterion
on all four starts and a verified mixed period from the original hunter or
the frozen supplementary detector. If this succeeds, apply the revised race
to all 14 original pairs. If it fails, stop after this round. A single
fresh control measures transfer narrowly.

## Results

Astra recommended retaining the Smith idea as a finite discovery heuristic
and testing transfer to convex polygons before expanding the catalogue.
The Sol workers built the blind controls, refined growth on the house pair
alone, and independently searched for exact periods. The refined growth
worker backtracks at the closest exposed segment and prunes a nearby open
corner when the exact angle inventory rules out its completion. It still
samples rational alignments of vertices and side midpoints. Each start
has caps of 90 tiles, 2,000 visited children, and a soft 12-second search
budget. Recorded witnesses survive independent full-patch checks. Wall-time
stops may change with machine load.

| Geometry | Original beam, depth range | Refined depth range | Successful starts | Standalone mixed period | Period from blind-grown patches |
| --- | ---: | ---: | ---: | --- | --- |
| Split hexagon, two pentagons | 0.43–0.68 | 1.52–1.55 | 4/4 | Found | 4/4 |
| Staggered strip, pentagon and hexagon | 0.54–0.82 | 1.04–1.53 | 1/4 | Found | 4/4 |
| Voronoi pair, pentagon and octagon | 0.57–0.66 | 1.54–1.55 | 4/4 | Missed | 4/4 |
| Fresh Voronoi pair, two hexagons | — | 1.54–1.56 | 4/4 | Missed | 4/4 |

Depth is seed-to-boundary clearance divided by the larger prototile's
diameter. The original beam used its earlier 240-node, 22-tile settings
on the same roots and seeds. The refinement increased effort and changed
the search. The comparison does not isolate a single algorithmic change.
Two perturbed negative pairs failed the exact angle screen and produced
no successful growth starts. Both Voronoi controls provably require both
species if they tile. The split and strip controls also allow periodic
omissions. Full mixed witnesses were required throughout.

**First benchmark.** The refined worker cleared the growth criterion on
two of three pairs. The fixed standalone period attack recovered two of
three mixed periods, so the combined gate failed. A diagnostic increase
of its three-tile motif budget from 128 to 1,024 located the missed
Voronoi witness on motif 288. This enlarged search was outside the gate.

**Fresh transfer.** The supplemental detector extracts displacements between
observed identically oriented copies and tests pairs of vectors whose cell
area matches a mixed inventory of up to eight tiles. It selects a subset
of observed faces and verifies the entire periodic tiling under the proposed
translations. It recovered a period from all 12 original positive patches,
including three strip patches that fell short of the depth target. Frozen
before release of the fourth control, it recovered the new four-tile
mixed period on all four starts. That pair uses four Voronoi site cosets
and two hexagonal species. The first Voronoi pair uses three site cosets
and a pentagon and octagon. Transfer within this construction family is
narrow evidence. [Original attempts and exact witnesses](runs/smith-refinement-2026-12-01)
· [Fresh mixed-period witnesses](runs/smith-refinement-2026-12-01/transfer-periods.json)

**Candidate rerun.** The fresh pass justified retesting all 14 original
omission-resistant pairs. None of the 56 starts reached the benchmark and
each exhausted its sampled contacts. The greatest clearance was 0.368
diameters (free-0-1306), a gain of at most 0.036 diameters for that pair.
The greatest gain across the batch was 0.179 diameters (joint-0-459).
The largest retained new candidate patch had five tiles. The earlier
pilot's deeper finite patches remain valid: the two searches make different
choices, and the refinement can prune a branch for an unfillable gap
inside the target disk. A bounded miss does not exclude other offsets,
orientations, or seed surroundings. [Candidate reruns](runs/smith-refinement-2026-12-01/candidates)

The 28 single-species inventories were excluded by replaying the exact angle
condition, so the final candidate period run skipped redundant singleton
quotient solves. The unchanged mixed search found no witness. Of 720 lattice
domains reached, 660 exceeded the placement cap, 47 forced overlap of the
anchor with a translate, and 13 were infeasible. None of the 56 short patches
supplied a mixed period. These misses carry limited weight.
[Candidate period records](runs/smith-refinement-2026-12-01/candidate-periods.json)

**Investment decision.** Close this sampling round. Keep calibrated growth
and patch-derived period recovery as diagnostic tools. Astra recommended
putting future design effort into pairs that realize several compatible
junctions together in one patch. The present joint generator supplies
separate demonstration patches for its two junctions. Increasing the number
of those samples has little support from these results.

## Reproduction

Run from the repository root in the locked environment. The growth commands
require fresh output directories. Both the exact reference construction
and the empirical patches are retained. Only the outline records go to
the search. No historical registry replay is required for this experiment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_refinement_run --baseline /tmp/smith-baseline-fresh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_refinement_run --period-output /tmp/smith-holdout-periods.json /tmp/smith-holdout-fresh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_refinement_run --cohort transfer --period-output /tmp/smith-transfer-periods.json /tmp/smith-transfer-fresh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_refinement_run --cohort candidates --period-output /tmp/smith-candidate-periods.json /tmp/smith-candidates-fresh
mise exec -- conda run --no-capture-output -n arisearch python -m research.discovery.smith_refinement_verify research/discovery/runs/smith-refinement-2026-12-01
```
