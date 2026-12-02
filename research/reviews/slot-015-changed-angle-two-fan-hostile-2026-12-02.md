# Slot 015 hostile review of the changed-angle two-fan patch

**Verdict. Valid contact-wide obstruction.** Changing the hexagon angle at the former 18° gap allows both hands of a second filler to fit. At the allocated metric all four assemblies have the two original interior junctions and a positive disk about each of the two new tips. Each dies at the far end of the second filler's flank. Three length comparisons exhaust the possible ways to end that flank throughout the positive shortened contact family. Plane tilings of these shapes from other contacts remain open.

## Native geometry and endpoint proof

Use $z=\exp(\pi i/10)$, $\phi=z^2+z^{-2}$. Native headings for P and Q are respectively $(0,4,8,12,16)$ and $(0,4,5,7,13,15)$ in units of 18°. The CCW angles of Q in degrees are $(90,108,162,144,72,144)$. Use the five poses in the [locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-015). Their angles of rotation in heading units are $(0,3,10,2,13)$, with the fourth face reflected. Keep the five full seams and old strict overhang. Normalize both side-zero lengths to 1. The native length words are $(1,t,g,1-\delta,d)$ and $(1,b,g,1,c,b)$, where $g=t+\phi\delta$, $d=1+\phi(t+\delta-1)$ by pentagon closure. Here $0<\delta<1$ and all lengths are positive.

Write $[u,v]=\operatorname{Im}(\overline u v)$, $B=z^4+z^{15}$ and $C=z^{13}$. Hexagon closure is $1+z^7+g z^5+bB+cC=0$. Hence $c=c_0+c_1g$ with $c_0=-[B,1+z^7]/[B,C]$ and $c_1=-[B,z^5]/[B,C]$. The exact sign checks below give $c_0>0$ and $\phi c_1>1$. Consequently $c>\delta$. These comparisons require no assumption about how $b$ compares to $c$.

Let $S$ be the shortened pentagon tip and $H=S+\delta z^2$ the host tip, native Q1. Use $A$ for the vertex adjacent to $H$ along the host's native side 1, so $A=H+bz^{18}$ is native Q2. At $S$ the straight host edge and the 108° pentagon leave 72°. The only fill is Q4, in either hand. Its flank along ray 2 has length $c$ or 1. Both strictly exceed $\delta$, putting $H$ inside that flank. The remaining sector at $H$ between rays 18 and 2 has width 72° because Q1 now has angle 108°. Again Q4 is the unique corner, in either hand. Its side along $HA$ has length $M\in\{c,1\}$, ending at native Q5 or Q3 respectively. **Both are 144° corners.**

| End ordering along ray 18 | Incident angles at the first end | Remaining angle |
|---|---|---|
| $M<b$ | 144° filler and straight host | 36° |
| $M>b$ | 162° host and straight filler | 18° |
| $M=b$ | 162° host and 144° filler | 54° |

All three residuals are positive and smaller than the minimum corner of 72°. Other tiles cannot cover a neighborhood of that endpoint. Any additional incident tile would contribute a full corner or a straight sector, and finitely many tiles meet a bounded disk by the common area lower bound and diameter upper bound. This proof includes rotations, reflections, partial contacts and coincident far tips. Its hypotheses prescribe the shortened seed. They do not force that seed to occur.

## Independent falsification and exact replay

At $t=1,\delta=1/1000$, the native construction separates all 21 face pairs in each of the four seven-face assemblies. The test uses both polygons' edge normals. Incident sectors cover both original disks of radius $1/10$ and both new disks of radius $1/4000$ in each assembly. It finds $b>c$ and $b>1$, so all four samples realize the first line of the table. The uncovered sectors are 18 and 19 in each assembly. This refutes an immediate-collision explanation and verifies where growth actually stops. The comparison of all 21 unordered centered face pairs in each assembly finds no translation matches. The local gap already settles extension of this seed.

I read the slot 014 search account, verifier, hostile review, allocation record and discovery checkpoint. Replaying its [affine separator and endpoint verifier](row-three-released-tip-check.py) reproduced all 20 listed supporting lines, both original disks, both short-tip disks and the common 18° gap. The worker's answer covers strict shortening. The preceding review also handles lengthening and the equal-length periodic boundary for the old word. No defect in the predecessor's restricted claim was found. The four original three-length rows and square-hole dimer have periodic witnesses. Both shortlisted two-length metrics were excluded by compulsory stars, and the specified automatic 165° bridge by its exact metric duals. Repeating these same metric or contact tests would duplicate those decisions. [Predecessor review](slot-014-row-three-shortened-seam-hostile-2026-12-01.md)

Replay from the repository root with SageMath 10.9 using the command below. The independent computation uses the given five seed poses, the unique corner with two hands at each of two successive tips, one rational sample, and two constant real-algebraic sign tests for the entire chamber. It uses no solver, randomness or cutoff.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; s=Path("research/reviews/slot-015-changed-angle-two-fan-hostile-2026-12-02.md").read_text(); exec(s.split("\n```python\n",1)[1].split("\n```",1)[0])'
```

```python
from sage.all import AA, QQ, CyclotomicField
from functools import lru_cache
from itertools import combinations
K=CyclotomicField(20); z=K.gen(); rays=[z**j for j in range(20)]
@lru_cache(None)
def sign(x): return AA(x).sign()
def det(a,b):
    v=K(a).conjugate()*b
    return (v-v.conjugate())/(2*z**5)
def walk(lengths,hs):
    f=[K(0)]
    for s,h in zip(lengths,hs): f.append(f[-1]+s*rays[h])
    assert f.pop()==0
    return tuple(f)
def pose(f,k,site,h): return tuple(site+rays[h]*(v-f[k]) for v in f)
def edges(f): return tuple(zip(f,f[1:]+f[:1]))
def sep(f,g):
    return any(all(sign(det(b-a,w-a))<=0 for w in t) for s,t in ((f,g),(g,f)) for a,b in edges(s))
def occupied(f,w):
    active=[]
    for a,b in edges(f):
        side=sign(det(b-a,w-a))
        if side<0: return set()
        if not side: active.append(b-a)
    return {j for j in range(20) if all(sign(det(v,rays[j]+rays[(j+1)%20]))>0 for v in active)}
def gap(fs,w): return set(range(20))-set.union(*(occupied(f,w) for f in fs))
def disk(fs,w,rad):
    assert not gap(fs,w)
    for f in fs:
        if occupied(f,w):
            for a,b in edges(f):
                d=det(b-a,w-a)
                assert not d or sign(d*d-rad**2*(b-a)*(b-a).conjugate())>0
def build(t,delta):
    phi=z**2+z**(-2); g=t+phi*delta; d=1+phi*(t+delta-1)
    A=1+g*z**5+z**7; B=z**4+z**15; C=z**13
    b=-det(A,C)/det(B,C); c=-det(B,A)/det(B,C)
    P=walk((1,t,g,1-delta,d),(0,4,8,12,16)); Q=walk((1,b,g,1,c,b),(0,4,5,7,13,15))
    R=tuple(w.conjugate() for w in reversed(Q))
    q=pose(Q,3,P[1],3); p=pose(P,2,P[1],10); r=pose(R,5,q[2],2); v=pose(P,0,q[1],13)
    root=(P,q,p,r,v); S=p[4]; H=r[4]
    def fill(w,j): return (pose(Q,4,w,(j-13)%20),pose(R,1,w,(j-3)%20))
    return root,fill(S,2),fill(H,18),(P,Q,R),(b,c,g,d)
delta = QQ(1)/1000
root, first, second, shapes, lengths = build(QQ(1), delta)
P,q,p,r,v = root
S,H = p[4],r[4]
b,c,g,d = lengths
assert all(sign(x)>0 for x in lengths) and sign(c-d)>0
assert all(sep(x,y) for x,y in combinations(root,2))
for f,i,h,j in ((P,0,q,3),(P,1,p,1),(q,0,v,0),(q,1,r,5),(q,2,p,2)):
    assert edges(f)[i]==edges(h)[j][::-1]
assert r[0]==v[0] and (v[4]-r[0])/(r[1]-r[0])==d/c
for w in q[1:3]: disk(root,w,QQ(1)/10)
assert gap(root,S)==set(range(2,6))
assert H-S==delta*z**2 and r[3]-H==b*z**18
assert sign(b-c)>0 and sign(b-1)>0
for i,f in enumerate(first):
    assert gap(root+(f,),H)=={18,19,0,1}
    for j,k in enumerate(second):
        fs=root+(f,k)
        assert all(sep(x,y) for x,y in combinations(fs,2))
        for w in (S,H): disk(fs,w,delta/4)
        endpoint=k[5] if j==0 else k[2]
        assert endpoint-H==(c if j==0 else 1)*z**18
        assert gap(fs,endpoint)=={18,19}
        normalized=[frozenset(w-sum(x)/len(x) for w in x) for x in fs]
        assert len(set(normalized))==7
        print("first/second hand",i,j,"at second flank end: sectors 18,19")
B,C=z**4+z**15,z**13
den=det(B,C)
c0=-det(B,1+z**7)/den
c1=-det(B,z**5)/den
phi=z**2+z**(-2)
assert c==c0+c1*g and sign(c0)>0 and sign(phi*c1-1)>0
print("all four packings, disks and uniform first-flank inequality verified")
```

## Decision checkpoint

**Pending allocation for a future reviewer.** At the changed sample, try a different mandatory star at native Q2. Its 162° angle requires a 90° Q0 and a 108° corner. Put Q0 on the side-1 ray with its length-$b$ flank, and P2 on the side-2 ray with its length-$g$ flank. Their unused flanks both have length 1 at $t=1$. Reconstruct the triple, then fill its three opposite endpoints in the same patch. Their predicted gaps are 108°, 108°, and 144°. At the last, test both a single 144° corner and two successive 72° corners. Positive interior at the three far endpoints would justify checking reflected periods. A death retires that star only. This changes which pentagon corner adjoins Q2 and avoids prescribing a shortened flank. For the old shortened metrics, a different Q2 star is also the cheapest test of whether any incidence survives, but they have no positive witness beyond the stranded seam. Hold those metrics pending such a witness.

**Single 15-minute allocation for slot 015.** Primary Sol was assigned the changed Q word and both successive tips, deferring other incidences of the old metrics. Positive disks authorize the far-end and competing-period checks. The exact obstruction across all three far-end length orders meets the failure stop. Checkpoint this branch without reassignment.
