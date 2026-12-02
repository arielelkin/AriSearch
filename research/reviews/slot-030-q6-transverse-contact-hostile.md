# Slot 030 hostile review of the Q6 transverse contact

**Verdict.** Valid obstruction for every positive metric realizing the two native angle words below. No tiling can contain the specific two-face contact between pentagon 7 and heptagon 8 of the seed-4 patch. Pentagon 3 and heptagon 0 already have the same contact in the six-face root. Both ten-face completions and the entire seed-4 incidence can therefore be retired. Plane tilability for the two shapes with other incidences remains unresolved.

## The two faces that suffice

Number corners cyclically from 0. In units of 15 degrees the native widths are

`P = (6,7,4,11,8)` and `Q = (6,7,11,5,11,11,9)`.

Assume that P0 and Q5 coincide, P4 and Q4 lie on the same ray from that point, and the interiors of the two faces are on opposite sides of the ray. Write p and q for the positive distances from the common origin to P4 and Q4. Reflections and all partial-edge contacts are allowed.

Two tiles sharing an interval on opposite sides cannot have width 11 at both of the far endpoints of their respective sides along the interval in a completed tiling. At unequal distances the nearer tip and the continuing side contribute 11 and 12, leaving 1. At equal distances the tips contribute 11 and 11, leaving 2. Both openings require a tile corner smaller than the minimum width 4. A straight side through the site requires 12. The two fixed compact prototiles give local finiteness by the positive minimum tile area and finite maximum diameter, so gaps at the site must be filled by incident tiles.

* **q < p.** At Q4 the incident widths are 11 and 12, leaving 1.
* **p < q.** At P4 the incident widths are 8 and 12. Only the native corner P2 fits the remaining 4. Its two flanks end at P1 of width 7 and P3 of width 11. The two boundaries of the opening run to the original P3 and Q4, both of width 11. In either hand the filler has one flank opposed to another flank with width 11 at both far tips. The preceding interval argument excludes every ordering of their lengths.
* **p = q.** The joint has widths 8 and 11 and leaves 5. Only Q3 fits, whose two adjacent corners Q2 and Q4 both have width 11. The boundary of the opening on the pentagon runs to P3 of width 11. This supplies the same impossible pair of tips in either hand.

This proof uses two fixed faces and the ordinary angle alphabet. Extra faces can only use part of an opening. The obstruction applies to every tiling containing the stated incidence, independently of either corner-charge inventory and of translational symmetry.

## Replay and attempted counterexamples

I reran the [slot 029 independent checker](changed-angle-q6-directed-repeat-check.sage) using the command in the [experiment notes](../searches/changed-angle-q6-directed-repeat.md). It confirmed the 80 unrestricted placements at the two directed-repeat joints, the incompatible forced Q4 copies, and the recorded bounded bank and displacement tests. That proof had left transverse growth open.

For slot 030 I reconstructed the two tip openings and tested unequal hands at opposite ends as well as equal hands. The native rotations for P2 are 1 direct and 7 reflected at tile 7, and 13 direct and 19 reflected at tile 3. All four simultaneous placements pack against the nine-face parent and against each of the two ten-face completions. All twelve trials leave width 1 at **both** original P3 corners, since at the sample the length of native side 3 is less than either of side lengths 1 and 2. Each of the two new P2s packs individually. Accepting a placement at the anchor without checking its far tip would produce a false positive.

Run from the repository root with SageMath 10.9:

```sh
mise exec -- conda run --no-capture-output -n arisearch sage -c '
from pathlib import Path
src=Path("research/reviews/changed-angle-q6-directed-repeat-check.sage").read_text()
exec(preparse(src.split("single={")[0]))
p,q=[list(map(decode,s)) for s in saved["lengths"]]
assert q[4]>p[4] and p[3]<min(p[1],p[2])
for i,j in [(7,8),(3,0)]:
    a,b=P[i],P[j]
    v,w=a[4]-a[0],b[4]-b[5]
    assert a[0]==b[5] and turn(a)==-turn(b) and det(v,w)==0 and v*w>0
hands=[list(cases(P[i][4],(4,),star(P,P[i][4])[0][0][0]).values()) for i in (3,7)]
parents=[P]+[P+(readface(t["added"][0]),) for t in row["trials"] if not t["forbidden"]]
assert list(map(len,hands))==[2,2] and len(parents)==3
for R in parents:
    for (a,),(b,) in product(*hands):
        assert separation(a,b) and all(separation(c,e) for c in (a,b) for e in R)
        for i in (3,7):
            g,w=star(R+(a,b),P[i][3])
            assert w==(11,12) and len(g)==1 and g[0][1]==1
'
```

The three length comparisons establish the all-metric scope. The bare three-dimer obstruction from slot 029 remains separate: those six pentagons alone do not contain this two-species contact.

## Implications for the retained seeds

In the [45 retained collars](../certificates/changed-angle-q6-double-charge.json), indices 2–5, 9–14, 19–20 and 25–28 already contain the forbidden contact as tiles 3/0. Of the [15 retained extensions](../certificates/changed-angle-q6-double-charge-growth.json), those from seeds 4, 5, 10, 13, 27 and 28 inherit it. To reproduce the finite screen, compare every stored native pentagon i to every stored heptagon j in each patch. Require the exact stored coordinate tuples i[0] = j[5], opposite hands, and equality mod 24 of the native side-4 headings h_i + 18 s_i and h_j + 14 s_j, where h is rotation and s hand. This detects precisely the stated directed contact for these ordered native polygons. All 16 affected root records carry that incidence for every realization preserving it. Absence of the contact from any remaining finite record makes no extension claim.

**Pending allocation.** Growth seed 15, child 0, avoids this contact. At tile 0 Q4 = tile 3 Q6 its widths (11,9) leave a width-4 opening on ray 1. Test both P2 hands there, including the two far endpoints of each placement, before investing in enclosure. That joint has different incident native corners from the one excluded here.

**Slot decision.** Primary Sol received one 15-minute allocation to transverse closure of seed 4, with a third fully enclosed tile as the constructive pass and an exhaustive compulsory conflict as the failure stop. The independent geometry meets the failure stop for the whole incidence family. The variable-shared-side Q5 repair remains held until a positive metric closes its remote tip. The old two-host site-3 layout remains excluded for every positive metric and requires a changed boundary flank before another trial. The local direction was written once in [direction-030.txt](convex-pair-overnight-allocations-2026-12-01.md#review-030).
