# Slot 029 hostile review of the Q6 pentagon repeat

**Verdict.** Valid finite interior witness. The proposed repetition of the P3 dimer fails even after stripping away every heptagon from the construction. At the exact seed-4 metric, three specified consecutive translates of the bare dimer cannot occur in any plane tiling by this pair. This local obstruction allows every isometry, partial contacts and arbitrary tiles outside the six pentagons. General periods and existence of a plane tiling at this metric remain open.

## What survived the review

I replayed the independent slot 028 checker including its optional full period attack. Opposite supports and covered endpoint disks certify every side of pentagons 1 and 4. Every enumerated local trial agreed, as did the period tests over 144 relative poses, all 511 nonempty subsets, 78 repeated-motion bases and 13 folded bands under the recorded restrictions on bases and anchors. Those finite tests produced no cell. The [nine-face certificate](../certificates/changed-angle-q6-adjacent-interiors.json) and [input checker](changed-angle-q6-adjacent-interiors-check.sage) specify the domain.

Write `P[i][j]` for native vertex j of face i and put `v = P[7][0] - P[1][0]`. The half-turn `z ↦ P[1][0]+P[4][0]-z` exchanges 0/8, 1/4, 2/6 and 3/7. Its image of tile 5 fits the width-11 opening at tile 6 Q1 = tile 8 Q0. I checked all eight single-corner poses there directly from native headings. All eight pack. Only direct P3 with rotation 11 and reflected P3 with rotation 2 leave a doubly saturated angular completion at every exposed vertex. The direct hand gives the half-turn mate. The restriction to a single corner at this particular anchor uses saturation.

## Obstruction for the bare dimer

Let D consist only of tiles 1 and 4. Place D−v, D, D+v. These six pentagons pack. At each of the two vertices `P[1][0]+n*v`, n = 0,1, the existing widths are 6 and 7. They leave one opening of width 11 starting on ray 3. Units throughout are 15 degrees. A side-interior contribution would have width 12. Among the native corner widths 4,5,6,7,8,9,11 the complete list of ordered fills is (4,7), (7,4), (5,6), (6,5), (11). The minimum width also excludes three-corner fills. This enumeration uses ordinary geometry without either charge restriction.

Each word gives eight native placements including both hands. At each opening, exact separating-edge tests against the six pentagons and between proposed fillers leave just the direct Q4 at rotation 13. These are precisely tile 6 and tile 6+v. Native vertex 1 of tile 6 lies strictly inside tile 6+v, as witnessed by all seven positive oriented edge determinants. Therefore even these two compulsory local completions are incompatible. This excludes every completion of this six-pentagon configuration at the recorded metric, including completions that break the putative periodic symmetry.

The check below replays the finite test from the slot 028 input alone. Run in the repository root with `mise exec -- conda run --no-capture-output -n arisearch sage -c '<code>'`. The polynomial root and headings are from the input checker. The separate number-field replay used the real embedding of the root of g⁴−10g²+1 in (3,4) and gave the same unique survivors. It also found that the half-turn-completed ten-face patch has 14 conflicting pairs against its first translate, after identifying two identical copies.

```python
from pathlib import Path
src029 = Path("research/reviews/changed-angle-q6-double-charge-check.sage").read_text()
exec(preparse(src029.split("E=VectorSpace")[0]))
exec(preparse("def options"+src029.split("def options",1)[1].split("old=json.loads")[0]))
r = json.loads(Path("research/certificates/changed-angle-q6-adjacent-interiors.json").read_text())["patch"]
T = build(r)
P = [tuple(map(point,m["vertices"])) for m in r["tiles"]]
v = P[7][0]-P[1][0]
def translate(p,n):
    return tuple(z+n*v for z in p)
D = [translate(P[i],n) for n in (-1,0,1) for i in (1,4)]
assert all(separation(p,q) for p,q in combinations(D,2))
assert list(parts(11)) and set(parts(11))=={(4,7),(7,4),(5,6),(6,5),(11,)}
for n in (0,1):
    z = P[1][0]+n*v
    assert star(D,z)==(((3,11),),(6,7))
    winners = []
    for word in parts(11):
        choices = []
        first = 3
        for width in word:
            candidates = []
            for k,hs in enumerate(H):
                for i in range(len(hs)):
                    if W[k][i]!=width:
                        continue
                    for s in (-1,1):
                        start = hs[i] if s==1 else 12-hs[i-1]
                        spec = k,i,(first-start)%24,s
                        candidates.append((spec,put(T,spec,z)))
            choices.append(candidates)
            first += width
        trials = list(product(*choices))
        assert len(trials)==8
        for trial in trials:
            polys = tuple(p for _,p in trial)
            if all(separation(p,q) for p in polys for q in D) and all(separation(p,q) for p,q in combinations(polys,2)):
                winners.append(trial)
    assert winners==[(((1,4,13,1),translate(P[6],n)),)]
assert all(det(b-a,P[6][1]-a)>0 for a,b in edges(translate(P[6],1)))
print("Both gaps force overlapping heptagons.")
```

## Side-length scope of the obstruction at the dressed boundary

The nine-face patch has a second, shorter obstruction that survives changing lengths at the same incidence. Tile 7 P0 and tile 8 Q5 coincide. Their P4 and Q4 sides run from this vertex along the same ray with interiors on opposite sides. A full P3-to-P3 mate at tile 7 would need an angle of width 8 or 11 at its P4 endpoint, depending on endpoint order.

* If q4 > p4, tile 7 P4 lies in the open Q4 side. The incident widths 8 and 12 leave only 4. This is the actual sample, with the opening on ray 14.
* If q4 = p4, the endpoints coincide with widths 8 and 11. They leave only 5.
* If q4 < p4, tile 8 Q4 instead lies in the open P4 side. Widths 11 and 12 leave 1, which no prototile can supply.

Thus no positive change of these lengths can make this dressed interface propagate while retaining the specified side incidence in a plane tiling. The half-turn gives the same obstruction on the opposite side. The bare-dimer exhaustive proof above is specific to the seed-4 metric.

## Checkpoint

The single slot 029 allocation has a scoped failure for the directed repeat. The half-turn collar survives as a finite packing. The quarter-side Q5 repair remains held at its remote-tip failure, and the previous two-host site-3 incidence remains excluded for every positive length. No second mechanism was allocated.

**Pending allocation.** Test the two hands of the unique width-4 native corner P2 at tile 7 P4, and at its half-turn mate tile 3 P4. Compare their outgoing exposed stars and collisions in one common nine-face patch. This tests transverse extension of the surviving interior pair without requiring the excluded P3 mate. A failure at both hands at one tip would kill the nine-face seed under the applicable filters. A surviving joint placement calls for checking complete boundary coverage of the adjacent heptagon.
