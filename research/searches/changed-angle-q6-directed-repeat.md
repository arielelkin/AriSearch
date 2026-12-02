# Seed-4 Q6 repeat of the enclosed P3 dimer

Let (P_i) denote placed tile (i) of the [nine-face parent](../certificates/changed-angle-q6-adjacent-interiors.json), including when it is a heptagon. A native side numbered (j) joins vertices (j,j+1) cyclically. The two pentagons (D=(P_1,P_4)) share the full native side 3. Use the unchanged recorded lengths and (v=P_7[0]-P_1[0]), which also maps (P_3) onto (P_4). Numbers in the [repeat certificate](../certificates/changed-angle-q6-directed-repeat.json) use the parent basis (1,g,g^2,g^3), where (g=sqrt2+sqrt3). Headings and turns use 15-degree units. A pose is (kind, native vertex, rotation, hand), with kind 0 for pentagons and kind 1 for heptagons.

## Closing the half-turn seam

The map (H(x)=P_1[0]+P_4[0]-x) exchanges 1/4, 0/8, 2/6 and 3/7. Its missing mate (H(P_5)) is a direct pentagon with vertex 3 anchored at (P_6[1]=P_8[0]) and rotation 11. The native sectors (6,7) leave ray 1 with width 11. In a doubly saturated fan the only complement is (11), so the native domain has eight poses. Each packs against the nine faces. The six heptagons each create two forbidden outgoing fans. The half-turn mate and reflected P3 at rotation 2 pass at every vertex, with side interiors counted. Both preserve the independently certified whole interiors of tiles 1 and 4 by inclusion.

The local directed test applies the corner inventories from the [double-charge analysis](changed-angle-q6-double-charge.md). The obstruction below uses the unrestricted alphabet. At either surviving completion the two full native P3-on-P3 mates across tile 7 overlap tile 8. The homologous one is (P_4+v). On the other side, both full P3 mates across tile 3 overlap tile 0, including (P_1-v). Each pair of fixed endpoints admits one exterior placement per hand. Since neither homologous pair can even pack, neither completion can enclose its additional two pentagons at that interface.

## Three dimers force incompatible heptagons

Use only the six pentagons (D-v,D,D+v). They pack. The vertices (P_1[0]) and (P_1[0]+v) each have a width-11 opening starting on ray 3 between native widths 6 and 7. Exact fan incidence uses all six tiles. A straight side through either site would occupy width 12, so every filling tile at these sites uses a native corner. In any tiling the remaining ordered angles at a site must be one of (4,7), (5,6), (6,5), (7,4), (11). The initial ray fixes a native corner placement uniquely once the kind, index and hand are chosen. This gives 40 tuples at each site.

Against the six fixed pentagons only the direct heptagon at native vertex 4 and rotation 13 survives at each site. At the first anchor it is precisely (P_6), and at the second it is (P_6+v). The independent replay clips the two convex polygons and checks an exact point strictly inside both. This excludes every tiling containing the three specified consecutive dimers, including a completion with no translational symmetry. This inference uses the geometry of the six pentagons and native angles. Arbitrary contacts in other placements, different repeat vectors and extendability of either ten-face packing remain open.

## Projection and seam attack

For a fixed motif take (m=min xcdot v), (M=max xcdot v) over all its vertices. If an integer translate by (nv) meets the motif, then (|n|lelfloor(M-m)/(vcdot v)floor). For the nine-face motif and each ten-face completion the bound is 5. For the bare dimer it is 2. Positive shifts are enumerated, with negative shifts obtained by exchanging the two faces. At (+v) the original motif identifies (P_3+v=P_4) and (P_1+v=P_7) and has 12 positive-area overlaps even after those identifications. The two completed motifs retain all 12. The bare repeating dimer has no positive-area overlaps at any shift.

To test exposed seams, split each bare-dimer side at all translated vertices lying on it and identify intervals modulo (v). Opposed occurrences cancel. The six exposed atomic intervals form two disjoint quotient cycles, with winding −1 and +1 and directed ray lists (19,3,2) and (14,7,15), respectively. There is no additional boundary surrounding a bounded hole. The replay compares exact oriented edge vectors including their lengths. It tries both choices of sign on the (v)-axis and on its perpendicular, both source and target cycles including self-pairings, and every cyclic alignment for the exterior bank matches. These include arbitrary longitudinal phase, transverse translations and glide candidates mapping (v) to (pm v). There is no single complete bank match in that domain. Separately, the six-tile forcing conflict applies to any proposed completion of this bare chain, including ones involving multiple staggered pieces.

## Exact replay

SageMath 10.9. The domains above are exhausted deterministically without solving a metric system. The search uses exact coefficient arithmetic and support tests. The replay rebuilds poses from lengths in the algebraic reals, uses halfplane clipping for collisions, and reconstructs seam incidence from local fans at interval midpoints.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/changed-angle-q6-directed-repeat.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/changed-angle-q6-directed-repeat-check.sage
```
