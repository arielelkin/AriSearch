"""Bounded mixed translation-cell search for an exact reopened pentagon patch."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
from math import lcm
from sage.all import QQ
from functools import cache
import runpy
import sys

g = runpy.run_path(str(Path(__file__).with_name('regular-pentagon-three-length-crown-fans.py')))
K, z, AA = [g[k] for k in ('K', 'z', 'AA')]
rays, side, edges, face, norm2 = [g[k] for k in ('rays', 'side', 'edges', 'face', 'norm2')]


def cross(a, b):
    x = a.conjugate()*b
    return (x-x.conjugate())*(-z**5)/2


def area(tile):
    return sum(cross(a, d) for a, d in edges(tile))/2


def projection(tile, normal):
    values = [AA(cross(normal, p)) for p in tile]
    return min(values), max(values)


@cache
def extreme_vertices(tile, d):
    lo = hi = tile[0]
    for v in tile[1:]:
        if side(d, v-lo) < 0:
            lo = v
        if side(d, v-hi) > 0:
            hi = v
    return lo,hi


def disjoint(p, q):
    # Independent separating-axis test with both minima and maxima.
    for d in {d for tile in (p, q) for _, d in edges(tile)}:
        a,b = extreme_vertices(p,d)
        c,e = extreme_vertices(q,d)
        if side(d,c-b) >= 0 or side(d,a-e) >= 0:
            return True
    return False


def verify_cell(tiles, u, v):
    d = AA(cross(u, v))
    if not d or abs(d) != AA(sum(map(area, tiles))):
        return False

    def bounds(p):
        a,b = projection(p,v)
        c,e = projection(p,u)
        x = sorted((-a/d,-b/d))
        y = sorted((c/d,e/d))
        return *x,*y

    boxes = list(map(bounds, tiles))
    for i, p in enumerate(tiles):
        ax, bx, ay, by = boxes[i]
        for j in range(i,len(tiles)):
            cx, dx, cy, dy = boxes[j]
            for m, n in product(range(int((ax-dx).floor())+1, int((bx-cx).ceil())),
                                range(int((ay-dy).floor())+1, int((by-cy).ceil()))):
                if i == j and m == n == 0:
                    continue
                moved = tuple(w+m*u+n*v for w in tiles[j])
                if not disjoint(p,moved):
                    return False
    return True


def heading(d):
    return next(i for i, r in enumerate(rays) if not side(r,d) and AA(d/r) > 0)


def net(p):
    coeffs = [K(0)]*10
    for _, d in edges(p):
        h = heading(d)
        coeffs[h % 10] += d/rays[h % 10]
    return tuple(coeffs)


def basis(tiles, stats):
    points = tuple(dict.fromkeys(v for p in tiles for v in p))
    ds = set()
    for a,b in combinations(points,2):
        v = b-a
        x,y = AA((v+v.conjugate())/2), AA(cross(K(1),v))
        ds.add(v if x > 0 or x == 0 and y > 0 else -v)
    ds = sorted(ds, key=lambda x: (norm2(x), tuple(x.list())))[:32]
    target = sum(map(area,tiles))
    target_interval = g['embedded'](target).real()
    for u,v in combinations(ds,2):
        stats['lattice bases'] += 1
        interval = (g['embedded'](u).conjugate()*g['embedded'](v)).imag()
        if not (interval.overlaps(target_interval) or (-interval).overlaps(target_interval)):
            continue
        if cross(u,v) in (target,-target) and verify_cell(tiles,u,v):
            return u,v
    return None


@cache
def box(tile):
    pts = [g['embedded'](p) for p in tile]
    return (min(v.real().lower() for v in pts), max(v.real().upper() for v in pts),
            min(v.imag().lower() for v in pts), max(v.imag().upper() for v in pts))


def separated_boxes(a,b):
    return any(a[i+1] <= b[i] or b[i+1] <= a[i] for i in (0,2))


def root_neighbors(patch):
    answer = []
    for a,d in edges(patch[0]):
        touching = []
        for i,p in enumerate(patch[1:],1):
            for b,e in edges(p):
                if side(d,e) or side(d,b-a):
                    continue
                q = sorted((AA((b-a)/d),AA((b+e-a)/d)))
                if max(q[0],AA(0)) < min(q[1],AA(1)):
                    touching.append((i,'P' if len(p)==5 else 'Q',
                                     (float(max(q[0],AA(0))),float(min(q[1],AA(1))))))
        answer.append(touching)
    return answer


def frontier(crown,patch):
    _,gaps,_ = g['incidence'](patch)
    forced = sorted((gap for gap in gaps if crown.forced(gap[2])),
                    key=lambda gap: (gap[2],crown.priority(gap)))
    for gap in forced:
        if next(crown.fans(patch,gap),None) is None:
            print('FRONTIER EMPTY',gap,'among',len(forced),'compulsory gaps',flush=True)
            return True
    print('FRONTIER has a fan at every one of',len(forced),'compulsory gaps',flush=True)
    return False


def short_periods(data):
    crown = g['Crown'](data['row'])
    patch = g['placements'](crown.native,data['anchored_poses'])
    root = frozenset(patch[0])
    radius2 = g['clearance'](patch, g['incidence'](patch)[0], crown.center)
    baseline, old_gap = crown.old_failure()
    taken = 0
    for p in patch:
        taken |= g['occupied'](p,old_gap[0])
    covers = all(taken >> ((old_gap[1]+j)%20) & 1 for j in range(old_gap[2]))
    candidates = set()
    for p in patch[1:]:
        if len(p) != len(root):
            continue
        for anchor in p:
            delta = anchor - patch[0][0]
            if delta and norm2(delta) < radius2 and frozenset(v+delta for v in root) == frozenset(p):
                candidates.add(delta)

    print('ROOT NEIGHBORS',root_neighbors(patch),flush=True)
    for p,q in combinations(patch,2):
        if not separated_boxes(box(p),box(q)):
            assert disjoint(p,q)

    conflicts = []
    remaining = []
    for delta in sorted(candidates,key=lambda d: (norm2(d),tuple(d.list()))):
        other = [tuple(v+delta for v in p) for p in patch]
        other_sets = list(map(frozenset,other))
        failed = None
        for i,p in enumerate(patch):
            for j,q in enumerate(other):
                if (not separated_boxes(box(p),box(q)) and frozenset(p) != other_sets[j]
                        and not disjoint(p,q)):
                    failed = (i,j)
                    break
            if failed is not None:
                break
        if failed is not None:
            conflicts.append(([str(c) for c in delta.list()],*failed))
        else:
            remaining.append([str(c) for c in delta.list()])
    print('PATCH AUDIT',len(patch),'tiles',Counter(map(len,patch)),
          'radius/diameter',float((radius2/crown.diam2).sqrt()),
          'old failure sector covered',covers,'increased radius',radius2 > baseline,flush=True)
    print('SHORT PERIODS',len(candidates),'conflicts',len(conflicts),'open',remaining,flush=True)
    frontier(crown,patch)
    return conflicts,remaining


def attack(data):
    crown = g['Crown'](data['row'])
    native = crown.native
    patch = g['placements'](native, data['anchored_poses'])
    stats = Counter()
    # Any slide, including partial contacts, preserves directional balance.
    p, q = native
    pnet = net(p)
    for h, mirror in product(range(20),(False,True)):
        r = tuple(x*rays[h] for x in face(q,mirror))
        stats['two-tile orientation tests'] += 1
        if any(a+b for a,b in zip(pnet,net(r))):
            continue
        stats['balanced two-tile orientations'] += 1
        for (a,d),(b,e) in product(edges(p),edges(r)):
            if (heading(d)-heading(e)) % 20 != 10:
                continue
            for v,w in product((a,a+d),(b,b+e)):
                t = v-w
                s1,s2 = AA((b+t-a)/d), AA((b+e+t-a)/d)
                if max(AA(0),s2) >= min(AA(1),s1):
                    continue
                moved = tuple(x+t for x in r)
                assert disjoint(p,moved)
                stats['endpoint-aligned mixed joins'] += 1
                found = basis((p,moved),stats)
                if found:
                    return (p,moved),found,stats
    entries = [[c for x in net(p) for c in x.polynomial().list() + [0]*(8-len(x.polynomial().list()))] for p in patch]
    den = lcm(*(int(QQ(c).denominator()) for row in entries for c in row))
    integer_entries = [[int(c*den) for c in row] for row in entries]
    radix = 8*max(abs(c) for row in integer_entries for c in row)+1
    signs = [sum(c*radix**i for i,c in enumerate(row)) for row in integer_entries]
    balanced = []
    # A finite local motif scope independent of the total patch size.
    for k in range(2,5):
        for ids in combinations(range(min(32,len(patch))),k):
            if len({len(patch[i]) for i in ids}) < 2:
                continue
            stats['mixed patch subsets'] += 1
            if sum(signs[i] for i in ids):
                continue
            balanced.append(ids)
    stats['balanced patch subsets'] = len(balanced)

    for ids in balanced[:24]:
        motif = tuple(patch[i] for i in ids)
        stats['balanced patch subsets tested'] += 1
        found = basis(motif,stats)
        if found:
            return motif,found,stats
    return None,None,stats


if __name__ == '__main__':
    data = json.loads(Path(sys.argv[1]).read_text())
    # Two distinct rectangles in a period cell with a T-junction.
    a = tuple(map(K,(0,2,2+z**5,z**5)))
    b = tuple(v+z**5 for v in (K(0),K(1),1+z**5,z**5))
    assert verify_cell((a,b,tuple(v+1 for v in b)), K(2), 1+2*z**5)
    assert not verify_cell((a,b,tuple(v+1 for v in b)), K(1), 4*z**5)
    print('INPUT',len(data['anchored_poses'])+1,'tiles',flush=True)
    if '--cells-only' not in sys.argv:
        short_periods(data)
    if '--patch-only' in sys.argv:
        sys.exit()
    motif, periods, stats = attack(data)
    if periods:
        assert verify_cell(motif,*periods)
        print('PERIOD',motif,periods,flush=True)
    print('PERIOD ATTACK',dict(stats),'found',bool(periods),flush=True)
