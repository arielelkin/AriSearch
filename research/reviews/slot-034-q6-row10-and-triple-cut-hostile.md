# Row 10 is periodic and the ten deferred side-cut rows have no tiling

**Review verdict.** The row-10 collar and torus are valid. The slot-033 claim that row 10 escaped both earlier period families was incorrect. The seed-15 review already names row 10. Its five equalities all hold, including \(p_0=q_0\). I repeated the seed-34 verifier and the 45-row endpoint screen. They reproduce the local cap obstruction and the reported 29 exclusions. The additional side-length test below settles the ten rows deferred by that screen. Among the 45 saved records, 39 admit no plane tiling and six admit a doubly periodic tiling. This is a classification of saved records. Exact realizations outside the covered length conditions and the general two-polygon problem remain open. [Slot-033 side-cut review](slot-033-q6-saturated-side-cuts-hostile.md) · [Slot-031 period family](slot-031-q6-seed15-periodic-torus-hostile.md) · [Saved lengths](../certificates/changed-angle-q6-double-charge.json)

## The physical collar and its competing period

At row 10 the native pentagon widths in units of 15 degrees are \((6,7,4,11,8)\). The heptagon widths are \((6,7,11,5,11,11,9)\). Native side \(i\) joins corner \(i\) to its successor. At the unique side length \(p_3\), a whole-edge mate must exchange the width-11 and width-8 endpoints. Each end takes a width-5 Q3 cap. The resulting two pentagons and two caps pack. Sol recovered one compatible collar among the 16 simultaneous products of the five saturated vertex-star domains. Its central pentagon meets Q0, Q5, Q3, P3 and Q2 in side order. The three bases and three bands extracted from this collar failed the bounded area test. Developing the forced oriented edge mates supplied the eight-face period. [Primary search](../searches/changed-angle-q6-row10-collar.sage) · [Exact poses and lattice](../certificates/changed-angle-q6-row10-collar.json)

I reconstructed the native edge vectors of every saved representative from the side lengths and headings. This confirmed disjoint interiors, all five full sides and the five complete vertex disks of the six-face collar. For the eight-face lattice cell I verified its exact area and all 32 distinct unordered representative/image tests with positive-width bounding-box intersections in both lattice coordinates (self-image pairs tested for each eligible nonzero shift). Area equality and disjoint interiors give coverage since the projected tile union is closed on the compact torus and any omitted point would lie in an open set. The basis has nonzero determinant. The seed-15 family proof independently implies the same conclusion even if this particular collar had failed. Its five equalities apply to rows 8, 10, 13, 15 and 16. The seed-37 torus covers row 37. The known periods remove all six whole-edge survivors from the candidate list. [Seed-37 torus](slot-032-q6-seed37-four-equality-torus-hostile.md)

## A triple side cut needs a host of double length

Assume a positive closed realization of these same two native angle words. Start with the saturated-limit theorem of slot 033. Any unrestricted plane tiling yields a (possibly different) plane tiling in which each full star has both \(d=\#5+\#7+\#9-\#11=0\) and \(e=\#6-\#7=0\). Native inventories cancel, the integer charge \(4d+e\) is nonnegative, and boundary-sized total charge gives arbitrarily large defect-free disks. Compactness preserves saturation as verified there. At a native corner on a straight side, the other bank must have corner word \((4,8)\), its reversal, or \((4,4,4)\). In a two-corner bank the P2 and P4 spokes must meet at equal distance since their remote native tips have widths 6, 7 or 11, none permitted against a straight side. Two tips of width 11 cannot meet even at equality. Thus the two-corner bank needs at least one of \(p_1=p_3, p_1=p_4, p_2=p_4\). All three equalities fail in every one of the 45 records. In a three-corner bank consecutive P2s must pair their spoke terminals of widths 7 and 11. Unequal distances again produce a forbidden tip on a straight side, and two 7s or two 11s cannot belong to a saturated star. This requires \(p_1=p_2=L\). [Charge, compactness and spoke proof](slot-033-q6-saturated-side-cuts-hostile.md)

**Additional necessary condition.** Suppose the two-corner bank is excluded and \(p_1=p_2=L\). At a strict side cut \(z\), the three P2 corners have both incident edges of length \(L\). On each of the two outer rays, an outer P2 side runs along the host line for exactly \(L\). Let \(a,b>0\) be the distances from \(z\) to the two endpoints of the host side.

* Neither distance can exceed \(L\). The corresponding P2 side would end at a native width-7 or width-11 corner strictly inside the host, impossible at a saturated cut.
* If either distance is less than \(L\), that host endpoint lies strictly inside an outer P2 side. Every cut is a three-P2 cut under the hypothesis, so this host endpoint itself is P2. Its host side must therefore have length \(L\), giving \(a+b=L\). As \(a,b>0\), both distances are then less than \(L\). Both host endpoints would have to be P2. No native side has two such endpoints.

Consequently \(a=b=L\), and the host side has length \(2L\). The proof permits unrelated contact arrangements at all four remote tips and either hand of each P2. A host endpoint exactly at distance \(L\) is included in the argument. This is a necessary condition across the stated metric family. Existence at the equality remains open.

The ten rows 9, 12, 17–22, 29 and 30 satisfy \(p_1=p_2\). None has any native length \(2p_1\). The other 35 fail \(p_1=p_2\) as well as the three two-corner equalities. Thus every saturated tiling at any of the 45 rows would be edge to edge. Running the endpoint test on all 45 now leaves exactly rows 8, 10, 13, 15, 16 and 37. For each of the other 39, a plane tiling would have a saturated limit but neither species survives the necessary whole-edge star tests there. This excludes original tilings with reflections, partial sides or a single species as well. The same proof applies to other positive realizations satisfying the same tested equalities and inequalities, including the double-length comparison. The ten new exclusions use that comparison and the empty endpoint domain jointly.

## Replay

The first command rereads Sol's saved coordinates using Sage algebraic reals and separating axes. The second independently enumerates signed cyclic stars of width 24. Stripping the cyclic shift preserves hand. At each step a consecutive pair must occur in reverse order with the two correct far corners in some remaining star. Also, a used species must retain a star for each of its native corners. A plane tiling retains every one of its stars under both deletions by induction. Empty domains prove nonexistence of such a tiling. Nonempty domains were settled here by actual periods. Both commands ran to completion with assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch sage -c 'import sys; exec(preparse(sys.stdin.read()))' <<'PY'
from pathlib import Path
src=Path("research/reviews/two-host-changed-angle-check.sage").read_text()
exec(preparse(src.split("records=json.loads")[0]))
def read(n):
    return json.loads(Path("research/certificates/changed-angle-q6-"+n+".json").read_text())
R=read("row10-collar"); C=R["orientation_cell"]
L=[list(map(decode,z)) for z in read("double-charge")["packings"][10]["lengths"]]
H=((0,5,13,14,18),(0,5,6,13,14,15,18))
U,V=map(point,C["basis"]); D=det(U,V)
def xy(w): return det(w,V)/D,det(U,w)/D
def checkface(face):
    k,j,h,s=face["spec"]; t=tuple(map(point,face["vertices"]))
    assert all(b-a==v*u[(h+s*g)%24] and v>0 for (a,b),g,v in zip(edges(t),H[k],L[k]))
    assert len(t)==len(H[k]) and turn(t)==s
    assert all(det(b-a,w-a)>0 for a,b in edges(ccw(t)) for w in t if w not in (a,b))
    return t
T=list(map(checkface,C["faces"]))
def area(t):return abs(sum(det(x,y) for x,y in edges(t)))/2
assert len(T)==8 and sum(map(area,T))==abs(D)
def box(t): return [(min(s),max(s)) for s in zip(*(xy(w) for w in t))]
checks=0
for i,t in enumerate(T):
    (a,b),(c,d1)=box(t)
    for j in range(i,len(T)):
        w=T[j]; (e,f),(g,h)=box(w)
        for m in range(floor(a-f)+1,ceil(b-e)):
            for n in range(floor(c-h)+1,ceil(d1-g)):
                if (i,m,n)!=(j,0,0):
                    assert separation(t,tuple(x+m*U+n*V for x in w))
                    checks+=1
A=list(map(checkface,R["collars"][0]["faces"]))
assert all(separation(t,w) for t,w in combinations(A,2))
assert all(not star(A,x)[0] for x in A[0])
assert all(sum((a,b) in edges(w) or (b,a) in edges(w) for w in A[1:])==1 for a,b in edges(A[0]))
print("Enclosed pentagon, faces in collar",len(A),"torus faces",len(T),"exact image tests",checks)
PY
```

```sh
mise exec -- conda run --no-capture-output -n arisearch python - <<'PY'
from fractions import Fraction
from pathlib import Path
import json
rows=json.loads(Path("research/certificates/changed-angle-q6-double-charge.json").read_text())["packings"]
W=((6,7,4,11,8),(6,7,11,5,11,11,9))
def prune(L):
    C=[(k,i,s) for k,w in enumerate(W) for i in range(len(w)) for s in (-1,1)]
    def side(c,step):
        k,i,s=c
        return L[k][i if s*step==1 else i-1]
    def far(c,step):
        k,i,s=c
        return k,(i+step*s)%len(W[k]),s
    def rings(seq,total):
        if total==24:
            a=[W[k][i] for k,i,s in seq]
            if (side(seq[-1],1)==side(seq[0],-1) and a.count(6)==a.count(7)
                    and a.count(11)==sum(a.count(n) for n in (5,7,9))):
                yield min(seq[j:]+seq[:j] for j in range(len(seq)))
            return
        for c in C:
            k,i,s=c
            if total+W[k][i]<=24 and (not seq or side(seq[-1],1)==side(c,-1)):
                yield from rings(seq+(c,),total+W[k][i])
    def pairs(w):return list(zip(w,w[1:]+w[:1]))
    S=set(rings((),0))
    while S:
        A={pair for w in S for pair in pairs(w)}
        I={c[:2] for w in S for c in w}
        allowed={k for k in (0,1) if all((k,i) in I for i in range(len(W[k])))}
        R={w for w in S if all(c[0] in allowed and (far(b,-1),far(c,1)) in A for c,b in pairs(w))}
        if R==S:break
        S=R
    return S
live=[]; triple=[]; f15=[]; f37=[]
for n,row in enumerate(rows):
    p,q=L=[[tuple(map(Fraction,v)) for v in z] for z in row["lengths"]]
    assert p[1]!=p[3] and p[1]!=p[4] and p[2]!=p[4]
    if p[1]==p[2]:
        triple.append(n)
        assert tuple(2*x for x in p[1]) not in p+q
    if prune(L):live.append(n)
    if [p[0],p[1],p[2],p[4],q[4]]==[q[0],q[5],q[3],q[2],q[6]]:f15.append(n)
    if [p[1],p[2],p[3],p[4]]==[q[4],q[6],q[1],q[3]]:f37.append(n)
assert triple==[9,12,17,18,19,20,21,22,29,30]
assert live==sorted(f15+f37)==[8,10,13,15,16,37]
print("Triple-cut rows",triple,"endpoint survivors",live,"torus families",f15,f37)
PY
```

## Handoff

**Pending allocation for the next reviewer.** A genuinely new construction would set \(p_1=p_2=L\) and \(q_1=2L\), and place three consecutive P2s at the midpoint of Q side 1. Retain the hand order pairing 7 with 11 at each inner spoke and at each host endpoint. All four far joints then demand a width-6 cap. Solve the native closure and opposing-flank equations for positive lengths outside both torus loci before growing anything. If feasible, assemble the four caps simultaneously, then ask for a complete tile interior and hunt competing periods. An incompatible cap or impossible closure eliminates that incidence. This is a proposed experiment at new lengths.

The variable-side Q5 repair is held. Its two matched seams led to a compulsory ray-13 far-tip obstruction at the tested metric. A positive closed realization clearing that tip in at least one hand is its discriminating test. The two-host site-3 layout is also held. Its width-9 fill forces opposed width-11 tips. A changed native flank with a viable terminal fan in one hand would justify revisiting it. [Q5 metric](../searches/mixed-angle-quarter-side-two-seams.md) · [Two-host obstruction](../searches/two-host-changed-angle.md)

**Sole slot-034 allocation.** Primary Sol was assigned the row-10 P3 double-cap collar for 15 minutes. An enclosed pentagon triggered the period attack and exhausted compulsory caps would have triggered a scoped obstruction. The verified torus met the early stopping test. The cost was deferring a new side-cut construction, the Q5 repair and the two-host redesign. The original direction remains the slot record, including its incorrect premise about row 10 escaping earlier tori. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-034)
