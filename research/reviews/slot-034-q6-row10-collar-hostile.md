# Row 10 has a unique saturated pentagon collar and a periodic tiling

**Verdict.** Valid exact collar and periodic counterexample. Row 10 already belongs to the five-equality seed-15 family. The slot-034 premise that it escaped that family was false. The new construction verifies the period directly at row 10 and exhibits the unique saturated whole-edge collar of its pentagon, up to isometry. The general convex-pair problem remains unresolved. [Earlier family and explicit list of rows](slot-031-q6-seed15-periodic-torus-hostile.md)

## Compulsory core and exhaustive collar

Angles and headings are in units of 15°. Use the native widths P = (6,7,4,11,8) and Q = (6,7,11,5,11,11,9) with side j running from corner j to j+1. The heading words are (0,5,13,14,18) and (0,5,6,13,14,15,18). For $r=\sqrt{3}$, the exact row-10 length classes, with the six distinct values, are

| Sides | Length |
|---|---:|
| P0, Q0 | 1 |
| P1, Q5 | $(11\sqrt{2}-5\sqrt{6})/4$ |
| P2, Q3 | $(3\sqrt{2}-\sqrt{6})/4$ |
| P3 | $(7-3r)/2$ |
| P4, Q2, Q4, Q6 | $r-3/2$ |
| Q1 | $3\sqrt{6}/2-2\sqrt{2}$ |

The two charge sums vanish at every vertex of a saturated tiling. The four necessary equalities for a saturated strict cut all fail by the displayed classes. Hence the saturated limit of any tiling is whole-edge, and it contains a P because the saturated Q6 star needs the width-4 corner of P. [Saturated limit and side-cut criterion](slot-033-q6-saturated-side-cuts-hostile.md)

Side P3 has a unique native length. Unswapped endpoints put two 11s at a vertex and leave width 2. At swapped endpoints, the direct half-turn places the second pentagon across the bond. The reflected endpoint swap preserves the half-plane of the first pentagon and their interiors intersect. Each end of the actual half-turn pair has widths 11 and 8 and needs Q3 of width 5. The ordered flanks of the two caps match $p_2=q_3$ and $p_4=q_2$, forcing direct hands, at rotations 12 and 0 respectively at the original P3 and P4. The resulting four-face core packs in exact coordinates.

Fix the central P in its native direct pose. At each corner enumerate all ordered completions of the remaining angle with native corners of either hand, total width 24, both charges zero and coincident far endpoints on every ray. The five domain sizes are (2,2,4,1,1). Each individual star packs. Among the 16 simultaneous products, exactly one places the same neighbor at both ends of each central side. Its six faces pack and fill a positive-radius disk at every corner of the original pentagon. Its native mates for P sides 0–4 are (Q0,Q5,Q3,P3,Q2). A Q0 mate was allowed throughout. No side-interior corner occurs anywhere in this patch, and each remaining gap admits a completion by saturated native angles.

The exact finite motion attack on those six faces gives three shifts up to sign. All three pairs fail the inventory-area comparison. Each of the three folded straight bands fails its band-area comparison. This exhausts the motion generators of that six-face motif from differences of isometry offsets and squares of reflected motions. The fixed point of the opposite-end test gives the next step. It reduces 46 rooted stars to 24, exactly one per species, native corner and hand. Propagating the resulting whole-edge neighbors from the central P gives eight reachable species/rotation/hand states. Use one representative per state. Differences between a reached face and the representative of its state supply return shifts and an exact period basis.

## Exact periodic witness

A representative with rotation h and hand s has native corner 0 at the given origin. Reflect in the horizontal axis when s = −1, then rotate by 15h degrees.

| Species | Rotation | Hand | Four times the origin |
|---|---:|---:|---|
| P | 0 | +1 | (0,0) |
| Q | 12 | +1 | (4,0) |
| Q | 20 | −1 | (-3+5r,-5+5r) |
| P | 12 | +1 | (-9+7r,-5+5r) |
| Q | 0 | +1 | (-17+7r,-5+r) |
| P | 8 | −1 | (-5+5r,-5-r) |
| Q | 8 | −1 | (9-r,3-5r) |
| P | 20 | −1 | (7-r,3-3r) |

The periods are $U=(1,r)$ and $V=((-15+3r)/4,(-3+5r)/4)$. The determinant $5r-3$ is the sum of all eight areas. The independent replay reconstructs the representatives from their native sides and poses. It checks all 32 unordered representative/image pairs with intersecting open coordinate boxes in the U,V basis, including possible self-images. Each exact intersection clip has area zero. All six collar tiles occur in this lift, with two tiles allowed to share a representative modulo the lattice. The compact union projected to the torus has full area. Its complement would be open and would have positive area if nonempty, so the projection covers. This proves a doubly periodic plane tiling at the exact row-10 metric.

The independent edge scan recovers 24 opposite whole-edge mates and 16 full three-corner links. Different native side labels are paired only for $p_0=q_0$, $p_1=q_5$, $p_2=q_3$, $p_4=q_2$, and $q_4=q_6$, all five occurring. These are precisely the seed-15 deformation equalities. Exact comparison against the saved rows returns 8, 10, 13, 15 and 16, in agreement with the earlier review. Together with seed 37, this accounts for all six rows left live by the slot-033 whole-edge endpoint test. The ten rows with a possible side cut were outside this allocation. [Seed-37 torus](slot-032-q6-seed37-four-equality-torus-hostile.md)

## Replay and handoff

The primary search uses exact arithmetic in $\mathbb Q(\sqrt{2}+\sqrt{3})$. The independent replay generates ordered width compositions, compares placed edge endpoints, and verifies disjointness by algebraic-real clipping. The replay checks the period over the entire finite image domain above, independently of the primary return-shift enumeration. Both commands ran to completion with SageMath 10.9, with no random choices or search timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-row10-collar.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-row10-collar-check.sage
```

[Exact certificate with corner stars, collar, motions and basis](../certificates/changed-angle-q6-row10-collar.json). The certified period meets the slot stopping test. Row 10 is retired. The slot ends here.
