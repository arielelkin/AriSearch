"""Independent first-contact census with directed lengths and exact AA signs."""

import json
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField

F = CyclotomicField(20)
z = F.gen()
e = QQ(1)/1000

def close(j,k,rest):
    # Solve the complex equation together with its conjugate.
    a,b = z**j,z**k
    den = a*b.conjugate()-a.conjugate()*b
    return ((rest.conjugate()*b-rest*b.conjugate())/den,
            (rest*a.conjugate()-rest.conjugate()*a)/den)

x,y = close(0,4,z**8+z**11+z**17/2+(1+e)*z**18)
u,v = close(12,15,F(1)/2+e*z**4+z**8/2)
L = {"P": (F(1)/2,e,F(1)/2,u,v), "Q": (x,y,F(1),F(1),F(1)/2,1+e)}
E = {s: tuple(map(AA,v)) for s,v in L.items()}
W = {"P": (5,6,6,6,7), "Q": (8,6,6,7,4,9)}
H = {"P": (0,4,8,12,15), "Q": (0,4,8,11,17,18)}
C = {j: tuple((s,i,d) for s,w in W.items() for i,m in enumerate(w)
              if m==j for d in (1,-1)) for j in (4,5,6,7,8,9)}

@cache
def fans(n):
    if n==0:
        return ((),)
    return tuple((j,)+tail for j in (*C,10) if j<=n for tail in fans(n-j))

def rays(corner,outward):
    s,i,d = corner
    if not outward:
        d = -d
    j = (i+d) % len(W[s])
    return E[s][i if d==1 else j],W[s][j]

def widths(left,right):
    a,p = rays(left,False)
    b,q = rays(right,True)
    if a==b:
        return 20-p-q
    return 10-(p if a<b else q)

def label(c):
    return f"{c[0]}{c[1]}{'D' if c[2]==1 else 'R'}"

def verify():
    for s,hs in H.items():
        assert W[s] == tuple(10-(h-hs[i-1])%20 for i,h in enumerate(hs))
        assert min(E[s])>0
    assert e < min(E["P"][3:5])
    assert 0 < E["P"][4]-e < QQ(1)/2
    assert set(fans(11)) == {(4,7),(7,4),(5,6),(6,5)}
    host = ("Q",5,1)
    result = Counter()
    for word in sorted(fans(11)):
        for two in product(*(C[j] for j in word)):
            star = (host,*two)
            # Rays starting at 0, 9 and 9+word[0] in this order.
            front = tuple(widths(star[i-1],s) for i,s in enumerate(star))
            eligible = all(fans(w) for w in front)
            if eligible:
                print(tuple(map(label,star)),front)
            result[word,eligible]+=1
    assert result == {((4,7),True):6,((4,7),False):2,
                      ((5,6),True):2,((5,6),False):18,
                      ((6,5),True):2,((6,5),False):18,((7,4),False):8}
    # A P-only sector 6 compels (6,7,7). Both placements next to
    # the short P[1] side have the same terminal 4-sector.
    complements = [(a,b,c,d) for a,b,c,d in product(range(4),repeat=4)
                   if 6+5*a+6*b+7*c+10*d==20]
    assert complements == [(0,0,2,0)]
    for hand in (1,-1):
        p7=("P",4,hand)
        assert widths(p7,("P",1,1)) == 4  # ray P1 -> P2 is the e-side
    print("counts",dict(result),"P-only short-side gap 4")

directions = tuple(z**j for j in range(20))
all_sectors = (1<<20)-1

def mask(h,width):
    return sum(1<<((h+i)%20) for i in range(width))

@cache
def side(w,h):
    t = w/directions[h]
    # The imaginary part has the sign of t-conjugate(t) divided by i.
    return AA((t-t.conjugate())/directions[5]).sign()

def native(s):
    vertices = [F(0)]
    for h,l in zip(H[s],L[s]):
        vertices.append(vertices[-1]+directions[h]*l)
    assert vertices.pop()==0
    assert all(side(p-vertices[i],h)>0 for i,h in enumerate(H[s])
               for j,p in enumerate(vertices) if j not in (i,(i+1)%len(vertices)))
    return tuple(vertices)

V = {s:native(s) for s in H}

@cache
def face(corner,h,point):
    s,i,d = corner
    hs = H[s]
    n = len(hs)
    # List cyclically from the placed vertex with the interior to the left.
    if d==1:
        turn = h-hs[i]
        points = tuple(point+z**turn*(V[s][(i+j)%n]-V[s][i]) for j in range(n))
        heads = tuple((turn+hs[(i+j)%n])%20 for j in range(n))
    else:
        turn = h+hs[(i-1)%n]+10
        points = tuple(point+z**turn*(V[s][(i-j)%n]-V[s][i]).conjugate() for j in range(n))
        heads = tuple((turn-hs[(i-j-1)%n]+10)%20 for j in range(n))
    assert heads[0]==h
    return tuple(zip(points,heads))

@cache
def cones(tile,point):
    sector = all_sectors
    for p,h in tile:
        sign = side(point-p,h)
        if sign<0:
            return 0
        if sign==0:
            sector &= mask(h,10)
    return sector

def cuts(missing):
    assert missing!=all_sectors
    for h in range(20):
        if (missing>>h)&1 and not (missing>>((h-1)%20))&1:
            yield h,next(w for w in range(1,20) if not (missing>>((h+w)%20))&1)

def inspect(tiles):
    choices = []
    for p in dict.fromkeys(p for t in tiles for p,_ in t):
        occupied = 0
        for t in tiles:
            c = cones(t,p)
            if c&occupied:
                return "sector overlap",None
            occupied |= c
        for h,w in cuts(occupied^all_sectors):
            decompositions = fans(w)
            if not decompositions:
                return "angular gap",None
            if any(10 in fan for fan in decompositions):
                continue
            count = sum(prod(len(C[x]) for x in fan)
                        for fan in decompositions)
            choices.append((count,w,h,str(p),p))
    if choices:
        return "expand",min(choices)
    return "slide",None

def descendants(site):
    _,w,h,_,p = site
    for fan in fans(w):
        for corners in product(*(C[x] for x in fan)):
            yield tuple(face(c,(h+sum(fan[:i]))%20,p) for i,c in enumerate(corners))

def hostile(depth):
    # This sweep does not use a polygon overlap filter. It rejects only
    # a sector overlap evaluated at a patch vertex or an impossible gap.
    orders = sorted(fans(11))
    totals = Counter()
    zero = F(0)
    for word in orders:
        for cs in product(*(C[j] for j in word)):
            root = (face(("Q",5,1),0,zero),face(cs[0],9,zero),face(cs[1],9+word[0],zero))
            stack = [(root,0)]
            while stack:
                tiles,level = stack.pop()
                status,site = inspect(tiles)
                totals[level,status]+=1
                if status=="expand":
                    if level==depth:
                        print("bounded frontier",tuple(map(label,cs)),tiles)
                        continue
                    stack.extend((tiles+addition,level+1) for addition in descendants(site))
                elif status=="slide":
                    print("continuous frontier",tuple(map(label,cs)),tiles)
    print("independent recursion",dict(sorted(totals.items())))
    assert totals == {(0,"angular gap"):46,(0,"expand"):10,
                      (1,"angular gap"):18,(1,"expand"):4,
                      (2,"angular gap"):6,(2,"expand"):4,
                      (3,"angular gap"):6,(3,"expand"):2,
                      (4,"angular gap"):4}

def check_certificate(path):
    data = json.loads(path.read_text())
    r = QQ(data["disk_radius"])

    def decode(coefficients):
        return sum((QQ(c)*z**i for i,c in enumerate(coefficients)),F(0))

    def patch(specs):
        return tuple(face((label[0],int(label[1]),1 if label[2]=="D" else -1),h,
                          decode(position)) for label,h,position in specs)

    def verify_pack(tiles):
        for a,b in product(tiles,repeat=2):
            if a is b:
                continue
            assert any(all(side(q-p,h)<=0 for q,_ in b) for p,h in a) or any(
                all(side(q-p,h)<=0 for q,_ in a) for p,h in b)

    def check_disk(tiles,position):
        used = 0
        for tile in tiles:
            c = cones(tile,position)
            if not c:
                continue
            assert not used&c
            used |= c
            for point,h in tile:
                t = (position-point)/directions[h]
                distance = AA((t-t.conjugate())/(2*directions[5]))
                assert distance==0 or distance>r
        assert used==all_sectors

    first = patch(data["tied_fill_example"])
    verify_pack(first)
    assert inspect(first)[0]=="expand"
    for point in (F(0),F(1),z**9/2,z**13):
        check_disk(first,point)
    for record in data["growth_depth_three"]:
        tiles = patch(record["faces"])
        verify_pack(tiles)
        assert inspect(tiles)[0]=="expand"
        for point in map(decode,record["disk_centers"]):
            check_disk(tiles,point)
    for record in data["terminal_branches"]:
        tiles = patch(record["faces"])
        position,h,w = record["gap"]
        occupied = 0
        for tile in tiles:
            occupied |= cones(tile,decode(position))
        assert (h,w) in cuts(occupied^all_sectors) and not fans(w)
    print("verified seed representative, two deepest disk packings,",
          len(data["terminal_branches"]),"retained terminal gaps")

    def cross(a,b):
        w = a.conjugate()*b
        return (w-w.conjugate())/(2*z**5)

    def motion(spec):
        label,h,coefficients = spec
        s,i,hand = label[0],int(label[1]),label[2]
        p = decode(coefficients)
        reflected = hand=="R"
        step = -1 if reflected else 1
        a,b = V[s][i],V[s][(i+step)%len(V[s])]
        if reflected:
            a,b = a.conjugate(),b.conjugate()
        multiplier = z**h * L[s][i if step==1 else (i-1)%len(V[s])]/(b-a)
        return s,reflected,multiplier,p-multiplier*a

    def trial_bases(specs):
        rel = {(False,F(1)):{F(0)}}
        for (s,f,a,b),(t,g,c,d) in product(map(motion,specs),repeat=2):
            if s!=t:
                continue
            if f!=g:
                a,b = a.conjugate(),b.conjugate()
            q = c/a
            rel.setdefault((f!=g,q),set()).add(d-q*b)
        translations = set()
        for (reversed_hand,a),offsets in rel.items():
            translations.update(b-c for b,c in combinations(offsets,2))
            if reversed_hand:
                translations.update(b+a*b.conjugate() for b in offsets)
        translations.discard(F(0))
        shifts = {frozenset((w,-w)) for w in translations}
        return combinations((next(iter(pair)) for pair in shifts),2)

    base = data["tied_fill_example"][:4]
    trials = [base+[[a,3,(z**9/2).list()],[b,10,(z**13).list()]]
              for a,b in product(data["tied_fill_patch_labels"],repeat=2)]
    for specs in trials:
        tiles = patch(specs)
        assert len(tiles)==6 and inspect(tiles)[0]=="expand"
        verify_pack(tiles)
        for point in (F(0),F(1),z**9/2,z**13):
            check_disk(tiles,point)
    print("verified all 16 simultaneous tied-end fills")
    trials.extend(record["faces"] for record in data["growth_depth_three"])
    areas = {s:sum(cross(a,b) for a,b in zip(v,v[1:]+v[:1]))/2 for s,v in V.items()}
    checked = 0
    for specs in trials:
        counts = Counter(label[0] for label,_,_ in specs)
        allowed = {i*areas["P"]+j*areas["Q"]
                   for i,j in product(range(counts["P"]+1),range(counts["Q"]+1))
                   if i+j}
        for a,b in trial_bases(specs):
            d = cross(a,b)
            assert d not in allowed and -d not in allowed
            checked+=1
    assert data["period_screen"] == {"bases":checked} == {"bases":362}
    print("independent area rejection of all",checked,"repeated-motion bases")

if __name__=="__main__":
    verify()
    hostile(4)
    check_certificate(Path(__file__).resolve().parents[1] /
                      "certificates/mixed-angle-q5-center.json")
