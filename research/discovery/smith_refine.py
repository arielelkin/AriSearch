"""Bounded, exact nearest-frontier backtracking in the Cartesian frame."""
from fractions import Fraction
from functools import lru_cache
from math import lcm
from random import Random
from time import monotonic

from .smith_angles import _half, _primitive
from .smith_generate import multiply_angles
from .smith_growth import (
    _box, _candidates, _diameter_squared, _distance_squared,
    _edges, _encode_point, _line, _overlap, _point_on_line, _polygon,
    _seed_point, sub, verify_patch,
)

TARGET_DEPTH_SQUARED = Fraction(9, 4)
NODE_CAP = 2000
TILE_CAP = 90
SECONDS_CAP = 12
GAP_STATE_CAP = 3000


def _segment(a, b, point):
    line, lo, hi = _line(a, b)
    return (a, b, line, lo, hi, _distance_squared(point, a, b, 1))


def _cut(segment, lo, hi, point):
    a, b, line, u, v, _ = segment
    lo, hi = max(lo, min(u, v)), min(hi, max(u, v))
    if lo >= hi:
        yield segment
        return
    if u < v:
        if u < lo:
            yield _segment(a, _point_on_line(line, lo), point)
        if hi < v:
            yield _segment(_point_on_line(line, hi), b, point)
    else:
        if hi < u:
            yield _segment(a, _point_on_line(line, hi), point)
        if v < lo:
            yield _segment(_point_on_line(line, lo), b, point)


def _extend(frontier, poly, point):
    """Cancel opposite coincident intervals, retaining all unmatched fragments."""
    frontier = list(frontier)
    for a, b in _edges(poly):
        edge = _segment(a, b, point)
        _, _, line, u, v, _ = edge
        incoming = [edge]
        for position in range(len(frontier) - 1, -1, -1):
            segment = frontier[position]
            _, _, other, x, y, _ = segment
            if line != other or (u < v) == (x < y):
                continue
            lo, hi = max(min(u, v), min(x, y)), min(max(u, v), max(x, y))
            if lo >= hi:
                continue
            frontier[position:position + 1] = _cut(segment, lo, hi, point)
            incoming = [fragment for part in incoming for fragment in _cut(part, lo, hi, point)]
        frontier.extend(incoming)
    return tuple(sorted(frontier, key=lambda segment: segment[-1]))


def _angle(a, b):
    real = a[0]*b[0] + a[1]*b[1]
    imag = a[0]*b[1] - a[1]*b[0]
    scale = lcm(real.denominator, imag.denominator)
    return _primitive((int(real * scale), int(imag * scale)))


def _gap_inventory(polygons):
    """Enumerate possible gap angles through one complete turn, or skip pruning."""
    atoms = {(-1, 0)}
    for poly in polygons:
        for i, p in enumerate(poly):
            atoms.add(_angle(sub(poly[(i + 1) % len(poly)], p), sub(poly[i - 1], p)))
    sums = {(1, 0)}
    agenda = [((1, 0), 0)]
    atoms = sorted(atoms)
    visited = set()
    while agenda:
        product, begins = agenda.pop()
        for i in range(begins, len(atoms)):
            total = _primitive(multiply_angles(product, atoms[i]))
            if _half(product) and not _half(total):
                continue
            sums.add(total)
            state = (total, i)
            if state in visited:
                continue
            visited.add(state)
            if len(visited) >= GAP_STATE_CAP:
                return None
            agenda.append(state)
    return sums


def _blocked_corner(frontier, point, target, inventory):
    if inventory is None:
        return False
    incoming = {}
    outgoing = {}
    for a, b, _, _, _, distance in frontier:
        if distance >= target:
            break
        incoming.setdefault(b, []).append(a)
        outgoing.setdefault(a, []).append(b)
    for vertex, before in incoming.items():
        after = outgoing.get(vertex, ())
        if len(before) != 1 or len(after) != 1:
            continue
        if sum((a-b)**2 for a, b in zip(vertex, point)) >= target:
            continue
        if _angle(sub(before[0], vertex), sub(after[0], vertex)) not in inventory:
            return True
    return False


def refine(polygons, tile, seed):
    """Start from the unchanged singleton of species tile, with seeded tie-breaking."""
    polygons = tuple(map(_polygon, polygons))
    if type(tile) is not int or not 0 <= tile < len(polygons):
        raise ValueError("invalid tile index")
    started = monotonic()
    rng = Random(seed)
    point = _seed_point(polygons[tile])
    diameter = _diameter_squared(polygons, 1)
    target = diameter * TARGET_DEPTH_SQUARED
    inventory = _gap_inventory(polygons)
    initial = ((tile, polygons[tile]),)
    initial_boundary = _extend((), polygons[tile], point)
    best = initial
    best_key = (False, initial_boundary[0][-1], 0, 1)
    nodes = 0
    visited = set()
    termination = "sampled-contacts-exhausted"
    reached_tile_cap = False

    @lru_cache(maxsize=2048)
    def radius(poly):
        return max(sum((a-b)**2 for a, b in zip(p, point)) for p in poly)

    @lru_cache(maxsize=1024)
    def candidates(a, b):
        options = {}
        line, _, _ = _line(a, b)
        for contact, species, poly in _candidates(polygons, a, b, 1):
            key = species, tuple(sorted(poly))
            for i, j in _edges(poly):
                other, lo, hi = _line(i, j)
                if other == line:
                    options.setdefault(key, (contact, species, poly, _box(poly), min(lo, hi), max(lo, hi)))
                    break
        return tuple(options.values())

    def available(frontier_edge, placements, boxes):
        a, b, _, u, v, _ = frontier_edge
        # The target point lies strictly inside the exposed segment. A child
        # may meet it at an endpoint, which leaves an adjacent fragment exposed.
        t = (u + v) / 2
        options = []
        for contact, species, poly, box, lo, hi in candidates(a, b):
            if not lo <= t <= hi:
                continue
            if any(_overlap(poly, box, p, pb) for (_, p), pb in zip(placements, boxes)):
                continue
            options.append((contact, species, poly, box))
        return options

    def search(placements, boxes, frontier, radii):
        nonlocal best_key, best, nodes, termination, reached_tile_cap
        depth = frontier[0][-1]
        buried = sum(r is not None and r < depth for r in radii)
        success = depth >= target and buried == len(polygons)
        score = (success, depth, buried, len(placements))
        if score > best_key:
            best_key, best = score, placements
        if success:
            termination = "target-depth"
            return True
        if nodes >= NODE_CAP:
            termination = "node-cap"
            return True
        if monotonic() - started >= SECONDS_CAP:
            termination = "time-cap"
            return True
        if len(placements) >= TILE_CAP:
            reached_tile_cap = True
            return False
        if _blocked_corner(frontier, point, target, inventory):
            return False
        options = available(frontier[0], placements, boxes)
        if not options:
            return False
        children = []
        for contact, species, poly, box in options:
            child = (*placements, (species, poly))
            key = frozenset((i, tuple(sorted(p))) for i, p in child)
            if key in visited:
                continue
            boundary = _extend(frontier, poly, point)
            profile = tuple(s[-1] for s in boundary[:6])
            r = radius(poly)
            improved = radii[species] is None or r < radii[species]
            child_radii = list(radii)
            if improved:
                child_radii[species] = r
            central_species = improved and r < target
            children.append((central_species, profile, contact, rng.random(), key, child,
                             (*boxes, box), boundary, tuple(child_radii)))
        children.sort(key=lambda item: item[:4], reverse=True)
        for _, _, _, _, key, child, child_boxes, boundary, child_radii in children:
            if key in visited:
                continue
            visited.add(key)
            nodes += 1
            if search(child, child_boxes, boundary, child_radii):
                return True
        return False

    species_radii = tuple(radius(polygons[tile]) if i == tile else None
                          for i in range(len(polygons)))
    search(initial, (_box(polygons[tile]),), initial_boundary, species_radii)
    raw = [{"tile": species, "polygon": [_encode_point(p) for p in poly]} for species, poly in best]
    result = verify_patch(polygons, raw, frame="cartesian")
    if Fraction(result["depth_squared"]) * diameter != best_key[1]:
        raise ValueError("incremental boundary disagrees with exact patch verification")
    buried_species = sorted({species for species, poly in best if radius(poly) < best_key[1]})
    result.update(
        placements=raw, frame="cartesian", random_seed=seed, seed_source={"tile": tile},
        initial_tile_count=1, initial_depth_squared=str(initial_boundary[0][-1] / diameter),
        termination=termination, evaluated_nodes=nodes, node_cap=NODE_CAP, tile_cap=TILE_CAP,
        target_depth_squared=str(TARGET_DEPTH_SQUARED), seconds_cap=SECONDS_CAP,
        reached_tile_cap=reached_tile_cap, buried_species=buried_species,
        gap_state_cap=GAP_STATE_CAP, complete_gap_inventory=inventory is not None,
        elapsed_seconds=round(monotonic() - started, 6),
    )
    return result
