# Slot 007 hostile review of the row-3 replacement seed

**Verdict. Valid periodic counterexample for row 3.** Four regular pentagons and four row-3 hexagons cover a translation torus. Two of the hexagon representatives are reflected. The lift contains the prescribed three-tile replacement seed and a positive-width collar. This completes the exclusion of the four individual metrics in the [three-length crown table](../searches/regular-pentagon-three-length-second-coronas.md). The unrestricted problem remains unresolved.

## What the smaller trials establish

I read the row-2 search, both certificates, native verifier, cell description and prior review. I replayed both the search and verifier. The edge-1 cell passed 34 ordered translate checks, all 22 directed side covers and the 13-face collar. This justified trying the changed incidence at the last metric. The row-3 five-hexagon crown had died in 18 nodes. The new seed changes that crown. [Row-2 counterexample and commands](../counterexamples/regular-pentagon-row-2-half-turn-cell.md) · [First-crown exclusions](../searches/regular-pentagon-three-length-crown-fans.md)

At row 3 the seed has disjoint interiors. The q half-turn on edge 1 overlaps the second pentagon. Edge 2 overlaps both pentagons and edge 3 overlaps the root. Edges 0, 4 and 5 fit. Their unoriented vertex-difference sets have sizes 68, 66 and 66. Across the resulting 6,568 unordered basis proposals the exact area matches number 12, 9 and 6 respectively. Each of the 27 permits an interior collision, also found in my independent check using shifts with both coefficients in {-1,0,1}. Thus the tested four-face lattices miss. The check below supplies a larger positive witness for the same seed. [Primary finite certificate](../certificates/regular-pentagon-row-3-half-turn.json) · [Primary native verifier](regular-pentagon-row-3-half-turn-check.py)

## How the seed closes

Number vertices and faces from zero. At q2 the hexagon contributes 162° and the half-turned pentagon contributes 108°. Fill the remaining 90° with face 3 below. Its other end meets q1, where face 4 supplies the last 108°. The two joined vertices of the hexagon now lie in the interior. This changes the orientation of the second hexagon from the failed edge-1 trial. Reflected face 5 and pentagon 6 extend the patch. Face 7 contacts the half-turned seed pentagon. The executable poses below fix all eight representatives.

For discovery I followed compulsory native corner fans from the three-face seed. In one 17-face branch a fold using observed translations between identically oriented tiles furnished the witness. Six unoriented displacements were available. The fourth tested pair and the tenth tested seed-containing subset gave four representatives of each species. No completeness assumption on fan growth or period proposals enters the proof. Other placements in that exploratory patch are unnecessary.

For z = exp(πi/10), the periods are

    u = −2z² − z⁴ − 2z⁶
    v = (−34 + 8z² − 17z⁴ + 26z⁶)/5.

The native signed area sum equals |det(u,v)|, with det(u,v) = (112z⁷ − 69z⁵ + 26z³ − 138z)/5. For each ordered pair of faces, closed coordinate boxes bound every possible meeting translate. Each of the 76 nonidentity comparisons has a separating supporting line. This includes translates of a face against itself. The eight compact images on the torus have disjoint interiors and full area. Any omitted point would have an open neighborhood of positive area. The lifted polygons therefore cover the plane with independent periods u and v.

As an independent check on the cell boundary, the 44 directed native sides have 48 opposite intervals. Four hexagon sides split into two intervals each. Every cover starts at zero, ends at one and has no gap or duplication. The 13 faces meeting the closed Cartesian bounding rectangle of the seed enlarged by 1/10 consist of five P and eight Q. Plane coverage makes their union contain that rectangle. Hence the seed, including both endpoints of every seed seam, has a closed Euclidean collar of width 1/10.

## Standalone exact replay

SageMath 10.9, positive twentieth-root embedding, deterministic, assertions enabled. The checker uses only the native angle and length words, five anchored additions to the seed, and the two displayed periods. It uses no search code or saved patch.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import combinations, product
from functools import cache
from sage.all import AA, QQ, CyclotomicField
K = CyclotomicField(20)
z = K.gen()
def det(a,b):
    d = a.conjugate()*b
    return (d-d.conjugate())*(-z**5)/2
@cache
def sign(x):
    return AA(x).sign()
def edges(f): return tuple(zip(f,f[1:]+f[:1]))
def walk(ds):
    f = [K(0)]
    for d in ds: f.append(f[-1]+d)
    assert f.pop()==0
    return tuple(f)
def area(f): return sum(det(a,b) for a,b in edges(f))/2
A,L,T = 1+z**2+z**4, z+z**15, z**10
assert det(L,T)
B,C = -det(A,T)/det(L,T), -det(L,A)/det(L,T)
assert len({K(1),B,C})==3 and min(sign(B),sign(C))==1
P = walk([z**(4*j) for j in range(5)])
Q = walk([k*z**h for k,h in zip((1,B,1,1,C,B),(0,1,2,4,10,15))])
q = tuple(1+z**6*(w-Q[3]) for w in Q)
p = tuple(P[1]+P[2]-w for w in P)
assert q[3:5]==(P[1],P[0]) and p[3]==q[2]
faces = [P,q,p]
# Native tile, reflection, heading, target face and vertex, own vertex.
for f,mirror,h,i,j,k in [(Q,1,2,1,2,5),(P,0,16,1,1,0),(Q,1,12,4,4,1),
                          (P,0,2,3,1,0),(Q,0,16,2,0,4)]:
    s = tuple(w.conjugate() for w in reversed(f)) if mirror else f
    faces.append(tuple(faces[i][j]+z**h*(w-s[k]) for w in s))
for f in faces:
    assert all(sign(det(b-a,w-a))>0 for a,b in edges(f) for w in f if w not in (a,b))
u = -2*z**2-z**4-2*z**6
v = (-34+8*z**2-17*z**4+26*z**6)/5
D = det(u,v)
S = sum(map(area,faces))
assert sign(S)==1 and D in (S,-S)
def box(f):
    pts = [(AA(det(w,v)/D),AA(det(u,w)/D)) for w in f]
    return [(min(col),max(col)) for col in zip(*pts)]
def shifts(a,b):
    return product(*(range((lo-other_hi).ceil(),(hi-other_lo).floor()+1)
            for (lo,hi),(other_lo,other_hi) in zip(a,b)))
def shift(f,m,n): return tuple(w+m*u+n*v for w in f)
def separated(f,g):
    for p,q in ((f,g),(g,f)):
        for a,b in edges(p):
            mx = max(sign(det(b-a,w-a)) for w in q)
            if mx<=0: return True
    return False
boxes = list(map(box,faces))
cuts,tests = [],0
for i,f in enumerate(faces):
    neighbors = []
    for j,g in enumerate(faces):
        for m,n in shifts(boxes[i],boxes[j]):
            if i==j and m==n==0: continue
            t = shift(g,m,n)
            assert separated(f,t), (i,j,m,n)
            neighbors.append(t)
            tests += 1
    for k,(a,b) in enumerate(edges(f)):
        d,parts = b-a,[]
        for t in neighbors:
            for c,e in edges(t):
                if det(d,c-a) or det(d,e-a): continue
                lo,hi = max(AA(0),AA((e-a)/d)),min(AA(1),AA((c-a)/d))
                if lo<hi: parts.append((lo,hi))
        end = 0
        for lo,hi in sorted(parts):
            assert lo==end
            end=hi
        assert end==1
        if len(parts)>1: cuts.append((i,k,len(parts)))
# Closed intersection with a Cartesian rectangle enlarged by 1/10.
verts = [w for f in faces[:3] for w in f]
xs,ys = [(w+w.conjugate())/2 for w in verts],[det(K(1),w) for w in verts]
margin = QQ(1)/10
a,b = min(xs,key=AA)-margin,max(xs,key=AA)+margin
c,d = min(ys,key=AA)-margin,max(ys,key=AA)+margin
rect = (a+c*z**5,b+c*z**5,b+d*z**5,a+d*z**5)
def closed_meet(f,g):
    for a,b in edges(f)+edges(g):
        s,t = [[AA(det(b-a,w)) for w in p] for p in (f,g)]
        if max(s)<min(t) or max(t)<min(s): return False
    return True
rb=box(rect)
collar=[(i,m,n) for i,f in enumerate(faces) for m,n in shifts(rb,boxes[i])
        if closed_meet(rect,shift(f,m,n))]
assert all((i,0,0) in collar for i in range(3))
assert D==(112*z**7-69*z**5+26*z**3-138*z)/5
assert tests==76 and cuts==[(1,4,2),(3,0,2),(5,0,2),(7,4,2)]
assert len(collar)==13 and sum(len(faces[i])==5 for i,m,n in collar)==5
print('det',D,'area',S,'ordered comparisons',tests,'splits',cuts)
print('collar',len(collar),'pentagons',sum(len(faces[i])==5 for i,m,n in collar))
print(collar)
PY
```

## Decision record

The single slot-007 allocation gave primary Sol the three-tile row-3 replacement and its six paired half-turn tests. A verified periodic extension triggered retirement of row 3 across seed choices. A four-face miss alone would have stopped only that finite search. The eight-face witness meets the positive stopping test; stop and checkpoint. Rows 1, 2 and 4 already have their own cells. No further crown metric from the four-row table requires time. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-007) · [Row 1](../counterexamples/regular-pentagon-row-1-replacement-cell.md) · [Row 4](../counterexamples/regular-pentagon-fourth-crown-mixed-period-2026-12-01.md)

**Pending allocation for the next reviewer.** The opportunity cost was the exceptional 165° two-host bridge. Slot 007 added no bridge exclusions. The 266 exclusions at 150° and 70 tested systems at 165° cover different finite domains. In the 165° template loop, take one angularly compatible P4/Q bridge whose perpendicular endpoint-displacement row is independent of the seed equalities. Append that row and the longitudinal bridge equation. Seek strictly positive side lengths and strict overhangs, then assemble the two endpoint tiles simultaneously and check all seed and flank overlaps. A feasible patch would reopen this incidence for interior growth and a period test. An exact positive-cone obstruction would retire that incidence over its full metric cone. This experiment awaits the next allocation. [Bridge equations and scope](../searches/two-host-two-edge-bridge.md) · [Enumerator](../searches/two-host-two-edge-bridge.sage)
