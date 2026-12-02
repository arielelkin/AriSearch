"""Directed-length obstruction accepting all edge-interior alternatives."""

import json
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

from sage.all import AA, QQ, CyclotomicField

F = CyclotomicField(20)
z = F.gen()
e = QQ(1)/4
half = QQ(1)/2
H = ((0,4,8,12,15),(0,4,8,11,17,18))
W = tuple(tuple(10-(h-hs[i-1])%20 for i,h in enumerate(hs)) for hs in H)

def close(f,g,r):
    den = f*g.conjugate()-f.conjugate()*g
    return ((r.conjugate()*g-r*g.conjugate())/den,
            (r*f.conjugate()-r.conjugate()*f)/den)

a,u = close(1+z**15,z**12,e*z**4+half*z**8)
x,y = close(F(1),z**4,z**8+z**11+half*z**17+(1+e)*z**18)
L = ((a,e,half,u,a),(x,y,1,1,half,1+e))
for hs,ls in zip(H,L):
    assert sum(z**h*l for h,l in zip(hs,ls))==0
    assert min(map(AA,ls))>0

C = {w:tuple((s,i,d) for s,ws in enumerate(W) for i,v in enumerate(ws)
            if v==w for d in (1,-1)) for w in range(4,10)}

@cache
def fans(n):
    if n==0:
        return ((),)
    return tuple((w,)+tail for w in (*C,10) if w<=n for tail in fans(n-w))

def flank(c,clockwise=False):
    s,i,d=c
    if clockwise:
        d=-d
    j=(i+d)%len(W[s])
    return F(L[s][i if d==1 else j]),(s,j,d)

def angle(c):
    return W[c[0]][c[1]]

@cache
def cmp(n):
    return AA(n).sign()

def joint(left,right):
    l,c=left
    r,d=right
    order=cmp(l-r)
    if order<0:
        return 10-angle(c),flank(c),(r-l,d)
    if order>0:
        return 10-angle(d),(l-r,c),flank(d)
    return 20-angle(c)-angle(d),flank(c),flank(d)

@cache
def extend(state,depth):
    width,l,r=state
    words=fans(width)
    if width==0 or depth==0 or any(10 in w for w in words):
        return bool(words)
    for w in words:
        for cs in product(*(C[b] for b in w)):
            left=(l,*(flank(c,True) for c in cs))
            right=(*(flank(c) for c in cs),r)
            if all(extend(joint(f,g),depth-1) for f,g in zip(left,right)):
                return True
    return False

def label(c):
    s,i,d=c
    return f"{'PQ'[s]}{i}{'D' if d==1 else 'R'}"

def companion():
    host=(1,5,1)
    left,right,other=host,(1,4,1),(1,3,-1)
    assert all(extend(joint(flank(l,True),flank(r)),2)
               for l,r in ((left,right),(right,other)))
    width,l,r=joint(flank(other,True),flank(left))
    assert width==6
    assert cmp(a-half/2)>0 and cmp(a-u)>0
    expected=[(4,2),(5,6),(5,6),(4,2),(3,2),(5,3),
              (1,2),(2,2),(1,2),(1,2)]
    for c,expected_widths in zip(C[6],expected,strict=True):
        first=joint(l,flank(c))
        last=joint(flank(c,True),r)
        assert (first[0],last[0])==expected_widths
        if expected_widths==(5,6):
            w,f,g=first
            assert w==5
            if label(c)=="P1R":
                assert (f[0],g[0],angle(f[1]),angle(g[1]))==(half-a,a,9,7)
            else:
                assert (f[0],g[0],angle(f[1]),angle(g[1]))==(1+e,u,8,7)
            widths=[(joint(f,flank(t))[0],joint(flank(t,True),g)[0]) for t in C[w]]
            assert widths == ([(1,6),(1,7)] if label(c)=="P1R" else [(4,3),(3,3)])
    print("verified companion endpoint tables at A")

def verify():
    host=(1,5,1)
    totals=Counter()
    for w in fans(11):
        assert len(w)==2 and 10 not in w
        for others in product(*(C[b] for b in w)):
            cs=(host,*others)
            ends=tuple(joint(flank(l,True),flank(r))
                       for l,r in zip(cs,cs[1:]+cs[:1]))
            loss=next((d for d in range(3)
                       if not all(extend(j,d) for j in ends)),None)
            totals[loss]+=1
            if loss is None or loss>0:
                print(tuple(map(label,cs)), "rays 9, next, 0",
                      tuple(j[0] for j in ends),"loss",loss)
    assert totals == {0:44,1:10,2:2}
    print("first losing depths",dict(totals))
    return totals

def certificate():
    parent = Path(__file__).resolve().parents[1]
    bitset = run_path(str(parent / "reviews/mixed-angle-q5-flanks.py"))
    # Rebuild polygons in the independent half-plane implementation,
    # substituting the lengths solved independently above.
    V = bitset["V"]
    for i,kind in enumerate("PQ"):
        bitset["L"][kind] = L[i]
        V[kind] = bitset["native"](kind)
    face, cones, cuts, side, inspect = (
        bitset[key] for key in ("face","cones","cuts","side","inspect"))
    full = bitset["all_sectors"]
    path = parent / "certificates/mixed-angle-matched-pentagon-flank.json"
    data = json.loads(path.read_text())
    r = QQ(data["disk_radius"])

    def decode(coefficients):
        return sum((QQ(c)*z**i for i,c in enumerate(coefficients)),F(0))

    def tile(spec):
        name,h,at = spec
        return face((name[0],int(name[1]),1 if name[2]=="D" else -1),h,decode(at))

    def gap(tiles,where):
        covered = 0
        for t in tiles:
            sector = cones(t,where)
            assert not covered&sector
            covered |= sector
        return set(cuts(full ^ covered))

    def patch(record):
        tiles = tuple(map(tile,record["faces"]))
        for f,g in combinations(tiles,2):
            assert (any(all(side(q-p,h)<=0 for q,_ in g) for p,h in f) or
                    any(all(side(q-p,h)<=0 for q,_ in f) for p,h in g))
        for where in map(decode,record.get("disks",[])):
            assert gap(tiles,where)==set()
            for f in tiles:
                if not cones(f,where):
                    continue
                for p,h in f:
                    q = (where-p)/z**h
                    height = (q-q.conjugate())/(2*z**5)
                    assert height==0 or AA(height)>r
        if "gap" in record:
            where,h,w = record["gap"]
            assert (h,w) in gap(tiles,decode(where)) and not fans(w)
        return tiles

    prescribed = data["prescribed"]
    C = z**13
    D = C+a*z**10
    E = D+a*z**15
    prefix = patch(prescribed["prefix"])
    assert decode(prescribed["matched_point"])==E
    assert gap(prefix,D)==set() and gap(prefix,E)=={(12,7)}
    for result in prescribed["fills"]:
        assert result["pack"] and result["counts"]=={
            "six disks":40,"angular obstruction":32,"eligible":8}
        patch(result["sample"])

    positives = data["positive_patches"]
    assert len(positives)==32
    assert len({tuple((n,h,tuple(s)) for n,h,s in p["faces"]) for p in positives})==32
    assert Counter((p["faces"][5][0],p["faces"][6][0]) for p in positives)=={
        (f,g):4 for f,g in product(("P4D","P4R","Q3D","Q3R"),("P1R","P2D"))}
    for record in positives:
        assert len(record["faces"])==8
        assert set(map(decode,record["disks"]))=={0,1,z**9/2,C,D,E}
        assert inspect(patch(record))[0]=="expand"
    for record in data["deepest_patches"]:
        assert len(record["faces"])==6 and len(record["disks"])==4
        assert inspect(patch(record))[0]=="expand"
    for record in data["prescribed_terminal_examples"]+data["terminals"]:
        patch(record)
    print("verified exact faces, positive disks and stored terminal sectors")

    def cross(p,q):
        val = p.conjugate()*q
        return (val-val.conjugate())/(2*z**5)

    areas = {s:sum(cross(p,q) for p,q in zip(v,v[1:]+v[:1]))/2 for s,v in V.items()}

    def motions(specs):
        copies = []
        for name,h,at in specs:
            s,i,d = name
            i = int(i)
            f = d=="R"
            pts = V[s]
            p,q = (pts[j%len(pts)] for j in (i,i+(-1 if f else 1)))
            if f:
                p,q=p.conjugate(),q.conjugate()
            edge = q-p
            alpha = z**h * L["PQ".index(s)][(i-1)%len(pts) if f else i]/edge
            copies.append((s,f,alpha,decode(at)-alpha*p))
        groups = defaultdict(set)
        groups[False,F(1)].add(F(0))
        for (s,f,a0,b0),(t,g,a1,b1) in product(copies,repeat=2):
            if s!=t:
                continue
            if f!=g:
                a0,b0=a0.conjugate(),b0.conjugate()
            linear=a1/a0
            groups[f!=g,linear].add(b1-linear*b0)
        shifts=set()
        for (reflected,linear),offsets in groups.items():
            shifts.update(b-c for b,c in combinations(offsets,2))
            if reflected:
                shifts.update(b+linear*b.conjugate() for b in offsets)
        shifts.discard(F(0))
        return {frozenset((v,-v)) for v in shifts}

    stats = Counter()
    for record in positives+data["deepest_patches"]:
        specs = record["faces"]
        counts = Counter(n[0] for n,_,_ in specs)
        allowed = {i*areas["P"]+j*areas["Q"]
                   for i,j in product(range(counts["P"]+1),range(counts["Q"]+1))
                   if i+j}
        shifts = tuple(next(iter(pair)) for pair in motions(specs))
        for u,v in combinations(shifts,2):
            stats["bases"]+=1
            if cross(u,v) in allowed or cross(v,u) in allowed:
                stats["basis area"]+=1
        for u in shifts:
            stats["shifts"]+=1
            # A canonical orbit key uses the x-coordinate after dividing
            # by the complex period. Use the minimum over vertices so
            # the result is independent of native starting labels.
            unique = {}
            heights=[]
            for spec in specs:
                poly = tuple(p for p,_ in tile(spec))
                quot = [(p/u+(p/u).conjugate())/2 for p in poly]
                n = AA(min(quot,key=AA)).floor()
                unique[frozenset(p-n*u for p in poly)]=spec[0][0]
                heights.extend(cross(u,p) for p in poly)
            if sum(areas[k] for k in unique.values())==max(heights,key=AA)-min(heights,key=AA):
                stats["strip area"]+=1
    print("independent period area filters",dict(stats))
    assert data["period_screen"]["rank_one"] == {"shifts":stats["shifts"]}
    assert data["period_screen"]["rank_two"] == {"bases":stats["bases"]}
    assert stats["basis area"]==stats["strip area"]==0

if __name__=="__main__":
    verify()
    companion()
    certificate()
