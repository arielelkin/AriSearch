"""Bounded patch growth and exact exposed-boundary depth for the Smith pilot.

A frame has metric diag(1, k), with k=1 in Cartesian coordinates and k=3
for the kite catalogue. The search samples rational isometries, aligning
endpoints or midpoints of edges. It reports only witnesses of finite growth.
"""
from __future__ import annotations

from collections import defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import isqrt
from random import Random

from research.discovery.verify import cross, interiors_overlap, sub


def _add(a, b):
    return a[0] + b[0], a[1] + b[1]


def _scale(s, p):
    return s * p[0], s * p[1]


def _edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def _metric_dot(a, b, k):
    return a[0] * b[0] + k * a[1] * b[1]


def _polygon(raw):
    poly = []
    for p in raw:
        if len(p) != 2 or any(type(v) not in (int, str, Fraction) for v in p):
            raise ValueError("expected exact rational coordinate pairs")
        poly.append(tuple(Fraction(v) for v in p))
    poly = tuple(poly)
    if len(set(poly)) != len(poly) or len(poly) < 3:
        raise ValueError("expected distinct vertices of a convex polygon")
    for a, b in _edges(poly):
        if any(cross(sub(b, a), sub(p, a)) <= 0 for p in poly if p not in (a, b)):
            raise ValueError("expected a strictly convex counterclockwise polygon")
    return poly


def _box(poly):
    x, y = zip(*poly)
    return min(x), max(x), min(y), max(y)


def _overlap(a, box_a, b, box_b):
    if any(box_a[i + 1] <= box_b[i] or box_b[i + 1] <= box_a[i] for i in (0, 2)):
        return False
    return interiors_overlap(a, b)


def _line(a, b):
    dx, dy = sub(b, a)
    if dx:
        slope = dy / dx
        return (0, slope, a[1] - slope * a[0]), a[0], b[0]
    return (1, a[0]), a[1], b[1]


def _point_on_line(line, t):
    if line[0]:
        return line[1], t
    return t, line[1] * t + line[2]


def _boundary(placements):
    """Split every supporting line at edge endpoints and classify its open intervals."""
    lines = defaultdict(lambda: defaultdict(list))
    for index, (_, poly) in enumerate(placements):
        for a, b in _edges(poly):
            line, u, v = _line(a, b)
            direction = 1 if u < v else -1
            lines[line][min(u, v)].append((index, direction, True))
            lines[line][max(u, v)].append((index, direction, False))
    exposed = []
    adjacent = [set() for _ in placements]
    for line, events in sorted(lines.items()):
        positions = sorted(events)
        active = {}
        for u, v in zip(positions, positions[1:]):
            # Apply removals first, so collinear continuations preserve the new edge.
            for index, direction, begins in sorted(events[u], key=lambda event: event[2]):
                if begins:
                    active[index] = direction
                else:
                    del active[index]
            if len(active) == 1:
                (index, direction), = active.items()
                a, b = _point_on_line(line, u), _point_on_line(line, v)
                exposed.append((index, a, b) if direction == 1 else (index, b, a))
            elif active:
                if len(active) != 2 or sum(active.values()) != 0:
                    raise ValueError("incompatible coincident edges")
                i, j = active
                adjacent[i].add(j)
                adjacent[j].add(i)
    return exposed, adjacent


def _distance_squared(p, a, b, k):
    edge = sub(b, a)
    t = _metric_dot(sub(p, a), edge, k) / _metric_dot(edge, edge, k)
    delta = sub(p, _add(a, _scale(max(0, min(1, t)), edge)))
    return _metric_dot(delta, delta, k)


def _graph_distances(adjacency):
    distances = {0: 0}
    queue = deque([0])
    while queue:
        index = queue.popleft()
        for other in adjacency[index] - distances.keys():
            distances[other] = distances[index] + 1
            queue.append(other)
    if len(distances) != len(adjacency):
        raise ValueError("placements must be connected by positive-length contacts")
    return distances


def _diameter_squared(polygons, k):
    return max(_metric_dot(delta, delta, k) for poly in polygons
               for a, b in combinations(poly, 2) for delta in [sub(a, b)])


def _seed_point(poly):
    return tuple(sum(axis) / len(poly) for axis in zip(*poly))


def _depth(exposed, seed, diameter_squared, k):
    return min(_distance_squared(seed, a, b, k) for _, a, b in exposed) / diameter_squared


def _rational_sqrt(value):
    numerator, denominator = isqrt(value.numerator), isqrt(value.denominator)
    if numerator ** 2 == value.numerator and denominator ** 2 == value.denominator:
        return Fraction(numerator, denominator)
    return None


@lru_cache(maxsize=2048)
def _poses(polygons, direction, k):
    """Each pose puts one full edge on the origin ray in the supplied direction."""
    poses = []
    ray_norm = _metric_dot(direction, direction, k)
    for tile, source in enumerate(polygons):
        reflected = tuple((x, -y) for x, y in reversed(source))
        seen = set()
        for poly in (source, reflected):
            for a, b in _edges(poly):
                edge = sub(b, a)
                length = _metric_dot(edge, edge, k)
                multiplier = _rational_sqrt(length / ray_norm)
                if multiplier is None:
                    continue
                new_edge = _scale(multiplier, direction)
                cos = _metric_dot(edge, new_edge, k) / length
                sin_scaled = cross(edge, new_edge) / length
                rotated = tuple((cos * x - k * sin_scaled * y, sin_scaled * x + cos * y)
                                for p in poly for x, y in [sub(p, a)])
                signature = tuple(sorted(rotated))
                if signature not in seen:
                    seen.add(signature)
                    poses.append((tile, rotated, new_edge))
    return tuple(poses)


def _candidates(polygons, a, b, k):
    reverse_edge = sub(a, b)
    axis = 0 if reverse_edge[0] else 1
    direction = _scale(1 / abs(reverse_edge[axis]), reverse_edge)
    seen = set()
    for tile, base, edge in _poses(polygons, direction, k):
        for candidate_anchor in (0, Fraction(1, 2), 1):
            for exposed_anchor in (0, Fraction(1, 2), 1):
                offset = _add(b, _add(_scale(exposed_anchor, reverse_edge),
                                      _scale(-candidate_anchor, edge)))
                lo, hi = sorted((offset[axis], offset[axis] + edge[axis]))
                contact = min(hi, max(a[axis], b[axis])) - max(lo, min(a[axis], b[axis]))
                if contact <= 0:
                    continue
                key = tile, base, offset
                if key not in seen:
                    seen.add(key)
                    yield contact, tile, tuple(_add(p, offset) for p in base)


def _edge_order(exposed, seed, k, rng):
    # Randomly vary equal or nearby priorities across attempts.
    return sorted(exposed, key=lambda e: _distance_squared(seed, e[1], e[2], k)
                  * Fraction(rng.randrange(75, 126), 100))


def _grow(polygons, initial, k, rng, max_tiles, edge_budget):
    placements = list(initial)
    boxes = [_box(poly) for _, poly in placements]
    seed = _seed_point(placements[0][1])
    exposed, _ = _boundary(placements)
    while len(placements) < max_tiles:
        chosen = None
        for _, a, b in _edge_order(exposed, seed, k, rng)[:edge_budget]:
            options = list(_candidates(polygons, a, b, k))
            rng.shuffle(options)
            options.sort(key=lambda option: option[0], reverse=True)
            for _, tile, poly in options:
                box = _box(poly)
                if any(_overlap(poly, box, p, pb) for (_, p), pb in zip(placements, boxes)):
                    continue
                chosen = tile, poly, box
                break
            if chosen:
                break
        if chosen is None:
            reason = "exposed-edge-budget" if len(exposed) > edge_budget else "sampled-contacts-exhausted"
            return placements, reason
        tile, poly, box = chosen
        placements.append((tile, poly))
        boxes.append(box)
        exposed, _ = _boundary(placements)
    return placements, "tile-budget"


def _frontier_profile(exposed, seed, k):
    return tuple(sorted(_distance_squared(seed, a, b, k) for _, a, b in exposed)[:8])


def _beam_grow(polygons, initial, k, rng, max_tiles, edge_budget, node_budget, beam_width):
    """Retain alternate early placements, with exact clearance as the main score."""
    seed = _seed_point(initial[0][1])
    placements = tuple(initial)
    exposed, _ = _boundary(placements)
    initial_score = _frontier_profile(exposed, seed, k)
    beam = [(initial_score, placements, tuple(_box(poly) for _, poly in placements), exposed)]
    best = beam[0]
    nodes = 0
    visited = set()
    for _ in range(len(initial), max_tiles):
        children = []
        for _, parent, boxes, frontier in beam:
            edges = sorted(frontier, key=lambda e: _distance_squared(seed, e[1], e[2], k))
            own_nodes = 0
            # Give each parent a comparable share of child evaluations at a level.
            parent_budget = max(beam_width, 4)
            for _, a, b in edges[:edge_budget]:
                options = list(_candidates(polygons, a, b, k))
                rng.shuffle(options)
                options.sort(key=lambda option: option[0], reverse=True)
                for _, tile, poly in options:
                    if nodes == node_budget or own_nodes == parent_budget:
                        break
                    box = _box(poly)
                    if any(_overlap(poly, box, p, pb) for (_, p), pb in zip(parent, boxes)):
                        continue
                    child = (*parent, (tile, poly))
                    key = frozenset((i, tuple(sorted(p))) for i, p in child)
                    if key in visited:
                        continue
                    visited.add(key)
                    nodes += 1
                    own_nodes += 1
                    boundary, _ = _boundary(child)
                    score = _frontier_profile(boundary, seed, k)
                    state = score, child, (*boxes, box), boundary
                    children.append(state)
                    if (score[0], len(child), score) > (best[0][0], len(best[1]), best[0]):
                        best = state
                if nodes == node_budget or own_nodes == parent_budget:
                    break
            if nodes == node_budget:
                return best[1], "node-budget", nodes
        if not children:
            return best[1], "beam-exhausted", nodes
        children.sort(key=lambda state: state[0], reverse=True)
        beam = children[:beam_width]
    return best[1], "tile-budget", nodes


def _encode_point(p):
    return [v.numerator if v.denominator == 1 else str(v) for v in p]


def _frame_metric(frame):
    if frame not in ("cartesian", "sqrt3"):
        raise ValueError("unknown coordinate frame")
    return 3 if frame == "sqrt3" else 1


def _distance_word(poly, k):
    return tuple(_metric_dot(delta, delta, k) for p in poly for q in poly
                 for delta in [sub(p, q)])


def _congruent(poly, source, k):
    if len(poly) != len(source):
        return False
    word = _distance_word(poly, k)
    return any(word == _distance_word(loop[i:] + loop[:i], k)
               for loop in (source, source[::-1]) for i in range(len(loop)))


def _read_placements(polygons, raw, k):
    placements = []
    boxes = []
    for item in raw:
        tile, poly = item["tile"], _polygon(item["polygon"])
        if type(tile) is not int or not 0 <= tile < len(polygons):
            raise ValueError("invalid tile index")
        if not _congruent(poly, polygons[tile], k):
            raise ValueError("placement is not congruent to its prototile")
        box = _box(poly)
        if any(_overlap(poly, box, p, pb) for (_, p), pb in zip(placements, boxes)):
            raise ValueError("overlapping placements")
        placements.append((tile, poly))
        boxes.append(box)
    if not placements:
        raise ValueError("expected at least one seed placement")
    return placements


def verify_patch(polygons, raw_placements, *, frame="sqrt3"):
    """Read an exported placement list and recompute its metrics from exact geometry."""
    polygons = tuple(map(_polygon, polygons))
    k = _frame_metric(frame)
    placements = _read_placements(polygons, raw_placements, k)
    exposed, adjacency = _boundary(placements)
    distances = _graph_distances(adjacency)
    seed = _seed_point(placements[0][1])
    depth = _depth(exposed, seed, _diameter_squared(polygons, k), k)
    return {
        "tile_count": len(placements),
        "seed_index": 0,
        "seed_point": _encode_point(seed),
        "depth_squared": str(depth),
        "seed_depth": min(distances[index] for index, _, _ in exposed),
        "exposed_segments": [
            {"placement": index, "edge": [_encode_point(a), _encode_point(b)]}
            for index, a, b in exposed
        ],
    }


def grow_patches(polygons, *, attempts=4, max_tiles=28, random_seed=0,
                 frame="sqrt3", seed_patches=(), edge_budget=12, strategy="greedy",
                 node_budget=240, beam_width=6):
    """Return verified exact patch metrics, using greedy or bounded beam search.

    The beam cap counts distinct feasible child patches per attempt.
    """
    polygons = tuple(map(_polygon, polygons))
    k = _frame_metric(frame)
    if not polygons or min(attempts, max_tiles, edge_budget) < 1:
        raise ValueError("expected prototiles and positive search bounds")
    if strategy not in ("greedy", "beam") or min(node_budget, beam_width) < 1:
        raise ValueError("expected greedy or beam strategy and positive beam bounds")
    diameter_squared = _diameter_squared(polygons, k)
    seeds = [({"tile": tile}, [(tile, poly)]) for tile, poly in enumerate(polygons)]
    seeds.extend(({"motif": index}, _read_placements(polygons, raw, k))
                 for index, raw in enumerate(seed_patches))
    for _, initial in seeds:
        if len(initial) > max_tiles:
            raise ValueError("seed patch exceeds max_tiles")
        _graph_distances(_boundary(initial)[1])
    results = []
    for attempt in range(attempts):
        seed_source, initial = seeds[attempt % len(seeds)]
        attempt_seed = random_seed + attempt
        rng = Random(attempt_seed)
        if strategy == "beam":
            placements, termination, nodes = _beam_grow(
                polygons, initial, k, rng, max_tiles, edge_budget, node_budget, beam_width
            )
        else:
            placements, termination = _grow(polygons, initial, k, rng, max_tiles, edge_budget)
        raw = [{"tile": tile, "polygon": [_encode_point(p) for p in poly]}
               for tile, poly in placements]
        result = verify_patch(polygons, raw, frame=frame)
        result.update(attempt=attempt, random_seed=attempt_seed, seed_source=seed_source,
                      initial_tile_count=len(initial), placements=raw, termination=termination)
        if strategy == "beam":
            result["evaluated_nodes"] = nodes
        results.append(result)
    best = max(results, key=lambda row: (Fraction(row["depth_squared"]), row["seed_depth"],
                                         row["tile_count"]))
    summary = {"attempts": results, "best": best, "frame": frame, "max_tiles": max_tiles,
               "edge_budget": edge_budget, "diameter_squared": str(diameter_squared)}
    if strategy == "beam":
        summary.update(strategy=strategy, node_budget=node_budget, beam_width=beam_width)
    return summary
