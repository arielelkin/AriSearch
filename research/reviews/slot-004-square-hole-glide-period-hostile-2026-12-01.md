# Slot 004 independent review of the square-hole glide

**Verdict.** At the square-hole metric the original pair of convex pentagons admits a doubly periodic tiling. Four copies of each species cover a cell of area 900. Five translated cells already contain both dimers of the requested glide seed strictly in their interior, including both seam endpoints. This retires the shape pair for every choice of seed. The general convex-pair problem remains unresolved.

## Construction and hostile checks

Take the [native pentagons](../searches/voronoi-resonant-dimer-2026-12-01.py) with \(r=\sqrt3\), \(a=(15-5r)/2\), \(b=a/r\). Write \(D\) for their root dimer in the coordinates of the replay below, and \(J(x,y)=(-y,x)\). Define

\[
 U=\tfrac{15}{2}(r-1,-r-1),\qquad V=2JU,\qquad h=(-U_x,U_y).
\]

Let \(B\) be the reflected notch move \((7,1,1)\). Its linear part is \((x,y)\mapsto(-rx-y,-x+ry)/2\) and its translation is \((-15-15r/2,15/2-15r)\). Let \(R(x)=h-x\). The four representatives are \(D,B(D),R(D),R(B(D))\), translated by \(\mathbb ZU+\mathbb ZV\). Following the original and reflected dimers along their common bank gives a strip of axial period \(B^2(x)-x=U\). A half-turned second strip fills the opposing bank. The construction uses the original pentagons throughout, including their legal partial contacts.

I first tested the competing period directly. The constituent pentagons have areas \((225+15r)/2\) and \((225-15r)/2\). Lattice-coordinate bounds leave 24 unordered-face/shift tests when each pair of representatives is considered once and all permitted shifts of a representative against itself are included. Exact separating-axis tests passed on all 24. The sum of areas equals \(\det(U,V)=900\). Disjoint interiors of the periodic copies and closedness of their union on the compact torus give coverage.

The independent replay below reconstructs the native vertices in a quadratic field from the side vectors and checks strict convexity. It tests the opposite orientation of every candidate side along every seam, including both endpoints of the possible translate ranges. All 40 native sides cancel in 48 directed intervals. Eight sides split. Away from the finite vertex and crossing set, opposite intervals cancel every change of covering multiplicity. Any two complementary faces on the torus can be connected by a transverse path avoiding that finite set. Thus the multiplicity is constant on these faces and the area identity sets it equal to one. Closedness fills the seams and vertices.

For the exact interior test, expand the lattice-coordinate bounding box of each of the four seed pentagons by \(1/10\) in both coordinates. The only cells whose closed tile boxes meet these expanded boxes have shifts \((-1,0),(0,-1),(0,0),(1,-1),(1,0)\). Since \(U\perp V\) and \(|V|=2|U|\), these five cells contain a Euclidean neighborhood of radius \(|U|/10=3\sqrt2/2\) around the entire two-dimer seed. This also supplies a finite 40-tile patch with an exact interior independent of the order of growth.

From the repository root, replay with the native environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import product
from sage.all import AA, QuadraticField, ceil, floor
K=QuadraticField(3,"r",embedding=AA(3).sqrt())
r=K.gen()
a=(15-5*r)/2
b=a/r
def add(p,q): return (p[0]+q[0],p[1]+q[1])
def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def det(p,q): return p[0]*q[1]-p[1]*q[0]
def dot(p,q): return p[0]*q[0]+p[1]*q[1]
def polygon(steps):
    p=[(K(0),K(0))]
    for s in steps: p.append(add(p[-1],s))
    assert p.pop()==p[0]
    return p
def edges(p): return zip(p,p[1:]+p[:1])
P=polygon([(-3-6*b,0),(3,-5*r),(3*b,-b*r),(3*b,b*r),(0,5*r)])
Q=polygon([(-a,a*r),(-15+2*a,0),(0,-5*r),(9,-r),(6-a,(6-a)*r)])
Q=[((-x-r*y)/2,(r*x-y)/2) for x,y in Q]
s=sub(P[2],Q[3])
Q=[add(v,s) for v in Q]
assert Q[4]==P[1]
for shape in (P,Q):
    for x,y in edges(shape):
        assert all(AA(det(sub(y,x),sub(z,x)))>0 for z in shape if z not in (x,y))
U=(15*(r-1)/2,-15*(r+1)/2)
V=(-2*U[1],2*U[0])
t=(-15-15*r/2,15*K(1)/2-15*r)
h=(-U[0],U[1])
def B(p):
    x,y=p
    return add(t,((-r*x-y)/2,(-x+r*y)/2))
def R(p): return sub(h,p)
assert all(sub(B(B(p)),p)==U for p in P+Q)
parts=[]
for fn,mirrored in [(lambda p:p,False),(B,True),(R,False),(lambda p:R(B(p)),True)]:
    for poly in (P,Q):
        face=[fn(x) for x in poly]
        parts.append(face[::-1] if mirrored else face)
D=det(U,V)
areas=[sum(det(x,y) for x,y in edges(p))/2 for p in parts]
assert D==sum(areas)==900
def bounds(p):
    X=[AA(det(v,V)/D) for v in p]
    Y=[AA(det(U,v)/D) for v in p]
    return [(min(X),max(X)),(min(Y),max(Y))]
boxes=[bounds(p) for p in parts]
segments=split=0
near=set()
for i,p in enumerate(parts):
    for x,y in edges(p):
        e=sub(y,x)
        spans=[]
        for j,q in enumerate(parts):
            ranges=[range(ceil(lo-hi2),floor(hi-lo2)+1)
                    for (lo,hi),(lo2,hi2) in zip(boxes[i],boxes[j])]
            for m,n in product(*ranges):
                if i<4: near.add((m,n))
                if (i,m,n)==(j,0,0): continue
                shift=(m*U[0]+n*V[0],m*U[1]+n*V[1])
                for s,t in edges(q):
                    d=sub(t,s)
                    start=sub(add(s,shift),x)
                    if det(e,d) or det(e,start) or AA(dot(e,d))>=0: continue
                    lo=max(AA(0),AA(dot(e,add(start,d))/dot(e,e)))
                    hi=min(AA(1),AA(dot(e,start)/dot(e,e)))
                    if lo<hi: spans.append((lo,hi))
        end=AA(0)
        for lo,hi in sorted(spans):
            assert lo==end
            end=hi
        assert end==1
        segments+=len(spans)
        split+=int(len(spans)>1)
assert all(abs(m)<=1 and abs(n)<=1 for m,n in near)
print("species areas",areas[:2],"covolume",D,"directed pieces",segments,"split sides",split)
print("closed boxes meeting the seed use shifts",sorted(near))
expanded=set()
for box in boxes[:4]:
    for other in boxes:
        opts=[range(ceil(lo-hi2-K(1)/10),floor(hi-lo2+K(1)/10)+1)
              for (lo,hi),(lo2,hi2) in zip(box,other)]
        expanded.update(product(*opts))
print("one tenth collar",sorted(expanded))
assert expanded<=set(product((-1,0,1),repeat=2))
assert expanded=={(-1,0),(0,-1),(0,0),(1,-1),(1,0)}
PY
```

## Audit of the previous worker's crown handoff

The [fourth crown pair's cell](../counterexamples/regular-pentagon-fourth-crown-mixed-period-2026-12-01.md) survives both the opposite-edge replay and the [independent lattice overlap test](../searches/regular-pentagon-three-length-deep-base-check.py). The first has 22 sides, 24 directed intervals, two split sides and absolute area ratio one. The second reconstructs the metric and tests the four-face cell. I also ran the [patch extraction](../searches/regular-pentagon-deep-patch-periods-2026-12-01.py) on the 101-face witness. Its first proposed lattice passed exact verification.

I checked the separate [161-face worker witness](../certificates/regular-pentagon-three-length-base-4.json) against the root-indexed cell in the [preceding review](slot-003-crown-and-dimer-hostile-2026-12-01.md). For each patch tile and representative, subtract their vertex centroids, require equality of the translated vertex sets, and check integrality of both determinant coordinates in the published lattice. Each pose has precisely one representative, with populations 43, 39, 37, 42 in root-indexed order. Every representative/shift triple is distinct. Thus the *whole patch* extends to the explicit period. The small-motif negative search missed that period. Its failure has no further bearing on this shape pair.

The four stored all-base first crowns replayed to exhaustion at 22, 23, 18 and 131 nodes in row order. The first three metrics still allow untested root incidences. The [two-host bridge](../searches/two-host-two-edge-bridge.md) has all 266 systems excluded in its stated 150° domain and 70 in its tested 165° prefix. The collinearity condition in that proof leaves special metrics outside the domain. The cheapest bridge discriminator is to impose the extra collinearity as an equation on one previously skipped incidence, then check strict metric feasibility and both flank endpoints. A feasible two-ended assembly would reopen it.

## Slot disposition

The [single allocation](convex-pair-overnight-allocations-2026-12-01.md#review-004) was the primary Sol's two-bank assembly at the reflected square-hole contact. Its pass required burial of both dimers followed by an independent test of the glide-square and a transverse repeat. Complete failure would have retired that contact. The construction above passes both tests and retires the whole metric. Checkpoint here. The cost of this allocation was deferring alternate first contacts in the first three crown metrics and the exceptional bridges.

**Pending allocation for the next reviewer.** In crown row 1, attach the hexagon's unit side 3 (zero-based indexing, 72°/144° endpoints) to a root pentagon. Attach a second pentagon across the adjacent root side at the 144° end. The shared corner sums to 108°+108°+144°=360°. Test whole fans at the two remaining ends of those contacts and look for a common extension burying this changed seed. An exact common interior would justify a period attack. An exhaustive fan death retires that incidence, while any cap or unconstrained straight contributor leaves it open.
