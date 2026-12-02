# Slot 003 independent review

## Regular-pentagon crowns

**Verdict.** At each of the four certificate metrics, a regular pentagon cannot occur in a plane tiling with all five of its sides mated to the designated hexagon base. This covers independent mirror choices, partial contacts outside the crown, and every second layer. The earlier exclusion required fifteen specified outer placements. The new test removes them all. A different first contact may still admit a tiling.

The replay starts with the six exact polygons in [certificate order](../certificates/regular-pentagon-three-length-second-coronas.json). With the same chirality on all five sides the forced-fan trees exhaust in 22, 23, 18 and 131 nodes. For rows 1–3 the base ends are 90° and 162°. Any nonconstant cyclic choice of base direction places two 162° angles together at some pentagon corner, overlapping the 108° root. The two constant choices are mirrors. In row 4 both ends are 126°. Up to rotating or reflecting the whole crown, a binary necklace of five base directions is constant, has one minority entry, or has two minority entries at distance one or two. Reflection reverses cyclic order and complements the bits. For up to two minority entries, reversal preserves their rotation class. The last three representatives exhaust in 131, 132 and 132 nodes. Each starts from six nonoverlapping tiles. Visually the fourth stored second corona has five outward-facing hexagons alternating with pairs of pentagons. Removing that entire rim leaves the failure intact.

I checked the existing [complete-fan verifier](regular-pentagon-two-length-crown-full-fans.py). A chosen gap has no available star containing a straight side sector. Consequently every occupant must put a native corner at its apex. Its first boundary ray fixes the first corner pose, including a separate reflected alternative. The two rays of each successive corner determine the next placement. This induction covers arbitrary isometries. When a straight sector could fit, the routine leaves that gap alone. It uses both polygons' separating axes, exact field arithmetic, and includes vertices inside another edge. No node-cap or open-leaf exception was accepted for the seven completed trees. In single-base reconnaissance row 4 and row 1 reached the 200-node budget. This review leaves isolated base contacts open.

From the repository root, the following reconstructs the six-tile seeds and checks the seven counts. The native-coordinate helper solves the two exact side-closure equations. The search uses the separate complete-fan verifier.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
import runpy
geometry = runpy.run_path("research/searches/regular-pentagon-three-length-crown-fans.py")
fans = runpy.run_path("research/reviews/regular-pentagon-two-length-crown-full-fans.py")["exhaust_fans"]
for row, expected in zip(geometry["rows"], ([22], [23], [18], [131,131,132,132])):
    native = geometry["native_tiles"](row)
    ring = geometry["placements"](native, row["anchored_poses"][:5])
    root = native[0]
    for mask, count in zip((0,1,3,5), expected):
        seed = [root]
        for j, tile in enumerate(ring[1:]):
            if mask & (1 << j):
                a, b = root[j], root[(j+1)%5]
                axis = (b-a)/(b-a).conjugate()
                tile = tuple(b-axis*(v-a).conjugate() for v in reversed(tile))
            seed.append(tile)
        assert fans(native, seed, 200, center=sum(root)/5) == count
        print(row["angle_word"], mask, count, flush=True)
PY
```

## Native dimers

**Verdict.** The [two-metric obstruction](../lemmas/resonant-dimer-single-notch-obstructions-2026-12-01.md) also works at the retained metrics 3 and 15/4. The square-hole metric escapes this test. I checked the native reversed P1/Q3 contact in both directions at each of these three additional metrics. At 3 and 15/4 exactly the direct move (4,0,6) remains. Each discarded tree ended in an impossible gap or zero geometrically possible poses. Iterating the sole mate partitions any tiling into three-dimer parents. With u=√3+√7, the independent replay of the parent checks gives squared alternating lengths (36, 432+216√3) and (225/4, 1575/4+225√3), respectively. Every corner is 120°, forcing three full seams at every vertex, where an odd cycle cannot alternate two lengths. Thus both native pairs are untileable. The two original double-collision metrics also replayed.

At the square-hole parameter (15−5√3)/2 the compulsory-fan routine leaves open branches for (4,0,6), (7,1,1) and (9,0,2). All four other notch mates fail immediately. The reflected glide (7,1,1) has an open leaf within a four-addition test whose search visited seven nodes. The same test closes that glide in each of the four control metrics. This metric-specific difference warrants trying to bury the glide. The [triad/tetrad exclusion](../lemmas/voronoi-triad-tetrad-shortest-sides.md) applies to any arrangement partitionable into those parents. I replayed both shortest-side palettes, the tetrad area 900, and the lattice covolume 1800−450√3. A native mixed-notch path can evade this parent argument.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
import runpy
s = runpy.run_path("research/searches/resonant-dimer-single-notch-obstructions-2026-12-01.py")
h, K = s["h"], s["K"]
for a in (K(3), K(15)/4, (15-5*h["r3"])/2):
    forced = h["report"](a)["forced"]
    assert (forced[1], forced[8]) == ((8,9,8), (1,2,1))
    check = s["shape_case"](a)
    live = []
    for move in h["notch_moves"](h["poly_poses"](a)):
        dead, counts = check(move)
        print(a, move[0], move[1], move[3], dead, counts)
        if not dead:
            live.append(move)
    keys = [(m[0],m[1],m[3]) for m in live]
    if a in (K(3), K(15)/4):
        assert keys == [(4,0,6)]
        print(s["inspect_parent"](a, live[0]))
    else:
        assert keys == [(4,0,6),(7,1,1),(9,0,2)]
PY
```

## Two-host bridge

The [bridge enumeration](../searches/two-host-two-edge-bridge.md) replayed to completion at 150°, yielding 266 exact positive-metric exclusions. The 165° worker run stops at its 70-system cap. The exact support identity proves the contradiction for each enumerated system. The solver explicitly requires the support-line collinearity to follow from the seed equations. Special metrics enforcing an additional collinearity remain outside this result. In the [seven-tile restart](../searches/two-host-bridge-continuation.sage) all four possible far-cap poses hit tile 1. Their complete lists of conflicts were (1,3), (1,6), (1,3,6), (1,3), with zero-based indexing. Site 5 already has the compulsory 90° gap on the five-tile seed. These are geometric stopping tests for the specified contacts. They leave the full two-shape problem unresolved.

## Exact periodic escape for the fourth crown pair

**Verdict.** Row 4 admits a doubly periodic tiling using both prototiles. This retires the entire metric for the aperiodicity problem. The [single-base patch](../certificates/regular-pentagon-three-length-base-4.json) grew outside the forbidden first corona. At a reviewed prefix with 111 tiles its squared normalized clearance was the larger root of 11x²−178x+691 and 69 tiles were buried. The repeated rows in the drawing suggested extracting translations between identically oriented tiles. Two such displacements occurred 88 and 87 times in that prefix. No growth assumption is needed in the certificate below.

Let z=exp(πi/10). With the native tiles and pose indexing of the crown certificate, take the root pentagon and the three attachments shown below. The translations are u=(−9z⁶−2z⁴−7z²+6)/5 and v=−z⁶+z⁴+2. The four tiles have area equal to the absolute determinant. The [cell verifier](../searches/regular-pentagon-three-length-crown-periods.py) checks separating axes for every pair of copies whose open coordinate intervals in the lattice basis could intersect. This includes nonzero translates of the same tile. Thus the closed union on the compact translation torus has full area and disjoint interiors. Its complement, if nonempty, would be open and have positive area. This is a covering. Both species occur twice.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
import runpy
s = runpy.run_path("research/searches/regular-pentagon-three-length-crown-periods.py")
g, z = s["g"], s["z"]
native = g["Crown"](4).native
tiles = g["placements"](native, [
    [1, False, 10, 0, 0, 1],
    [1, False, 0, 1, 2, 1],
    [0, False, 10, 1, 2, 0],
])
u = (-9*z**6-2*z**4-7*z**2+6)/5
v = -z**6+z**4+2
assert s["verify_cell"](tiles, u, v)
PY
```

The earlier statement leaving isolated base contacts open applies to the fan test alone. This cell settles the fourth pair independently of the choice of seed.
