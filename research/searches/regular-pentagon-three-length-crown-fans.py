"""Reopen the four exact pentagon crowns at two seeds, using compulsory corner fans."""
import argparse
from collections import Counter
from functools import cache
from itertools import combinations
import json
from pathlib import Path
import runpy

from sage.all import CIF, QQbar

here = Path(__file__).resolve().parent
geom = runpy.run_path(str(here.parent / 'reviews/regular-pentagon-two-length-crown-full-fans.py'))
K, z, AA = [geom[k] for k in ('K', 'z', 'AA')]
exact_side, polygon, edges = [geom[k] for k in ('side', 'polygon', 'edges')]
rays = tuple(z**i for i in range(20))
rows = json.loads((here.parent / 'certificates/regular-pentagon-three-length-second-coronas.json').read_text())
full = (1 << 20) - 1
certified_embedding = CIF(QQbar.zeta(20))
embedded_powers = tuple(certified_embedding**i for i in range(8))


@cache
def embedded(x):
    return sum((c * y for c, y in zip(x.list(), embedded_powers) if c), CIF(0))


@cache
def side(u, v):
    if not u or not v:
        return 0
    x = (embedded(u).conjugate() * embedded(v)).imag()
    if x.lower() > 0:
        return 1
    if x.upper() < 0:
        return -1
    a = u.conjugate()*v
    return 0 if a == a.conjugate() else exact_side(u, v)


@cache
def bounds(p):
    pts = [embedded(v) for v in p]
    return (min(v.real().lower() for v in pts),max(v.real().upper() for v in pts),
            min(v.imag().lower() for v in pts),max(v.imag().upper() for v in pts))


@cache
def compatible(p, q):
    a0, a1, a2, a3 = bounds(p)
    b0, b1, b2, b3 = bounds(q)
    if a1 <= b0 or b1 <= a0 or a3 <= b2 or b3 <= a2:
        return True
    return any(all(side(d, v-a) <= 0 for v in b)
               for s, b in ((p, q), (q, p)) for a, d in edges(s))


@cache
def half_plane(d):
    return sum(1 << j for j in range(20) if side(d, rays[j]*(1+z)) > 0)


@cache
def occupied(p, v):
    x0, x1, y0, y1 = bounds(p)
    w = embedded(v)
    if w.real().upper() < x0 or w.real().lower() > x1 or w.imag().upper() < y0 or w.imag().lower() > y1:
        return 0
    result = full
    for a, d in edges(p):
        s = side(d, v-a)
        if s < 0:
            return 0
        if s == 0:
            result &= half_plane(d)
    return result


def native_tiles(row):
    w = row['angle_word']
    h = [0]
    for a in w[1:]:
        h.append((h[-1] + 10 - a) % 20)
    u, v, t = [sum((rays[j] for j, k in zip(h, row['length_classes']) if k == i), K(0))
               for i in range(3)]

    def det(x, y):
        return x.conjugate()*y - y.conjugate()*x

    lengths = K(1), -det(u, t)/det(v, t), -det(v, u)/det(v, t)
    assert all(AA(length) > 0 for length in lengths)
    assert len(set(lengths)) == 3
    return polygon((6,)*5, (1,)*5), polygon(w, [lengths[k] for k in row['length_classes']])


def face(p, mirror):
    return tuple(v.conjugate() for v in reversed(p)) if mirror else p


def placements(native, poses):
    patch = [native[0]]
    for t, mirror, r, parent, corner, own in poses:
        p = face(native[t], mirror)
        patch.append(tuple((v-p[own])*rays[r] + patch[parent][corner] for v in p))
    assert all(compatible(p, q) for p, q in combinations(patch, 2))
    return patch


def incidence(patch):
    vertices = {}
    for i, p in enumerate(patch):
        for j, v in enumerate(p):
            vertices.setdefault(v, (i, j))
    result = []
    exposed = []
    for v, label in vertices.items():
        taken = 0
        for p in patch:
            sector = occupied(p, v)
            assert not (taken & sector)
            taken |= sector
        if taken == full:
            continue
        exposed.append(v)
        for j in range(20):
            if taken >> j & 1 or not taken >> ((j-1) % 20) & 1:
                continue
            n = next(n for n in range(1, 21) if taken >> ((j+n) % 20) & 1)
            result.append((v, j, n, label))
    return vertices, result, exposed


def norm2(x):
    return AA(x*x.conjugate())


def clearance(patch, vertices, center):
    atoms = set()
    for p in patch:
        for a, d in edges(p):
            knots = [(AA(0), a), (AA(1), a+d)]
            x0,x1,y0,y1 = bounds((a,a+d))
            for v in vertices:
                w = embedded(v)
                if (w.real().upper() < x0 or w.real().lower() > x1
                        or w.imag().upper() < y0 or w.imag().lower() > y1):
                    continue
                if v == a or v == a+d or side(d, v-a):
                    continue
                t = AA((v-a)/d)
                if 0 < t < 1:
                    knots.append((t, v))
            knots.sort()
            for (_, b), (_, c) in zip(knots, knots[1:]):
                if (c, b) in atoms:
                    atoms.remove((c, b))
                else:
                    atoms.add((b, c))
    assert atoms

    def segment_distance(b, c):
        d = c-b
        t = (center-b)/d
        s = min(AA(1), max(AA(0), AA((t+t.conjugate())/2)))
        return norm2(center-b) - norm2(d)*(2*s*AA((t+t.conjugate())/2) - s*s)

    return min(segment_distance(b, c) for b, c in atoms)


class Crown:
    def __init__(self, number):
        self.row = rows[number-1]
        self.native = native_tiles(self.row)
        self.center = sum(self.native[0])/5
        self.catalog = {}
        for t, p in enumerate(self.native):
            for mirror in (False, True):
                q = face(p, mirror)
                for i, v in enumerate(q):
                    d = q[(i+1) % len(q)]-v
                    h = next(j for j in range(20) if not side(rays[j],d) and AA(d/rays[j]) > 0)
                    a = occupied(q, v).bit_count()
                    r = -h % 20
                    tile = tuple((w-v)*rays[r] for w in q)
                    self.catalog.setdefault(a, {}).setdefault(frozenset(tile), (tile,t,mirror,r,i))
        self.angles = sorted(self.catalog)
        self.diam2 = max(norm2(b-a) for p in self.native for a, b in combinations(p, 2))

    @cache
    def totals(self, n):
        return n == 0 or any(a <= n and self.totals(n-a) for a in self.angles)

    def forced(self, n):
        return not self.totals(n-10)

    def priority(self, gap):
        v, j, n, label = gap
        return norm2(v-self.center), n, j, label

    def fans(self, patch, gap):
        v, heading, width, (parent, corner) = gap

        def fill(left, h, extra, poses):
            if left == 0:
                yield extra, poses
                return
            for a in self.angles:
                if a > left or not self.totals(left-a):
                    continue
                for p, t, mirror, r, i in self.catalog[a].values():
                    q = tuple(v+x*rays[h] for x in p)
                    if all(compatible(s, q) for s in patch+extra):
                        pose = (t, mirror, (r+h) % 20, parent, corner, i)
                        yield from fill(left-a, (h+a) % 20, extra+[q], poses+[pose])

        return fill(width, heading, [], [])

    def old_failure(self):
        def visit(patch):
            _, gaps, _ = incidence(patch)
            forced = sorted((g for g in gaps if self.forced(g[2])), key=self.priority)
            for gap in forced:
                if not self.totals(gap[2]):
                    return gap
            assert forced
            first = forced[0]
            options = list(self.fans(patch, first))
            if not options:
                return first
            return visit(patch+options[0][0])

        old = placements(self.native, self.row['anchored_poses'])
        vertices, _, exposed = incidence(old)
        assert all(not occupied(p, v) for p in old[:6] for v in exposed)
        return clearance(old, vertices, self.center), visit(old)

    def search(self, number, mode, budget, cert, restart=None):
        baseline, target = self.old_failure()
        print('BASELINE', number, float((baseline/self.diam2).sqrt()), target, flush=True)
        seed = self.row['anchored_poses'][:{'base':1, 'ring':5}[mode]]
        if restart is not None:
            assert restart['row'] == number and restart['mode'] == mode
            assert restart['anchored_poses'][:len(seed)] == seed
            seed = restart['anchored_poses']
        patch = placements(self.native, seed)
        first_sq = clearance(patch, incidence(patch)[0], self.center)
        stats = Counter()
        best_sq = first_sq
        best_depth = len(patch)
        best_witness = None
        seen = set()

        def visit(patch, poses):
            nonlocal best_sq, best_depth, best_witness
            if stats['nodes'] >= budget:
                stats['cap'] += 1
                return False
            key = frozenset(frozenset(p) for p in patch)
            if key in seen:
                stats['transpositions'] += 1
                return False
            seen.add(key)
            stats['nodes'] += 1
            if stats['nodes'] % 50 == 0:
                print('PROGRESS', number, mode, dict(stats), 'best depth', best_depth, flush=True)
            vertices, gaps, exposed = incidence(patch)
            if any(not self.totals(n) and self.forced(n) for _, _, n, _ in gaps):
                stats['angular deaths'] += 1
                return False
            best_depth = max(best_depth, len(patch))
            # The root clearance cannot exceed the distance to any exposed vertex.
            bound = min(norm2(v-self.center) for v in exposed)
            if bound > best_sq or (mode == 'ring' and bound > baseline):
                sq = clearance(patch, vertices, self.center)
                ring = placements(self.native, self.row['anchored_poses'][:5])
                has_ring = all(frozenset(p) in key for p in ring)
                buried = has_ring and all(not occupied(p, v) for p in ring for v in exposed)
                target_mask = sum(1 << ((target[1]+k) % 20) for k in range(target[2]))
                target_taken = 0
                for p in patch:
                    target_taken |= occupied(p, target[0])
                target_covered = target_taken & target_mask == target_mask
                passed = buried and target_covered and sq > baseline
                if sq > best_sq or passed:
                    best_sq = max(best_sq, sq)
                    print('PATCH', number, mode, stats['nodes'], len(patch),
                          float((sq/self.diam2).sqrt()), 'buried', buried,
                          'old sector covered', target_covered, flush=True)
                    best_witness = {'row': number, 'mode': mode, 'anchored_poses': poses,
                                    'root_clearance2': str(sq),
                                    'normalized_clearance': float((sq/self.diam2).sqrt()),
                                    'buried_first_ring': buried, 'old_sector_covered': target_covered,
                                    'passes': passed}
                    if cert:
                        cert.write_text(json.dumps(best_witness, indent=2)+'\n')
                    if passed and mode == 'ring':
                        return True
            forced = [g for g in gaps if self.forced(g[2])]
            if not forced:
                stats['straight-compatible leaves'] += 1
                return False
            if mode == 'ring':
                preferred = sorted(forced, key=self.priority)[:1]
            else:
                preferred = sorted(forced, key=lambda g: (g[2], self.priority(g)))[:5]
            fans = [list(self.fans(patch, g)) for g in preferred]
            choices = min(fans, key=len)
            if not choices:
                stats['geometric deaths'] += 1
            for extra, moves in choices:
                if visit(patch+extra, poses+moves):
                    return True
                if stats['cap']:
                    break
            return False

        passed = visit(patch, seed)
        done = 'PASS' if passed else 'OPEN' if stats['cap'] or stats['straight-compatible leaves'] else 'EMPTY'
        print('RESULT', number, mode, done, dict(stats), 'best depth', best_depth,
              'normalized radius', float((best_sq/self.diam2).sqrt()), flush=True)
        return done


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rows', type=int, nargs='+', choices=range(1, 5))
    parser.add_argument('--mode', choices=('ring', 'base'), required=True)
    parser.add_argument('--budget', type=int, default=300)
    parser.add_argument('--certificate', type=Path)
    parser.add_argument('--restart', type=Path)
    args = parser.parse_args()
    assert not args.certificate or len(args.rows) == 1
    for number in args.rows:
        restart = json.loads(args.restart.read_text()) if args.restart else None
        Crown(number).search(number, args.mode, args.budget, args.certificate, restart)
        for fn in (side, occupied, compatible, edges, embedded, half_plane, bounds):
            fn.cache_clear()
