# Slot 031 hostile review of the seed-15 collar and its periodic competitor

**Verdict.** Valid local enclosure and valid periodic counterexample. At the exact metric of growth seed 15, child 0, four pentagons and four heptagons tile a flat torus edge to edge. Their translates give a doubly periodic plane tiling. The same abstract torus works for every positive closed realization of the native angle words satisfying five side equalities. This retires those metrics as aperiodic candidates. The unrestricted two-polygon problem remains unresolved.

## What the assembly does

The source is [growth certificate](../certificates/changed-angle-q6-double-charge-growth.json), row 15, child 0, with its original seven faces numbered 0–6. Angles below are in units of 15°. The native words are P = (6,7,4,11,8) and Q = (6,7,11,5,11,11,9). Lowercase side index j runs from native corner j to j+1 cyclically.

I replayed the [slot 030 independent verifier](changed-angle-q6-transverse-tips-check.sage). It confirmed all twelve simultaneous pairs against the three parents and the twelve sign witnesses. The [two-face obstruction](slot-030-q6-transverse-contact-hostile.md) also handles equality and reversal of the parent lengths. This eliminated the seed-4 incidence across metrics and gave a concrete way to challenge either hand in the next patch.

At seed 15 the Q4 of face 0 and Q6 of face 3 leave exactly width 4, with start ray 1. Both P2 hands pack. Reflected P2, rotation 18, leaves width 1 at its P3. Direct P2, rotation 12, is face 7. Its P3 coincides with face 0 Q3 because p2=q3, and its P1 with face 3 Q5 because p1=q5. The openings at those two ends are width 8 on ray 18 and width 6 on ray 0. The ordinary angle words are (8) or (4,4) at the first and (6) at the second. Enumerating all native corners and both hands gives six placements at the first, four at the second. All 24 simultaneous trials pack. Exactly two leave ordinary angle completions at every exposed vertex. Both use direct P4 of rotation 0 at the first end (face 8). At the second end, face 9 can be direct P0 or direct Q0 of rotation 0. The pentagon choice reproduces the forbidden aligned P0/Q5 contact at faces 9 and 3. That illustrates why the local angle screen alone cannot approve a collar.

Use the heptagon choice for face 9. Face 10 is direct Q3 of rotation 12 at face 7 P4, also the direct Q2 placement at face 7 P0. The five sides of face 7 are supported in full, in native order, by faces 9, 3, 0, 8 and 10. Every corner of 7 has a full disk and all eleven faces have disjoint interiors. No positive-length slide is needed. This is a whole enclosed pentagon, surviving the failed predecessor contact.

## Period witness and scope

Take the eight representatives **0, 1, 2, 4, 5, 6, 8, 10**. Write e(j) for the unit vector at 15j degrees. Two periods in the coordinates of the saved patch are

    U = [e(7) + 13 e(5) + 13 e(3) + e(1)] / 6
    V = 3 e(7) + 4 e(5) − 4 e(3) − 3 e(1).

Their determinant is 31/2 + 43√3/6, exactly the sum of the eight face areas. The replay below tests every translate capable of meeting a representative, including translates of each face against itself. The projection bounds are exact coordinates in the U,V basis. The separating-axis test allows common edges and vertices. Disjoint interiors and equality of area give full coverage on the torus, since a finite union of closed projected faces cannot miss a point without missing an open set. Lifting gives the claimed tiling. Faces 3, 7 and 9 of the heptagon completion are lattice translates of 2, 5 and 0, respectively. Finite enumeration suggested the witness. Its verification covers every translate.

**Five-equality family.** Keep these native angle words and impose

    p0=q0, p1=q5, p2=q3, p4=q2, q4=q6.

Take any strictly positive side lengths giving closed convex native polygons. Use the same signed edge pairings as in the verified sample torus. The replay checks that each directed side has one opposite mate modulo the lattice and that the five displayed comparisons are the only ones between different side labels. The remaining gluings pair identical labels. Gluing the new faces by the same endpoint identifications preserves the topological torus and its vertex links. At each of the 16 vertices exactly three sectors sum to 24 as in the sample. The resulting compact orientable surface therefore carries a Euclidean metric everywhere. Its complete simply connected flat universal cover is the Euclidean plane. Its deck transformations preserve orientation and act freely, so every nonidentity deck transformation is a translation. The deck group of the torus is ℤ². This gives a periodic tiling for each such metric, with periods allowed to vary. Translational periods in other tilings of these shapes are immaterial to this counterexample.

Five of the 45 [retained collar records](../certificates/changed-angle-q6-double-charge.json) satisfy the equalities, at five distinct exact metrics. Their zero-based indices are 8, 10, 13, 15, 16. The retained growth children covered are (8,1), (10,0), (13,0), (15,0), (16,0). This family exclusion concerns the shapes, even when a particular patch at one of their metrics cannot itself extend. No converse has been established.

## Independent replay

From the repository root, using SageMath 10.9. The source of native polygon, star and separation primitives is the earlier algebraic-real verifier. The torus checks use the explicit basis and representatives above and do not call the motion search.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage -c 'import sys; exec(preparse(sys.stdin.read()))' <<'PY'
from pathlib import Path
src = Path("research/reviews/changed-angle-q6-transverse-tips-check.sage").read_text()
src = src.split('cert=load("transverse-tips")')[0].replace(
    'load("adjacent-interiors")["patch"]',
    'load("double-charge-growth")[15]["children"][0]["patch"]')
exec(preparse(src))
p,q = [list(map(decode,s)) for s in saved["lengths"]]
assert [p[0],p[1],p[2],p[4],q[4]] == [q[0],q[5],q[3],q[2],q[6]]
z = P[0][4]
assert z == P[3][6] and star(P,z) == (((1,4),),(9,11))
F = pose((0,2,12,1),z)
A = pose((0,4,0,1),F[3])
B = pose((1,0,0,1),F[1])
C = pose((1,3,12,1),F[4])
assert C == pose((1,2,12,1),F[0])
R = P+(F,A,B,C)
assert all(separation(x,y) for x,y in combinations(R,2))
for j,k in enumerate([9,3,0,8,10]):
    a,b = F[j],F[(j+1)%5]
    assert any((a,b)==e or (b,a)==e for e in edges(R[k]))
    assert not star(R,a)[0]
ids = (0,1,2,4,5,6,8,10)
U = (u[7]+13*u[5]+13*u[3]+u[1])/6
V = 3*u[7]+4*u[5]-4*u[3]-3*u[1]
D = det(U,V)
assert D == 31/2+43*AA(3).sqrt()/6
assert D == sum(area2(R[i])/2 for i in ids)
def xy(w):
    return det(w,V)/D,det(U,w)/D
def box(f):
    return [(min(s),max(s)) for s in zip(*(xy(w) for w in f))]
for i,j in product(ids,repeat=2):
    (a,b),(c,d) = box(R[i])
    (e,f),(g,h) = box(R[j])
    for m in range(ceil(a-f),floor(b-e)+1):
        for n in range(ceil(c-h),floor(d-g)+1):
            if (i,m,n)!=(j,0,0):
                assert separation(R[i],tuple(w+m*U+n*V for w in R[j]))
def eqmod(w):
    return all(a==floor(a) for a in xy(w))
def sig(i,j):
    return ("P" if len(R[i])==5 else "Q")+str(j)
from collections import defaultdict
cross=set()
paired=set()
vertices=defaultdict(list)
for i in ids:
    for j,(a,b) in enumerate(edges(R[i])):
        x,y=xy(a)
        vertices[(x-floor(x),y-floor(y))].append(W[int(len(R[i])==7)][j])
        matches=[]
        for k in ids:
            for l,(c,d) in enumerate(edges(R[k])):
                if (i,j)==(k,l):continue
                if turn(R[i])==turn(R[k]): c,d=d,c
                if b-a==d-c and eqmod(a-c):matches.append((k,l))
        assert len(matches)==1
        k,l=matches[0]
        paired.add(tuple(sorted(((i,j),(k,l)))))
        names=sorted((sig(i,j),sig(k,l)))
        if names[0]!=names[1]:cross.add(tuple(names))
assert cross=={('P0','Q0'),('P1','Q5'),('P2','Q3'),('P4','Q2'),('Q4','Q6')}
assert len(paired)==24 and len(vertices)==16
assert all(len(w)==3 and sum(w)==24 for w in vertices.values())
print("Exact enclosed pentagon, degree-one eight-face torus, five length equations verified.")
PY
```

## Handoff

**Pending allocation.** Growth seed 37, child 0, avoids the slot-030 contact and its lengths violate all five displayed equalities. Faces 5 Q3 and 6 Q2 leave width 8 on ray 17. Try P4 in both hands and P2+P2 in all four hands there. Test both far ends, then check whether an enclosed tile survives. A forced conflict retires the indicated incidence to the extent its length comparisons are proved. The variable-side Q5 alternative still needs a positive realization changing the ray-13 far-tip comparison. The old two-host site-3 layout remains excluded for every positive metric. A different boundary tip must survive every width-9 fill to reopen it.

**Sole slot allocation.** Primary Sol was assigned seed-15 enclosure and the period attack for 15 minutes. A supported complete interior triggered the independent lattice test. Exhaustion of both hands would have stopped the branch at its smallest verified conflict. The torus meets the periodic-witness stop and retires the five-equality family. The cost was deferring the Q5 repair and two-host redesign. [Original direction](convex-pair-overnight-allocations-2026-12-01.md#review-031).
