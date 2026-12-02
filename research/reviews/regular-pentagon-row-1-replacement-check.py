"""Independent native-coordinate replay of the row-1 patch and its cell."""
from collections import Counter
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
HERE = Path(__file__).resolve().parents[1]
CERT = HERE / 'certificates' / 'regular-pentagon-row-1-replacement.json'


def decode(c):
    return K(list(map(QQ, c)))


def det(u, v):
    x = u.conjugate()*v
    return (x-x.conjugate())*(-z**5)/2


@cache
def sign(x):
    return AA(x).sign()


def sides(p):
    return list(zip(p, p[1:]+p[:1]))


def area(p):
    return sum(det(a,b) for a,b in sides(p))/2


P = tuple(map(K, (0, 1, 1+z**4, z**2+z**6, z**6)))
Q = tuple(map(K, (0, 1,
    (8-z**2+4*z**4-2*z**6)/5,
    (-2+9*z**2+4*z**4+3*z**6)/5,
    (-2+4*z**2+4*z**4+3*z**6)/5,
    (-2+4*z**2-z**4+3*z**6)/5)))
native = P, Q

row = json.loads((HERE / 'certificates' / 'regular-pentagon-three-length-second-coronas.json').read_text())[0]
assert row['angle_word'] == [5,9,5,4,8,9]
assert row['length_classes'] == [0,1,2,0,0,1]
heads = (0,1,6,12,14,15)
lengths = [(b-a)/z**h for (a,b), h in zip(sides(Q), heads)]
assert all(x == x.conjugate() and sign(x) > 0 for x in lengths)
assert lengths == [K(1), lengths[1], lengths[2], K(1), K(1), lengths[1]]
assert len(set(lengths)) == 3
assert det(z+z**15, z**6)   # unique solution of the two-vector closure equation
assert all(b-a == z**(4*j) for j,(a,b) in enumerate(sides(P)))
for shape in native:
    assert all(sign(det(b-a,v-a)) > 0 for a,b in sides(shape)
               for v in shape if v not in (a,b))


def reconstruct(poses):
    patch = [P]
    for species, mirror, h, parent, corner, own, slide in poses:
        assert slide is None
        shape = native[species]
        if mirror:
            shape = tuple(v.conjugate() for v in shape[::-1])
        anchor = patch[parent][corner] - z**h*shape[own]
        patch.append(tuple(anchor+z**h*v for v in shape))
    return patch


def axes(p):
    return tuple(b-a for a,b in sides(p))


def projection(p, d):
    vals = [AA(det(d,v)) for v in p]
    return min(vals),max(vals)


def separate(p,q):
    for d in axes(p)+axes(q):
        a,b = projection(p,d)
        c,e = projection(q,d)
        if b <= c or e <= a:
            return True
    return False


def boundary(patch):
    answer = set()
    for i, tile in enumerate(patch):
        for a,b in sides(tile):
            d = b-a
            cover = []
            for j, other in enumerate(patch):
                if i == j:
                    continue
                for c,e in sides(other):
                    if det(d,c-a) or det(d,e-a) or sign((e-c)/d) >= 0:
                        continue
                    lo,hi = max(K(0),(e-a)/d,key=AA),min(K(1),(c-a)/d,key=AA)
                    if sign(hi-lo) > 0:
                        cover.append((lo,hi))
            end = K(0)
            for lo,hi in sorted(cover,key=lambda pair: AA(pair[0])):
                assert sign(lo-end) >= 0
                if lo != end:
                    answer.add((a+end*d,a+lo*d))
                end = hi
            if end != 1:
                answer.add((a+end*d,b))
    return answer


def meet_segment(tile,a,b):
    lo,hi = AA(0),AA(1)
    for c,e in sides(tile):
        f,slope = AA(det(e-c,a-c)), AA(det(e-c,b-a))
        if slope > 0:
            lo = max(lo,-f/slope)
        elif slope < 0:
            hi = min(hi,-f/slope)
        elif f < 0:
            return False
    return lo <= hi


def sector(tile, v):
    active = []
    for a,b in sides(tile):
        s = sign(det(b-a,v-a))
        if s < 0:
            return 0
        if not s:
            active.append(b-a)
    return sum(1 << j for j in range(20)
               if all(sign(det(d,z**j*(1+z))) > 0 for d in active))


def mask(patch,v):
    result = 0
    for t in patch:
        s = sector(t,v)
        assert not result & s
        result |= s
    return result


def shift(tile, v):
    return tuple(x+v for x in tile)


data = json.loads(CERT.read_text())
assert data['poses'][:2] == [[1,False,18,0,1,3,None],[0,False,6,0,0,0,None]]
patch = reconstruct(data['poses'])
assert len(patch) == 11 and Counter(map(len,patch)) == {5:4,6:7}
assert all(separate(a,b) for a,b in combinations(patch,2))
assert patch[1][3:5] == (P[1],P[0])
assert patch[2][:2] == (P[0],P[4])
assert patch[1][4:6] == (patch[2][0],patch[2][4])
rim = boundary(patch)
assert len(rim) == 22
assert rim == {(decode(a),decode(b)) for a,b in data['boundary']}
assert all(not meet_segment(tile,a,b) for a,b in rim for tile in patch[:3])
vertices = {v for t in patch for v in t if any(sector(q,v) for q in patch[:3])}
assert all(mask(patch,v) == (1 << 20)-1 for v in vertices)
assert {P[0],P[1],P[4],patch[1][5]} <= vertices

cell = data['cell']
assert cell['indices'] == [0,1,2,3]
parts = [patch[j] for j in cell['indices']]
u,v = map(decode,(cell['u'],cell['v']))
assert u == -2+2*z**2-2*z**4+3*z**6
assert v == (-2-11*z**2-z**4-7*z**6)/5
for d in (u,v):
    assert any(frozenset(shift(a,d)) == frozenset(b) or frozenset(shift(a,-d)) == frozenset(b)
               for a,b in combinations(patch,2) if len(a)==len(b))
cov = det(u,v)
assert cov and abs(AA(cov)) == AA(sum(map(area,parts)))
assert abs(AA(cov)) == AA((-56*z**7+37*z**5-18*z**3+74*z)/10)


def lattice_box(tile):
    x = [AA(det(w,v)/cov) for w in tile]
    y = [AA(det(u,w)/cov) for w in tile]
    return (min(x),max(x)),(min(y),max(y))


def shifts(i,j,boxes):
    return product(*(range(int((lo-hi2).ceil()),int((hi-lo2).floor())+1)
                     for (lo,hi),(lo2,hi2) in zip(boxes[i],boxes[j])))


boxes = list(map(lattice_box,parts))
tests = 0
for i,j in product(range(len(parts)),repeat=2):
    for m,n in shifts(i,j,boxes):
        if i==j and m==n==0:
            continue
        moved = shift(parts[j],m*u+n*v)
        assert separate(parts[i],moved)
        tests += 1

# Test every quotient class of the buried patch against the cell.
extended = []
for k,tile in enumerate(patch):
    cx = sum(tile,K(0))/len(tile)
    good = []
    for j,part in enumerate(parts):
        if len(tile)!=len(part):
            continue
        d = cx-sum(part,K(0))/len(part)
        m,n = det(d,v)/cov,det(u,d)/cov
        if m.is_rational() and n.is_rational() and QQ(m).is_integer() and QQ(n).is_integer():
            if frozenset(tile) == frozenset(shift(part,d)):
                good.append((j,int(QQ(m)),int(QQ(n))))
    assert len(good)<=1
    extended.append(good[0] if good else None)
print('burial',len(patch),'tiles,',len(rim),'boundary intervals,',len(vertices),'saturated seed sites')
print('period',len(parts),'native tiles,',tests,'ordered lattice translate tests, area',AA(abs(AA(cov))))
print('buried patch fold',extended)
