"""Independent native-endpoint, clearance and prescribed fan-tree replay."""
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
rays = [z**j for j in range(20)]
radius = QQ(1)/10


@cache
def wedge(a, b):
    c = a.conjugate()*b
    return (c-c.conjugate())/(2*z**5)


@cache
def sign(a):
    return int(AA(a).sign())


@cache
def heading(d):
    return next(i for i, ray in enumerate(rays) if not wedge(ray,d) and sign(d/ray) > 0)


def native(lengths, hs):
    vertices = [K(0)]
    for l,h in zip(lengths,hs):
        assert sign(l) > 0
        vertices.append(vertices[-1]+l*rays[h])
    assert not vertices.pop()
    return tuple(vertices)


def polygons(e):
    v = 1+z**4-z**6
    U, V = z+z**15, z**10
    R = 1+(1+e)*z**2+z**4
    b = -wedge(R,V)/wedge(U,V)
    c = -wedge(U,R)/wedge(U,V)
    return (native((1,1+e,1+e,1,1+e*v), (0,4,8,12,16)),
            native((1,b,1+e,1,c,b), (0,1,2,4,10,15)))


def reverse(f):
    return tuple(w.conjugate() for w in f[::-1])


def place(f,h,k,site):
    return tuple(site+rays[h%20]*(w-f[k]) for w in f)


def seed(P,Q):
    q = place(Q,6,3,P[1])
    p = place(P,10,2,P[1])
    r = place(reverse(Q),2,5,q[2])
    s = place(P,16,0,q[1])
    return P,q,p,r,s


@cache
def edges(f):
    return tuple((w, f[(k+1)%len(f)]-w) for k,w in enumerate(f))


@cache
def support(patch_f, other):
    for a,d in edges(patch_f):
        if all(sign(wedge(d,w-a)) <= 0 for w in other):
            return True
    return False


def fits(f, g):
    return support(f,g) or support(g,f)


def prove_segment(old, new):
    # Directions of every marked edge are constant on the interpolating
    # segment. Every comparison below is affine when using its unit ray.
    for f,g in zip(old,new):
        for (a,d),(b,e) in zip(edges(f),edges(g)):
            h = heading(d)
            assert h == heading(e)
            for x,y in zip(f,g):
                expected = 0 if x in (a,a+d) else 1
                assert sign(wedge(rays[h],x-a)) == expected
                assert sign(wedge(rays[h],y-b)) == expected
    for (f,g),(ff,gg) in zip(combinations(old,2), combinations(new,2)):
        assert any(
            all(sign(wedge(rays[heading(d)],w-a)) <= 0 and
                sign(wedge(rays[heading(d)],v-b)) <= 0 for w,v in zip(q,qq))
            for p,q,pp,qq in ((f,g,ff,gg),(g,f,gg,ff))
            for (a,d),(b,_) in zip(edges(p),edges(pp)))
    for i, (f,ff) in enumerate(zip(old,new)):
        for j, (g,gg) in enumerate(zip(old,new)):
            if i == j:
                continue
            for w,v in zip(f,ff):
                ds = [(wedge(rays[heading(d)],w-a), wedge(rays[heading(d)],v-b))
                      for (a,d),(b,_) in zip(edges(g),edges(gg))]
                if min(sign(x) for x,_ in ds) < 0:
                    assert any(sign(x) < 0 and sign(y) < 0 for x,y in ds)
                else:
                    assert all(sign(x) == sign(y) for x,y in ds)


@cache
def at(f,w):
    if w in f:
        k = f.index(w)
        a,b = heading(f[(k+1)%len(f)]-w),heading(f[k-1]-w)
        return frozenset((a+j)%20 for j in range((b-a)%20))
    for a,d in edges(f):
        if sign(wedge(d,w-a)) < 0:
            return frozenset()
    for a,d in edges(f):
        if not wedge(d,w-a):
            h = heading(d)
            return frozenset((h+j)%20 for j in range(10))
    return frozenset(range(20))


def uncovered(faces,w):
    occupied = set()
    for f in faces:
        sectors = at(f,w)
        assert not occupied.intersection(sectors)
        occupied.update(sectors)
    return {(h,next(j for j in range(1,21) if (h+j)%20 in occupied))
            for h in range(20) if h not in occupied and (h-1)%20 in occupied}


def verify_disks(faces):
    for w in faces[1][1:3]:
        assert not uncovered(faces,w)
        for f in faces:
            if at(f,w):
                for a,d in edges(f):
                    clearance = wedge(rays[heading(d)], w-a)
                    assert not clearance or sign(clearance-radius) > 0


def word_catalogue(P,Q):
    shapes = ((P,reverse(P)),(Q,reverse(Q)))
    words = {}
    for species, pair in enumerate(shapes):
        for mirror, f in enumerate(pair):
            for k, (a,d) in enumerate(edges(f)):
                h = heading(d)
                n = (heading(f[k-1]-a)-h)%20
                words.setdefault(n, []).append((species,mirror,k,h,f))
    assert set(words) == {4,5,6,8,9}
    return words


def full_fans(faces, word, w, h, n):
    if not n:
        yield ()
    for k in sorted(word):
        if k > n:
            continue
        for species,mirror,j,start,native_face in word[k]:
            g = place(native_face,h-start,j,w)
            if all(fits(f,g) for f in faces):
                item = (species,mirror,j,start,h%20)
                for rest in full_fans(faces+(g,),word,w,h+k,n-k):
                    yield ((item,g),)+rest


@cache
def corner_sum(n):
    return n == 0 or any(a <= n and corner_sum(n-a) for a in (4,5,6,8,9))


def native_area(f):
    return sum(wedge(a,d) for a,d in edges(f))/2


def check_cell(reps, u, v):
    d = wedge(u,v)
    total = sum(map(native_area,reps))
    assert sign(total) > 0 and d in (total,-total)
    bounds = []
    for f in reps:
        uv = [(AA(wedge(w,v)/d), AA(wedge(u,w)/d)) for w in f]
        bounds.append(tuple((min(c),max(c)) for c in zip(*uv)))
    comparisons = 0
    contacts = []
    for i, f in enumerate(reps):
        neighbors = []
        for j, g in enumerate(reps):
            ranges = [range((lo-bhi).ceil(), (hi-blo).floor()+1)
                      for (lo,hi),(blo,bhi) in zip(bounds[i],bounds[j])]
            for m,n in product(*ranges):
                if (i,0,0) == (j,m,n):
                    continue
                moved = tuple(w+m*u+n*v for w in g)
                assert fits(f,moved), (i,j,m,n)
                comparisons += 1
                neighbors.append((j,m,n,moved))
        for k, (a,ab) in enumerate(edges(f)):
            axis = rays[heading(ab)]
            pieces = []
            for j,m,n,g in neighbors:
                for l, (c,cd) in enumerate(edges(g)):
                    if wedge(ab,cd) or wedge(ab,c-a) or heading(cd) == heading(ab):
                        continue
                    left = max(AA(0),AA((c+cd-a)/axis))
                    right = min(AA(ab/axis),AA((c-a)/axis))
                    if left < right:
                        pieces.append((left,right,j,l,m,n))
            end = 0
            for left,right,*_ in sorted(pieces):
                assert left == end
                end = right
            assert end == AA(ab/axis)
            contacts.append((i,k,len(pieces)))
    print("determinant",d,"area sum",total)
    print("ordered comparisons",comparisons,"directed sides",len(contacts),
          "intervals",sum(v for _,_,v in contacts))
    print("split sides (representative indices)",[(i,k,n) for i,k,n in contacts if n > 1])
    assert comparisons == 60 and len(contacts) == 44


P0,Q0 = polygons(QQ(0))
P,Q = polygons(QQ(1)/1000)
old, new = seed(P0,Q0),seed(P,Q)
prove_segment(old,new)
verify_disks(old)
verify_disks(new)
# Independently join the old face-6 endpoint at old face-3 vertex 1.
six = place(P0,2,0,old[3][1])
assert old[3][2] == six[4]
assert new[3][2] != place(P,2,0,new[3][1])[4]
assert new[1][3] == new[0][1] and new[1][4] == new[0][0]
certificate = Path(__file__).parents[1]/"certificates"/"row-three-fixed-heading-deformation-cell.json"
data = json.loads(certificate.read_text())
assert QQ(data["epsilon"]) == QQ(1)/1000
first = new[4][4]
assert (18,4) in uncovered(new,first)
first_fans = list(full_fans(new,word_catalogue(P,Q),first,18,4))
assert {fan[0][0] for fan in first_fans} == {(1,0,4,10,18),(1,1,1,6,18)}
plain = next(fan[0][1] for fan in first_fans if fan[0][0][1] == 0)
assert (0,2) in uncovered(new+(plain,),plain[3]) and not corner_sum(2)
grown = new
for item in data["growth"]:
    i,k = item["site"]
    w = grown[i][k]
    heading0,n = item["gap"]
    assert (heading0,n) in uncovered(grown,w) and not corner_sum(n-10)
    species,mirror,j,h = item["pose"]
    f = (P,Q)[species]
    if mirror:
        f = reverse(f)
    addition = place(f,h,j,w)
    assert at(addition,w) == frozenset((heading0+t)%20 for t in range(n))
    assert all(fits(g,addition) for g in grown)
    grown += (addition,)
    assert not uncovered(grown,w)
uids = data["representatives"]
assert len(grown) == 11 and uids[:5] == list(range(5))
reps = tuple(grown[i] for i in uids)
assert sorted(map(len,reps)) == [5]*4+[6]*4
u,v = (K([QQ(x) for x in row]) for row in data["periods"])
check_cell(reps,u,v)
print("independent affine segment, both fan disks, lost native endpoint and periodic cell verified")
