# Doubly saturated free-metric Q6 collars

The prescribed all-tied Q6 root admits exact seven-face extensions outside
the three audited P-only loci. One extension buries two joints using the
same new heptagon. The bounded period attack finds no cell at three
extension entries, including the two-joint witness.

## Two independent corner inventories

Write angles in units of 15 degrees. The available widths are
(4,5,6,7,8,9,11,12), with 12 representing a side interior. Each
native tile has zero net charge for both (d=#5+#7+#9-#11) and
(e=#6-#7), because the native words are
(P=(6,7,4,11,8)) and (Q=(6,7,11,5,11,11,9)).

A complete star has at most one 11. The width-13 complements are
((4,9),(5,8),(6,7),(4,4,5)) up to order, so (dge0).
At (d=0) each 7 accompanies both a 6 and an 11, hence (ege0).
At (d>0), (ege-3) since at most three 7s fit, so (4d+e>0).
Its zero stars are exactly those with (d=e=0). Without an 11 these
use only 4, 8 and 12. The independent enumeration checks 29 unordered
partitions of 24, including 12, of which 11 are doubly saturated.

In a tiling the total combined charge in a radius-(R) disk is
(O(R)). Whole tiles contribute zero and the remaining native corners
are from tiles in a fixed-width boundary strip, with a linear count
by bounded diameters and positive tile areas. Positive charge sites
are thus (O(R)). For fixed (r), their (r)-neighborhood covers
only (O(Rr^2)) area, so arbitrarily large translated defect-free
disks exist. Extract a locally convergent subsequence of tile
placements along disks with (r	oinfty), using the fixed finite
prototile set and uniform diameter and area bounds. Local coverage
and interior disjointness persist. Around any limiting corner, choose
a small disk containing no other limiting corner. Eventually it contains
exactly the corresponding native corners of the approximants. Their
total charge is zero because every complete star in the disk has
zero charge and side interiors contribute zero. This proves saturation
of the limit. The prior [P-only audit](../literature/pentagrid-monohedral-source-audit.md)
is the separate reason for excluding the three listed metric loci.

The old eight-face certificate has sectors ((6,12)) at tile 1 P0.
Its width-6 opening admits only a second 6, giving (d=0,e=2).
This rejects that core before any choice of filler.

## Exact collar experiment

Use the native headings (P=(0,5,13,14,18)),
(Q=(0,5,6,13,14,15,18)) in the same angle units. A pose is
(kind, native anchor, rotation, hand), using 0 for P and 1 for Q.
The fixed input is the 44 sign triples in the previous
[free root table](../certificates/changed-angle-q6-free-roots.json).
Endpoint angle checks retain 20. The search compares the two lengths
on each shared ray, orders native sectors around its first endpoint,
and includes every angularly permitted native corner and hand. Any new
width 12 is an unresolved straight-side slide in the directed phase.
Every outgoing ray between two known sectors must likewise admit a
doubly saturated completion at its first endpoint. Equal comparisons
are allowed. At placement identical copies are counted once.

This gives 377 labeled products of outer fills and outgoing comparisons.
At the prescribed root ((0,1,2,-1,+1)) with relations ((0,0,0)),
the three outer ends offer (6), (8) or (4+4), and (11), respectively.
There are 32 products after the outgoing angle screens and eight positive
off-locus results. Across the 20 regions there are 45 such entries, from
five root labels. All 45 have exact nonoverlapping samples with every
exposed sector eligible and four complete disks. No surviving collar
entry requires an explicit straight fill at one of its three outer
joints. The symbolic ray tests allow width 12 at outgoing endpoints.

Native closure is four homogeneous equations in twelve lengths.
Fourier–Motzkin elimination in the closure kernel enforces strict
positivity and the directed comparisons. The off-locus union uses
both strict signs of (p_1-p_3) and (p_2-p_4), and either strict sign
of either (p_3-p_4) or (p_1-p_2). The field is
(mathbb Q(g)), (g=sqrt2+sqrt3), with basis (1,g,g^2,g^3)
and (g^4-10g^2+1=0). Each successful sample is checked at common
exact coordinates. Strict supports and radius-(10^{-6}) disks are
independently checked in algebraic reals.

At each sample the growth test uses a smallest nonoverlapping anchored
fill domain among single-gap joints with at least two incident tiles.
A joint is deferred when a completion includes a straight-side slide.
The growth budget is one chosen joint per sample. There are 15
angle-eligible seven-face extensions. Eight bury five disks and seven
bury six. All growth exclusions concern the selected joints at the
recorded exact samples.

- Entry 0 of the collar list and entry 0 of the growth list give the
  first witness. Tiles 1 P4 and 4 P3 have sectors ((8,11)) with
  width 5 from ray 2. Both Q3 hands pack. Direct rotation 13 buries the
  joint, while the reflected rotation 20 produces forbidden ((6,12))
  and ((12,11)) sectors.
- Entry 4 gives a two-joint witness. Direct Q4 at rotation 13 fills
  ((6,7)) at tiles 1 P0 and 3 P1. Its Q3 lands at tiles 1 P4 and
  4 P3. The edge from Q3 to Q4 is opposed to the reflected P4–P0
  side, and the retained tie (q_3=p_4) makes both endpoint placements
  agree. The complete stars are ((6,7,11)) and ((5,8,11)).
  The full seven-face patch has six certified buried disks.

## Bounded periodicity attack and replay

At extension entries from seeds 0, 1 and 4, the attack tests 144 relative
poses of P+P, P+Q and Q+Q endpoint-anchored motifs per entry. Directional
balance and exact interval contact leave 12 contacts per entry.
It also tests 127 nonempty patch subsets per entry, with 3, 3 and 5
directionally balanced. Motif lattice generators are differences of
vertices. Repeated motions from the native same-kind poses give 6, 10
and 28 lattice-vector pairs, all failing exact inventory area. Straight
bands folded along the motion shifts give 4, 5 and 8 strip trials, all
failing exact band area. The cell test uses determinant-area equality and
all lattice translates whose open coordinate boxes meet. Larger motifs,
other generators and general rank-one periods remain open.

SageMath 10.9. Deterministic enumeration uses the finite domains above,
one growth step per sample and three extension period attacks. The
independent verifier uses heading-derived angles, algebraic reals and a
compact normalized polytope to cross-check the comparison decisions.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-double-charge.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-double-charge-growth.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-double-charge-check.sage
```

[Comparison and collar certificate](../certificates/changed-angle-q6-double-charge.json) ·
[Extension and period certificate](../certificates/changed-angle-q6-double-charge-growth.json) ·
[Independent algebraic-real verifier](../reviews/changed-angle-q6-double-charge-check.sage)

The independent replay completed the charge, comparison and geometry
checks. The optional second implementation of the period enumeration
(`Q6_DOUBLE_PERIOD_REPLAY=1`) was still running at checkpoint. The stated
period counts are from the completed exact growth-search replay.
