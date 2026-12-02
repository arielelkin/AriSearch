# Seed 34 does not tile the plane

**Correction from the final review.** Row 10 satisfies all five seed-15 period equalities, including p0 = q0. The proposed row-10 restart below used an incorrect uniqueness premise. The final review also settled the ten deferred records. [Final classification and replay](slot-034-q6-row10-and-triple-cut-hostile.md)

**Verdict.** At seed 34, child 1, all six fills of the side cut pack. Five leave an impossible ordinary angle. The sixth survives the ordinary test. A separate argument excludes **every plane tiling at this metric**, including assemblies that omit the seed, use reflections or have arbitrarily many partial-edge contacts. The side-cut argument also gives a length criterion for all positive metrics with these two angle words. Applying it with an endpoint test excludes 29 of the 45 saved metrics.

## Why the first surviving patch is insufficient

The slot 032 handoff describes a real thirteen-face enclosure and a bounded search on that enclosure. I replayed its independent checker. It reproduced the disk checks, the 30 failures after the inventory-area screen among 2,278 bases, and the 68 band failures. I also ran the separate eleven-face sibling replay. It recovered a four-pentagon, four-heptagon torus with 34 image checks, 24 edge mates and 16 full vertex links. This settles seed 37 and the positive family with the four documented equalities, including the proposed restart at its ten-face parent. [Primary checker](changed-angle-q6-seed37-joint-check.sage) · [Sibling torus and replay](slot-032-q6-seed37-four-equality-torus-hostile.md)

At seed 34 the native widths in units of 15° are P = (6,7,4,11,8), Q = (6,7,11,5,11,11,9). Native side j starts at corner j. At tile 5 P2 in the interior of tile 2 P side 3, the open sector starts at ray 17 and has width 8. The only possible fills are one P4 or two P2s. Each allows both hands independently. All six pack against the seven parent faces. A reflected right-hand P2 puts two width-11 tips together, leaving 2. A direct right-hand P2 leaves 1 at tile 5 P3 against its side. A direct P4 also leaves 1 at tile 5 P3. Reflected P4, rotation 19, has ordinary angle completions at every exposed vertex. Its own P0 is on tile 5 side 2, with widths (6,12) and a remaining 6. This full star has positive charge. That observation alone excludes this last placement only in a saturated tiling. [Exact poses and metric, row 34, child 1](../certificates/changed-angle-q6-double-charge-growth.json)

Sol's completed search settled the ordinary survivor. Four sides of tile 2 have interval support, including both parts of side 3. Its side 4 is exposed. At tile 2 P4 the two compulsory P2 caps both overlap tile 4 in their interiors. I replayed both cap and interval checks, as well as the finite area screen on the eight-face survivor's 300 bases and 25 straight bands. Neither cap extends the parent. The independent argument below settles the separate question of other assemblies at the same metric. [Cap, cut and interval replay](changed-angle-q6-seed34-subdivision-check.sage) · [Local comparison proof](slot-033-q6-seed34-strict-subdivision-hostile.md)

## A necessary length equality for any saturated side cut

Use d = #5 + #7 + #9 − #11 and e = #6 − #7. The native inventories of both tiles have d=e=0. At an entire star the charge 4d+e is nonnegative and vanishes exactly for d=e=0. Indeed at most one 11 fits, since two leave 2, and its remaining 13 must include 5, 7 or 9. If d=0 and a 7 occurs, the remaining widths beside 7 and 11 must supply 6, so e=0. If d is positive then e≥−3. A width-12 straight sector has zero charge.

If any plane tiling exists, some plane tiling has zero charge at every star. In a disk of radius R the charge sum is O(R), since tiles wholly within contribute zero and the tiles meeting the boundary lie in a bounded-width band with disjoint interiors of uniformly positive area. Positive charges are positive integers. For each fixed r, neighborhoods of radius r about positive-charge sites in the enlarged disk therefore occupy O_r(R) area. Taking R sufficiently large gives disks of radius r without defects. Translate their centers to the origin and use local compactness of placements to extract a plane tiling as r tends to infinity. Bounded diameters and a positive minimum area bound tile counts on each compact set. Coverage and disjoint interiors pass to the limit. In a sufficiently small disk isolating a limiting corner, the convergent native corners eventually have the same total charge as the limiting native corners there. They are a union of entire zero-charge stars in the approximants. This establishes saturation in the limit even when several corner locations merge. [Charge argument and earlier replay](../searches/changed-angle-q6-double-charge.md)

At a true side cut in a saturated tiling, the native widths on the other side of a straight sector are exactly (4,8) in either order or (4,4,4). The only widths 4 and 8 are P2 and P4. Consider an interior ray separating two of these corners. The far tips of the two tile sides must be at equal distances. Otherwise the nearer tip is against a straight sector. The possible terminal widths are 7 and 11 at the neighbors of P2, and 11 and 6 at the neighbors of P4. None of 6, 7 or 11 is permitted against a straight sector in a saturated star.

* For a P2–P4 spoke, the two side choices at P2 are p1 ending at width 7 and p2 ending at 11. At P4 they are p3 ending at 11 and p4 ending at 6. Two 11s cannot meet. A necessary equality is p1=p3, p1=p4 or p2=p4.
* For a P2–P2 spoke, the far endpoints cannot both be 11 or both be 7. A saturated star has at most one of each. Thus the two lengths are p1 and p2, and p1=p2.

Consequently **if all four equalities fail, every saturated tiling is edge to edge**. A partial overlap of two boundary edges would put a native corner in the relative interior of another edge. Local finiteness ensures every side has a neighbor along its interior. This reduction allows arbitrary original tilings and both hands. The argument does not assert that every original tiling is saturated.

## An elementary exclusion at seed 34

Suppose the four cut equalities fail and p3 occurs only as side P3 among the twelve native sides. In any saturated tiling containing a pentagon its side 3 must meet another pentagon's whole side 3. That side joins widths 11 and 8. Aligning the two 11 ends leaves width 2. The remaining pairing therefore aligns 11 with 8. It forces a single width-5 Q3 into the remaining sector. To match both flanks of Q3 requires the multiset equality **{p2,p4} = {q2,q3}**, with multiplicities. At seed 34, p2 equals neither q2 nor q3, p3 is unique, and the four cut equalities all fail. This excludes every pentagon from the saturated limit. A heptagon alone is also impossible there. Its Q6 has width 9, which in a saturated star requires 11 and 4, and only a pentagon has angle 4. Thus a saturated limit cannot exist. This proves nonexistence of an unrestricted tiling. The same proof applies to every positive closed realization satisfying those inequalities with unequal flank multisets.

## A finite test on the 45 saved metrics

Where cuts are excluded, enumerate all oriented whole-edge vertex stars by native indices and hands. Iterate two necessary tests. First, for every consecutive corner pair in a retained star, the same faces must occur in reverse cyclic order at the opposite end of the edge, with the corresponding adjacent corner on each face and unchanged hand. Delete a star if any such pair is absent. Second, delete a tile species if any of its native corners has lost all stars. Remove stars containing that species and repeat. Every actual saturated plane tiling survives each deletion by induction. All words have width 24 and at most six native corners, so this search exhausts its stated domain. The test only uses the equivalence classes of exact side lengths. Each empty result therefore also excludes all positive closed realizations with the same equality pattern. Equality patterns refined by splitting classes have a subset of the available stars as long as all four cut equalities still fail.

| Result | Rows of the 45-entry collar certificate (zero-based) |
|---|---|
| No tiling by the saturated-limit test | 0–7, 11, 14, 23–28, 31–36, 38–44 |
| Whole-edge endpoint test leaves stars | 8, 10, 13, 15, 16, 37 |
| At least one of the four cut equalities holds, whole-edge test deferred | 9, 12, 17–22, 29, 30 |

Rows 8, 13, 15 and 16 satisfy the five seed-15 period equalities. Row 37 satisfies the seed-37 period equalities. Row 10 also satisfies the seed-15 equalities, as the final replay established. A nonempty local star list proves neither a plane tiling nor periodicity. The ten deferred rows are a separate side-subdivision question. [Length records](../certificates/changed-angle-q6-double-charge.json) · [Seed-15 torus](slot-031-q6-seed15-periodic-torus-hostile.md)

## Independent replay

The first command reconstructs local geometry in the real algebraic numbers. The second uses exact rational coefficients in the stored field basis (1,g,g²,g³), g=√2+√3 of degree four. It uses no numerical comparisons, randomness, timeout or prescribed seed incidence for its nonexistence test. Both commands ran to completion.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage -c 'import sys; exec(preparse(sys.stdin.read()))' <<'PY'
from pathlib import Path
src=Path("research/reviews/changed-angle-q6-transverse-tips-check.sage").read_text().split('cert=load("transverse-tips")')[0].replace('load("adjacent-interiors")["patch"]','load("double-charge-growth")[34]["children"][1]["patch"]')
exec(preparse(src))
z=P[5][2]
assert on(*edges(P[2])[3],z) and z not in P[2]
assert star(P,z)==(((17,8),),(4,12))
def gaps(S):
    for x in {tuple(v) for t in S for v in t}:
        yield star(S,vector(AA,x))
choices={s:A for w in words(8) for s,A in cases(z,w,17).items()}
assert len(choices)==6
for s,A in choices.items():
    S=P+A
    assert all(separation(v,w) for v,w in combinations(S,2))
    dead=any(not words(n) for g,w in gaps(S) for a,n in g)
    if s==((0,4,19,-1),):
        assert not dead
        assert star(S,A[0][0])==(((19,6),),(6,12))
        assert not compositions(*star(S,A[0][0]))
    else: assert dead
print("Six packings, five ordinary exclusions, one ordinary survivor with a positive-charge completion.")
PY
```

```sh
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
W=((6,7,4,11,8),(6,7,11,5,11,11,9))
def good(widths):
    return widths.count(11)==sum(widths.count(j) for j in (5,7,9)) and widths.count(6)==widths.count(7)
def ordered(n):
    if n==0:
        yield ()
    for w in (4,5,6,7,8,9,11,12):
        if w<=n:
            for tail in ordered(n-w): yield (w,)+tail
sat={tuple(sorted(w)) for w in ordered(24) if good(w)}
assert {w for w in sat if 12 in w}=={(12,12),(4,8,12),(4,4,4,12)}
assert all(4 in w for w in sat if 9 in w)
assert all(w.count(7)<=1 and w.count(11)<=1 for w in sat)
def classify(row):
    L=row["lengths"];p,q=L
    if any(p[i]==p[j] for i,j in [(1,3),(1,4),(2,4),(1,2)]):return "cut equality"
    corners=[(k,i,s) for k,w in enumerate(W) for i in range(len(w)) for s in (-1,1)]
    def flanks(c):
        k,i,s=c; a,b=L[k][i-1],L[k][i]
        return (a,b) if s==1 else (b,a)
    F={c:flanks(c) for c in corners}
    def dfs(seq,left):
        if left==0:
            if F[seq[-1]][1]==F[seq[0]][0] and good([W[k][i] for k,i,s in seq]): yield seq
            return
        for c in corners:
            k,i,s=c
            if W[k][i]<=left and (not seq or F[seq[-1]][1]==F[c][0]):
                yield from dfs(seq+(c,),left-W[k][i])
    def far(c,t):
        k,i,s=c
        return k,(i+t*s)%len(W[k]),s
    def pairs(w):return tuple(zip(w,w[1:]+w[:1]))
    S=list(dfs((),24)); live={0,1}
    while True:
        S=[w for w in S if all(c[0] in live for c in w)]
        adj={a for w in S for a in pairs(w)}
        R=[w for w in S if all((far(d,-1),far(c,1)) in adj for c,d in pairs(w))]
        present={(k,i) for w in R for k,i,s in w}
        remain={k for k in live if all((k,i) in present for i in range(len(W[k])))}
        if live==remain and len(S)==len(R):return "survives" if live else "excluded"
        live,S=remain,R
rows=json.loads(Path("research/certificates/changed-angle-q6-double-charge.json").read_text())["packings"]
# Normalize each real algebraic side as its four rational basis coefficients.
from fractions import Fraction
for row in rows:
    row["lengths"]=[[tuple(map(Fraction,v)) for v in lengths] for lengths in row["lengths"]]
p,q=rows[34]["lengths"]
assert p.count(p[3])==1 and p[3] not in q and p[2] not in (q[2],q[3])
out={key:[] for key in ("cut equality","survives","excluded")}
for i,row in enumerate(rows):out[classify(row)].append(i)
assert out["cut equality"]==[9,12,17,18,19,20,21,22,29,30]
assert out["survives"]==[8,10,13,15,16,37] and len(out["excluded"])==29
print(out)
PY
```

## Disposition

**Original allocation proposal (superseded).** At row 10, p0 occurs only once among native lengths and must meet another p0 in a saturated tiling. Matching P1 to P1 would put two 7s at one star, so swap the endpoints. Each end now has widths (6,7), with the unique saturated complement (11). Place both width-11 caps and extend their compatible stars simultaneously around one of the pentagons. Discard the saved incidence already ruled out by the aligned P0/Q5 obstruction. Require a complete pentagon collar with whole edges and disks, and test its siblings for a competing torus. Exhausting the swapped-endpoint caps would retire the metric. The variable-side Q5 repair is held at its ray-13 far tip. The old two-host site-3 fill is held until its two opposed 11-tips change. [Q5 obstruction](../searches/mixed-angle-quarter-side-two-seams.md) · [Two-host obstruction](../searches/two-host-changed-angle.md)

**Sole slot-033 allocation.** Primary Sol was assigned fifteen minutes to enclose tile 2 through seed 34's strict side cut, with independent native-coordinate falsification, a sibling-period hunt on success and a stop on a proved obstruction. The independent saturated-limit proof retires the metric, irrespective of how much of the ordinary collar can be assembled. The cost was deferring the Q5 repair and two-host redesign. [Direction written once](convex-pair-overnight-allocations-2026-12-01.md#review-033)
