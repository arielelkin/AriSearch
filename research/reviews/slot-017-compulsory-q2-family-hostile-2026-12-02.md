# Slot 017 hostile review of the compulsory 162° vertex

**Valid.** Throughout the changed-angle family with $t=1$ and $0<\delta<1$, the two polygons admit no plane tiling. This excludes every contact pattern at these metrics, including reflections and overhangs. The unrestricted two-polygon problem remains unresolved.

## What changed since slot 016

Slot 016 excluded a specified three-tile star. I read its native search, checker, review and discovery checkpoint, and replayed both the worker's checker and the review's embedded verifier. The worker's 1,140 simultaneous packings, 420 survivors at the first endpoints, and 588 collisions plus 252 terminal gaps at the next step all reproduced. Its 25,654 trial bases covered six fixed inventories. The review's six-face witness covered four disks of radius $1/10$ and failed all eight unit-joint fills. Its extension along $t=1$ applies to that star. Neither predecessor proof requires an edge-to-edge tiling. [Worker's proof](../searches/row-three-changed-angle-q2-star.md) · [Predecessor review](slot-016-changed-angle-q2-star-hostile-2026-12-02.md)

## A compulsory center replaces the chosen seam

Write $z=\exp(\pi i/10)$ and $\phi=z^2+z^{-2}$. Native headings in units of 18° are $(0,4,8,12,16)$ for P and $(0,4,5,7,13,15)$ for Q. Starting at the origin the lengths are $(1,1,g,1-\delta,g)$ and $(1,b,g,1,c,b)$, where $g=1+\phi\delta$. The code below gives $b,c$ by solving Q closure. These are positive strictly convex walks on the open interval by the predecessor's closure and length inequalities.

Every Q has a corner Q2 of 162°. In units of 18° that corner occupies 9 sectors and leaves 11. The native corner sizes are 4, 5, 6, 8 and 9. A straight side occupies 10. Only $5+6$ or $6+5$ fills 11. Size 5 forces Q0. Size 6 permits Q1 or one of five labeled P corners. Fixing the host by a plane isometry gives 48 labeled seeds, with both hands of each neighbor. Each is a packing at the center because its convex polygons lie in disjoint angular sectors. At the sample the native coordinate check also certifies a radius-$1/10$ disk at every center. A tiling comprised entirely of P is impossible since $6a+10b=20$ has no solution with $a\ge1$ and $b\ge0$ integers. It therefore suffices to rule out the 48 stars. Compactness, positive area and bounded diameter of the two prototiles give local finiteness, so every residual angular sector in a plane tiling must be filled by incident tiles.

**Endpoint test.** Trace a shared ray to the nearer of its two far corners. A flank records its remaining length, the native index at its far end and which way it traverses the native boundary. If the lengths differ, the longer side contributes 10 sectors and continues for their difference. If the lengths agree, both far corners contribute their actual angles. A side that ends continues around that polygon on its next native flank. The two incident sectors share the ray pointing back, so the remaining angle is one wedge bounded by these two continuations.

At depth zero, test whether native angles and straight sectors can fill the wedge. At the next depth, try every ordered sequence of native corners filling it, in both hands. Every new shared ray must pass the preceding depth. A wedge that admits a straight sector passes unconditionally, preserving every possible position of a sliding edge. Depth zero and every successive depth give necessary conditions by induction on the depth. Different endpoints may independently choose incompatible tiles; that relaxation can only keep extra seeds. A negative decision therefore needs no assumption about compatible branches meeting elsewhere. The same argument applies to a tile encountered twice. The transfer uses geometry intrinsic to the flanks and does not assume finitely many global tile orientations.

| Scope | Centered seeds | All first endpoints admit angles | After one round | After two rounds |
|---|---:|---:|---:|---:|
| $t=1$, $0<\delta<1$, $\delta\ne1/\phi$ | 48 | 32 | 4 | 0 |
| $t=1$, $\delta=1/\phi$ | 48 | 32 | 6 | 0 |

All flank lengths, including remainders after an overhang, are affine in $\delta$ on each comparison branch. For an open interval the replay collects the interior zeros of every comparison used in one exact midpoint run and subdivides there. A leaf with no such zero has the same control flow throughout by induction on its successive comparisons. Identically zero comparisons retain equality. The recursion terminates here with five open intervals and four cut points. Each cut point receives a separate run. This certifies the open parameter line, without inferring constancy between an arbitrary set of metric samples. The exceptional value $1/\phi$ gives $g=2$; its extra two seed labels both use P1 and both fail at depth two.

**What the surviving patch looks like.** At $\delta=1/1000$, the four depth-one survivors all have Q2 direct, then Q0 reflected, then P0 direct, P2 reflected, P3 direct or P4 reflected. P is mirror-symmetric about the line through P1 and the midpoint of side 3. This follows by reversing the equal-angle walk and comparing its length word about P1. The four labels give two actual geometries. For all four the losing depth-two ray is the common Q0–P ray. The full unit seam is the slot 016 geometry. In the other geometry the P flank ends at distance $1-\delta$ inside Q's unit flank. With P3 direct the other two joints are $gz^5,bz^{14}$. Attach P0 direct at these with initial sector rays 1 and 10, and Q4 reflected at $(1-\delta)z^{19}$ with ray 19. These six faces cover disks of radius $1/4000$ at the center and the three joints. The replay separates all 15 face pairs. At the end of the unit flank, $z^{19}$, the remaining 72° wedge accepts either hand of Q4. Both seven-face extensions cover a fifth disk there and both expose a 36° vacancy. For the six fixed faces the 72 endpoint-derived shifts give 2,556 unordered bases, none with the necessary area. The impossibility proof is the compulsory-corner exclusion.

## Hostile checks, defects and scope

I checked the possibility of an edge interior at the compulsory center, sliding contacts at later endpoints, equal flank lengths, P-only tilings and duplicate seed labels from P's reflection symmetry. Treating every legal straight-sector continuation as a success is deliberate. Geometric support calculations at the sample independently reproduce the first-endpoint classification for all 48 exact assemblies. No unresolved defect was found in the scoped slot 016 claim. Extending its seed exclusion directly to the whole pair would omit other realizable local packings. The exhaustive center test supplies that missing implication. Equality at $\delta=0$, reversal at $\delta<0$, and general $t\ne1$ are outside the interval proof.

I replayed the primary Sol's native geometry search and separate sample flank test. Of 3,808 labeled packings covering four disks, 1,128 pass the first frontier. Their 2,256 compulsory next placements yield 1,176 overlaps and 1,080 packings with a terminal gap. The worker's period screen gives zero area matches among 75,632 bases across 18 labeled inventories; reflection-equivalent P labels repeat some searches. The flank test rejects 16, 28 and 4 seeds at successive depths. These independent implementations agree on the exclusion. [Sol's native geometry](../searches/row-three-compulsory-q2.py) · [Sol's flank verifier](row-three-compulsory-q2-flanks.py)

## Exact replay

Run the following command at the workspace root with SageMath 10.9. The exclusion uses only the native angle words and affine length forms. The final coordinate cross-check reuses the slot 016 placement and support routines. No solver, tolerance, seed or timeout enters these tests.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B -c 'from pathlib import Path; s=Path("research/reviews/slot-017-compulsory-q2-family-hostile-2026-12-02.md").read_text(); exec(s.split("\n```python\n",1)[1].split("\n```",1)[0])'
```

```python
from collections import namedtuple
from functools import cache
from itertools import combinations
from runpy import run_path
from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**-2

def det(x, y):
    w = x.conjugate() * y
    return (w - w.conjugate()) / (2*z**5)

def closure(g):
    a = 1 + g*z**5 + z**7
    u, v = z**4 + z**15, z**13
    return -det(a,v)/det(u,v), -det(u,a)/det(u,v)

class Line(namedtuple("Line", "constant slope")):
    def __sub__(self, other):
        return Line(self.constant-other.constant, self.slope-other.slope)

b0, c0 = closure(K(1))
b1, c1 = closure(1+phi)
one, g = Line(K(1),K(0)), Line(K(1),phi)
b, c = Line(b0,b1-b0), Line(c0,c1-c0)
angles = ((6,6,6,6,6), (5,6,9,8,4,8))
lengths = ((one,one,g,Line(K(1),K(-1)),g), (one,b,g,one,c,b))
corners = [(s,k,j) for s,word in enumerate(angles)
           for k in range(len(word)) for j in (1,-1)]

def arm(s,k,j):
    side = k if j == 1 else k-1
    return s, (k+j)%len(angles[s]), j, lengths[s][side]

def arms(s,k,j):
    return arm(s,k,j), arm(s,k,-j)

@cache
def chains(n):
    if n == 0:
        return [()]
    result = []
    for e in corners:
        width = angles[e[0]][e[1]]
        if width <= n:
            result.extend((e,)+tail for tail in chains(n-width))
    return result

@cache
def sign(x):
    return AA(x).sign()

@cache
def order(line):
    if line.slope:
        root = -line.constant / line.slope
        if sign(root-low) > 0 and sign(high-root) > 0:
            cuts.add(root)
    return sign(line.constant + sample*line.slope)

@cache
def seam(left, right, depth):
    s,k,j,l = left
    r,h,i,m = right
    cmp = order(l-m)
    gap = 20 - (angles[s][k] if cmp <= 0 else 10) - (angles[r][h] if cmp >= 0 else 10)
    if gap == 0 or (gap >= 10 and chains(gap-10)):
        return True
    if depth == 0:
        return bool(chains(gap))
    first = arm(s,k,j) if cmp <= 0 else (s,k,j,l-m)
    last = arm(r,h,i) if cmp >= 0 else (r,h,i,m-l)
    for chain in chains(gap):
        tail = first
        for e in chain:
            start,end = arms(*e)
            if not seam(tail,start,depth-1):
                break
            tail = end
        else:
            if seam(tail,last,depth-1):
                return True
    return False

def passing(seed,depth):
    fans = [arms(*e) for e in seed]
    return all(seam(fans[i-1][1],fans[i][0],depth) for i in range(len(fans)))

seeds = [((1,2,1),)+chain for chain in chains(11)]
assert len(seeds) == 48

def run(x,y,at):
    global low,high,sample,cuts
    low,high,sample,cuts = x,y,at,set()
    seam.cache_clear()
    order.cache_clear()
    return tuple(sum(passing(seed,depth) for seed in seeds) for depth in range(3))

ordinary = (32,4,0)
at = K(QQ(1)/1000)
assert run(at,at,at) == ordinary
middle = [s for s in seeds if passing(s,1)]
assert all(s[:2] == ((1,2,1),(1,0,-1)) for s in middle)
assert {s[2] for s in middle} == {(0,0,1),(0,2,-1),(0,3,1),(0,4,-1)}
for seed in middle:
    a,b_,c_ = [arms(*e) for e in seed]
    assert [seam(l,r,2) for l,r in ((c_[1],a[0]),(a[1],b_[0]),(b_[1],c_[0]))] == [True,True,False]

intervals = [(K(0),K(1))]
points, cells = set(), []
while intervals:
    x,y = intervals.pop()
    result = run(x,y,(x+y)/2)
    if cuts:
        ends = [x]+sorted(cuts,key=AA)+[y]
        points.update(cuts)
        intervals.extend(zip(ends,ends[1:]))
    else:
        cells.append((x,y,result))
assert len(cells) == 5 and all(row[2] == ordinary for row in cells)
assert len(points) == 4 and 1/phi in points
for x in sorted(points,key=AA):
    assert run(x,x,x) == ((32,6,0) if x == 1/phi else ordinary)
run(1/phi,1/phi,1/phi)
extra = set(seed for seed in seeds if passing(seed,1)).difference(middle)
assert {s[2] for s in extra} == {(0,1,1),(0,1,-1)}
print("48 seeds; five open intervals and four ties; no depth-two survivors")

# Separate geometric cross-check at the sample. This part reuses the native
# coordinate primitives from slot 016. The exclusion above is independent.
native = run_path("research/reviews/row-three-changed-angle-q2-star-check.py")
def pose(s,k,j,start,point):
    return native["place"]("PQ"[s],k,j==-1,start%20,point)

run(at,at,at)
for seed in seeds:
    start = 5
    faces, tips = [], []
    for s,k,j in seed:
        face,first,last,_ = pose(s,k,j,start,K(0))
        faces.append(face)
        tips.append((first,last))
        start += angles[s][k]
    assert all(native["separate"](f,h) for f,h in combinations(faces,2))
    native["disk"](faces,K(0),QQ(1)/10)
    sites = [min((tips[i-1][1],tips[i][0]),key=lambda w: AA(w*w.conjugate())) for i in range(3)]
    gaps = [n for site in sites for _,n in native["repr_gaps"](native["vacancies"](faces,site))]
    assert passing(seed,0) == all(chains(n) or (n>=10 and chains(n-10)) for n in gaps)
    if seed == ((1,2,1),(1,0,-1),(0,3,1)):
        for site,(s,k,j,h) in zip(sites,((0,0,1,1),(0,0,1,10),(1,4,-1,19))):
            faces.append(pose(s,k,j,h,site)[0])
        assert all(native["separate"](f,h) for f,h in combinations(faces,2))
        for site in [K(0)]+sites:
            native["disk"](faces,site,QQ(1)/4000)
        assert native["period_screen"](tuple(faces)) == (72,2556,0,0,0)
        site = z**19
        assert native["repr_gaps"](native["vacancies"](faces,site)) == ((15,4),)
        for hand in (1,-1):
            extra = pose(1,4,hand,15,site)[0]
            assert all(native["separate"](extra,f) for f in faces)
            grown = faces+[extra]
            native["disk"](grown,site,QQ(1)/4000)
            assert any(n==2 for pt in set(sum(grown,()))
                       for _,n in native["repr_gaps"](native["vacancies"](grown,pt)))
print("48 native centers verified; six-face shortening witness and bounded period screen verified")
```

## Decision checkpoint

**Pending allocation for the next reviewer.** Consider freeing the hexagon side that caused the unavoidable 36° tip. At $t=1,\delta=1/1000$ retain P and change Q's lengths to $(1,b',g,g,c',b')$, solving its two real closure equations for $b',c'$. The three central full seams still have lengths $b',g,1$. Use Q5 direct at the unit tip, then Q4 direct in the 72° wedge at the adjacent P0, as in slot 016. On the shared ray from P0 toward P4 the old Q4 flank had length 1 and ended too soon. The proposed flank has length $g$, matching P's flank exactly. Its intended 144° and 108° corners leave a fillable 108°. The first discriminator is to place a native 108° corner there while completing the neighboring end of the $c'$ flank in the same packing. Check closure, actual endpoint orders and separation first. A simultaneous interior warrants a competing-period test; a terminal wedge or collision exhausts only the hands and incidence actually tested. This metric change is untested.

The changed-word equality and reverse order remain on hold. Their first discriminators are the merged-tip star and the first overhang under reversal. For changed-word $t\ne1$ strict shortening, the compulsory-center test can be run with $g=t+\phi\delta$ and $d=\phi(t+\delta)+1-\phi$; a surviving seed needs a simultaneous native interior. The older angle word has a periodic equality chamber and both prescribed strict orders have failed. A distinct old-word contact needs a surviving far-end placement before further work. These branches received no slot 017 time allocation.

**Single 15-minute allocation, slot 017.** Primary Sol was assigned the compulsory Q2 center at the changed sample. A surviving interior triggered exact frontier and period tests. Exhaustion of every compulsory center triggered verification and closure. The independent family test meets that stop on the whole $t=1,\ 0<\delta<1$ line. The opportunity cost was deferring equality, reversal and changes to other side lengths. The slot closes with its original allocation. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-017)
