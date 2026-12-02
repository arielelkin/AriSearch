"""Finite two-period attacks for exact Cartesian Smith discovery candidates.

The lattice branch scans bounded square-lattice HNF quotients, with integer
phases and the eight square-lattice isometries. Additional constructions use
a covered convex parent, motif vertex differences and exact full-edge joins. Unresolved runs are scoped
to these attacks and cannot establish shape-only forcing.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, islice, product
from math import ceil, floor, lcm

from ortools.sat.python import cp_model

from . import boundary_screen, boundary_verify, boundary_words, verify
from .screen import hnf_domains


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def mul(n, p):
    return n * p[0], n * p[1]


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def squared_distance(p, q):
    x, y = verify.sub(p, q)
    return x*x + y*y


def congruent(a, b):
    """Cyclic or reversed correspondence of exact Cartesian distances."""
    n = len(a)
    return len(b) == n and any(
        all(squared_distance(a[i], a[j]) ==
            squared_distance(b[(k+d*i) % n], b[(k+d*j) % n])
            for i, j in combinations(range(n), 2))
        for k, d in product(range(n), (-1, 1))
    )


def lattice_coordinates(poly, u, v, det):
    alpha = [Fraction(verify.cross(p, v)) / det for p in poly]
    beta = [Fraction(verify.cross(u, p)) / det for p in poly]
    return min(alpha), max(alpha), min(beta), max(beta)


def translate_overlaps(a, b, bounds_a, bounds_b, u, v, *, same=False):
    a_min_x, a_max_x, a_min_y, a_max_y = bounds_a
    b_min_x, b_max_x, b_min_y, b_max_y = bounds_b
    for m in range(floor(a_min_x-b_max_x)+1, ceil(a_max_x-b_min_x)):
        for n in range(floor(a_min_y-b_max_y)+1, ceil(a_max_y-b_min_y)):
            if same and m == n == 0:
                continue
            shift = add(mul(m, u), mul(n, v))
            if verify.interiors_overlap(a, verify.shift(b, shift)):
                return True
    return False


def verify_witness(candidate, witness, required_species):
    """Check candidate binding, congruence, all periodic overlaps and area."""
    verify.require(candidate.get("frame", "cartesian") == "cartesian", "expected Cartesian coordinates")
    verify.require(witness["kind"] == "cartesian_periodic", "wrong witness kind")
    polygons = tuple(verify.convex_polygon(p) for p in candidate["polygons"])
    verify.require(witness["candidate"] == candidate["id"], "wrong candidate ID")
    scale = witness["coordinate_scale"]
    verify.require(type(scale) is int and scale > 0, "invalid witness coordinate scale")
    prototypes = [tuple(mul(scale, q) for q in p) for p in polygons]
    u, v = verify.points(witness["period_vectors"])
    det = verify.cross(u, v)
    verify.require(det != 0, "dependent period vectors")
    placed = []
    actual = set()
    for item in witness["placements"]:
        species = item["species"]
        verify.require(type(species) is int and 0 <= species < len(prototypes),
                       "unknown species")
        poly = verify.convex_polygon(item["polygon"])
        verify.require(congruent(prototypes[species], poly), "incongruent placement")
        placed.append(poly)
        actual.add(species)
    verify.require(actual == set(required_species), "wrong species inventory")
    verify.require(sum(verify.area2(p) for p in placed) == 2*abs(det),
                   "period area differs from placement area")
    bounds = [lattice_coordinates(poly, u, v, det) for poly in placed]
    checks = 0
    for i, a in enumerate(placed):
        for j in range(i, len(placed)):
            verify.require(not translate_overlaps(a, placed[j], bounds[i], bounds[j],
                                                  u, v, same=i == j),
                           "periodic overlap")
            checks += 1
    # The locally finite union is closed, so a gap would have positive area.
    return {"valid": True, "placements": len(placed), "placement_pair_checks": checks}


def witness_for(candidate, tiles, periods, method):
    points = [p for _, poly in tiles for p in poly] + list(periods)
    scale = lcm(*(Fraction(value).denominator for p in points for value in p))
    def encode(p):
        return [int(value*scale) for value in p]

    witness = {"kind": "cartesian_periodic", "candidate": candidate["id"], "method": method,
               "coordinate_scale": scale, "period_vectors": [encode(p) for p in periods],
               "placements": [{"species": species, "polygon": [encode(p) for p in poly]}
                              for species, poly in tiles]}
    checked = verify_witness(candidate, witness, {species for species, _ in tiles})
    return {"status": "PERIODIC_WITNESS", "witness": witness, "verification": checked}


def translational_parent(tiles):
    """Return basis for a covered parallelogram or centrally symmetric hexagon."""
    polygons = [poly for _, poly in tiles]
    hull = verify.hull(p for poly in polygons for p in poly)
    n = len(hull)
    if n not in (4, 6):
        return None
    center2 = add(hull[0], hull[n//2])
    if any(add(hull[i], hull[i+n//2]) != center2 for i in range(n//2)):
        return None
    if sum(verify.area2(p) for p in polygons) != verify.area2(hull):
        return None
    if any(verify.interiors_overlap(a, b) for a, b in combinations(polygons, 2)):
        return None
    if n == 4:
        return verify.sub(hull[1], hull[0]), verify.sub(hull[-1], hull[0])
    return tuple(verify.sub(add(hull[i], hull[i+1]), center2) for i in (0, 1))


def joined_polygons(left, right):
    """Place every equal full edge of right opposite an edge of left."""
    for a, b in edges(left):
        target = verify.sub(a, b)
        norm = squared_distance(a, b)
        for reflect in (False, True):
            oriented = right if not reflect else tuple((x, -y) for x, y in reversed(right))
            for c, d in edges(oriented):
                if squared_distance(c, d) != norm:
                    continue
                x, y = verify.sub(d, c)
                s = Fraction(x*target[0]+y*target[1]) / norm
                t = Fraction(x*target[1]-y*target[0]) / norm
                placed = []
                for p in oriented:
                    dx, dy = verify.sub(p, c)
                    placed.append(add(b, (s*dx-t*dy, t*dx+s*dy)))
                yield tuple(placed)


def vertex_periods(tiles):
    """Try area-compatible bases whose vectors join two motif vertices."""
    polygons = tuple(poly for _, poly in tiles)
    if any(verify.interiors_overlap(a, b) for a, b in combinations(polygons, 2)):
        return None
    vertices = sorted({point for poly in polygons for point in poly})
    scale = lcm(*(Fraction(value).denominator for p in vertices for value in p))
    grid = [tuple(int(scale * value) for value in p) for p in vertices]
    vectors = sorted({verify.sub(q, p) for p, q in combinations(grid, 2)},
                     key=lambda v: (squared_distance((0, 0), v), v))
    area2 = sum(verify.area2(poly) for poly in polygons)
    scaled_area2 = int(scale**2 * area2)
    for x, y in combinations(vectors, 2):
        scaled_det = verify.cross(x, y)
        if 2*abs(scaled_det) != scaled_area2:
            continue
        u, v = mul(Fraction(1, scale), x), mul(Fraction(1, scale), y)
        det = Fraction(scaled_det, scale**2)
        bounds = [lattice_coordinates(poly, u, v, det) for poly in polygons]
        if all(not translate_overlaps(a, polygons[j], bounds[i], bounds[j], u, v,
                                      same=i == j)
               for i, a in enumerate(polygons) for j in range(i, len(polygons))):
            return u, v
    return None


def read_motif(prototypes, raw):
    """Validate supplied placement geometry in a common exact integer scaling."""
    tiles = []
    for item in raw:
        species = item["tile"]
        verify.require(type(species) is int and 0 <= species < len(prototypes),
                       "unknown motif species")
        raw_poly = item["polygon"]
        verify.require(all(len(p) == 2 and
                           all(type(value) in (int, str, Fraction) for value in p)
                           for p in raw_poly), "motif coordinates must be exact rational pairs")
        points = tuple(tuple(Fraction(value) for value in p) for p in raw_poly)
        scale = lcm(*(value.denominator for point in points for value in point))
        scaled = verify.convex_polygon([[int(scale * value) for value in p] for p in points])
        poly = tuple(mul(Fraction(1, scale), p) for p in scaled)
        verify.require(congruent(prototypes[species], poly), "incongruent motif placement")
        tiles.append((species, poly))
    verify.require(all(not verify.interiors_overlap(a, b)
                       for (_, a), (_, b) in combinations(tiles, 2)), "overlapping motif")
    return tiles


def search_supplied_motifs(candidate, inventory, motifs):
    attempts = []
    for index, tiles in motifs:
        if {species for species, _ in tiles} != set(inventory):
            continue
        attempts.append(index)
        periods = translational_parent(tiles) or vertex_periods(tiles)
        if periods:
            result = witness_for(candidate, tiles, periods, "supplied motif")
            result["witness"]["motif_index"] = index
            return result, attempts
    return None, attempts


def construct_witness(candidate, tiles):
    periods = translational_parent(tiles)
    if periods:
        return witness_for(candidate, tiles, periods, "given convex parent")
    periods = vertex_periods(tiles)
    if periods:
        return witness_for(candidate, tiles, periods, "vertex periods of given motif")
    if len(tiles) == 1:
        tiles = tiles * 2
    (first, left), (second, right) = tiles
    seen = set()
    for placed in joined_polygons(left, right):
        placed = verify.hull(placed)
        if placed in seen:
            continue
        seen.add(placed)
        pair = ((first, left), (second, placed))
        periods = translational_parent(pair)
        if periods:
            return witness_for(candidate, pair, periods, "full-edge convex parent")
        periods = vertex_periods(pair)
        if periods:
            return witness_for(candidate, pair, periods, "vertex periods of full-edge motif")
    return None


def motif_extensions(motif, next_tile):
    species, prototype = next_tile
    seen = set()
    for _, support in motif:
        for placed in joined_polygons(support, prototype):
            placed = verify.hull(placed)
            if placed in seen:
                continue
            seen.add(placed)
            if all(not verify.interiors_overlap(placed, poly) for _, poly in motif):
                yield motif + ((species, placed),)


def grow_full_edge_motifs(order, branch_limit):
    def grow(motif, remaining):
        if not remaining:
            yield motif
            return
        for extended in islice(motif_extensions(motif, remaining[0]), branch_limit):
            yield from grow(extended, remaining[1:])

    yield from grow(order[:1], order[1:])


def search_full_edge_motifs(candidate, tiles, cap, branch_limit):
    counts = {3: 0, 4: 0}
    seen = set()
    streams = []
    for order_prefix in product(tiles, repeat=3):
        for size in (3, 4):
            for tail in product(tiles, repeat=size-3):
                order = order_prefix + tail
                if len({species for species, _ in order}) == len(tiles):
                    streams.append(iter(grow_full_edge_motifs(order, branch_limit)))
    while streams and sum(counts.values()) < cap:
        pending = []
        for stream in streams:
            motif = next(stream, None)
            if motif is None:
                continue
            pending.append(stream)
            key = tuple(sorted(motif))
            if key in seen:
                continue
            seen.add(key)
            counts[len(motif)] += 1
            periods = translational_parent(motif) or vertex_periods(motif)
            if periods:
                return witness_for(candidate, motif, periods, "grown full-edge motif"), counts
            if sum(counts.values()) >= cap:
                break
        streams = pending
    return None, counts


def lattice_orientations(poly):
    masks = set()
    for swap, sx, sy in product((False, True), (-1, 1), (-1, 1)):
        oriented = tuple((sx*y, sy*x) if swap else (sx*x, sy*y) for x, y in poly)
        anchor = min(oriented)
        masks.add(verify.hull(verify.sub(p, anchor) for p in oriented))
    return sorted(masks)


def area_possible(areas, domain):
    if len(areas) == 1:
        return domain >= areas[0] and domain % areas[0] == 0
    a, b = areas
    return any(domain >= count*a+b and (domain-count*a) % b == 0
               for count in range(1, domain//a+1))


def solve_quotient(oriented, hnf, *, solve_seconds, max_placements):
    a, b, c = hnf
    u, v = (a, 0), (b, c)
    det = a*c
    size_bound = sum(len(masks) for _, masks in oriented)*det
    if size_bound > max_placements:
        return "PLACEMENT_CAP", []
    placements = []
    for species, masks in oriented:
        for i, j in product(range(a), range(c)):
            for mask in masks:
                poly = verify.shift(mask, (i, j))
                bounds = lattice_coordinates(poly, u, v, det)
                if not translate_overlaps(poly, poly, bounds, bounds, u, v, same=True):
                    placements.append((species, poly, bounds, (i, j) == (0, 0)))
    model = cp_model.CpModel()
    chosen = [model.new_bool_var(f"p{i}") for i in range(len(placements))]
    model.add(sum(verify.area2(p[1])*x for p, x in zip(placements, chosen)) == 2*det)
    for species, _ in oriented:
        # A global translation may move a distinguished copy's anchor to zero.
        anchored = species == oriented[0][0]
        model.add_bool_or([x for (kind, _, _, at_zero), x in zip(placements, chosen)
                           if kind == species and (at_zero or not anchored)])
    for i, (_, poly, bounds, _) in enumerate(placements):
        for j in range(i):
            _, other, other_bounds, _ = placements[j]
            if translate_overlaps(poly, other, bounds, other_bounds, u, v):
                model.add_at_most_one((chosen[i], chosen[j]))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = solve_seconds
    solver.parameters.max_deterministic_time = solve_seconds
    solver.parameters.num_search_workers = 1
    status = solver.solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.status_name(status), [(p[0], p[1]) for p, x in zip(placements, chosen)
                                            if solver.boolean_value(x)]
    return solver.status_name(status), []


def hunt_periods(candidate, *, max_index=32, max_hnf=128, solve_seconds=.1,
                 max_placements=384, max_motifs=8, max_grown_motifs=16,
                 motif_branch_limit=2):
    """Attack both-species and both omission cases with named finite limits."""
    verify.require(candidate.get("frame", "cartesian") == "cartesian", "expected Cartesian coordinates")
    verify.require(len(candidate["polygons"]) == 2, "expected two polygons")
    verify.require(max_index >= 1 and max_hnf >= 1 and max_placements >= 1 and
                   max_motifs >= 0 and max_grown_motifs >= 0 and motif_branch_limit >= 1 and
                   solve_seconds > 0, "invalid finite-search bound")
    prototypes = tuple(verify.convex_polygon(poly) for poly in candidate["polygons"])
    orientations = [(i, lattice_orientations(p)) for i, p in enumerate(prototypes)]
    motifs = [(index, read_motif(prototypes, raw))
              for index, raw in enumerate(candidate.get("motifs", ())[:max_motifs])
              if 1 <= len(raw) <= 3]
    domains = tuple(hnf_domains(max_index))
    runs = []
    for inventory in ((0,), (1,), (0, 1)):
        tiles = [(index, prototypes[index]) for index in inventory]
        proper = [orientations[index] for index in inventory]
        areas = [verify.area2(poly) for _, poly in tiles]
        eligible = [(a, b, c) for a, b, c in domains if area_possible(areas, 2*a*c)]
        attempts = []
        result, motif_attempts = search_supplied_motifs(candidate, inventory, motifs)
        if result is None:
            result = construct_witness(candidate, tiles)
        grown_counts = {3: 0, 4: 0}
        if result is None:
            result, grown_counts = search_full_edge_motifs(candidate, tiles, max_grown_motifs,
                                                          motif_branch_limit)
        if result is None:
            for a, b, c in eligible[:max_hnf]:
                status, placed = solve_quotient(proper, (a, b, c),
                                               solve_seconds=solve_seconds,
                                               max_placements=max_placements)
                attempts.append({"hnf": [a, b, c], "status": status})
                if placed:
                    result = witness_for(candidate, placed, ((a, 0), (b, c)), "integer HNF")
                    break
        runs.append({"species": list(inventory), "attempts": attempts,
                     "supplied_motifs_tested": motif_attempts,
                     "grown_motifs_tested": {str(n): count for n, count in grown_counts.items()},
                     "area_compatible_hnf_domains": len(eligible),
                     "completed_hnf_search": len(attempts) == len(eligible) and
                     all(a["status"] == "INFEASIBLE" for a in attempts),
                     **(result or {"status": "NO_WITNESS_WITHIN_BOUNDS"})})
    return {"status": ("PERIODIC_WITNESS" if any("witness" in r for r in runs)
                       else "NO_WITNESS_WITHIN_BOUNDS"),
            "limits": {"max_index": max_index, "max_hnf": max_hnf,
                       "solve_seconds": solve_seconds, "max_placements": max_placements,
                       "max_motifs": max_motifs, "max_supplied_motif_tiles": 3,
                       "max_grown_motifs": max_grown_motifs,
                       "motif_branch_limit": motif_branch_limit,
                       "integer_lattice_orientations": "D4",
                       "geometric_motifs": "supplied seed, given placement or up to three equal full-edge joins",
                       "geometric_bases": "covered convex parent or motif vertex differences"},
            "runs": runs}


EIGHT_FACE_WORDS = (
    ((1, 3, 2, 2, 2, 3), (2, 4, 4, 3, 3, 5)),
    ((1, 3, 3, 2, 2, 4), (3, 4, 4, 4, 3, 5)),
    ((2, 4, 3, 3, 3, 4), (3, 5, 5, 4, 4, 6)),
    ((2, 4, 4, 3, 3, 5), (4, 5, 5, 5, 4, 6)),
)


def calibrate_eight_face():
    """Rediscover the four historical controls before independently replaying them."""
    results = []
    for pair in EIGHT_FACE_WORDS:
        tiles = [{"id": boundary_words.tile_id(word), "word": word,
                  "polygon": boundary_words.vertices(word)} for word in pair]
        ids = tuple(tile["id"] for tile in tiles)
        result = boundary_screen.search_periodic(
            boundary_screen.StateBank(tiles), ids, max_index=8, node_budget=10_000,
            propagation_budget=500_000, required_tiles=ids)
        verify.require(result["status"] == "PERIODIC_WITNESS", "missing calibration witness")
        witness = result["witness"]
        checked = boundary_verify.verify_periodic(witness)
        verify.require(checked["placements"] == 8 and
                       set(witness["species_present"]) == set(ids),
                       "wrong historical calibration inventory")
        results.append({"words": pair, "verification": checked, **result})
    return results
