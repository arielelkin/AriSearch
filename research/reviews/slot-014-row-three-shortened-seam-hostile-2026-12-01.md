# Slot 014 hostile review of the shortened row-3 seam

**Verdict. Valid exclusion of the changed contact throughout its positive metric domain.** At the proposed strict shortening, both mirror choices can bury the pentagon tip. Both necessarily strand the opposite hexagon tip. Reversing the length inequality strands the same tip immediately. Equality returns to the periodic chamber when the other five full seams and the prior strict overhang are retained. The strict cases exclude a seed. Plane tilings of those pairs from other seeds remain unclassified.

## Native endpoint proof

Keep the native headings and the displayed CCW face order of the [slot 013 review](slot-013-row-three-deformation-periodic-escape-2026-12-01.md). Faces 2 and 3 share a ray from the interior junction at face 1 vertex 2. Face 2 side 3 runs out along that ray with length $p_3$. Reflected face 3 side 4 runs back along it with length $l_0$. Its far tip is **native Q vertex 1**, angle 162°. In the sample replay the ray has heading 2 in units of 18°.

* If $p_3>l_0$, the 162° tip meets a pentagon side interior. The residual angle is 18°.
* If $p_3<l_0$, the pentagon ends first. Its 108° corner and the host side interior leave 72°. The least corner is 72°, unique up to vertex choice and handedness at native Q vertex 4. Thus a single Q must occupy the sector. Its side along the remaining host ray has length either $l_3=l_0$ or $l_4$. For these headings, horizontal Q closure gives
  $$l_4=l_0+l_1\cos(18°)+l_2\cos(36°)+l_3\cos(72°)>l_0.$$
  The omitted side 5 is vertical. The host residual $l_0-p_3$ is strictly less than **both** possible flanks. Hence native Q vertex 1 lies strictly inside a side of the filler. The straight sector of 180° and the host's 162° leave 18°.
* If $p_3=l_0$, the endpoints coincide. Under the other retained contact hypotheses the [rotated face-6 periodic cell](slot-013-row-three-deformation-periodic-escape-2026-12-01.md) applies, including its order condition $l_4>p_4$.

An 18° space cannot contain any native corner or an edge-interior sector. Local finiteness follows from the common positive lower bound on tile area and upper bound on diameter. Thus a plane tiling cannot fill this space by a sequence of tiles accumulating at its tip. The argument permits arbitrary rotations, reflections and partial side contacts. It does not require the changed seed to occur in an arbitrary tiling. The two strict cases use only the indicated local contacts and the length constraints in the proof.

## Falsification at the allocated metric

I reconstructed the native walks independently at $p_0=p_1=1$, $p_3=999/1000$. All five retained full seams, the old strict overhang, pairwise separation, and closed disks of radius $1/10$ at both old junctions pass. The new open sector consists of sectors 2 through 5. Rotating the native Q by 12 heading steps or its reversed conjugate by 16 fills it without collision with the five faces. Thus a proposed immediate-overlap explanation is false. At the opposite endpoint, the one remaining sector in both placements is sector 1. The endpoint calculation above extends the failure to the full strict cone. There is no surviving branch of this seed to send to a period search.

Run from the repository root with assertions enabled. The 20 rotations tested for each hand cover the unique outgoing ray of an anchored corner because all native rays and the two sector boundaries are multiples of 18°. The verifier imports no research code.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from itertools import combinations
from sage.all import AA, QQ, CyclotomicField
K=CyclotomicField(20); z=K.gen()
def det(a,b):
    w=K(a).conjugate()*b
    return (w-w.conjugate())/(2*z**5)
def solve(r,u,v):
    return -det(r,v)/det(u,v), -det(u,r)/det(u,v)
def poly(lengths, directions):
    f=[K(0)]
    for s,k in zip(lengths,directions):
        assert AA(s)>0
        f.append(f[-1]+s*z**k)
    assert f.pop()==0
    return tuple(f)
def place(f,h,k,a): return tuple(a+z**h*(v-f[k]) for v in f)
def mirror(f): return tuple(v.conjugate() for v in reversed(f))
def ed(f): return list(zip(f,f[1:]+f[:1]))
def sep(f,g): return any(all(AA(det(b-a,w-a))<=0 for w in q) for p,q in ((f,g),(g,f)) for a,b in ed(p))
def mask(f,w):
    vals=[det(b-a,w-a) for a,b in ed(f)]
    if min(map(AA,vals))<0: return set()
    return {j for j in range(20) if all(AA(det(b-a,z**j+z**((j+1)%20)))>0 for (a,b),c in zip(ed(f),vals) if c==0)}
one=K(1)
s=QQ(999)/1000
p2,d=solve(one+z**4+s*z**12,z**8,z**16)
b,c=solve(one+p2*z**2+z**4,z+z**15,z**10)
P=poly((1,1,p2,s,d),(0,4,8,12,16))
Q=poly((1,b,p2,1,c,b),(0,1,2,4,10,15))
q=place(Q,6,3,P[1])
p=place(P,10,2,P[1])
r=place(mirror(Q),2,5,q[2])
v=place(P,16,0,q[1])
patch=[P,q,p,r,v]
assert all(sep(f,g) for f,g in combinations(patch,2))
for site in q[1:3]:
    parts=[mask(f,site) for f in patch]
    assert len(set.union(*parts))==sum(map(len,parts))==20
    for f,sector in zip(patch,parts):
        if not sector: continue
        for a,b0 in ed(f):
            v0=det(b0-a,site-a)
            assert v0==0 or AA(100*v0**2-(b0-a)*(b0-a).conjugate())>0
for f,i,g,j in ((P,0,q,3),(P,1,p,1),(q,0,v,0),(q,1,r,5),(q,2,p,2)):
    assert ed(f)[i]==ed(g)[j][::-1]
overhang=(v[4]-r[0])/(r[1]-r[0])
assert 0<AA(overhang)<1
w=p[4]; tip=r[4]
assert p[3]==r[5]==q[2] and (tip-w)==(1-s)*z**2
gap=set(range(20))-set.union(*(mask(f,w) for f in patch))
print('missing sectors',sorted(gap),'host residual',1-s,'c>1',AA(c)>1)
assert gap==set(range(2,6))
for m,base,k in ((False,Q,4),(True,mirror(Q),1)):
    options=[(h,place(base,h,k,w)) for h in range(20) if mask(place(base,h,k,w),w)==gap]
    (h,F),=options
    openatend=set(range(20))-(mask(r,tip)|mask(F,tip))
    print('mirrored',m,'heading',h,'fits',all(sep(F,g) for g in patch),'host/filler/unused at host tip',len(mask(r,tip)),len(mask(F,tip)),sorted(openatend))
    assert len(mask(r,tip))==9 and len(mask(F,tip))==10 and openatend=={1}
    assert all(sep(F,g) for g in patch)
PY
```

## Predecessor audit and decision

I inspected the slot 013 generator, certificate, independent checker, search account and hostile review. I replayed the independent sample checker and the three-parameter affine gluing check. The sample has 60 potentially meeting ordered translates, 44 covered sides and 48 positive subintervals. The family check reproduced the same 48 labelled mates and shifts at all three parameters. Each split endpoint is affine and signed area is quadratic. Pairing gives locally constant multiplicity off the edges and mean multiplicity one. This justifies retirement throughout the positive six-full-seam chamber. The worker's single-parameter handoff understates the scope of the existing review. No edits to that record are required.

The two earlier two-length metrics were excluded by exhaustive native stars. The four original three-length rows and square-hole dimer have periodic witnesses. The 165° automatic bridge has exact metric obstructions for all 2,200 native systems in its stated domain. None offers a new construction by changing the seed at the same retired metric or repeating that bridge system. [Two-length review](slot-011-two-length-second-metric-hostile-2026-12-01.md) · [Four-row review](slot-007-row-three-periodic-cell-hostile-2026-12-01.md) · [Dimer cell](../counterexamples/resonant-dimer-reflected-plane-cell.md) · [Bridge review](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md)

**Pending allocation for a future reviewer.** Change the Q angle word to $(90,108,162,144,72,144)$ degrees. This changes Q1 and Q5 together, preserving their sum at the first interior junction and the original angle sum at the second. The new host tip would leave 72° next to a straight filler. Solve closure for the new native headings $(0,4,5,7,13,15)$, re-anchor the five faces on their mating rays, and check a *second* 72° filler at the former 18° obstruction in the same patch. Positive lengths, disjoint interiors and a disk about both successive tips would justify a competing-period test. A nonpositive closure or forced conflict rejects the particular trial to its verified scope. This is a geometric test still to be allocated.

**Sole 15-minute allocation.** Primary Sol was assigned the shortened row-3 seam, deferring a changed dimer geometry outside the known periodic pair. A surviving endpoint fan with a common interior triggers a period attack. The exact all-metric obstruction meets the failure stop. Verify and checkpoint this incidence, with no reassignment. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-014)
