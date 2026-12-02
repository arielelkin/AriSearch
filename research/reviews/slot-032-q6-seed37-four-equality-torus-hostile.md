# Seed 37 admits an eight-face periodic tiling across a four-equality family

**Verdict.** Valid periodic counterexample. An eleven-face collar at growth seed 37 folds to a four-pentagon, four-heptagon torus. Its edge pairings prove that **every positive closed realization** of these angle words with
\[
p_1=q_4,\qquad p_2=q_6,\qquad p_3=q_1,\qquad p_4=q_3
\]
admits a doubly periodic tiling. The four closure equations and four edge equalities have rank eight in the twelve side lengths. Positivity at seed 37 gives a relatively open three-dimensional family after fixing scale. Among the 45 saved roots, only row 37 satisfies these four equalities. Its length words violate all five equalities of the earlier seed-15 witness. Plane tilability and forcing for general pairs remain unresolved. [Growth seed and lengths](../certificates/changed-angle-q6-double-charge-growth.json) · [Earlier torus](slot-031-q6-seed15-periodic-torus-hostile.md)

## Two different collars at the same metric

I replayed both slot-031 verifications. The first verified the exact unit-torus area and 113 lattice-image comparisons. The other recovered the 24 edge mates and 16 full vertex links behind the seed-15 family exclusion.

For seed 37 use child 0 and retain faces 0–6 in file order. P and Q have directed native side headings (0,5,13,14,18) and (0,5,6,13,14,15,18) in units of 15°. Angle words are (6,7,4,11,8) and (6,7,11,5,11,11,9). Native side j starts at corner j. At the common point of 5 Q3 and 6 Q2 the ordinary gap starts on ray 17 and has width 8. Its only words are (8) and (4,4). Side interiors contribute 12, so all six handed placements are anchored. All six pack. Each P2 pair leaves width 1 at 5 Q4, on ray 1. Direct P4 leaves width 1 at its own P3, on ray 0. Reflected P4 of rotation 19 survives. Its two matched flanks end at 5 Q4 and 6 Q1.

Take the following three further faces, with numbering specific to this review. A pose (kind,corner,rotation,hand) rotates after reflecting when hand is −1. The indicated corner is placed at the stated anchor.

| Face | Pose | Anchor |
|---|---|---|
| 7 | (P,4,19,−1) | 5 Q3 |
| 8 | (P,1,7,−1) | 7 P0 |
| 9 | (Q,0,12,+1) | 7 P3 |
| 10 | (Q,4,0,+1) | 7 P1 |

Faces 8 and 9 close the two outer joints and leave side 1 of face 7 exposed. Both ends of that side now have an 11-unit gap. Q side 4 joins two width-11 tips and has the required length \(q_4=p_1\). Both (Q,4,0,+1) and (Q,5,16,−1) cover the opening. The five full opposite sides are (8,0), (10,4), (9,6), (6,1), (5,3), in native order. Those five full sides already impose exactly the four torus equalities. The remaining pairing joins P side 0 to P side 0. Deforming the native lengths while keeping these five supports full therefore keeps a periodic competitor. The angular sectors at each end fill a disk, since all other edges of the incident strictly convex faces have positive clearance there. The reflected cap leaves an ordinary width-7 gap at its Q3 against a side interior that fails the double-charge test. The direct cap extends periodically.

The primary search reached a different thirteen-face collar first. I replayed its independent interval, disk, motion and band checks. The thirteen faces enclose the pentagon. Two closed stars have widths (4,6,7,7), and a third site has a width-5 gap against sectors (7,12); all three fail double saturation. Its 2,278 tested bases and 68 straight bands gave no cell in that finite domain. The direct cap above settles the metric irrespective of whether the thirteen-face collar extends. The first-collar stopping rule can therefore miss a periodic competitor on an already available sibling. [Primary certificate](../certificates/changed-angle-q6-seed37-joint.json) · [Primary independent replay](changed-angle-q6-seed37-joint-check.sage)

## Period and family proof

Take representatives 0,1,2,3,4,5,6,8. The replay below gives both periods exactly over \(\mathbb Q[\sqrt2+\sqrt3]\), checks that 7,9,10 are lattice translates of 3,1,0, and verifies that the areas of all eight representatives add to the absolute determinant. In lattice coordinates, two coordinate intervals [a,b] and [e,f] can meet with positive width only at integral shifts strictly between a−f and b−e. A separating-axis test verifies disjoint interiors for all 34 unordered-pair/image checks with overlapping open bounding boxes, including self-shifts. The projected compact union has full torus area. Any missing point would have an open neighborhood of positive area. This proves full coverage and a doubly periodic lift. The 34 comparisons use the basis and representatives specified here.

To vary the metric, retain the abstract edge identifications of this sample torus. Each of the 48 directed sides has a unique mate, with reverse boundary direction; the four displayed length equalities suffice for every gluing. The other paired sides already have the same native label. The sample identifies the topology as a connected orientable torus. Changing positive lengths preserves the 24 edge identifications and all 16 vertex links. Each link consists of three corners with total angle 24 in units of 15°. Hence the closed surface has a Euclidean metric at its edges and vertices as well as inside the faces. Its complete simply connected flat universal cover is the Euclidean plane. Orientation-preserving Euclidean deck motions act freely, hence by translations. The deck group of the torus gives two independent translations. This proof allows both orientations of either tile. A single such tiling suffices to falsify forced aperiodicity of each pair. The equalities are sufficient; other incidences may also permit periods.

## Independent replay

The Sage check reads native lengths and poses. It reconstructs the six first placements, both caps, the period, edge partners, and abstract vertex links without importing the seed-37 growth search. No random choices or search timeout are involved.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage -c 'import sys; exec(preparse(sys.stdin.read()))' <<'PY'
from pathlib import Path
src = Path("research/reviews/changed-angle-q6-transverse-tips-check.sage").read_text()
src = src.split('cert=load("transverse-tips")')[0].replace(
    'load("adjacent-interiors")["patch"]',
    'load("double-charge-growth")[37]["children"][0]["patch"]')
exec(preparse(src))
z = P[5][3]
assert z == P[6][2] and star(P,z) == (((17,8),),(5,11))
choices = {s:A for w in words(8) for s,A in cases(z,w,17).items()}
assert len(choices)==6
for s,A in choices.items():
    patch=P+A
    assert all(separation(v,w) for v,w in combinations(patch,2))
    empty=[(x,g) for t in patch for x in t for a,g in star(patch,x)[0] if not words(g)]
    if s==((0,4,19,-1),):
        assert not empty
    else:
        tip=P[5][4] if len(s)==2 else A[0][3]
        assert (tip,1) in empty
F=pose((0,4,19,-1),z)
A=pose((0,1,7,-1),F[0])
B=pose((1,0,12,1),F[3])
for spec in [(1,5,16,-1),(1,4,0,1)]:
    C=pose(spec,F[1])
    Z=P+(F,A,B,C)
    assert all(separation(v,w) for v,w in combinations(Z,2))
    for j,(i,k) in enumerate([(8,0),(10,4),(9,6),(6,1),(5,3)]):
        a,b=edges(F)[j]
        assert edges(Z[i])[k] in [(a,b),(b,a)]
        assert not star(Z,a)[0]
ids=(0,1,2,3,4,5,6,8)
U=point([['9/4','-57/4','-1/4','5/4'],['-15/4','49/4','-1/4','-5/4']])
V=point([['3/4','-121/12','-1/4','11/12'],['9/8','49/8','-1/8','-5/8']])
D=det(U,V)
def xy(w):
    return det(w,V)/D,det(U,w)/D
assert abs(D)==sum(area2(Z[i]) for i in ids)/2
for i,j in [(7,3),(9,1),(10,0)]:
    shift=Z[i][0]-Z[j][0]
    assert all(k in ZZ for k in xy(shift)) and Z[i]==tuple(v+shift for v in Z[j])
def box(t):
    return [(min(s),max(s)) for s in zip(*(xy(w) for w in t))]
checks=0
for k,i in enumerate(ids):
    for j in ids[k:]:
        (a,b),(c,d1)=box(Z[i])
        (e,f),(g,h)=box(Z[j])
        for m in range(floor(a-f)+1,ceil(b-e)):
            for n in range(floor(c-h)+1,ceil(d1-g)):
                if (i,m,n)!=(j,0,0):
                    assert separation(Z[i],tuple(w+m*U+n*V for w in Z[j]))
                    checks+=1
assert checks==34
pairs=[]
for i in ids:
    for j,(a,b) in enumerate(edges(Z[i])):
        mates=[]
        for k in ids:
            for l,(v,w) in enumerate(edges(Z[k])):
                if (i,j)==(k,l): continue
                if turn(Z[i])==turn(Z[k]): v,w=w,v
                if b-a==w-v and all(t in ZZ for t in xy(a-v)):
                    mates.append((k,l))
        assert len(mates)==1
        if (i,j)<mates[0]: pairs.append(((i,j),mates[0]))
assert len(pairs)==24
types={i:int(len(Z[i])==7) for i in ids}
def label(i,j):
    return ("Q" if types[i] else "P")+str(j)
cross={tuple(sorted((label(i,j),label(k,l)))) for (i,j),(k,l) in pairs
       if label(i,j)!=label(k,l)}
assert cross=={("P1","Q4"),("P2","Q6"),("P3","Q1"),("P4","Q3")}
# Identify vertices abstractly, using only the mates and the hands.
from collections import defaultdict
links=defaultdict(set)
for (i,j),(k,l) in pairs:
    m=(j+1)%len(Z[i])
    n=(l+1)%len(Z[k])
    a,b=(l,n) if turn(Z[i])!=turn(Z[k]) else (n,l)
    for x,y in [((i,j),(k,a)),((i,m),(k,b))]:
        links[x].add(y)
        links[y].add(x)
orbits={frozenset({x}|adj) for x,adj in links.items()}
assert len(orbits)==16 and sum(map(len,orbits))==48
assert all(len(o)==3 and all(links[x]==o-{x} for x in o)
           and sum(W[types[i]][j] for i,j in o)==24 for o in orbits)
rows=load("double-charge")["packings"]
def member(row):
    p,q=row["lengths"]
    return all(p[a]==q[b] for a,b in [(1,4),(2,6),(3,1),(4,3)])
assert [i for i,row in enumerate(rows) if member(row)]==[37]
eq=[]
for k in range(2):
    for ax in range(2):
        eq.append([u[h][ax] if i==k else 0 for i,hs in enumerate(H) for h in hs])
for a,b in [(1,4),(2,6),(3,1),(4,3)]:
    v=[0]*12
    v[a],v[5+b]=1,-1
    eq.append(v)
assert matrix(AA,eq).rank()==8
print("Six placements, two collars, 34 image tests, 24 edge mates, 16 vertex links, rank eight.")
PY
```

## Handoff

**Pending allocation.** Seed 34, child 1, retains three of the four new edge equalities and breaks \(p_3=q_1\). It escapes both established torus families and the slot-030 P0/Q5 alignment. It already exhibits a strict side-interior contact: tile 5 P2 lies inside tile 2 P side 3, with sectors (4,12) and a width-8 opening on ray 17. Try the two P4 hands and four P2 pairs there. Check both ends of the subdivided side and the internal ray of each pair. A whole tile retaining a strict subdivision would test a genuinely different contact from the two full-edge tori. If all six fail, identify the shortest forced contact; a metric-wide claim needs all length orders including ties. [Growth certificate](../certificates/changed-angle-q6-double-charge-growth.json)

The variable-side Q5 repair remains held until a positive metric repairs the ray-13 far tip. For the two-host layout, every width-9 fill at site 3 has a pair of opposed width-11 tips. A changed flank that avoids that pair is the cheapest reason to revisit it. [Q5 review](slot-023-mixed-angle-two-parameter-domain-hostile-2026-12-02.md) · [Two-host obstruction](../searches/two-host-changed-angle.md)

**Sole slot-032 allocation.** Primary Sol was assigned fifteen minutes to enclose a pentagon at seed 37 and attack competing periods. A complete interior triggered the period test; six compulsory failures would have stopped growth at the smallest conflict. The independent periodic witness meets the retirement test for this entire four-equality family. This used the slot otherwise available for a variable-side Q5 repair or a two-host redesign. [Original direction](convex-pair-overnight-allocations-2026-12-01.md#review-032)
