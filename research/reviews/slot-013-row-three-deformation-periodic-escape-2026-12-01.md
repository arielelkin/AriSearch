# Slot 013 hostile review of the row-3 fixed-heading deformation

**Verdict. Valid periodic escape throughout the five-face contact chamber defined below.** The five faces retain interior neighborhoods of both joined vertices while a nonregular pentagon breaks a necessary full-edge match of the marked eight-face cell. Rotating the pentagon in face 6 restores a periodic cell for every metric in this chamber. This retires the deformation with these incidences. The unrestricted convex-pair problem remains unresolved.

## What the actual patch requires

Use the zero-based face and side indices of the [eight-face row-3 witness](slot-007-row-three-periodic-cell-hostile-2026-12-01.md). The native headings in units of 18° are $(0,4,8,12,16)$ for P and $(0,1,2,4,10,15)$ for Q. Write $p_i,l_j$ for the corresponding native lengths. Let $(i,k)$ denote side $k$ in the counterclockwise displayed order of face (i), including the reversal used for a reflected Q.

The full contacts within faces 0–4 are the following. They are read from the exact patch at the original metric.

| Face/side | Opposite face/side | Length condition |
|---|---|---|
| (0,0) | (1,3) | $p_0=l_3$ |
| (0,1) | (2,1) | both $p_1$ |
| (1,0) | (4,0) | $l_0=p_0$ |
| (1,1) | (3,5) | $l_1=l_5$ |
| (1,2) | (2,2) | $l_2=p_2$ |
| (2,3) | (3,4) | $p_3=l_0$ |

Side (4,4) also lies along (3,0) from one endpoint, with a strict overhang $l_4>p_4$. These hypotheses preserve the far endpoint coincidences in the five-face patch. Retaining only the angle sums at the two interior vertices allows other chambers.

Normalize $p_0=1$. Since $p_0=p_3$, the component of pentagon closure perpendicular to side 4 forces $p_1=p_2=t$. Indeed, after dividing the edge sum by the side-4 unit direction, the imaginary components of sides 0 and 3 cancel, and those of the unit directions of sides 1 and 2 are opposite and nonzero. Thus the two length words are

$$P=(1,t,t,1,d),\qquad Q=(1,b,t,1,c,b).$$

The remaining closure equations determine $d,b,c$ uniquely as real affine functions of $t$, given explicitly in the verifier. Their denominator for the two Q equations is nonzero since $z+z^{15}$ has nonzero imaginary part and $z^{10}=-1$, where $z=\exp(\pi i/10)$. The chamber in this review is $t,b,d>0, c>d$. The ordered positive edge vectors turn once through the given strictly convex angles.

## The competing period

At the original torus seam between side (4,2) and side (6,3) in the neighboring cell, the old poses prescribe lengths $t$ and 1. This rules out the original *marked* gluing for every $t\ne 1$, even allowing both periods to vary. Replay at $t=101/100$ verifies a disk of radius $1/100$ about each of $q_1,q_2$ inside the five-face patch.

In the competing cell, use native pentagon sides (4,0,1,2,3) around face 6, starting with displayed side 0. Rotate its native frame by 72° from the old pose and anchor its native vertex 4 at face 3 vertex 1. All other orientations and displayed anchors persist. The disputed side now has length $t$ on both sides. The split sides on faces 1, 3, 5 and 7 each have length $c$, cut into $d$ and $c-d$. This allows the split points to move with the metric.

Let $F_{ij}$ denote the displayed vertices below. Take $u=F_{41}-F_{33}$ and $v=F_{03}-F_{55}$. The verifier pairs every directed subedge to a reversed subedge translated by $mu+nv$. Its exact matching list, including these integer shifts, agrees at $t=99/100,1,101/100$. Each subedge endpoint is affine in $t$, including a split endpoint since its side vector is $c$ times a fixed unit vector. Each paired endpoint identity therefore holds identically by interpolation at two parameters. Strict positivity of $d,c-d$ keeps the subdivision valid. The sum of the eight polygon areas equals $-\det(u,v)$ at all three parameters. Both sides are polynomials of degree at most two, so this identity also holds throughout the chamber.

Here is why these checks establish coverage for its entire continuous range. The area sum is positive, hence the two periods are independent. In the locally finite union of all lattice translates, coverage multiplicity is constant away from the segment boundaries in the following sense. Crossing a generic point of any segment exchanges equally many entering and leaving polygon interiors by the directed pairings, including any coincident segments. Any two points off the boundaries can be joined by a path transverse to the boundaries and avoiding their vertices and isolated crossings. The multiplicity at both points is therefore the same. Its mean over the torus equals the tile area divided by the covolume, which is one. An interior overlap would have positive area. Closedness of the locally finite union gives coverage also on the boundaries. This proves an unrestricted plane tiling with two periods for each metric specified above. The oriented area identity and affine matches give the family proof; merely trying three metrics would not.

As a separate check at $101/100$, I applied the row-3 witness's bounding-box enumeration with the changed faces and periods. All 60 potentially meeting ordered translate pairs separated, including self-translates. All 44 directed side covers matched; four split. Thirteen tiles met the seed rectangle enlarged by (1/10). The verifier below instead checks direct subedge reversals, signed area, and supporting-line distance at the two filled fans. Its seam proof is independent of the bounding-box filter.

## Exact replay

Run the following Python block on standard input to `mise exec -- conda run --no-capture-output -n arisearch python -B -` from the repository root. Arithmetic uses the twentieth cyclotomic field with its positive-angle embedding and exact real signs. The nine shifts per directed segment are sufficient because this test needs one certifying partner for each segment. It makes no claim to enumerate all periods.

```python
from itertools import product
from sage.all import AA, QQ, CyclotomicField
K = CyclotomicField(20)
z = K.gen()
def det(a,b):
    w = a.conjugate()*b
    return (w-w.conjugate())/(2*z**5)
def walk(steps):
    f = [K(0)]
    for s in steps: f.append(f[-1]+s)
    assert f.pop()==0
    return tuple(f)
def evaluate(t):
    d = -(1+t*z**4+t*z**8+z**12)/z**16
    A,L,T = 1+t*z**2+z**4, z+z**15, z**10
    b,c = -det(A,T)/det(L,T), -det(L,A)/det(L,T)
    assert min(map(AA,(t,b,d,c-d)))>0
    P = walk([s*z**(4*j) for j,s in enumerate((1,t,t,1,d))])
    Q = walk([s*z**h for s,h in zip((1,b,t,1,c,b),(0,1,2,4,10,15))])
    q = tuple(1+z**6*(w-Q[3]) for w in Q)
    faces = [P,q,tuple(P[1]+P[2]-w for w in P)]
    R = tuple(w.conjugate() for w in reversed(Q))
    for f,h,i,j,k in [(R,2,1,2,5),(P,16,1,1,0),(R,12,4,4,1),
                      ((P[4],)+P[:4],6,3,1,0),(Q,16,2,0,4)]:
        faces.append(tuple(faces[i][j]+z**h*(w-f[k]) for w in f))
    for k in (1,2):
        site=q[k]
        incident=[f for f in faces[:5] if site in f]
        assert len(incident)==3
        sectors=0
        for f in incident:
            for a,l in zip(f,f[1:]+f[:1]):
                if site in (a,l): continue
                cross=det(l-a,site-a)
                assert AA(cross)>0 and AA(10000*cross**2-(l-a)*(l-a).conjugate())>0
            idx=f.index(site)
            left=f[(idx+1)%len(f)]-site
            right=f[idx-1]-site
            hits={j for j in range(20) if AA(det(left,z**j+z**(j+1)))>0 and AA(det(z**j+z**(j+1),right))>0}
            bitset=sum(1<<j for j in hits)
            assert not (sectors & bitset)
            sectors |= bitset
        assert sectors==(1<<20)-1
    u,v = faces[4][1]-faces[3][3], faces[0][3]-faces[5][5]
    splits = {(1,4):c-d,(7,4):c-d,(3,0):d,(5,0):d}
    atoms = {}
    area = K(0)
    for i,f in enumerate(faces):
        for j,(p,r) in enumerate(zip(f,f[1:]+f[:1])):
            area += det(p,r)/2
            cut = splits.get((i,j))
            vertices = (p,r) if cut is None else (p,p+(r-p)*cut/c,r)
            for k,seg in enumerate(zip(vertices,vertices[1:])):
                atoms[i,j,k] = seg
    assert len(atoms)==48 and area==-det(u,v)
    ids = {e:i for i,e in atoms.items()}
    assert len(ids)==len(atoms)
    mates = {}
    for i,(p,r) in atoms.items():
        possibilities = []
        for m,n in product((-1,0,1), repeat=2):
            h = m*u+n*v
            if (r-h,p-h) in ids: possibilities.append((ids[r-h,p-h],m,n))
        partner, = possibilities
        mates[i] = partner
    return mates
standard = evaluate(QQ(1))
for t in (QQ(99)/100,QQ(101)/100):
    assert evaluate(t)==standard
print('48 identical directed subedge matches and signed area identity at three metrics')
```

## Decision and restart

Slot 012's [angular enumeration](../searches/two-host-two-edge-bridge-exceptional.py) replayed with 2,200 placements in each bridge order and zero exceptional facing groups. I inspected its metric generator and certificate. Its solver-free cyclotomic checker independently reproduced 2,200 duals, zero positive metrics and zero uncertified systems. The [independent projection proof](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) replayed on the larger 4,480-system domain, ruling out 896 coincident side prescriptions and the other 3,584 by signed projections. That retires the automatic bridge before packing. The two exact two-length metrics stay untileable, the four original three-length metrics have periodic cells, and the square-hole dimer has a periodic tiling across seed choices.

**Pending allocation for the next reviewer.** Change exactly the distant coincidence between (2,3) and (3,4) while keeping their common endpoint at $q_2$. Try $p_3<l_0$. The pentagon tip then ends inside a hexagon side and leaves $360°-180°-108°=72°$. Place Q's native 72° corner 4 in each handedness, retaining both previously interior fans. Check overlaps and the new far tip in the same patch. In the reverse order, the reflected Q tip at native vertex 1 leaves only $360°-180°-162°=18°$. This proposes a different incidence and awaits a new decision.

**Sole slot 013 allocation.** Primary Sol was assigned the row-3 local deformation and a competing-period attack, deferring a changed native dimer contact. A metric escaping the marked torus triggered assembly and testing another gluing. A verified periodic cell triggered retirement to its proved scope. The native face-6 change meets that stop throughout the specified chamber. Checkpoint this branch with no reassignment. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-013)
