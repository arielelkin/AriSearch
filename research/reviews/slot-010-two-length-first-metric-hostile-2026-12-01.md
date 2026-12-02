# Slot 010 hostile review of the first two-length hexagon

**Verdict.** Valid whole-metric exclusion. A unit regular pentagon and the exact hexagon below admit no plane tiling, even allowing reflections and split sides. The unrestricted convex-pair problem remains open.

Let \(z=\exp(\pi i/10)\), \(L=1+z^4-z^6>1\). Starting at zero, add the side vectors with headings \((0,1,7,9,10,15)\) in units of 18° and lengths \((1,L,1,1,1,L)\) to obtain the counterclockwise hexagon \(Q\). Its native angles in the same units are \((5,9,4,8,9,5)\). Use zero-based indices. Any tiling containing a hexagon can be moved by a plane isometry so that this tile is native.

At \(Q_3\) the residual sector has size 12. A straight side would leave 2, below the smallest corner 4. The multisets summing to 12 from the native corners are \((6,6),(4,8),(4,4,4)\). The first gives the unique two-pentagon patch because the two native sides meeting at \(Q_3\) are both unit. The [slot 009 replay](regular-pentagon-two-length-double-contact-check.py) again closed the four compulsory subtrees in 29, 8, 8 and 5 nodes while leaving the straight-contact offset at \(Q_2\) free.

**One seam rules out both remaining partitions.** Follow \(Q_3Q_4\) across the open sector from the last incident tile back to the root. This last tile must be a hexagon with its corner 2 or 3 at \(Q_3\). Alignment of the seam fixes its pose for each handedness. Look at \(Q_4\), where the root occupies 162°.

| Last hexagon corner | Handedness | Rotation in 18° units | What meets the root at \(Q_4\) | Gap |
|---|---|---:|---|---:|
| 2 | direct | 18 | interior of the length-\(L\) side | 18° |
| 2 | reflected | 16 | corner 3, 144° | 54° |
| 3 | direct | 12 | corner 2, 72° | 126° |
| 3 | reflected | 18 | corner 4, 162° | 36° |

Every gap is below 180°. Each is below the smallest corner or is 126°, absent from the angle list and less than twice the minimum 72°. The endpoint already contradicts a tiling with these two incident hexagons alone. Other tiles on either side of the seam, including tiles in arbitrary orientations, cannot fill this gap. Placing the entire star independently gave four patches in each mixed order and eight in the triple-72° case. Each packed without overlap at the center and died at the first compulsory-gap check. There were no open or capped leaves. The proof uses all possible tiles *at a single vertex of any hexagon*, which is what makes this a whole-metric exclusion. Pentagons alone cannot surround a pentagon vertex since \(360=108a+180b\) has no solution in integers \(a\ge1,b\ge0\).

**Hostile checks.** I tried both orders, both handednesses and the long-side overhang. An independent native-coordinate half-plane replay below checks the actual sector of each neighbor, enumerates its rotation, and measures the residual sector at the far endpoint. The 20 rotations are exhaustive here because a native incident ray must coincide with the fixed seam. The replay also closes the double-pentagon case by a separate 43-node compulsory-fan traversal. No geometry defect or repair was found. The result is specific to these exact shapes.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
import runpy
g=runpy.run_path("research/reviews/regular-pentagon-two-length-crown-full-fans.py")
z=g["z"]
w,c,L=g["cases"][0]
P=g["polygon"]((6,)*5,(1,)*5)
Q=g["polygon"](w,tuple(L if code else 1 for code in c))
v=Q[3]
def pose(j,m,r):
    return tuple(v+z**r*(p-Q[j] if m==1 else (p-Q[j]).conjugate())
                 for p in (Q if m==1 else Q[::-1]))
def gaps_at(faces,pt):
    used=0
    for face in faces:
        bits=g["occupied"](face,pt)
        assert not used & bits
        used |= bits
    return tuple((h,next(k for k in range(1,21) if used>>((h+k)%20)&1))
                 for h in range(20) if used>>((h-1)%20)&1 and not used>>h&1)
assert gaps_at((Q,),v)==((17,12),)
lasts={(2,1):18,(2,-1):16,(3,1):12,(3,-1):18}
for (j,m),rotation in lasts.items():
    fits=[]
    for r in range(20):
        tile=pose(j,m,r)
        expected=sum(1<<((9-i)%20) for i in range(1,w[j]+1))
        if g["occupied"](tile,v)==expected:
            assert g["compatible"](Q,tile)
            fits.append((r,gaps_at((Q,tile),Q[4])))
    print(j,m,fits)
    assert fits==[(rotation, {(2,1):((9,1),),(2,-1):((7,3),),
                               (3,1):((3,7),),(3,-1):((8,2),)}[j,m])]
D=[tuple(Q[3]+z**17*t for t in P),tuple(Q[4]+z**19*t for t in P)]
assert g["exhaust_fans"]((P,Q),[Q]+D,1200)==43
print("double pentagon subtree closed")
PY
```

**Pending allocation for the next reviewer.** The second word \((5,9,4,9,5,8)\) still has only a seed exclusion. At its 162° corner \(Q_1\), the necessary 198° sector is exactly 90°+108°. A straight side would leave 18°. The regular pentagon on the unit side 0 is already excluded. Put it on the short side 1, keep its overhang, and try the other hexagon's native right corners 0 and 4 in both hands across side 0. Check the far tips in the same patch. Exhausting this last order could retire the second metric. A surviving interior would justify a period test. The automatic 165° bridges still need a positive exact metric and a seven-tile packing satisfying \(q=\ell_1-2\ell_4>0\). The exceptional bridge, the four periodic three-length metrics and the periodic square-hole dimer retain their earlier closures.

**Slot 010 allocation.** Primary Sol was assigned the residual \(Q_3\) stars at the first metric. A common collar was to trigger a competing-period search. Complete exhaustion meets the failure stop and retires the metric. The second word and the automatic bridge were deferred. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-010)
