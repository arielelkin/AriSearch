"""Exact successor and two-bank fan experiment for the square-hole dimer."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import json
import runpy

from sage.all import AA, ceil, floor

HERE = Path(__file__).parent
H = runpy.run_path(str(HERE / "voronoi-resonant-dimer-2026-12-01.py"))
K, add, sub, dot, cross, sign, spin, compose, edges, placed, heading = (
    H[name] for name in ("K", "add", "sub", "dot", "cross", "sign", "spin",
                         "compose", "edges", "placed", "heading")
)
a = (15 - 5 * H["r3"]) / 2
source = H["poly_poses"](a)
identity = (0, 0, (K(0), K(0)))
moves = {(k, f, j): (k, f, t) for k, f, t, j in H["notch_moves"](source)}
roots = (identity, moves[7, 1, 1])


def scale(v, s):
    return v[0] * s, v[1] * s


def mask(start, size):
    return sum(1 << ((start + j) % 12) for j in range(size))


@cache
def inverse(g):
    k, f, p = g
    k = (k if f else -k) % 12
    return k, f, spin(scale(p, -1), k, f)


@cache
def data(g):
    return placed(source, g)


@cache
def outline(g):
    return data(g)[2]


@cache
def box(g):
    return tuple((min((v[i] for v in outline(g)), key=AA),
                  max((v[i] for v in outline(g)), key=AA)) for i in range(2))


@cache
def relative_collision(g):
    return any(H["interior_overlap"](p, q) for p in data(identity)[:2] for q in data(g)[:2])


def disjoint(g, patch):
    b = box(g)
    for h in patch:
        c = box(h)
        if any(sign(hi - x) <= 0 or sign(y - lo) <= 0
               for (lo, hi), (x, y) in zip(b, c)):
            continue
        if relative_collision(compose(inverse(h), g)):
            return False
    return True


@cache
def ray(d):
    return heading(d)


@cache
def edge_data(g):
    return tuple((p, q, sub(q, p), ray(sub(q, p))) for p, q in edges(outline(g)))


@cache
def arc(g, at):
    p = outline(g)
    if at in p:
        i = p.index(at)
        lo = ray(sub(p[(i + 1) % 7], at))
        hi = ray(sub(p[i - 1], at))
        return mask(lo, (hi - lo) % 12)
    for p, q, d, k in edge_data(g):
        if not cross(d, sub(at, p)) and sign(dot(sub(at, p), sub(q, at))) > 0:
            return mask(k, 6)
    return 0


@cache
def gaps(occupied):
    return tuple((i, next(n for n in range(1, 12) if occupied & (1 << ((i + n) % 12))))
                 for i in range(12)
                 if occupied & (1 << ((i - 1) % 12)) and not occupied & (1 << i))


corners = defaultdict(list)
for k, f in source:
    for v in outline((k, f, identity[2])):
        occupied = arc((k, f, identity[2]), v)
        start = next(i for i in range(12) if occupied & (1 << i) and
                     not occupied & (1 << ((i - 1) % 12)))
        corners[start].append((occupied.bit_count(), k, f, v))


@cache
def sums(n, sizes):
    return n == 0 or any(m <= n and sums(n - m, sizes) for m in sizes)


def fans(point, start, size, patch):
    if not size:
        yield ()
        return
    for m, k, f, vertex in corners[start]:
        if m > size or not sums(size - m, (3, 4, 8)):
            continue
        g = k, f, sub(point, vertex)
        if disjoint(g, patch):
            for tail in fans(point, (start + m) % 12, size - m, patch + (g,)):
                yield (g,) + tail


def exposed(patch, targets):
    """Split each oriented target edge at all patch vertices on it."""
    intervals = []
    tips = set(v for g in patch for v in outline(g))
    for g in targets:
        for i, (p, q, d, k) in enumerate(edge_data(g)):
            points = sorted((v for v in tips if H["belongs"](v, p, q)),
                            key=lambda v: AA(dot(sub(v, p), d)))
            for x, y in zip(points, points[1:]):
                mid = scale(add(x, y), K(1) / 2)
                if not any(j != g and arc(j, mid) == mask((k + 6) % 12, 6) for j in patch):
                    intervals.append((roots.index(g), i, x, y))
    return intervals


def point_json(p):
    return [str(v) for v in p]


def poses_json(patch):
    return [[k, f, point_json(v)] for k, f, v in patch]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", type=int, default=1200)
    parser.add_argument("--dimers", type=int, default=28)
    parser.add_argument("--corner-only", action="store_true",
                        help="also try finite corner fans where a straight contributor can fit")
    parser.add_argument("--root-first", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    stats = Counter()
    leaves = []
    seen = set()
    best = None
    occupied_roots = set(v for g in roots for v in outline(g))
    target_edges = tuple(e for g in roots for e in edges(outline(g)))

    @cache
    def on_target(p):
        return p in occupied_roots or any(H["belongs"](p, x, y) for x, y in target_edges)

    def visit(patch, label):
        nonlocal best
        key = frozenset(patch)
        if key in seen:
            return "duplicate"
        if stats["nodes"] >= args.nodes:
            return "node cap"
        seen.add(key)
        stats["nodes"] += 1
        stats["max dimers"] = max(stats["max dimers"], len(patch))
        points = set(v for g in patch for v in outline(g))
        sectors = []
        for point in sorted(points, key=lambda p: (str(p[0]), str(p[1]))):
            occupied = 0
            for g in patch:
                wedge = arc(g, point)
                assert not occupied & wedge
                occupied |= wedge
            sectors.extend((point, start, size) for start, size in gaps(occupied))

        def record(reason, sector=None):
            stats[reason] += 1
            witness = {"reason": reason, "successor": label, "poses": poses_json(patch)}
            if sector:
                point, start, size = sector
                witness["gap"] = [point_json(point), start, size]
            if reason in ("open", "dimer cap", "buried"):
                witness["root exposed intervals"] = [
                    [i, j, point_json(x), point_json(y)] for i, j, x, y in intervals]
                witness["root gaps"] = [[point_json(p), k, n] for p, k, n in root_gaps]
            leaves.append(witness)
            return reason

        for sector in sectors:
            if not sums(sector[2], (3, 4, 6, 8)):
                return record("angle", sector)
        selected = None
        for sector in sectors:
            point, start, size = sector
            if size >= 6 and sums(size - 6, (3, 4, 6, 8)):
                continue
            opts = tuple(fans(point, start, size, patch))
            if not opts:
                return record("empty", sector)
            priority = (len(opts), not on_target(point), size)
            if args.root_first:
                priority = (not on_target(point), len(opts), size)
            if selected is None or priority < selected[0]:
                selected = (priority, opts)
        root_gaps = [
            (p, k, n) for p, k, n in sectors
            if on_target(p)
        ]
        intervals = exposed(patch, roots)
        score = (len(root_gaps), len(intervals), len(patch))
        if best is None or score < best[0]:
            best = (score, patch, label)
            print("best", score, "successor", label, flush=True)
        if not root_gaps and not intervals:
            return record("buried")
        if len(patch) >= args.dimers:
            return record("dimer cap")
        if selected is None:
            if args.corner_only:
                optional = []
                for p, start, size in sectors:
                    if (p, start, size) in root_gaps:
                        opts = tuple(fans(p, start, size, patch))
                        if opts:
                            optional.append((len(opts), opts))
                if optional:
                    selected = min(optional, key=lambda x: x[0])
            record("open")
        if selected is None:
            return "open"
        for fan in selected[1]:
            outcome = visit(patch + fan, label)
            if outcome in ("buried", "node cap"):
                return outcome
        return "returned"

    outcomes = []
    for label, move in moves.items():
        successor = compose(roots[1], move)
        if successor in roots:
            patch = roots
            mode = "return"
        elif not disjoint(successor, roots):
            outcomes.append([label, "overlap"])
            continue
        else:
            patch = roots + (successor,)
            mode = "new"
        before = stats.copy()
        result = visit(patch, label)
        delta = stats - before
        delta.pop("max dimers", None)
        outcomes.append([label, mode, result, dict(delta)])
        print(outcomes[-1], flush=True)
    result = {"a": str(a), "field": "u=sqrt(3)+sqrt(7)",
              "moves": [list(x) for x in moves], "nodes": args.nodes,
              "dimers": args.dimers, "corner_only": args.corner_only, "root_first": args.root_first,
              "outcomes": outcomes, "counts": dict(stats), "leaves": leaves}
    if best:
        result["best"] = [best[0], poses_json(best[1]), best[2]]
    if args.out:
        args.out.write_text(json.dumps(result, indent=2) + "\n")
    print("counts", dict(stats), flush=True)


if __name__ == "__main__":
    main()
