# Slot 005 hostile review of the row-1 replacement contact

**Verdict — valid periodic escape.** The first-row regular pentagon and hexagon tile the plane with two copies of each per translation cell. Three of the four representatives are exactly the allocated seed. This retires the first-row metric across all incidences. The unrestricted problem remains unresolved.

## Construction and checks

Use the [first metric](../certificates/regular-pentagon-three-length-second-coronas.json), with hexagon angles (90°,162°,90°,72°,144°,162°) in cyclic order and side classes (0,1,2,0,0,1). Let the initial P have first edge [0,1], with positive orientation. Place Q so that Q3=P1 and Q4=P0. Add the half-turn of P about the midpoint of P4 P0. The corner at P0 now has angles 108°,108°,144°. The fourth representative is the half-turn of Q about the midpoint of Q5 Q0. Numerals denote zero-based native vertices. For z=exp(πi/10), the periods are

    u = (2 + 11z² + z⁴ + 7z⁶)/5
    v = 2 − 2z² + 2z⁴ − 3z⁶.

I assembled complete fans of actual polygons nearest the three initial tiles. A finite 24-tile patch with the seed interior yielded nine distinct unoriented same-pose displacements. Of the 36 vector pairs, the first ranked exact mixed-area proposal gave the four representatives above. I used the [period extractor](../searches/regular-pentagon-deep-patch-periods-2026-12-01.py) with its species areas set to row 1 and its [exact separating-axis check](../searches/regular-pentagon-three-length-crown-periods.py). One admissible cell suffices, independently of the search ordering. The previous all-five-hexagon corona exclusion still holds at this metric.

The separate replay below reconstructs the native shapes, their orientations and their side lengths from the angle word and closure. It checks every potential opposite-side contact on the torus. All 22 oriented edges cancel in 24 intervals, including two split sides. The periodic covering multiplicity is constant away from the segment arrangement: along a transverse path avoiding all vertices and crossings, the oriented boundary contributions cancel at each crossing. Its integral is the cell area, so that constant is one. Closedness fills the edges and vertices; any overlapping interiors would contain a point off the edges. This gives existence, coverage and disjoint interiors with the authorized partial contacts.

For a finite check on burial, take the three seed boxes in lattice coordinates, expand both coordinates by 1/10 and include every shifted cell with a face box meeting one of them. Exactly six shifts suffice: (−1,0), (0,−1), (0,0), (0,1), (1,0), (1,1). These 24 native tiles include every tile needed to cover the expanded seed boxes. The maximum norm of the two dual coordinate functionals is max(|u|,|v|)/|det(u,v)|. Thus the whole three-tile seed, including both ends of each seam, has a closed Euclidean collar of width |det(u,v)|/(10 max(|u|,|v|)) in this finite union. This witness also covers the straight-compatible gap at the 72° endpoint; excluding slides there would have invalidated a negative search.

## Standalone exact replay

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import product
from sage.all import AA, CyclotomicField, QQ, ceil, floor
K=CyclotomicField(20)
z=K.gen()
def cross(a,b):
    v=a.conjugate()*b
    return (v-v.conjugate())*(-z**5)/2
def walk(ds):
    out=[K.zero()]
    for d in ds: out.append(out[-1]+d)
    assert out.pop()==0
    return tuple(out)
def edges(poly): return zip(poly,poly[1:]+poly[:1])
P=walk([z**(4*i) for i in range(5)])
angles=[5,9,5,4,8,9]
classes=[0,1,2,0,0,1]
h=[0]
for w in angles[1:]: h.append(h[-1]+10-w)
A,B,C=[sum((z**k for k,t in zip(h,classes) if t==j),K(0)) for j in range(3)]
length=[K(1),-cross(A,C)/cross(B,C),-cross(B,A)/cross(B,C)]
assert len(set(length))==3 and all(AA(x)>0 for x in length)
Q0=walk([z**k*length[t] for k,t in zip(h,classes)])
g=(P[0]-P[1])/(Q0[4]-Q0[3])
assert g*g.conjugate()==1
Q=tuple(P[1]+g*(w-Q0[3]) for w in Q0)
assert (Q[3],Q[4])==(P[1],P[0])
cell=(P,Q,tuple(P[0]+P[4]-w for w in P),tuple(Q[0]+Q[5]-w for w in Q))
u=(2+11*z**2+z**4+7*z**6)/5
v=2-2*z**2+2*z**4-3*z**6
D=cross(u,v)
for face in cell:
    for x,y in edges(face):
        assert all(AA(cross(y-x,w-x))>0 for w in face if w not in (x,y))
area=sum(cross(x,y) for f in cell for x,y in edges(f))/2
assert area in (D,-D) and AA(area)>0
def coord(t): return (AA(cross(t,v)/D),AA(cross(u,t)/D))
def bounds(f):
    return [(min(axis),max(axis)) for axis in zip(*(coord(w) for w in f))]
boxes=list(map(bounds,cell))
def shifts(i,j,eps):
    return product(*(range(ceil(lo-hi2-eps),floor(hi-lo2+eps)+1)
                     for (lo,hi),(lo2,hi2) in zip(boxes[i],boxes[j])))
pieces=split=0
for i,f in enumerate(cell):
    for x,y in edges(f):
        d=y-x
        matches=[]
        for j,q in enumerate(cell):
            for m,n in shifts(i,j,0):
                if (i,m,n)==(j,0,0): continue
                shift=m*u+n*v
                for a,b in edges(q):
                    if cross(d,a+shift-x) or cross(d,b-a): continue
                    s,t=AA((a+shift-x)/d),AA((b+shift-x)/d)
                    l,r=max(t,0),min(s,1)
                    if l<r: matches.append((l,r))
        end=0
        for l,r in sorted(matches):
            assert l==end
            end=r
        assert end==1
        pieces+=len(matches)
        split+=len(matches)>1
collar=set().union(*(set(shifts(i,j,QQ(1)/10)) for i in range(3) for j in range(4)))
print("directed intervals",pieces,"split sides",split,"collar",sorted(collar))
print("absolute covolume",abs(AA(D)),"D",D)
PY
```

## Comparison with the primary worker’s witnesses

The [11-tile burial](../certificates/regular-pentagon-row-1-replacement.json) and [18-tile extension](../certificates/regular-pentagon-row-1-replacement-frontier.json) each contain exactly the four cell representatives as their first four tiles. In each witness only tile 5 (zero-based) lies outside their four translation orbits. This explains why requiring all poses to fold prevented the primary search from accepting this lattice. The cell proves a periodic extension of the seed; the particular 11- and 18-tile patches need not extend in that same way. To reproduce the comparison, append the following to the standalone Python input above.

```python
import json
from pathlib import Path
for name in ['regular-pentagon-row-1-replacement','regular-pentagon-row-1-replacement-frontier']:
    cert=json.loads(Path('research/certificates',name+'.json').read_text())
    patch=[P]
    for species,mirror,k,parent,corner,own,slide in cert['poses']:
        face=(P,Q0)[species]
        if mirror: face=tuple(x.conjugate() for x in reversed(face))
        pt=face[own]
        if slide is not None: pt+=K([QQ(q) for q in slide])*(face[(own+1)%len(face)]-pt)
        patch.append(tuple((w-pt)*z**k+patch[parent][corner] for w in face))
    for i in range(4): assert set(patch[i])==set(cell[i])
    unmatched=[]
    for i,f in enumerate(patch):
        def match(q):
            delta=sum(f)/len(f)-sum(q)/len(q)
            return set(f)=={w+delta for w in q} and all(t in QQ and QQ(t).denominator()==1 for t in (cross(delta,v)/D,cross(u,delta)/D))
        if not any(match(q) for q in cell): unmatched.append(i)
    print(name,len(patch),'outside cell orbits',unmatched)
```

## Slot disposition

The [unchanged direction](convex-pair-overnight-allocations-2026-12-01.md#review-005) selected the row-1 replacement contact for burial and a competing-period attack. Both passed. A complete obstruction would have retired this incidence alone. The verified periodic cell meets the early stop for the whole metric. No additional allocation was made.

- The preceding square-hole result survived replay of the [two-bank audit](resonant-dimer-reflected-two-bank-check.py) and [standalone cell](resonant-dimer-reflected-plane-cell-check.py). The two buried seeds had 20 and 19 checked tips respectively. The 10-dimer witness had zero axial conflicts in 74 tests. The 11-dimer witness had 18 in 102. The surviving cell has four P and four Q, 48 native translate checks and covolume 900. Retire that metric and crown row 4, whose independent [four-face cell](../counterexamples/regular-pentagon-fourth-crown-mixed-period-2026-12-01.md) already settled it.
- Crown rows 2 and 3 still have empty prescribed first-ring trees and untested replacement contacts. The new row-1 half-turn cell suggests a small constructive discriminator before any open-ended growth.
- The [two-host bridge](../searches/two-host-two-edge-bridge.md) still has 266 certified failures in the 150° template and 70 in its tested 165° prefix. A previously skipped incidence can be tested by adjoining the extra collinearity equation to the seed equations and imposing the bridge-length and strict overhang constraints. An exact feasible metric with compatible poses at both flank endpoints would reopen the branch. A dual obstruction closes only that incidence. This alternative was deferred in slot 005.

**Pending allocation for the next reviewer.** In crown row 2 the side-3 endpoint order is reversed (144°,72°). Put its 144° vertex at the root P0 and the adjacent P across the other root edge there. Attach a second Q by a half-turn across each of the first Q’s sides in turn, discard overlapping poses, and try to pair the outer boundary intervals by translations of the four-tile motif, allowing splits. A verified quotient retires the exact metric; exhaustion rules out only this four-tile construction. This experiment has not been run as part of slot 005.
