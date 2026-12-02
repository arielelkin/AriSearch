# Slot 009 hostile review of the two-pentagon contact at Q3

**Verdict: valid seed exclusion.** At the first two-length hexagon metric, the three tiles around the 144° vertex can close both far seam endpoints simultaneously. No plane tiling contains the three tiles in those positions. Two exact compulsory-fan traversals close the seed. The other angle decompositions at that vertex remain open.

## Patch and competing completions

Use case 0 of the [two-length checker](regular-pentagon-two-length-crown-full-fans.py). In the embedding $z=\exp(\pi i/10)$, write $P$ for the unit regular pentagon and $Q$ for the native counterclockwise hexagon, both with first vertex 0 and first edge 1. Put $Q$ in its native pose and the two pentagons at $Q_3+z^{17}P$ and $Q_4+z^{19}P$. The unit edges coincide in reverse on sides 2 and 3. At $Q_3$ the three corners fill $144+108+108=360$ degrees. The remaining sector at $Q_2$ is 180° and that at $Q_4$ is 90°.

There are four ways to fit a hexagon at $Q_4$. For each of these there are 20 geometrically distinct corner-only completions at $Q_2$ disjoint from the other four tiles. For example, with $Q_0$ of a new positive hexagon at $Q_4$ and rotation 5, put $P_0$ of a new positive pentagon at $Q_2$ with rotation 11 and $Q_2$ of a new positive hexagon at $Q_2$ with rotation 10. Rotations use 18° units. These six tiles saturate all three named vertices. Counting corner-only completions leaves open additional straight contacts at $Q_2$.

| Native corner at $Q_4$ | Handedness | Rotation | Subtree nodes | Open leaves |
|---|---:|---:|---:|---:|
| 0 | + | 5 | 5 | 0 |
| 0 | − | 10 | 9 | 0 |
| 5 | + | 10 | 7 | 0 |
| 5 | − | 5 | 3 | 0 |

## Hostile test and stopping claim

For the negative test, discard every prescribed filler at $Q_2$. After each of the four $Q_4$ poses, choose only gaps where a straight angle plus an arbitrary sum of native corners is impossible. A plane extension must put a complete corner fan there. The first tile edge bounding the wedge fixes the first corner pose, and each next ray fixes its successor. This derives the rotation grid for the tested fan even if unrelated tiles have arbitrary orientations. Corner order, both reflections, split seams, and coincidences with interior points of existing edges are covered. Intersections of tile interiors use exact signs on supporting lines of both convex polygons. An empty fan list gives a leaf of the contradiction tree. Each branch terminates before the depth limit. The enclosing tree has 25 nodes including the seed. A separate exact implementation using its own half-plane test and a different gap order exhausts 43 nodes. This falsifies the inference from simultaneous endpoint completion to plane extension. No repair to the antecedent 33-node side-0 exclusion was required.

## Replay

Run from the repository root with SageMath in the prescribed environment. The replay has no random selection. The last two assertions use the independent implementation with a 1,200-node limit.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B - <<'PY'
from functools import cache
from itertools import combinations
from sage.all import AA, CIF, QQbar, CyclotomicField
K = CyclotomicField(20)
z = K.gen()
rays = [z**j for j in range(20)]
angles = [(6,)*5, (5,9,4,8,9,5)]
heads = [(0,4,8,12,16), (0,1,7,9,10,15)]
L = 1+z**4-z**6
lengths = [(1,)*5, (1,L,1,1,1,L)]
native = []
for hs,ls in zip(heads,lengths):
    p=[K(0)]
    for h,l in zip(hs,ls): p.append(p[-1]+rays[h]*l)
    assert p.pop()==0
    native.append(tuple(p))
def pose(t,m,r,i,v):
    return (t,m,r,(v-rays[r]*(native[t][i] if m==1 else native[t][i].conjugate())))
@cache
def geometry(s):
    t,m,r,b=s
    vertices=tuple(b+rays[r]*(x if m==1 else x.conjugate()) for x in native[t])
    inward=tuple((r+m*h+(10 if m==-1 else 0))%20 for h in heads[t])
    return vertices,inward
powers=[CIF(QQbar.zeta(20))**i for i in range(8)]
@cache
def signim(x):
    y=sum((a*p for a,p in zip(x.list(),powers) if a),CIF(0)).imag()
    if y.lower()>0:return 1
    if y.upper()<0:return -1
    return AA((x-x.conjugate())/z**5).sign()
@cache
def disjoint(a,b):
    for first,other in [(a,b),(b,a)]:
        v,hs=geometry(first)
        w=geometry(other)[0]
        if any(all(signim((x-y)*rays[-h])<=0 for x in w) for y,h in zip(v,hs)):
            return True
    return False
@cache
def sectors(tile, x):
    vs,hs=geometry(tile)
    mask=(1<<20)-1
    for v,h in zip(vs,hs):
        k=signim((x-v)*rays[-h])
        if k<0:return 0
        if k==0: mask &= sum(1<<((h+i)%20) for i in range(10))
    return mask
def gaps(patch):
    for v in dict.fromkeys(x for s in patch for x in geometry(s)[0]):
        taken=0
        for s in patch:
            mask=sectors(s,v)
            assert not (taken & mask)
            taken |= mask
        for h in range(20):
            if (taken>>((h-1)%20))&1 and not (taken>>h)&1:
                n=next(n for n in range(1,21) if (taken>>((h+n)%20))&1)
                yield v,h,n
@cache
def possible(n):
    return n==0 or any(a<=n and possible(n-a) for a in (4,5,6,8,9))
def fans(patch,v,h,n):
    if n==0:
        yield ()
        return
    seen=set()
    for t,word in enumerate(angles):
        for i,a in enumerate(word):
            if not possible(n-a): continue
            for m in (1,-1):
                # Reflected CCW wedge begins along reflected reversed incoming edge.
                first=heads[t][i] if m==1 else 10-heads[t][(i-1)%len(word)]
                s=pose(t,m,(h-first)%20,i,v)
                identity=frozenset(geometry(s)[0])
                if identity in seen:continue
                seen.add(identity)
                assert sectors(s,v)==sum(1<<((h+j)%20) for j in range(a))
                if all(disjoint(s,other) for other in patch):
                    for tail in fans(patch+(s,),v,(h+a)%20,n-a):
                        yield (s,)+tail
q=pose(1,1,0,0,K(0))
v=geometry(q)[0]
seed=(q,pose(0,1,17,0,v[3]),pose(0,1,19,0,v[4]))
assert all(disjoint(a,b) for a,b in combinations(seed,2))
assert not any(x==v[3] for x,_,_ in gaps(seed))
def qgap(patch,i):
    (gap,)= [g for g in gaps(patch) if g[0]==v[i]]
    return gap
def explore(patch,depth=0):
    options=[]
    for x,h,n in sorted(gaps(patch),key=lambda a:(a[2],str(a[0]),a[1])):
        if possible(n-10):continue
        ways=list(fans(patch,x,h,n))
        if not ways: return (1,0,0)
        options.append(ways)
        if len(ways)==1:break
    if not options or depth==16: return (1,1,0)
    out=[explore(patch+path,depth+1) for path in min(options,key=len)]
    return (1+sum(a for a,b,c in out),sum(b for a,b,c in out),1+max(c for a,b,c in out))
assert qgap(seed,2)[1:]==(11,10) and qgap(seed,4)[1:]==(5,5)
branches = []
for path in fans(seed,*qgap(seed,4)):
    s, = path
    patch = seed+path
    i = geometry(s)[0].index(v[4])
    ways = list(fans(patch,*qgap(patch,2)))
    assert len({frozenset(frozenset(geometry(t)[0]) for t in pair) for pair in ways})==20
    assert all(not any(x in (v[2],v[3],v[4]) for x,_,_ in gaps(patch+pair)) for pair in ways)
    branches.append((i,s[1],s[2],explore(patch)))
assert branches == [(0,1,5,(5,0,1)),(0,-1,10,(9,0,6)),
                    (5,1,10,(7,0,4)),(5,-1,5,(3,0,1))]
print(branches)

# Different traversal and native geometry implementation.
import runpy
g=runpy.run_path('research/reviews/regular-pentagon-two-length-crown-full-fans.py')
w,c,L=g['cases'][0]
p=g['polygon']((6,)*5,(1,)*5)
q=g['polygon'](w,tuple(L if code else 1 for code in c))
s=[q,tuple(q[3]+z**17*t for t in p),tuple(q[4]+z**19*t for t in p)]
assert g['exhaust_fans']((p,q),s,1200)==43
print('second implementation: 43 nodes, exhaustive')
PY
```

## Other branches and next review

- The [slot 008 bridge audit](../searches/two-host-two-edge-bridge-exceptional.md) replayed over 2,835 labelled Q words. Both facing placements have displacement $z_{24}^{16}(\ell_1-\ell_4)$, with 2,200 angular attachments per order. The exceptional template is retired. The automatic 165° branch still needs a positive solution with $q=\ell_1-2\ell_4$ and strict overhangs, then seven simultaneous disjoint interiors. A positive fit earns endpoint work. Extending the 70-system negative prefix alone does not. The 266 exclusions at 150° stand.
- For the second two-length word, the independent replay confirmed that the side-0 single-base seed dies in 19 nodes. This slot adds no evidence on its other contacts. Its unit side 3 runs from a 162° corner to a 90° corner. A replacement P there would leave a compulsory single 90° corner at the 162° end. A compatible two-ended fan could reopen the branch. Hold while the first word has a complete native-vertex test within reach.
- The [four three-length metrics](slot-007-row-three-periodic-cell-hostile-2026-12-01.md) and [square-hole dimer](slot-004-square-hole-glide-period-hostile-2026-12-01.md) have verified competing periods. Their retirement applies across seed choices.

**Pending allocation for the next reviewer.** The residual sector at the first word's $Q_3$ is 216°. The only partitions into available angles are $108+108$, $144+72$ and $72+72+72$. A straight contribution would leave 36°, below every native corner. The first partition is the seed just excluded because both incident sides of both polygons there have unit length. Assemble the other two partitions in every order and handedness at one native $Q_3$. If every case dies, no tiling can contain a $Q$ and the regular pentagon cannot tile alone. If a case survives, inspect its exact interior and attack competing periods. This experiment awaits a later allocation.

**Sole slot 009 allocation.** Primary Sol was assigned the two-pentagon contact on sides 2 and 3 of the first word. The pass criterion called for a common seed collar and a competing-period test. Exact seed exhaustion met the failure stop, so checkpoint this incidence and keep the metric open. The automatic bridge and second two-length metric were deferred. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-009)
