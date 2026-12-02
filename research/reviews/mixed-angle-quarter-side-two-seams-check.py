"""Independent directed-length exclusion and support-based witness checks."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path
from runpy import run_path
import sys

from sage.all import AA, QQ, CyclotomicField

F = CyclotomicField(20)
z = F.gen()
b = QQ(1)/4
H = {"P": (0,4,8,12,15), "Q": (0,4,8,11,17,18)}
W = {s: tuple(10-(h-hs[i-1])%20 for i,h in enumerate(hs))
     for s,hs in H.items()}

def solve(f,g,r):
    # Solve f*l + g*m = -r together with the conjugate equation.
    den = f*g.conjugate()-f.conjugate()*g
    return ((r.conjugate()*g-r*g.conjugate())/den,
            (r*f.conjugate()-r.conjugate()*f)/den)

a,e = solve(1+z**12+z**15,z**4,b*z**8)
x,y = solve(F(1),z**4,z**8+z**11+b*z**17+(1+e)*z**18)
L = {"P":(a,e,b,a,a),"Q":(x,y,1,1,b,1+e)}
for shape, hs in H.items():
    ls = L[shape]
    assert all(AA(l)>0 for l in ls)
    assert sum(z**h*l for h,l in zip(hs,ls))==0

length = {s:tuple(map(AA,ls)) for s,ls in L.items()}
corners = {w:tuple((s,i,d) for s,ws in W.items() for i,k in enumerate(ws)
                   if k==w for d in (1,-1)) for w in range(4,10)}

@cache
def fans(n):
    if n==0:
        return ((),)
    return tuple((w,)+tail for w in (*corners,10) if w<=n for tail in fans(n-w))

def flank(c,direction):
    s,i,d = c
    d *= direction
    j = (i+d)%len(W[s])
    return length[s][i if d==1 else j],(s,j,d)

def angle(c):
    return W[c[0]][c[1]]

def first_endpoint(left,right):
    l,c = left
    r,d = right
    if l<r:
        return 10-angle(c),flank(c,1),(r-l,d)
    if l>r:
        return 10-angle(d),(l-r,c),flank(d,1)
    return 20-angle(c)-angle(d),flank(c,1),flank(d,1)

@cache
def survives(state,depth):
    width, l, r = state
    words = fans(width)
    # A whole branch containing a straight sector survives unconditionally.
    if width==0 or depth==0 or any(10 in w for w in words):
        return bool(words)
    for word in words:
        for cs in product(*(corners[w] for w in word)):
            incoming = (l,*(flank(c,-1) for c in cs))
            outgoing = (*(flank(c,1) for c in cs),r)
            if all(survives(first_endpoint(f,g),depth-1)
                   for f,g in zip(incoming,outgoing)):
                return True
    return False

def label(c):
    s,i,d = c
    return f"{s}{i}{'D' if d==1 else 'R'}"

def verify_census():
    assert set(fans(11))=={(4,7),(7,4),(5,6),(6,5)}
    by_word = defaultdict(Counter)
    last = []
    for word in fans(11):
        for other in product(*(corners[w] for w in word)):
            cs = (("Q",5,1),*other)
            states = [first_endpoint(flank(cs[i-1],-1),flank(c,1))
                      for i,c in enumerate(cs)]
            losses = tuple(next((depth for depth in range(4) if not survives(j,depth)),4)
                           for j in states)
            labels = tuple(map(label,cs))
            by_word[word][min(losses)] += 1
            if min(losses)>=2:
                last.append((labels,losses))
    totals = sum(by_word.values(),Counter())
    assert totals=={0:39,1:15,2:1,3:1}
    print("first losing depths",dict(totals),"by angle word",
          {k:dict(v) for k,v in by_word.items()})
    print("late stars and individual losses on rays 0, 9 and third ray",last)
    # A pentagon-only star at any 6-unit corner uses exactly two 7s.
    assert [(i,j,k,l) for i,j,k,l in product(range(4),repeat=4)
            if 5*i+6*j+7*k+10*l==14]==[(0,0,2,0)]

def decode(items):
    return sum((QQ(c)*z**i for i,c in enumerate(items)),F(0))

def determinant(p,q):
    u = p.conjugate()*q
    return (u-u.conjugate())/(2*z**5)

def verify_certificate(path):
    bitset = run_path(str(Path(__file__).with_name("mixed-angle-q5-flanks.py")))
    for k in H:
        bitset["L"][k] = L[k]
        bitset["V"][k] = bitset["native"](k)
    face, cones, cuts, side = (bitset[k] for k in ("face","cones","cuts","side"))
    all_sectors = bitset["all_sectors"]
    data = json.loads(path.read_text())
    r = QQ(data["disk_radius"])
    assert {k:tuple(map(decode,ls)) for k,ls in data["lengths"].items()}==L

    def tile(spec):
        name,h,at = spec
        s,i,d = name
        return face((s,int(i),1 if d=="D" else -1),h,decode(at))

    def sector(tiles,p):
        occupied = 0
        for t in tiles:
            c = cones(t,p)
            assert not (c & occupied)
            occupied |= c
        return tuple(cuts(all_sectors ^ occupied))

    def verify_patch(rec):
        tiles = tuple(map(tile,rec["faces"]))
        for f,g in combinations(tiles,2):
            assert any(all(side(q-p,h)<=0 for q,_ in second)
                       for first,second in ((f,g),(g,f)) for p,h in first)
        for p in map(decode,rec["disks"]):
            assert not sector(tiles,p)
            for t in tiles:
                if cones(t,p):
                    for q,h in t:
                        height = determinant(z**h,p-q)
                        assert height==0 or AA(height)>r
        if "exposed" in rec:
            front = {p:sector(tiles,p) for t in tiles for p,_ in t}
            assert {p:j for p,j in front.items() if j} == {
                decode(at):tuple(map(tuple,g)) for at,g in rec["exposed"]}
        if "terminal" in rec:
            p,h,w = rec["terminal"]
            assert (h,w) in sector(tiles,decode(p)) and not fans(w)

    verify_patch(data["seed"])
    for rec in (*data["simultaneous_witnesses"].values(),*data["deepest_geometry"]):
        verify_patch(rec)
    assert not data["geometric_frontier"]
    print("verified exact strict supports, stored patches, covered disks and terminal sectors")

    def motions(specs):
        copies = []
        for name,h,at in specs:
            s,i,d = name
            i = int(i)
            f = d=="R"
            turn = z**(h+H[s][i-1]+10 if f else h-H[s][i])
            p = bitset["V"][s][i]
            copies.append((s,f,turn,decode(at)-turn*(p.conjugate() if f else p)))
        by_linear = defaultdict(set)
        by_linear[False,F(1)].add(F(0))
        for (s,f,A,B),(t,g,C,D) in product(copies,repeat=2):
            if s!=t:
                continue
            if f!=g:
                A,B = A.conjugate(),B.conjugate()
            q = C/A
            by_linear[f!=g,q].add(D-q*B)
        shifts = set()
        for (reflect,q),offsets in by_linear.items():
            shifts.update(u-v for u,v in combinations(offsets,2))
            if reflect:
                shifts.update(u+q*u.conjugate() for u in offsets)
        shifts.discard(F(0))
        return tuple({min((u,-u),key=str) for u in shifts})

    area = {s:sum(determinant(p,q) for p,q in zip(v,v[1:]+v[:1]))/2
            for s,v in bitset["V"].items()}
    stats = Counter()
    from sage.all import ComplexIntervalField
    interval = ComplexIntervalField(80)
    root = interval(z)

    @cache
    def enclosure(v):
        value = interval(0)
        for coeff in reversed(v.list()):
            value = value*root+coeff
        return value.real()

    def less(v,w):
        i,j = enclosure(v),enclosure(w)
        if i.upper()<j.lower():
            return True
        if j.upper()<=i.lower():
            return False
        return AA(v)<AA(w)

    det = cache(determinant)
    for specs in data["screened_patches"]:
        shifts = motions(specs)
        amounts = Counter(spec[0][0] for spec in specs)
        allowed = {i*area["P"]+j*area["Q"] for i,j in
                   product(range(amounts["P"]+1),range(amounts["Q"]+1)) if i+j}
        for u,v in combinations(shifts,2):
            stats["bases"]+=1
            den = det(u,v)
            if den in allowed or -den in allowed:
                stats["basis area"]+=1
        faces = [(spec[0][0],tuple(p for p,_ in tile(spec))) for spec in specs]
        points = {p for _,face in faces for p in face}
        templates = []
        for kind,vertices in faces:
            c = sum(vertices)/len(vertices)
            templates.append((kind,c,frozenset(p-c for p in vertices)))
        for u in shifts:
            stats["strips"]+=1
            k,h = next((k,h) for k,h in enumerate(u.list()) if h)
            unique = {(shape,c-(c[k]/h).floor()*u):s for s,c,shape in templates}
            heights = iter(det(u,p) for p in points)
            lo = hi = next(heights)
            for height in heights:
                if less(height,lo):
                    lo = height
                if less(hi,height):
                    hi = height
            if sum(area[s] for s in unique.values())==hi-lo:
                stats["strip area"]+=1
    print("independent period area filters",dict(stats))
    results = {"rank_one":{"shifts":stats["strips"]},"rank_two":{"bases":stats["bases"]}}
    if data["period_screen"]["rank_two"]:
        assert data["period_screen"] == results
    assert not (stats["basis area"] or stats["strip area"])
    return results

if __name__=="__main__":
    verify_census()
    if len(sys.argv)>1:
        verify_certificate(Path(sys.argv[1]))
