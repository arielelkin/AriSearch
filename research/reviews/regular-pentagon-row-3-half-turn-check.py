"""Independently replay the six row-3 motifs from native vertices in Q(zeta_20)."""
import argparse
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import AA, CIF, QQbar, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**h for h in range(20))
certificates = Path(__file__).resolve().parents[1] / 'certificates'
certificate = certificates / 'regular-pentagon-row-3-half-turn.json'
embedding = tuple(CIF(QQbar.zeta(20))**h for h in range(8))


def coeff(w):
    return [str(c) for c in K(w).list()]


def det(a, b):
    return (a.conjugate()*b - a*b.conjugate())*(-z**5)/2


@cache
def sign(w):
    if not w:
        return 0
    interval = sum((c*p for c,p in zip(w.list(),embedding) if c),CIF(0)).real()
    if interval.lower() > 0:
        return 1
    if interval.upper() < 0:
        return -1
    return 1 if AA(w) > 0 else -1


def edges(tile):
    return tuple(zip(tile, tile[1:]+tile[:1]))


def area(tile):
    return sum(det(a,b) for a,b in edges(tile))/2


def native():
    P = (K(0),K(1),1+z**4,z**2+z**6,z**6)
    a = (12+z**2+6*z**4-3*z**6)/5
    Q = (K(0),K(1),a,a+z**2,a+z**2+z**4,
         (-3+6*z**2+z**4+7*z**6)/5)
    row = json.loads((certificates / 'regular-pentagon-three-length-second-coronas.json').read_text())[2]
    heads = (0,1,2,4,10,15)
    assert row['angle_word'] == [10-(heads[j]-heads[j-1])%20 for j in range(6)]
    assert row['length_classes'] == [0,1,0,0,2,1]
    lengths = [(b-a)/rays[h] for (a,b),h in zip(edges(Q),heads)]
    assert lengths == [K(1),lengths[1],K(1),K(1),lengths[4],lengths[1]]
    assert len(set(lengths)) == 3 and all(AA(length)>0 for length in lengths)
    assert det(z+z**15,z**10) != 0
    assert all(b-a == z**(4*j) for j,(a,b) in enumerate(edges(P)))
    for tile in (P,Q):
        assert all(sign(det(b-a,w-a)) > 0
                   for a,b in edges(tile) for w in tile if w not in (a,b))
    return P,Q


def separating_edge(p, q):
    for i,(a,b) in enumerate(((p,q),(q,p))):
        for j,(v,w) in enumerate(edges(a)):
            if all(sign(det(w-v,c-v)) <= 0 for c in b):
                return [i,j]
    return None


def strict_inside(p, w):
    return all(sign(det(b-a,w-a)) > 0 for a,b in edges(p))


def inset_overlap(p, q):
    """Average the vertices of the exact intersection to obtain an interior point."""
    clipped = p
    for a,b in edges(q):
        result = []
        for u,v in edges(clipped):
            s,t = det(b-a,u-a),det(b-a,v-a)
            if sign(s) >= 0:
                result.append(u)
            if sign(s)*sign(t) < 0:
                result.append((s*v-t*u)/(s-t))
        clipped = tuple(result)
    point = sum(clipped)/len(clipped)
    assert strict_inside(p,point) and strict_inside(q,point)
    return coeff(point)


def occupied(tile, v):
    """Indices of open 18-degree sectors incident to v in this tile."""
    sides = [(b-a, sign(det(b-a,v-a))) for a,b in edges(tile)]
    if any(s < 0 for _,s in sides):
        return set()
    return {i for i in range(20)
            if all(s > 0 or sign(det(d,rays[i]*(1+z))) > 0 for d,s in sides)}


def wedge_fans(P, Q, parts, v):
    # The same 90-degree gap is maximal in the seed and in each surviving motif.
    taken = set().union(*(occupied(p,v) for p in parts))
    gap = {17,18,19,0,1}
    assert not (gap & taken) and {16,2} <= taken
    # Straight contributors have width 10 and the least corner width is 4.
    # A full fan must be one 90-degree hexagon corner, possibly reflected.
    for tile in (P,Q):
        assert min(len(occupied(tile,w)) for w in tile) >= 4
    candidates = {}
    for kind,tile in enumerate((P,Q)):
        for reflected in (False,True):
            other = tuple(w.conjugate() for w in reversed(tile)) if reflected else tile
            for j,w in enumerate(other):
                sector = occupied(other,w)
                if len(sector) != len(gap):
                    continue
                for h,r in enumerate(rays):
                    if {(i+h)%20 for i in sector} == gap:
                        moved = tuple(v+r*(c-w) for c in other)
                        assert occupied(moved,v) == gap
                        candidates.setdefault(frozenset(moved),(kind,reflected,j,h,moved))
    accepted = []
    for kind,reflected,j,h,moved in candidates.values():
        supports = [separating_edge(p,moved) for p in parts]
        if all(s is not None for s in supports):
            accepted.append({'pose': [kind,reflected,j,h], 'supports': supports})
    assert accepted
    return {'vertex': coeff(v), 'first_ray': 17, 'width': 5,
            'distinct_candidates': len(candidates), 'accepted': accepted}


def lattice_box(tile,u,v,D):
    coordinates = [(AA(det(w,v)/D),AA(det(u,w)/D)) for w in tile]
    return [(min(axis),max(axis)) for axis in zip(*coordinates)]


def first_collision(parts,u,v,D):
    boxes = [lattice_box(tile,u,v,D) for tile in parts]
    for i,j in product(range(len(parts)),repeat=2):
        domains = [range(int((lo-other_hi).ceil()),int((hi-other_lo).floor())+1)
                   for (lo,hi),(other_lo,other_hi) in zip(boxes[i],boxes[j])]
        for m,n in product(*domains):
            if i == j and m == n == 0:
                continue
            moved = tuple(w+m*u+n*v for w in parts[j])
            if separating_edge(parts[i],moved) is None:
                inset_overlap(parts[i],moved)
                return [i,j,m,n]
    return None


def test_bases(parts,target):
    points = sorted({w for tile in parts for w in tile},key=coeff)
    shifts = sorted({min(a-b,b-a,key=coeff) for a,b in combinations(points,2)},key=coeff)
    checked = 0
    matches = []
    for u,v in combinations(shifts,2):
        checked += 1
        D = det(u,v)
        if D not in (target,-target):
            continue
        collision = first_collision(parts,u,v,D)
        assert collision is not None, ('candidate packing',u,v)
        matches.append([coeff(u),coeff(v),collision])
    assert checked == len(shifts)*(len(shifts)-1)//2
    return {'vertices': len(points), 'unoriented_differences': len(shifts),
            'pairs': checked, 'area_matches': matches}


def replay():
    P,Q = native()
    q = tuple(1+z**6*(w-Q[3]) for w in Q)
    pp = tuple(P[1]+P[2]-w for w in P)
    assert q[3:5] == (P[1],P[0]) and pp[1:3] == (P[2],P[1])
    seed = P,q,pp
    supports = [separating_edge(a,b) for a,b in combinations(seed,2)]
    assert all(s is not None for s in supports)
    target = 2*(area(P)+area(Q))
    report = {'row': 3, 'q_rotation': 6, 'native_Q': list(map(coeff,Q)),
              'native_areas': [coeff(area(P)),coeff(area(Q))], 'target': coeff(target),
              'seed_supports': supports, 'seed_wedge': wedge_fans(P,Q,seed,q[2]), 'motifs': []}
    for i in (1,0,2,3,4,5):
        qq = tuple(q[i]+q[(i+1)%6]-w for w in q)
        entry = {'edge': i}
        if i == 1:
            u,v = P[3]-q[1],P[4]-qq[5]
            D = det(u,v)
            assert D not in (target,-target)
            entry['inherited_basis'] = [coeff(u),coeff(v),coeff(D)]
        hits = [[j,inset_overlap(p,qq)] for j,p in enumerate(seed)
                if separating_edge(p,qq) is None]
        if hits:
            entry['overlap_points'] = hits
        else:
            motif = seed+(qq,)
            entry['wedge'] = wedge_fans(P,Q,motif,q[2])
            entry.update(test_bases(motif,target))
        report['motifs'].append(entry)
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate',action='store_true')
    report = replay()
    if parser.parse_args().write_certificate:
        with certificate.open('x') as out:
            json.dump(report,out,separators=(',',':'))
            out.write('\n')
    assert report == json.loads(certificate.read_text())
    for entry in report['motifs']:
        if 'overlap_points' in entry:
            print('edge',entry['edge'],'strict overlaps with seed tiles',
                  [j for j,_ in entry['overlap_points']])
        else:
            print('edge',entry['edge'],'basis pairs',entry['pairs'],
                  'area matches with collisions',len(entry['area_matches']),
                  'wedge extensions',len(entry['wedge']['accepted']))
