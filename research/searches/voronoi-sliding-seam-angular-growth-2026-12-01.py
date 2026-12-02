"""Grow the two-pentagon seam while pruning impossible angles at every new contact."""

from fractions import Fraction as F
from functools import cmp_to_key
import runpy
from pathlib import Path
from functools import lru_cache
import sys

DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parents[1]))
c = runpy.run_path(str(DIR / "voronoi-cross-seam-side-covers-2026-12-01.py"))
h = c["H"]
sub, dot, cross, unit = [h[k] for k in ("sub", "dot", "cross", "unit")]


def half(z):
    return int(z[1] < 0 or (z[1] == 0 and z[0] < 0))


def compare(a, b):
    if half(a) != half(b):
        return 1 if half(a) else -1
    z = cross(a, b)
    return -1 if z > 0 else 1 if z < 0 else 0


def space(polygons):
    types = sorted(set(sum(c["words"](polygons), [])) | {(-1, 0)})
    seen = set()
    stack = [((1, 0), 0, 0)]
    while stack:
        z, k, n = stack.pop()
        for i in range(k, len(types)):
            x, y = types[i]
            w = unit((z[0] * x - 3 * z[1] * y, z[0] * y + z[1] * x))
            turns = n + (half(w) != half(z))
            if turns >= 2:
                continue
            if (w, i) not in seen:
                seen.add((w, i))
                stack.append((w, i, turns))
    return {z for z, i in seen}


def defects(polys, allowed):
    points = set(p for poly in polys for p in poly)
    bad = []
    for p in points:
        cones = []
        for poly in polys:
            if p in poly:
                i = poly.index(p)
                a, b = poly[(i + 1) % 5], poly[i - 1]
                cones.append((unit(sub(a, p)), unit(sub(b, p))))
            else:
                for a, b in h["sides"](poly):
                    if c["candidate"]["onseg"](p, a, b) is not None:
                        cones.append((unit(sub(b, p)), unit(sub(a, p))))
                        break
        if len(cones) == 1:
            continue
        cones.sort(key=lambda t: cmp_to_key(compare)(t[0]))
        for (_, a), (b, _) in zip(cones, cones[1:] + cones[:1]):
            if a == b:
                continue
            z = unit((dot(a, b), cross(a, b)))
            if z not in allowed:
                bad.append([p, z])
    return bad


def unpack(raw):
    return [tuple(tuple(map(F, p)) for p in row["polygon"]) for row in raw]


from research.discovery import smith_growth as G
import json
from random import Random


@lru_cache(maxsize=50000)
def cone(poly, p):
    if p in poly:
        i = poly.index(p)
        return unit(sub(poly[(i + 1) % 5], p)), unit(sub(poly[i - 1], p))
    for a, b in h["sides"](poly):
        if (
            min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
            and not cross(sub(b, a), sub(p, a))
        ):
            return unit(sub(b, p)), unit(sub(a, p))
    return None


def in_box(p, box):
    return box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3]


def cone_ok(arcs, allowed):
    if len(arcs) <= 1:
        return True
    arcs = sorted(arcs, key=lambda t: cmp_to_key(compare)(t[0]))
    return all(
        a == b or unit((dot(a, b), cross(a, b))) in allowed
        for (_, a), (b, _) in zip(arcs, arcs[1:] + arcs[:1])
    )


def admissible(old, new, old_boxes, box, allowed):
    # At any vertex newly shared by two polygons, the old partial fan changes.
    # All other existing and new vertices retain their previous gap feasibility.
    affected = set()
    near = [
        p
        for (_, p), b in zip(old, old_boxes)
        if b[0] <= box[1] and box[0] <= b[1] and b[2] <= box[3] and box[2] <= b[3]
    ]
    for p in near:
        for v in p:
            if in_box(v, box) and cone(new, v):
                affected.add(v)
        for v in new:
            if cone(p, v):
                affected.add(v)
    for v in affected:
        arcs = [z for p in [new, *near] if (z := cone(p, v))]
        if not cone_ok(arcs, allowed):
            return False
    return True


def run(polygons, initial, nodes, beam_width=4, child_cap=6, seed_index=0):
    polygons = tuple(map(G._polygon, polygons))
    k = 3
    W = space(polygons)
    initial = tuple(G._read_placements(polygons, initial, k))
    seed = G._seed_point(initial[seed_index][1])
    rng = Random(81 + seed_index)
    frontier, _ = G._boundary(initial)
    initial_score = G._frontier_profile(frontier, seed, k)
    best = (initial_score, initial, tuple(G._box(p) for _, p in initial), frontier)
    beam = [best]
    visited = set()
    n = 0
    bad = 0
    levels = []
    while n < nodes and len(levels) < 26:
        children = []
        for _, patch, boxes, frontier in beam:
            edges = sorted(
                frontier, key=lambda e: G._distance_squared(seed, e[1], e[2], k)
            )
            own = 0
            for _, a, b in edges[:8]:
                options = list(G._candidates(polygons, a, b, k))
                rng.shuffle(options)
                options.sort(key=lambda t: t[0], reverse=True)
                for contact, s, p in options:
                    box = G._box(p)
                    if any(
                        G._overlap(p, box, q, bx) for (_, q), bx in zip(patch, boxes)
                    ):
                        continue
                    new = (*patch, (s, p))
                    sig = frozenset((i, tuple(sorted(v))) for i, v in new)
                    if sig in visited:
                        continue
                    visited.add(sig)
                    if not admissible(patch, p, boxes, box, W):
                        bad += 1
                        continue
                    n += 1
                    own += 1
                    front, _ = G._boundary(new)
                    score = G._frontier_profile(front, seed, k)
                    child = score, new, (*boxes, box), front
                    children.append(child)
                    if (score[0], score, len(new)) > (
                        best[0][0],
                        best[0],
                        len(best[1]),
                    ):
                        best = child
                    if n >= nodes or own >= child_cap:
                        break
                if n >= nodes or own >= child_cap:
                    break
            if n >= nodes:
                break
        if not children:
            break
        children.sort(key=lambda item: item[0], reverse=True)
        beam = children[:beam_width]
        levels.append(len(children))
        print(
            "level",
            len(levels),
            "size",
            len(best[1]),
            "children",
            n,
            "discarded",
            bad,
            flush=True,
            file=sys.stderr,
        )
    raw = [{"tile": s, "polygon": [G._encode_point(v) for v in p]} for s, p in best[1]]
    assert not defects(unpack(raw), W)
    metrics = G.verify_patch(
        polygons, [raw[seed_index], *raw[:seed_index], *raw[seed_index + 1 :]]
    )
    return {
        "placements": raw,
        "seed_index": seed_index,
        "depth_squared": metrics["depth_squared"],
        "graph_depth": metrics["seed_depth"],
        "levels": levels,
        "explored": n,
        "discarded": bad,
    }


def verify_saved(polygons, data):
    raw = data["placements"]
    native = unpack(raw)
    assert not defects(native, space(polygons))
    surrounded = []
    for i, rec in enumerate(raw):
        metrics = G.verify_patch(polygons, [rec, *raw[:i], *raw[i + 1 :]])
        if i == data["seed_index"]:
            assert metrics["depth_squared"] == data["depth_squared"]
            assert metrics["seed_depth"] == data["graph_depth"]
        if not metrics["seed_depth"]:
            continue
        complete = True
        for p in native[i]:
            arcs = sorted(
                (z for q in native if (z := cone(q, p))),
                key=lambda t: cmp_to_key(compare)(t[0]),
            )
            complete &= all(a == b for (_, a), (b, _) in zip(arcs, arcs[1:] + arcs[:1]))
        surrounded.append((rec["tile"], complete))
    return (
        len(raw),
        len(surrounded),
        sum(v for _, v in surrounded),
        sorted({s for s, v in surrounded if v}),
    )


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    parser.add_argument("--nodes", type=int, default=300)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--cap", type=int, default=6)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--initial", type=Path)
    args = parser.parse_args()
    d = runpy.run_path(str(DIR / "voronoi-sliding-macro-seam-2026-12-01.py"))
    polygons = d["shapes"]()
    if args.check:
        result = verify_saved(polygons, json.loads(args.check.read_text()))
        assert result == (23, 8, 7, [0, 1])
        print(
            "Verified 23 placements, eight edge-surrounded tiles, seven geometrically complete seeds."
        )
    else:
        initial = (
            json.loads(args.initial.read_text())["placements"]
            if args.initial
            else d["double"](polygons)
        )
        print(
            json.dumps(
                run(polygons, initial, args.nodes, args.width, args.cap, args.seed),
                indent=2,
            )
        )
