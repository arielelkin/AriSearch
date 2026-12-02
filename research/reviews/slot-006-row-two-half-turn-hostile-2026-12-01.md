# Slot 006 hostile review of the row-2 half-turn construction

**Verdict. Valid periodic counterexample at the entire row-2 metric.** Two regular pentagons and two of the row-2 hexagons cover a translation torus. All three tiles of the specified replacement seed occur in its lift and have an explicit common collar. The general convex-pair problem remains unresolved.

## What changed

I inspected both row-1 pose certificates, the fan and folding code, the cell description and the independent verifier. The row-1 replay passed all 26 native translate comparisons, 22 exposed intervals and 12 saturated seed sites. Patch index 5 is outside the four translation orbits. This is a genuine periodic extension of the seed, which suffices to retire row 1. The cell description contains stray control bytes in its displayed formulae (six form feeds, two carriage returns, two backspaces). The literal coordinates and basis in the executable verifier resolve that transcription defect. [Row-1 native verifier](regular-pentagon-row-1-replacement-check.py) · [Row-1 patch](../certificates/regular-pentagon-row-1-replacement.json) · [Longer checkpoint](../certificates/regular-pentagon-row-1-replacement-frontier.json)

Row 2 had lost its prescribed five-Q crown in a complete 23-node tree. The experiment changed the incidence at the 144° vertex. Take the positive unit pentagon P starting along [0,1]. Place the positive hexagon Q with vertices Q3=P1 and Q4=P0, numbering from zero. Add the half-turn of P across side 1, meaning rotation about its midpoint. At P1 the three angles are 108°, 144°, 108°. Add the half-turn of Q across **its side 1**. This changes the first crown and yields four actual cell representatives. [Exact native metric, second row](../certificates/regular-pentagon-three-length-second-coronas.json) · [Prescribed-crown exclusion](../searches/regular-pentagon-three-length-crown-fans.md)

For z = exp(πi/10), a basis is

    u = (14z⁶ − 8z⁴ + 2z² − 11)/5
    v = (9z⁶ − 3z⁴ + 12z² − 11)/5.

The native signed area sum equals |det(u,v)| = −4z⁷ + 3z⁵ − 2z³ + 6z. Closed lattice-coordinate boxes leave 34 ordered representative/shift comparisons, including self-translates. A native separating axis permits boundary contact in every comparison. The four images are compact on the torus. Their interior-disjoint area sum exhausts its area, and an omitted point would lie in an open complement of positive area. Thus these are plane tiles with two independent periods.

The independent boundary attack matches every directed side exactly once along its length, after subdivision. The 22 sides give 24 intervals. Side 4 of each hexagon splits in two. Inflating both coordinates of the three seed boxes by 1/10 requires eight cell shifts, listed in the replay. All 32 lifted representatives in those eight cells together cover the three seed tiles and their closed Euclidean collar of width |det(u,v)|/(10 max(|u|,|v|)). This follows from the dual coordinate functionals and the exhaustive box bounds. The exact cell and collar meet the early stopping condition.

## Independent replay

The deterministic construction tested half-turns in increasing Q side order and stopped at side 1. Its lattice proposals were unordered pairs of vertex differences of the four-tile motif, up to vector signs, with the exact mixed area. This finite proposal rule supplies a positive witness. No other motif or lattice needs to be excluded. The standalone check below reconstructs the metric from edge-vector closure and checks the witness directly. SageMath 10.9, positive twentieth-root embedding, assertions enabled.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import product, combinations
from sage.all import AA, CyclotomicField, QQ
K = CyclotomicField(20)
z = K.gen()
def cross(a,b):
    t = a.conjugate()*b
    return (t-t.conjugate())*(-z**5)/2
def sides(f): return list(zip(f,f[1:]+f[:1]))
def walk(ds):
    out = [K(0)]
    for d in ds: out.append(out[-1]+d)
    assert out.pop()==0
    return tuple(out)
def half(f,i): return tuple(f[i]+f[(i+1)%len(f)]-w for w in f)

# Native coordinates from row 2 of the three-length crown table.
angles=(5,9,5,8,4,9)
classes=(0,1,0,0,2,1)
h=[0]
for k in angles[1:]: h.append(h[-1]+10-k)
a,b,c=[sum((z**r for r,t in zip(h,classes) if t==j),K(0)) for j in range(3)]
assert cross(b,c)
length=[K(1),-cross(a,c)/cross(b,c),-cross(b,a)/cross(b,c)]
assert len(set(length))==3 and all(w==w.conjugate() and AA(w)>0 for w in length)
P=walk([z**(4*i) for i in range(5)])
native=walk([length[t]*z**r for t,r in zip(classes,h)])
g=(P[0]-P[1])/(native[4]-native[3])
assert g*g.conjugate()==1
Q=tuple(P[1]+g*(w-native[3]) for w in native)
cell=(P,Q,half(P,1),half(Q,1))
assert (Q[3],Q[4])==(P[1],P[0])
assert all(AA(cross(y-x,w-x))>0 for f in cell for x,y in sides(f)
           for w in f if w not in (x,y))
u=(14*z**6-8*z**4+2*z**2-11)/5
v=(9*z**6-3*z**4+12*z**2-11)/5
D=cross(u,v)
area=sum(cross(x,y) for f in cell for x,y in sides(f))/2
assert D and area in (D,-D)
def coords(w): return AA(cross(w,v)/D),AA(cross(u,w)/D)
boxes=[[(min(axis),max(axis)) for axis in zip(*(coords(w) for w in f))] for f in cell]
def shifts(i,j,eps):
    return product(*(range((lo-hi2-eps).ceil(),(hi-lo2+eps).floor()+1)
             for (lo,hi),(lo2,hi2) in zip(boxes[i],boxes[j])))
split=[]
total=0
for i,f in enumerate(cell):
    for k,(x,y) in enumerate(sides(f)):
        d=y-x
        pieces=[]
        for j,q in enumerate(cell):
            for m,n in shifts(i,j,0):
                if (i,m,n)==(j,0,0): continue
                shift=m*u+n*v
                for a,b in sides(q):
                    if cross(d,a+shift-x) or cross(d,b-a): continue
                    s,t=AA((a+shift-x)/d),AA((b+shift-x)/d)
                    l,r=max(t,0),min(s,1)
                    if l<r: pieces.append((l,r))
        end=0
        for l,r in sorted(pieces):
            assert l==end
            end=r
        assert end==1
        total+=len(pieces)
        if len(pieces)>1: split.append((i,k,len(pieces)))
eps=QQ(1)/10
collar=sorted(set().union(*(set(shifts(i,j,eps)) for i in range(3) for j in range(4))))
tested=sum(1 for i,j in product(range(4),repeat=2) for m,n in shifts(i,j,0)
           if (i,m,n)!=(j,0,0))
for i,j in product(range(4),repeat=2):
    for m,n in shifts(i,j,0):
        if (i,m,n)==(j,0,0): continue
        moved=tuple(w+m*u+n*v for w in cell[j])
        for a,b in sides(cell[i])+sides(moved):
            s1=[AA(cross(b-a,w)) for w in cell[i]]
            s2=[AA(cross(b-a,w)) for w in moved]
            if max(s1)<=min(s2) or max(s2)<=min(s1): break
        else: raise AssertionError((i,j,m,n))
assert (tested,total,split)==(34,24,[(1,4,2),(3,4,2)])
assert collar==[(-1,0),(-1,1),(0,-1),(0,0),(0,1),(1,-1),(1,0),(1,1)]
assert area==-4*z**7+3*z**5-2*z**3+6*z
print('exact area',area,'native box tests',tested,'pieces',total,'split',split)
print('collar shifts',collar)
PY
```

## Comparison with the primary certificate

The primary search independently found the same four poses and the same basis in reversed order. I ran its native-coordinate verifier against both saved certificates. It confirmed 34 ordered translate checks, 20 unsplit sides and two split sides. Its tighter Cartesian collar uses 13 faces (six P, seven Q) and covers the seed bounding rectangle expanded by 1/10 in each Cartesian direction. The row-2 native areas coincide exactly, so the irrational area-ratio assumption in the row-1 folding code would fail here. The row-2 construction specifies its inventory by poses and verifies their exact areas directly. [Primary cell](../certificates/regular-pentagon-row-2-half-turn.json) · [13-face collar](../certificates/regular-pentagon-row-2-half-turn-collar.json) · [Native verifier](regular-pentagon-row-2-half-turn-check.py)

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/regular-pentagon-row-2-half-turn-check.py
```

## Decision record

The only allocated task was the row-2 half-turn construction. The alternative stopping condition would have recorded the six placements and the finite translation domain tested. The cell instead retires this metric for every seed, handedness and contact convention admitting these placements. Crown rows 1 and 4 and the square-hole dimer remain retired by their own exact cells. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-006) · [Fourth-row cell](../counterexamples/regular-pentagon-fourth-crown-mixed-period-2026-12-01.md) · [Square-hole cell](../counterexamples/resonant-dimer-reflected-plane-cell.md)

**Pending allocation for the next reviewer.** Row 3 is the remaining metric in the four-row table. Its prescribed first crown failed in 18 nodes. Its side classes and side-3 endpoint angles agree with row 2, while the other angle order and exact metric differ. Assemble the same three-tile seed at row 3, attach the Q side-1 half-turn, and recompute the vertex-difference bases using row-3 areas. A passing separation and area check would retire the last pair in the table. An overlap, compulsory empty gap, or empty finite basis domain has only its stated scope. No row-3 search was allocated here.

Exceptional 165° bridges waited this cycle. The 150° template has 266 exact exclusions and the 70 tested at 165° form a prefix. A discriminator there is a previously skipped collinearity imposed as an extra linear equality, with positive lengths, strict overhangs and mutually compatible realized endpoint poses. A feasible assembly would reopen it. An infeasibility certificate would eliminate that incidence. Slot 006 added no bridge exclusions. [Bridge domain](../searches/two-host-two-edge-bridge.md) · [Bridge review](slot-002-bridge-and-sliding-parent-hostile-2026-12-01.md)
