"""Exact fan growth at the row-1 side-3 replacement contact."""
from collections import Counter
import argparse
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
g = runpy.run_path(str(HERE / 'regular-pentagon-three-length-crown-fans.py'))
p = runpy.run_path(str(HERE / 'regular-pentagon-three-length-crown-periods.py'))
K, AA, rays = (g[k] for k in ('K', 'AA', 'rays'))
cross = p['cross']
CROWN = g['Crown'](1)
NATIVE = CROWN.native
SEED = [(1, False, 18, 0, 1, 3), (0, False, 6, 0, 0, 0)]
ORIGINAL = g['placements'](NATIVE, SEED)
CERT = HERE.parent / 'certificates' / 'regular-pentagon-row-1-replacement.json'


def coeff(x):
    return list(map(str, x.list()))


def intervals(patch):
    vertices = {v for tile in patch for v in tile}
    exposed = set()
    for tile in patch:
        for a, d in g['edges'](tile):
            knots = {K(0), K(1)}
            for v in vertices:
                if g['side'](d, v-a) == 0:
                    t = (v-a)/d
                    if 0 < AA(t) < 1:
                        knots.add(t)
            ordered = sorted(knots, key=AA)
            for s, t in zip(ordered, ordered[1:]):
                b, c = a+s*d, a+t*d
                if (c, b) in exposed:
                    exposed.remove((c, b))
                else:
                    assert (b, c) not in exposed
                    exposed.add((b, c))
    return sorted(exposed, key=lambda ab: tuple(map(coeff, ab)))


def decode(poses):
    patch = [NATIVE[0]]
    for t, mirror, r, parent, corner, own, slide in poses:
        native = g['face'](NATIVE[t], mirror)
        point = native[own]
        if slide is not None:
            point += K([K.base_ring()(s) for s in slide])*(native[(own+1) % len(native)]-point)
        patch.append(tuple((w-point)*rays[r]+patch[parent][corner] for w in native))
    return patch


def relevant(vertex):
    return any(g['occupied'](tile, vertex) for tile in ORIGINAL)


def straight_catalog():
    result = {}
    for t, native in enumerate(NATIVE):
        for mirror in (False, True):
            tile = g['face'](native, mirror)
            for i, (a, d) in enumerate(g['edges'](tile)):
                h = next(j for j, r in enumerate(rays) if not g['side'](r, d) and AA(d/r) > 0)
                base = tuple((w-a)*rays[-h % 20] for w in tile)
                result.setdefault(frozenset(base), (base, t, mirror, -h % 20, i))
    return list(result.values())


STRAIGHT = straight_catalog()


def straight_samples(patch, vertex, h, parent, corner):
    """Sample each feasible component and flag intervals of positive length."""
    for base, t, mirror, r, i in STRAIGHT:
        direction = base[(i+1) % len(base)]*rays[h]
        zero = tuple(vertex+w*rays[h] for w in base)
        critical = {K(0), K(1)}
        # Interior collision with a fixed tile requires strict overlap on
        # every separating axis. Their intersection is an open interval.
        for fixed in patch:
            lo, hi = K(0), K(1)
            for d in {d for tile in (zero, fixed) for _, d in g['edges'](tile)}:
                a, b = p['extreme_vertices'](zero, d)
                c, e = p['extreme_vertices'](fixed, d)
                slope = cross(d, direction)
                bounds = cross(d, a-e), cross(d, b-c)
                if slope:
                    left, right = sorted((bound/slope for bound in bounds), key=AA)
                    lo, hi = max(lo, left, key=AA), min(hi, right, key=AA)
                elif AA(bounds[0]) >= 0 or AA(bounds[1]) <= 0:
                    break
                if AA(lo) >= AA(hi):
                    break
            else:
                critical.update((lo, hi))
        ends = sorted(critical, key=AA)
        samples = [(s, False) for s in ends[1:-1]]
        samples += [((a+b)/2, True) for a, b in zip(ends, ends[1:])]
        for s, continuum in samples:
            moved = tuple(w-s*direction for w in zero)
            if all(g['compatible'](tile, moved) for tile in patch):
                yield moved, (t, mirror, (r+h) % 20, parent, corner, i, coeff(s)), continuum


def fans(patch, gap, slides):
    v, heading, width, (parent, corner) = gap
    regular = [(extra, [(*pose, None) for pose in poses], False)
               for extra, poses in CROWN.fans(patch, gap)]
    if not slides or CROWN.forced(width):
        return regular

    # Enumerate the straight contributor's position among angular summands
    # and place the corner contributors before testing the slide range.
    def corners(left, h, extra, poses, straight_heading):
        if not left:
            if straight_heading is not None:
                for q, pose, continuum in straight_samples(patch+extra, v, straight_heading, parent, corner):
                    regular.append((extra+[q], poses+[pose], continuum))
            return
        filled = straight_heading is not None
        for a in CROWN.angles:
            if a <= left and CROWN.totals(left-a-(0 if filled else 10)):
                for tile, t, mirror, r, i in CROWN.catalog[a].values():
                    q = tuple(v+x*rays[h] for x in tile)
                    if all(g['compatible'](s, q) for s in patch+extra):
                        pose = (t, mirror, (r+h) % 20, parent, corner, i, None)
                        corners(left-a, (h+a) % 20, extra+[q], poses+[pose], straight_heading)
        if not filled and left >= 10 and CROWN.totals(left-10):
            corners(left-10, (h+10) % 20, extra, poses, h)

    corners(width, heading, [], [], None)
    return regular


def search(budget, slides, depth_limit):
    stats = Counter()
    terminals = []
    best = None
    seen = set()

    def visit(patch, poses):
        nonlocal best
        if stats['nodes'] >= budget:
            stats['budget'] += 1
            return
        key = frozenset(frozenset(tile) for tile in patch)
        if key in seen:
            stats['transpositions'] += 1
            return
        seen.add(key)
        stats['nodes'] += 1
        _, gaps, exposed = g['incidence'](patch)
        seed_gaps = [gap for gap in gaps if relevant(gap[0])]
        forced = [gap for gap in gaps if CROWN.forced(gap[2])]
        angular = next((gap for gap in forced if not CROWN.totals(gap[2])), None)
        if angular:
            stats['angular'] += 1
            terminals.append((poses, 'angular', angular[1:]))
            return
        if best is None or len(seed_gaps) < best:
            best = len(seed_gaps)
            boundary = intervals(patch)
            state = {'poses': poses, 'seed_gaps': [(coeff(v), h, n, label)
                                                   for v, h, n, label in seed_gaps],
                     'boundary': [(coeff(a), coeff(b)) for a, b in boundary]}
            CERT.write_text(json.dumps(state, indent=2)+'\n')
            print('PATCH', len(patch), len(seed_gaps), len(boundary), dict(stats), flush=True)
        if not seed_gaps:
            assert all(not relevant((a+b)/2) for a, b in intervals(patch))
            assert all(not relevant(v) for v in exposed)
            return patch, poses
        if len(patch) >= depth_limit:
            stats['depth'] += 1
            return

        short = sorted(forced, key=lambda gap: (gap[2], not relevant(gap[0]), gap[3], gap[1]))
        available = []
        for gap in short[:12]:
            options = fans(patch, gap, False)
            if not options:
                stats['overlap'] += 1
                terminals.append((poses, 'overlap', gap[1:]))
                return
            available.append((gap, options))
        if available and len(available[0][1]) == 1:
            gap, options = available[0]
        else:
            local = [(gap, options) for gap, options in available if relevant(gap[0])]
            if local:
                gap, options = min(local, key=lambda x: (len(x[1]), x[0][2], x[0][3]))
            elif slides:
                gap = min(seed_gaps, key=lambda g: (g[2], g[3], g[1]))
                options = fans(patch, gap, True)
                if any(c for _, _, c in options):
                    stats['unexhausted slide intervals'] += 1
                if not options:
                    stats['empty exact fan including slides'] += 1
                    terminals.append((poses, 'slide', gap[1:]))
            elif available:
                gap, options = available[0]
            else:
                stats['deferred straight gap'] += 1
                return
        for extra, moves, _ in options:
            hit = visit(patch+extra, poses+moves)
            if hit:
                return hit
            if stats['budget']:
                return

    hit = visit(ORIGINAL, [(*pose, None) for pose in SEED])
    state = json.loads(CERT.read_text())
    state.update(stats=dict(stats), terminals=terminals, node_budget=budget, tile_cap=depth_limit,
                 explored_slides=slides, burial=bool(hit))
    CERT.write_text(json.dumps(state, indent=2)+'\n')
    print('RESULT', dict(stats), 'burial', bool(hit), flush=True)
    return hit


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget', type=int, default=300)
    parser.add_argument('--tile-cap', type=int, default=35)
    parser.add_argument('--slides', action='store_true')
    args = parser.parse_args()
    search(args.budget, args.slides, args.tile_cap)
