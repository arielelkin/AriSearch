# Slot 016 independent review of the full-seam Q2 star

**Verdict. Valid local construction and complete obstruction for the prescribed star.** At the allocated sample a six-face packing covers closed disks of radius $1/10$ at the central Q2 and at the three far endpoints of its seams. The unit-seam endpoint nevertheless prevents any plane tiling containing this star for the entire normalized line $t=1, 0<\delta<1$. Other stars of the same shapes remain open.

## Seed and exact inequalities

Use CCW native vertex and side indices starting at zero. Put $z=\exp(\pi i/10)$, $\phi=z^2+z^{-2}$, $g=1+\phi\delta$. The pentagon has headings $0,4,8,12,16$ in units of 18° and lengths $1,1,g,1-\delta,g$. The hexagon has headings $0,4,5,7,13,15$, lengths $1,b,g,1,c,b$, and angles $90,108,162,144,72,144$ degrees. The values $b,c$ solve its complex closure. Use $a=1+gz^5+z^7, u=z^4+z^{15}, v=z^{13}$ and $[x,y]=\operatorname{Im}(\overline{x}y)$. Then $b=-[a,v]/[u,v]$ and $c=-[u,a]/[u,v]$. Both are affine functions of $g$. The exact signs in the replay give $b(1)>c(1)>2$ and $b'>c'>1$. Hence $b>c>2, b>g>1$ throughout the stated line. The polygons close with positive lengths, and their directions turn strictly through one complete revolution.

Fix the native Q host. At its vertex 2, the host occupies the wedge from ray 5 to ray 14 counterclockwise. Attach reflected Q0 in the next 90° and reflected P2 in the remaining 108°. The three full seams from this center are on rays 14, 5 and 19 with lengths $b,g,1$, respectively. Denote their other ends by $B,G,U$. The gaps there are 108°, 108°, 144°. At the sample $\delta=1/1000$, place direct P0 at each of $B,G$, with starting rays 10 and 1, and direct Q3 at $U$ with starting ray 15. Exact supporting-line tests separate all 15 face pairs. Covered angular sectors and clearance to each inactive support certify all four disks in this same packing.

## Why the unit seam stops every extension

The open sector at $U$ runs from ray 15 to ray 3. Along ray 15 the reflected Q side extends length $b$ to its native Q2 (162°). Along ray 3 the reflected P extends length 1 to its native P0, denoted by $W$. From $W$ its next side follows ray 7 for length $g$. At $U$ the only decompositions of 144° use one Q3 or Q5, or two Q4 corners of 72°. Each corner has two hands. The table covers every choice.

| Fill of the sector at $U$ | Obstruction |
|---|---|
| Two Q4 corners, any hands | The Q4 abutting ray 15 has flank 1 or $c$, both less than $b$. Its far 144° corner against the straight Q side leaves 36°. |
| Q3, reflected | Its $g$-flank on ray 15 ends at Q2 strictly before $b$. The 162° corner against the straight side leaves 18°. |
| Q3, direct | Its $g$-flank on ray 3 overruns $W$, leaving 72° at $W$. A compulsory Q4 there shares the remaining $g-1$ of this flank, ending at a 144° corner against a flank ending at Q2 (162°). If Q4 ends first the gap is 36°, if both end together it is 54°, and if Q2 ends first it is 18°. |
| Q5, either hand | On ray 3 its flank $L\in\{c,b\}$ overruns $W$. A compulsory Q4 at $W$ has adjacent flanks 1 and $c$. On ray 3 it faces length $L-1>1$, and on ray 7 it faces length $g>1$. Whichever ray takes its unit flank, that flank ends against a straight side at a 144° corner, leaving 36°. |

Every terminal gap is strictly positive and below the smallest native corner, 72°. A tiling by these two compact shapes is locally finite by their uniform area lower bound and diameter upper bound. Any tile covering the open gap near its apex must therefore contribute a corner or straight sector there, and neither fits. A collision encountered earlier also prevents extension. The endpoint test permits partial sides and arbitrary isometries. Other tiles at $B,G$ cannot repair the obstruction at $U$ or $W$.

## Hostile checks and scope

I rebuilt the three-face seed and the subsequent tips from native walks. At the sample all eight local fills of $U$ fit the seed. For the three fills that force another Q4 at $W$, both hands actually fit before a later terminal gap occurs. The six-face witness meets the positive-interior threshold. A separate period test takes endpoint differences of oppositely directed parallel sides of that fixed witness, identifies signs, and compares each pair's absolute determinant to the inventory area. Its 84 shifts give 3,486 pairs and zero matches. The universal obstruction for the star comes from the endpoint proof. Plane tilability at any of the sampled shapes' other stars remains unresolved.

I also read the slot 015 worker's search, checker, review and discovery checkpoint. Running the worker's native checker reproduced the four seven-face packings and zero covolume matches for 4,753, 4,278, 4,278 and 4,005 basis pairs. Its 36°/54°/18° trichotomy includes coincident endpoints and excludes the prescribed strict shortened seed across its positive metric family. Its new interior tips justified testing a distinct full-seam star. No defect was found in the scoped predecessor claim. [Slot 015 search and replay command](../searches/row-three-changed-angle-two-fan.md)

## Independent replay

The following SageMath 10.9 program uses exact cyclotomic coordinates and real algebraic signs. Its finite domain is the specified sample, two native hands, the eight local fills of the unit endpoint, both hands at each required further Q4, the six-face witness, and its finite lattice screen. The four affine sign comparisons certify the length inequalities for the full line. There is no solver, randomness or internal timeout.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; s=Path("research/reviews/slot-016-changed-angle-q2-star-hostile-2026-12-02.md").read_text(); exec(s.split("\n```python\n",1)[1].split("\n```",1)[0])'
```

```python
from functools import lru_cache
from itertools import combinations, product
from sage.all import AA, QQ, CyclotomicField
K=CyclotomicField(20); z=K.gen(); rays=[z**j for j in range(20)]
@lru_cache(None)
def sign(x): return AA(x).sign()
def cross(a,b):
    v=K(a).conjugate()*b
    return (v-v.conjugate())/(2*z**5)
def edges(f): return zip(f,f[1:]+f[:1])
def walk(ls,hs):
    f=[K(0)]
    for l,h in zip(ls,hs): f.append(f[-1]+l*rays[h])
    assert f.pop()==0
    return tuple(f)
phi=z**2+z**(-2); delta=QQ(1)/1000; g=1+phi*delta; d=g
u=z**4+z**15; v=z**13; a=1+g*z**5+z**7
b=-cross(a,v)/cross(u,v); c=-cross(u,a)/cross(u,v)
ns=[walk((1,1,g,1-delta,d),(0,4,8,12,16)),walk((1,b,g,1,c,b),(0,4,5,7,13,15))]
hs=[(0,4,8,12,16),(0,4,5,7,13,15)]
def pose(s,k,m,j,pt):
    f=ns[s]; h=hs[s]
    rot=(j+(h[k-1]+10) if m else j-h[k])%20
    f=tuple(pt+rays[rot]*((w-f[k]).conjugate() if m else w-f[k]) for w in f)
    return f[::-1] if m else f
@lru_cache(None)
def sep(f,h):
    return any(all(sign(cross(b-a,w-a))<=0 for w in t) for s,t in ((f,h),(h,f)) for a,b in edges(s))
def fits(fs):
    return all(sep(f,h) for f,h in combinations(fs,2))
@lru_cache(None)
def mask(f,x):
    sides=[(b-a,sign(cross(b-a,x-a))) for a,b in edges(f)]
    if any(d<0 for _,d in sides): return set()
    return {j for j in range(20) if all(d or sign(cross(u,rays[j]+rays[(j+1)%20]))>0 for u,d in sides)}
def gap(fs,x):
    return set(range(20)).difference(*(mask(f,x) for f in fs))
def disk(fs,w,r):
    assert not gap(fs,w)
    for f in fs:
        if mask(f,w):
            for a,b in edges(f):
                h=cross(b-a,w-a)
                assert not h or sign(h*h-r*r*(b-a)*(b-a).conjugate())>0

host=ns[1]; center=host[2]
q=pose(1,0,1,14,center); p=pose(0,2,1,19,center)
root=(host,q,p)
B,G,U=host[1],host[3],center+rays[19]
assert fits(root) and not gap(root,center)
assert [gap(root,w) for w in (B,G,U)]==[set(range(10,16)),set(range(1,7)),{15,16,17,18,19,0,1,2}]
assert B==center+b*rays[14]==q[0] and G==center+g*rays[5]==p[1]
assert U==q[4]==p[3] and center==q[5]==p[2]
W=U+rays[3]
assert W==p[4] and p[0]==W+d*rays[7] and q[3]==U+b*rays[15]

c1=-cross(u,z**5)/cross(u,v); b1=-cross(z**5,v)/cross(u,v)
B1=b-b1*(g-1); C1=c-c1*(g-1)
assert all(sign(x)>0 for x in (C1-2,B1-C1,c1-1,b1-c1))

arms=(pose(0,0,0,10,B),pose(0,0,0,1,G))
witness=root+arms+(pose(1,3,0,15,U),)
assert fits(witness)
for w in (center,B,G,U):disk(witness,w,QQ(1)/10)
print('six-face witness: four disks of radius 1/10')

for k,m in product((3,5),(0,1)):
    f=pose(1,k,m,15,U); fs=root+(f,)
    assert fits(fs) and not gap(fs,U)
    if (k,m)==(3,1):
        assert len(gap(fs,U+g*rays[15]))==1
        continue
    assert gap(fs,W)=={3,4,5,6}
    for hand in (0,1):
        grown=fs+(pose(1,4,hand,3,W),)
        assert fits(grown) and not gap(grown,W)
        if k==3: assert len(gap(grown,U+g*rays[3]))==1
        else: assert len(gap(grown,W+rays[3 if hand else 7]))==2
for i,j in product((0,1),repeat=2):
    fs=root+(pose(1,4,i,15,U),pose(1,4,j,19,U))
    assert fits(fs) and not gap(fs,U)
    assert len(gap(fs,U+(1 if i else c)*rays[15]))==2
print('all eight unit-tip choices exhausted, including both hands at W')

edge_list=[(a,b) for f in witness for a,b in edges(f)]
shifts=set()
for (a,b),(c,d) in combinations(edge_list,2):
    if cross(b-a,d-c) or sign((b-a)/(d-c))>=0:continue
    for w in (a-c,a-d,b-c,b-d):
        if w and -w not in shifts:shifts.add(w)
area=sum(cross(a,b) for a,b in edge_list)/2
pairs=list(combinations(shifts,2))
matches=sum(1 for u,v in pairs if cross(u,v) in (area,-area))
assert (len(shifts),len(pairs),matches)==(84,3486,0)
print('witness period screen:',len(shifts),len(pairs),matches)
```

## Decision checkpoint

**Pending allocation for the next reviewer.** At $t=1,\delta=1/1000$, test all centered Q2 stars. A straight sector would leave 18° beside Q2 and three further corners would already exceed the 198° complement. The sole decomposition is Q0 (90°) plus a 108° corner. Fix the host by a global isometry. There are 48 labeled seeds before geometric rejection, from two cyclic orders, six choices of the 108° corner (five P corners or Q1), and two hands for each neighbor. For each seed inspect the actual first endpoint of each shared ray, including strict overhangs and equal tips. Grow a survivor at its smallest fillable wedge. Exhaustive death would exclude the sample pair because P alone cannot fill 360° at a pentagon corner, even with straight sectors. A survivor needs a simultaneous interior and a competing-period check before it earns another cycle.

The changed-word equality and reversed shortened contacts remain on hold. Their cheapest discriminators are the merged-tip star at equality and the first exposed endpoint under reversal. Reopen either upon an exact interior witness that clears this endpoint. For the earlier angle word the prescribed shortened and lengthened seeds are excluded, and the equal-length chamber has a periodic witness. A different old-word incidence would need its own simultaneous far-end witness to justify another allocation. [Predecessor review](slot-015-changed-angle-two-fan-hostile-2026-12-02.md)

**Single 15-minute allocation for slot 016.** Primary Sol was assigned the $b,g,1$ full-seam Q2 star, deferring equality, reversal and other native contacts. Positive disks triggered frontier and competing-period tests. The complete obstruction above meets the failure stop and checkpoints the slot without reassignment. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-016)
