"""Fold the row-1 replacement patch along observed same-orientation translations."""
from collections import Counter
from itertools import combinations
import argparse
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
r = runpy.run_path(str(HERE / 'regular-pentagon-row-1-replacement.py'))
g, p, K, AA = (r[key] for key in ('g', 'p', 'K', 'AA'))
CROWN, NATIVE, cross = (r[key] for key in ('CROWN', 'NATIVE', 'cross'))
GROWN = r['CERT'].with_name('regular-pentagon-row-1-replacement-frontier.json')


def try_fold(patch, support_min, stats):
    centers = [sum(tile, K(0))/len(tile) for tile in patch]
    shapes = [frozenset(v-c for v in tile) for tile, c in zip(patch, centers)]
    counts = Counter()
    for i, j in combinations(range(len(patch)), 2):
        if shapes[i] == shapes[j]:
            d = centers[j]-centers[i]
            assert d
            counts[min(d, -d, key=r['coeff'])] += 1
    vecs = [d for d, support in counts.items() if support >= support_min]
    vecs.sort(key=lambda d: (-counts[d], g['norm2'](d), r['coeff'](d)))
    stats['vectors'] = len(counts)
    stats['vectors used'] = len(vecs)
    stats['max support'] = max(counts.values(), default=0)
    # Exact area matching with screening by certified enclosure.
    inventories = Counter(map(len, patch))
    a, b = map(p['area'], NATIVE)
    assert not (b/a).is_rational()
    areas = {m*a+n*b: (m,n) for m in range(1, inventories[5]+1)
             for n in range(1, inventories[6]+1)}
    amin, amax = AA(a+b), AA(sum(map(p['area'], patch)))
    for u, v in combinations(vecs, 2):
        stats['vector pairs'] += 1
        box = (g['embedded'](u).conjugate()*g['embedded'](v)).imag()
        if ((box.upper() < amin and -box.lower() < amin)
                or box.lower() > amax or -box.upper() > amax):
            continue
        d = cross(u, v)
        if d not in areas and -d not in areas:
            continue
        stats['mixed-area matches'] += 1
        reps = {}
        for i, c in enumerate(centers):
            m, n = AA(cross(c, v)/d).floor(), AA(cross(u, c)/d).floor()
            key = shapes[i], c-m*u-n*v
            reps.setdefault(key, i)
        ids = sorted(reps.values())
        m, n = areas.get(d) or areas[-d]
        pool_p = [i for i in ids if len(patch[i]) == 5]
        pool_q = [i for i in ids if len(patch[i]) == 6]
        if len(pool_p) == m and len(pool_q) == n:
            stats['whole-quotient area matches'] += 1
        # The whole patch can contain additional classes. A valid subset
        # containing the locked seed already retires the metric.
        required = {0, 1, 2}
        for ps in combinations(pool_p, m):
            for qs in combinations(pool_q, n):
                chosen = sorted(ps+qs)
                if not required.issubset(chosen):
                    continue
                stats['seed-containing subsets tested'] += 1
                if p['verify_cell']([patch[i] for i in chosen], u, v):
                    return {'u': r['coeff'](u), 'v': r['coeff'](v), 'indices': chosen}
    return None


def grow(initial, initial_poses, budget, tile_cap):
    stats = Counter()
    best = len(initial)-1
    seen = set()
    center = sum(NATIVE[0])/5

    def visit(patch, poses):
        nonlocal best
        if stats['nodes'] >= budget:
            stats['budget leaves'] += 1
            return
        stats['nodes'] += 1
        key = frozenset(frozenset(tile) for tile in patch)
        if key in seen:
            stats['duplicate states'] += 1
            return
        seen.add(key)
        _, gaps, _ = g['incidence'](patch)
        forced = [gap for gap in gaps if CROWN.forced(gap[2])]
        if any(not CROWN.totals(n) for _, _, n, _ in forced):
            stats['angular deaths'] += 1
            return
        if len(patch) > best:
            best = len(patch)
            state = {'poses': poses, 'search_stats': dict(stats), 'tile_cap': tile_cap,
                     'node_budget': budget}
            GROWN.write_text(json.dumps(state, indent=2)+'\n')
            print('GROW', len(patch), dict(stats), flush=True)
        if len(patch) >= tile_cap:
            stats['tile cap leaves'] += 1
            return
        ranked = sorted(forced, key=lambda gap: (gap[2], g['norm2'](gap[0]-center), gap[3], gap[1]))
        available = []
        for gap in ranked[:10]:
            options = r['fans'](patch, gap, False)
            if not options:
                stats['geometric deaths'] += 1
                return
            available.append(options)
        if not available:
            stats['deferred straight leaves'] += 1
            return
        for extra, moves, _ in min(available, key=len):
            visit(patch+extra, poses+moves)
            if stats['budget leaves']:
                break

    visit(initial, initial_poses)
    state = json.loads(GROWN.read_text())
    state['search_stats'] = dict(stats)
    state['boundary'] = [(r['coeff'](a), r['coeff'](b))
                         for a,b in r['intervals'](r['decode'](state['poses']))]
    GROWN.write_text(json.dumps(state, indent=2)+'\n')
    print('GROW RESULT', dict(stats), flush=True)
    return state['poses']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grow', type=int, default=0)
    parser.add_argument('--tile-cap', type=int, default=45)
    parser.add_argument('--support', type=int, default=1)
    args = parser.parse_args()
    state = json.loads(r['CERT'].read_text())
    poses = state['poses']
    patch = r['decode'](poses)
    if args.grow:
        poses = grow(patch, poses, args.grow, args.tile_cap)
        patch = r['decode'](poses)
    stats = Counter()
    cell = try_fold(patch, args.support, stats)
    print('FOLD', len(patch), dict(stats), cell, flush=True)
    target = GROWN if args.grow else r['CERT']
    state = json.loads(target.read_text())
    state.update(fold=dict(stats), support_min=args.support, cell=cell)
    target.write_text(json.dumps(state, indent=2)+'\n')
