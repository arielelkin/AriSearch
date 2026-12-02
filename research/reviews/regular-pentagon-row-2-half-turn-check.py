"""Reconstruct the native cell, test lattice packing and edge coverage, and verify burial."""
import argparse
from collections import Counter
import json
from itertools import product
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
CERTS = Path(__file__).resolve().parents[1] / 'certificates'
CELL = CERTS / 'regular-pentagon-row-2-half-turn.json'
COLLAR = CERTS / 'regular-pentagon-row-2-half-turn-collar.json'


def decode(coordinates):
    return K(list(map(QQ, coordinates)))


def det(u,v):
    a = u.conjugate()*v
    return (a-a.conjugate())*(-z**5)/2


def edges(polygon):
    return tuple(zip(polygon,polygon[1:]+polygon[:1]))


def area(polygon):
    return sum(det(a,b) for a,b in edges(polygon))/2


def shift(polygon, d):
    return tuple(w+d for w in polygon)


def interval(poly, axis):
    values = [AA(det(axis,w)) for w in poly]
    return min(values),max(values)


def separated(p, q, allow_boundary=True):
    for a,b in edges(p)+edges(q):
        lo,hi = interval(p,b-a)
        other_lo,other_hi = interval(q,b-a)
        if allow_boundary and (hi <= other_lo or other_hi <= lo):
            return True
        if hi < other_lo or other_hi < lo:
            return True
    return False


def native():
    P = (K(0),K(1),1+z**4,z**2+z**6,z**6)
    Q = (K(0), K(1), (6+3*z**2-2*z**4+z**6)/5,
         (6+3*z**2-2*z**4+6*z**6)/5,
         (1+8*z**2-7*z**4+11*z**6)/5,
         (1-2*z**2+3*z**4+z**6)/5)
    row = json.loads((CERTS / 'regular-pentagon-three-length-second-coronas.json').read_text())[1]
    heads = (0,1,6,8,14,15)
    assert row['angle_word'] == [10-(heads[j]-heads[j-1])%20 for j in range(6)]
    assert row['length_classes'] == [0,1,0,0,2,1]
    lengths = [(b-a)/z**h for (a,b),h in zip(edges(Q),heads)]
    assert lengths == [K(1),lengths[1],K(1),K(1),lengths[4],lengths[1]]
    assert len(set(lengths)) == 3 and all(AA(length)>0 for length in lengths)
    assert det(z+z**15,z**14)  # the two unknown side lengths are unique
    assert all(b-a == z**(4*j) for j,(a,b) in enumerate(edges(P)))
    for tile in (P,Q):
        assert all(AA(det(b-a,w-a)) > 0 for a,b in edges(tile) for w in tile if w not in (a,b))
    return P,Q


def lattice_box(poly,u,v,D):
    coordinates = [(AA(det(w,v)/D),AA(det(u,w)/D)) for w in poly]
    return tuple((min(axis),max(axis)) for axis in zip(*coordinates))


def possible_shifts(fixed,moving):
    return product(*(range(int((lo-hi2).ceil()),int((hi-lo2).floor())+1)
                     for (lo,hi),(lo2,hi2) in zip(fixed,moving)))


def edge_cover(parts, neighbors):
    counts = Counter()
    splits = []
    for i, (tile, adjacent) in enumerate(zip(parts,neighbors)):
        for j, (a,b) in enumerate(edges(tile)):
            d = b-a
            pieces = []
            for other in adjacent:
                for c,e in edges(other):
                    if det(d,c-a) or det(d,e-a) or AA((e-c)/d) >= 0:
                        continue
                    lo = max(AA(0),AA((e-a)/d))
                    hi = min(AA(1),AA((c-a)/d))
                    if lo < hi:
                        pieces.append((lo,hi))
            end = AA(0)
            for lo,hi in sorted(pieces):
                assert lo == end
                end = hi
            assert end == 1
            counts[len(pieces)] += 1
            if len(pieces) > 1:
                splits.append((i,j))
    return counts,splits


def collar(parts,u,v,D,boxes):
    # The seed is strictly inside the rectangle, with 1/10 clearance in
    # either coordinate. Use exact field comparisons for its four extrema.
    vertices = [w for p in parts[:3] for w in p]
    x = [(w+w.conjugate())/2 for w in vertices]
    y = [det(K(1),w) for w in vertices]
    margin = QQ(1)/10
    a,b = min(x,key=AA)-margin,max(x,key=AA)+margin
    c,d = min(y,key=AA)-margin,max(y,key=AA)+margin
    rectangle = (a+c*z**5,b+c*z**5,b+d*z**5,a+d*z**5)
    rect_box = lattice_box(rectangle,u,v,D)
    faces = [[i,m,n] for i,tile in enumerate(parts)
             for m,n in possible_shifts(rect_box,boxes[i])
             if not separated(rectangle,shift(tile,m*u+n*v),allow_boundary=False)]
    assert all([i,0,0] in faces for i in range(3))
    return {'margin': str(margin), 'bounds': [list(map(str,k.list())) for k in (a,b,c,d)],
            'faces': faces}


def check_edge_zero(P,q,pp):
    other = tuple(q[0]+q[1]-w for w in q)
    motif = P,q,pp,other
    # Positive test rays bisect the 18-degree sectors. At q[1] the only
    # possible 108-degree fan consists of one P, unique by its dihedral symmetry.
    w = q[1]
    vacant = []
    for h in range(20):
        d = z**h*(1+z)
        if all(not all(AA(det(b-a,w-a)) > 0
                       or (det(b-a,w-a) == 0 and AA(det(b-a,d)) > 0)
                       for a,b in edges(tile)) for tile in motif):
            vacant.append(h)
    assert vacant == list(range(3))+list(range(17,20))
    forced = tuple(w+z**17*x for x in P)
    assert not separated(forced,pp)


def verify(write_collar):
    data = json.loads(CELL.read_text())
    P,Q = native()
    assert data['row'] == 2 and data['q_rotation'] == 2
    assert tuple(map(decode,data['native_Q'])) == Q
    assert list(map(decode,data['native_areas'])) == [area(P),area(Q)]
    q = tuple(1+z**2*(w-Q[3]) for w in Q)
    pp = tuple(P[1]+P[2]-w for w in P)
    assert q[3:5] == (P[1],P[0]) and pp[1:3] == (P[2],P[1])
    record, = (r for r in data['placements'] if 'basis' in r)
    assert record['edge'] == 1
    check_edge_zero(P,q,pp)
    qq = tuple(q[1]+q[2]-w for w in q)
    parts = P,q,pp,qq
    u,v = map(decode,record['basis'])
    differences = {a-b for tile in parts for a in tile for other in parts for b in other}
    assert u in differences and v in differences
    assert u == P[3]-q[1] == (-11+12*z**2-3*z**4+9*z**6)/5
    assert v == P[4]-qq[5] == (-11+2*z**2-8*z**4+14*z**6)/5
    D = det(u,v)
    assert D == 6*z-2*z**3+3*z**5-4*z**7
    assert AA(D) > 0 and D == 4*area(P) == 4*area(Q)
    assert D == sum(map(area,parts)) == decode(data['target_area'])

    boxes = [lattice_box(tile,u,v,D) for tile in parts]
    neighbors = [[] for _ in parts]
    tests = 0
    for i,j in product(range(len(parts)),repeat=2):
        for m,n in possible_shifts(boxes[i],boxes[j]):
            if i == j and m == n == 0:
                continue
            moved = shift(parts[j],m*u+n*v)
            assert separated(parts[i],moved), (i,j,m,n)
            neighbors[i].append(moved)
            tests += 1
    counts,splits = edge_cover(parts,neighbors)

    # Packing plus full torus area certifies plane coverage. Thus including
    # every face meeting the closed rectangle covers it and buries the seed.
    patch = collar(parts,u,v,D,boxes)
    if write_collar:
        with COLLAR.open('x') as out:
            json.dump(patch,out,indent=2)
            out.write('\n')
    assert patch == json.loads(COLLAR.read_text())
    print('ordered lattice checks',tests,'edge counts by number of pieces',dict(sorted(counts.items())))
    print('split edge indices',splits)
    print('collar faces',len(patch['faces']), 'inventories',
          dict(sorted(Counter(len(parts[i]) for i,_,_ in patch['faces']).items())))
    print('covolume',abs(AA(D)),'signed determinant',D)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-collar', action='store_true')
    verify(parser.parse_args().write_collar)
