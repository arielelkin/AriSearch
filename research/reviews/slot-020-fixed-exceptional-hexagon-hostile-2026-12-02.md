# Slot 020 hostile review of the fixed exceptional hexagon

**Verdict.** At the unique positive metric of the original hexagon with \(c=1\), the admissible pentagons of the allocated one-parameter family tile with it only when \(t=1\). That pair has an explicit doubly periodic tiling. The fixed-hexagon deformation is retired over its entire positive domain.

## What was reviewed

Slot 019's worker preserved the original hexagon side 3 of length one and reversed its order against the pentagon flank. At its sample the five-face patch packed, and both hands of the compulsory filler at \(Y\) collided with the center. I ran the native assembly with its output in memory and compared it by JSON equality with the [retained certificate](../certificates/row-three-reversed-flank.json). All fields matched, including the 63 geometrically distinct companion closures that pass the angular frontier test. The separate [flank recursion](row-three-reversed-flank-recursion.py) reproduced 40, six and two first rejections at depths zero, one and three. The worker's open sign chamber is a proper subset of the subsequent review's classification.

I replayed the [slot 019 interval proof and cell](slot-019-reversed-flank-classification-hostile-2026-12-02.md). It checked 15 open leaves and all 14 interior ties on the negative line. The one exceptional hexagon, at \(c=1\), tiles with its symmetric pentagon. Four pentagons and four hexagons cover the period torus by exact area and all 56 potentially meeting ordered translate tests, including nonzero self-shifts. This gives a fully assembled parent for the new experiment.

## The released contact

Let \(z=e^{\pi i/10}\), \(\phi=z^2+z^{-2}\). The native walks use headings \((0,4,8,12,16)\) and \((0,4,5,7,13,15)\) in units of 18 degrees. Set the hexagon lengths to \((1,b,g,1,1,b)\) by requiring closure. The code solves two real equations exactly. Here \(0<b<1\), \(g>0\). Give the pentagon lengths
\[
 (1,t,g,1+(t-g)/\phi, g+(t-1)/\phi).
\]
Both walks close. Positivity gives precisely \(t>L=1-\phi g\), because \(L>0\) and \(L>g-\phi\). The increasing native headings turn once with every turn strictly between zero and a half-turn, so positive closed walks are strictly convex.

At \(t=1001/1000\), place \(Q_2D@5,Q_0R@14,P_2R@19\) at the origin. Their two full flanks meet at \(B=bz^{14}\) and \(G=gz^5\). On the third ray the reflected hexagon ends at \(U=z^{19}\) while the pentagon continues to \(tU\). The 72-degree gap at \(U\) accepts either hand of \(Q_4@15\). For each hand, direct pentagon corners \(P_0@10\) at \(B\) and \(P_0@1\) at \(G\) give a six-face packing with closed disks of radius \(1/4000\) at the origin, \(U,B,G\). At \(tU\) it has a further 72-degree gap. On the other flank, at \(S=U+bz^{15}\), the reflected hexagon presents its 162-degree corner against the side interior of the filler. Each filler flank has length one and strictly overruns \(S\). Their two sectors alone leave 18 degrees; the smallest native corner is 72 degrees. This rules out extension of either hand regardless of all companion choices.

The other first-round survivor uses the direct pentagon corner 3 in place of reflected corner 2. At both centers either hand of a second hexagon can also cover the pentagon overrun endpoint. The eight labeled seven-face packings in the replay cover five disks of radius \(1/4000\) each and still have the original 18-degree gap at \(S\) and a 36-degree gap at \(2U\).

I also ran the worker's [sample flank census](row-three-exceptional-asymmetry-flanks.py). It independently rejected 46 seeds immediately and the remaining two after one fill. An intermediate version of the [sample geometry script](../searches/row-three-exceptional-asymmetry.py) misindexed the reflected hexagon and then asserted incorrect tangent sectors. In its counterclockwise vertex array the terminal point is `r[3]`. The host occupies nine sectors starting at ray 5 and the filler occupies ten starting at ray 15. The native-coordinate replay below checks all three facts directly. I reran the worker’s corrected on-disk script. All four 144-choice companion enumerations and all eight seven-face witnesses passed.

## Every other center and metric

At a hexagon's 162-degree corner the remaining 198 degrees must be 90 plus 108 degrees in either order. The hexagon's 90-degree corner and any of six 108-degree corners may be reflected, giving 48 labeled stars after normalizing the host. A tiling by the pentagon alone cannot fill one of its vertices since \(6m+10n=20\) has no nonnegative integer solution with \(m\ge1\). Local finiteness follows from positive minimum tile area and bounded diameter.

The [slot 017 directed-flank engine](slot-017-compulsory-q2-family-hostile-2026-12-02.md) tests necessary continuations along every shared ray. The shorter side ends against the longer side, or two native corners meet at equality. It tries every ordered corner fill in both hands and retains any wedge admitting a straight sector. It permits independent, even incompatible, choices at separate joints, so its rejections apply with unrestricted contacts. The replay below replaces its lengths and clears its comparison caches at each parameter test.

To include arbitrarily large \(t\), put \(t=L+x/(1-x)\) and multiply all lengths by \(1-x\) for \(0<x<1\). This positive similarity preserves tilability. Each length becomes an affine function with constant term its value at \(L\) and slope its value at \(L+1\) minus twice its value at \(L\). All queried residual comparisons are therefore affine on their executed branch. Subdivide an interval at every interior root encountered at its midpoint, rerun each child, and check each cut separately. A leaf without roots follows the same comparison branches throughout. Hence the finite exhaustion certifies the whole unbounded parameter range.

At the allocated sample just two of 48 seeds pass the first endpoint test. Neither passes a single subsequent round. The interval sweep has three open leaves. From small to large \(t\), the survivor counts by depth are \((4,1,0),(2,0),(2,0)\). The two interior cuts are \(1\) and \(7z^7-6z^6-4z^5+6z^4+z^3-8z+10\). The second has counts \((2,0)\); the first is the verified parent tiling. In particular neither slide freedom nor an exceptional equality supplies an untested metric. No changes were required to the predecessor's classification. The unrestricted two-polygon problem remains unresolved.

## Independent replay

From the repository root, with SageMath in the locked environment and assertions enabled, run

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -Bu -c 'from pathlib import Path; s=Path("research/reviews/slot-020-fixed-exceptional-hexagon-hostile-2026-12-02.md").read_text(); exec(s.split("\n~~~python\n",1)[1].split("\n~~~",1)[0])'
~~~

The deterministic test uses the predecessor's independently implemented flank engine and native geometric support checks. It does not import the primary Sol's slot 020 computation.

~~~python
from pathlib import Path
src=Path("research/reviews/slot-017-compulsory-q2-family-hostile-2026-12-02.md").read_text()
exec(src.split("\n```python\n",1)[1].split("\nordinary = ",1)[0])
from collections import Counter
dstar=(1-c.constant)/c.slope
gs=1+phi*dstar
bs,cs=closure(gs)
assert cs==1
lo=1-phi*gs
assert sign(lo)>0 and sign(lo+phi-gs)>0
def native(t):
    return ((1,t,gs,1+(t-gs)/phi,gs+(t-1)/phi),(1,bs,gs,1,1,bs))
N0,N1=native(lo),native(lo+1)
lengths=tuple(tuple(Line(K(a),K(b-2*a)) for a,b in zip(u,v)) for u,v in zip(N0,N1))
def census(x,y,at):
    global low,high,sample,cuts
    low,high,sample,cuts=x,y,at,set()
    seam.cache_clear()
    order.cache_clear()
    left=seeds
    sizes=[]
    for d in range(6):
        left=[s for s in left if passing(s,d)]
        sizes.append(len(left))
        if not left: break
    return tuple(sizes)
def project(t):
    return (t-lo)/(1+t-lo)
test=project(QQ(1001)/1000)
print("sample",census(test,test,test))
todo,points,leaf=[(K(0),K(1))],set(),[]
while todo:
    x,y=todo.pop()
    r=census(x,y,(x+y)/2)
    if cuts:
        ends=[x]+sorted(cuts,key=AA)+[y]
        points.update(cuts)
        todo.extend(zip(ends,ends[1:]))
    else: leaf.append((x,y,r))
values={x:census(x,x,x) for x in points}
print("leaves",Counter(r for _,_,r in leaf),"ties",Counter(values.values()))
surv=[lo+x/(1-x) for x,r in values.items() if r[-1]]
print("surviving t",[(t,AA(t)) for t in surv])

assert all(not r[-1] for _,_,r in leaf)
assert len(values)==2 and surv==[K(1)] and census(test,test,test)==(2,0)
other=7*z**7-6*z**6-4*z**5+6*z**4+z**3-8*z+10
assert {lo+x/(1-x) for x in values}=={K(1),other}
assert len(leaf)==3 and sorted(r for _,_,r in leaf)==[(2,0),(2,0),(4,1,0)]
assert sign(1-bs)>0
for lens in (N0,N1):
    assert all(sum(a*z**h for a,h in zip(word,heading))==0
               for word,heading in zip(lens,((0,4,8,12,16),(0,4,5,7,13,15))))
from runpy import run_path
n=run_path("research/reviews/row-three-changed-angle-q2-star-check.py")
t=QQ(1001)/1000
for k,ls in zip("PQ",native(t)):
    n["NATIVE"][k]=n["walk"](ls,n["headings"][k])
pose=n["place"]
O=K(0)
q,G,B,_=pose("Q",2,False,5,O)
r,B2,U,_=pose("Q",0,True,14,O)
S=U+bs*z**15
assert r[3]==S
gap=lambda fs,w:n["repr_gaps"](n["vacancies"](fs,w))
for v,hand in ((2,True),(3,False)):
    p,E,G2,_=pose("P",v,hand,19,O)
    base=q,r,p
    for name,f,_,_ in n["options"](U,15,4):
        assert n["tangent"](r,S)==n["wedge"](5,9)
        assert n["tangent"](f,S)==n["wedge"](15,10)
        patch=base+(f,pose("P",0,False,10,B)[0],pose("P",0,False,1,G)[0])
        assert all(n["separate"](h,k) for h,k in combinations(patch,2))
        for w in (O,U,B,G): n["disk"](patch,w,QQ(1)/4000)
        assert gap(patch,E)==((19,4),)
        assert gap((r,f),S)==gap(patch,S)==((14,1),)
        print(v,name,"at E",end=" ")
        for label,ff,_,_ in n["options"](E,19,4):
            grown=patch+(ff,)
            assert all(n["separate"](h,k) for h,k in combinations(grown,2))
            for w in (O,U,B,G,E):n["disk"](grown,w,QQ(1)/4000)
            assert gap(grown,S)==((14,1),) and gap(grown,2*U)==((17,2),)
            print(label,end=" ")
        print()
~~~

## Branch disposition

| Branch | Resolved uncertainty | Cheapest discriminator and disposition |
|---|---|---|
| Exceptional hexagon, asymmetric pentagon | Both overrun fillers bury the unit joint. Each leaves the same 18-degree gap on the opposite flank. Every other seed dies for every positive metric except the known periodic parent. | Retire the entire line. Its positivity endpoint has a zero side. |
| Original symmetric line and matched flank | Slot 019 settled the remaining negative symmetric metrics. Slot 018 certified a period on the matched interval \(0\le\delta<1\). | Retire the proved domains. Elsewhere require a new contact that closes both far endpoints before extending a patch. |
| Changed hexagon angles | The particular corner responsible for the loss has been located at the far end of the reflected hexagon's side 1. This suggests a local test changing its angle and retaining both short and long seam endpoints. | Hold for the experiment below. A simultaneous frontier passing exact first-end tests warrants a period attack. An unavoidable short wedge retires that incidence. |
| Older angle word and two-host bridge | The older six-seam contact has a periodic equality chamber and both strict orders fail. The automatic 165-degree bridge failed metric closure. | Hold unless a different native contact has a positive closed metric and legal simultaneous far endpoints. [Seam review](slot-014-row-three-shortened-seam-hostile-2026-12-01.md) · [Bridge review](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Pending allocation for the next reviewer.** Change the hexagon corner sizes in units of 18 degrees to \((8,6,6,7,4,9)\), with headings \((0,4,8,11,17,18)\). Solve closure of \((1,b,g,1,1,b)\) anew and first test \(0<b<1\), positivity and convexity of both walks. Use the same pentagon formula at \(t=1001/1000\). Try \(Q_2D@8,Q_0R@14,P_2R@2\) at the origin and both hands of \(Q_4@18\) at \(U=z^2\). The old far tip now presents a 108-degree corner to the filler side, leaving 72 degrees. Actually place both compulsory fillers there and at \(tU\) in one packing, and try to bury the two far endpoints with no impossible frontier. Independently test the changed compulsory 162-degree corner, now \(Q_5\); its complement can be filled by 72 and 126 degrees in either order. The experiment is unrun.

**Single 15-minute allocation, slot 020.** Primary Sol was assigned the fixed exceptional hexagon with the asymmetric pentagon. A simultaneous interior past the released seam with a viable frontier would trigger competing-period tests. Exhaustion of every compulsory center triggers closure and checkpointing. The independent classification reaches this stop. The opportunity cost was deferring a changed-angle assembly and distinct two-host incidences. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-020)
