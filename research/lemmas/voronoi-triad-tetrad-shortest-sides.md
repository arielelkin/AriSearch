# The critical triad and tetrad cannot tile, even together

Take the exact three-dimer hexagon H and four-dimer nonconvex dodecagon T at the critical metric in the [construction](../searches/voronoi-regularized-mixed-macros-2026-12-01.py). Allow every orientation, reflection, partial contact and either omission. No tiling by H and T exists. The original convex pentagons may admit other groupings.

Both tiles have minimum edge length m = 15 − 5√3. All angles of H are 120°. T has four each of 90°, 120° and 240°. At every 120° corner of either tile exactly one incident edge has length m. The two endpoints of every m edge are 120° on H and, in cyclic order up to reflection, 240° and 120° on T. These statements, fourfold symmetry of T and the area computation below have an [exact checker](../searches/voronoi-triad-tetrad-shortest-sides.py).

In any tiling each m edge must mate a whole m edge. A neighbor cannot overhang either end: a flat sector can coexist only with two 90° corners, while neither endpoint of m is 90°. The opposing side chain therefore consists of whole edges, each of length at least m.

Three 120° corners at a vertex would supply exactly three incidences of m edges, which must pair on the rays of that vertex. This is impossible. If H occurs, consider one of its m edges. Its mate has a 120° endpoint, whether the mate belongs to H or T. At that endpoint two 120° corners would require a third. Thus H cannot occur.

For T alone, any two mating short sides pair each reflex end to a convex end. Around each copy the directed short edges run in one common sense from reflex to convex when its boundary is traversed counterclockwise, or the reverse sense for its mirror image. Opposite-side contacts traverse their common boundary oppositely. Matching the endpoints forces equal chirality. Fourfold symmetry then makes the neighbor a translate. If p and q are the endpoints of the short edge, and o is the center of the copy, the neighbor displacement is u=p+q−2o. The four short edges force displacements u, Ju, −u and −Ju, where J is a quarter turn. Induction therefore forces an entire square lattice of copies through any tile.

The area of T is 900 and the lattice covolume is |u|²=1800−450√3, strictly between 900 and 1800. One such lattice has covered-area density strictly between one half and one. If another tile is present, its own lattice of forced copies must either coincide as placed tiles with the first lattice or have disjoint tile interiors from the first. In the latter case the two covered-area densities add to more than one, an impossibility. A single lattice leaves positive area uncovered. This rules out T alone.

The obstruction retires the whole triad/tetrad regrouping at the hole-closing metric, including arrangements that mix the parent types or slide along longer sides. It leaves the original dimer’s other assemblies open.
