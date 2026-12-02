"""Independent shape-only torus search and exact Cartesian witness checks."""
from fractions import Fraction
from itertools import islice, product
from math import gcd, isqrt

from ortools.sat.python import cp_model

from . import smith_period, verify


def normalized_shapes(candidate):
    """Use a shared coordinate unit and discard arbitrary prototype origins."""
    polygons = tuple(verify.convex_polygon(p) for p in candidate["polygons"])
    relative = [tuple(verify.sub(p, poly[0]) for p in poly) for poly in polygons]
    unit = gcd(*(value for poly in relative for p in poly for value in p))
    return unit, [tuple((x // unit, y // unit) for x, y in p) for p in relative]


def inventory_areas(shapes, species, max_tiles, max_index):
    areas = [verify.area2(shapes[i]) for i in species]
    counts = {}
    for inventory in product(range(1, max_tiles + 1), repeat=len(species)):
        if sum(inventory) > max_tiles:
            continue
        total = sum(n * a for n, a in zip(inventory, areas))
        if total % 2 == 0 and total // 2 <= max_index:
            index = total // 2
            counts[index] = min(sum(inventory), counts.get(index, max_tiles))
    return counts


def domain_priority(hnf):
    a, b, c = hnf
    u, v = (a, 0), (b, c)

    def norm(p):
        return p[0] ** 2 + p[1] ** 2

    while True:
        if norm(v) < norm(u):
            u, v = v, u
        q = round(Fraction(u[0] * v[0] + u[1] * v[1], norm(u)))
        if not q:
            return -norm(u), norm(v), hnf
        v = verify.sub(v, smith_period.mul(q, u))


def eligible_domains(areas):
    for index in sorted(areas, key=lambda value: (areas[value], value)):
        domains = [(a, b, index // a) for a in range(1, index + 1)
                   if index % a == 0 for b in range(a)]
        yield from sorted(domains, key=domain_priority)


def forbidden_offsets(a, b):
    """Integer translations giving strict intersection, from the difference hull."""
    hull = verify.hull(verify.sub(p, q) for p in a for q in b)
    sides = [(p, verify.sub(q, p)) for p, q in smith_period.edges(hull)]
    xrange = range(min(x for x, _ in hull) + 1, max(x for x, _ in hull))
    yrange = range(min(y for _, y in hull) + 1, max(y for _, y in hull))
    return tuple((x, y) for x, y in product(xrange, yrange)
                 if all(verify.cross(d, verify.sub((x, y), p)) > 0 for p, d in sides))


def solve_domain(masks, offsets, hnf, *, max_placements, solve_time, max_tiles):
    a, b, c = hnf
    index = a * c
    if len(masks) * index > max_placements:
        return "PLACEMENT_CAP", []

    def reduce(x, y):
        quotient, j = divmod(y, c)
        return (x - quotient * b) % a, j

    zero = (0, 0)
    if any(reduce(*offset) == zero and offset != zero for offset in offsets[0, 0]):
        return "ANCHOR_SELF_OVERLAP", []
    phases = list(product(range(a), range(c)))
    model = cp_model.CpModel()
    placements = {}
    for i, (species, polygon) in enumerate(masks):
        if any(reduce(*offset) == zero and offset != zero for offset in offsets[i, i]):
            continue
        for phase in phases:
            placements[i, phase] = model.new_bool_var(f"p{len(placements)}")
    if len(placements) == 0:
        return "NO_PLACEMENTS", []
    model.add(placements[0, zero] == 1)
    model.add(sum(placements.values()) <= max_tiles)
    model.add(sum(verify.area2(masks[i][1]) * value for (i, _), value in placements.items())
              == 2 * index)
    for species in {i for i, _ in masks}:
        model.add_bool_or([value for (i, _), value in placements.items() if masks[i][0] == species])
    for (i, j), raw in offsets.items():
        relative = {reduce(*offset) for offset in raw}
        if i == j:
            relative.discard(zero)
        for x, y in phases:
            start = placements.get((i, (x, y)))
            if start is None:
                break
            for dx, dy in relative:
                target_phase = reduce(x + dx, y + dy)
                if i == j and target_phase <= (x, y):
                    continue
                stop = placements.get((j, target_phase))
                if stop is not None:
                    model.add_at_most_one((start, stop))
    solver = cp_model.CpSolver()
    solver.parameters.max_deterministic_time = solve_time
    solver.parameters.num_search_workers = 1
    status = solver.solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.status_name(status), []
    return solver.status_name(status), [
        (masks[i][0], verify.shift(masks[i][1], phase))
        for (i, phase), value in placements.items() if solver.boolean_value(value)
    ]


def partial_seam_poses(left, right, divisions):
    """Align each opposed edge pair at rational sample points on its seam."""
    seen = set()
    for a, b in smith_period.edges(left):
        target = verify.sub(a, b)
        target_norm = target[0] ** 2 + target[1] ** 2
        for reflected in (right, tuple((x, -y) for x, y in reversed(right))):
            for c, d in smith_period.edges(reflected):
                dx, dy = verify.sub(d, c)
                norm = dx ** 2 + dy ** 2
                ratio = Fraction(norm, target_norm)
                p, q = isqrt(ratio.numerator), isqrt(ratio.denominator)
                if p ** 2 != ratio.numerator or q ** 2 != ratio.denominator:
                    continue
                length = Fraction(p, q)
                rx, ry = smith_period.mul(length, target)
                cos = (dx * rx + dy * ry) / norm
                sin = (dx * ry - dy * rx) / norm
                pose = [(cos * x - sin * y, sin * x + cos * y)
                        for x, y in (verify.sub(point, c) for point in reflected)]
                shifts = {Fraction(i, divisions) - length * Fraction(j, divisions)
                          for i, j in product(range(divisions + 1), repeat=2)}
                for s in sorted(shifts, key=lambda offset: (-min(1, offset + length) + max(0, offset), offset)):
                    if s >= 1 or s + length <= 0:
                        continue
                    offset = smith_period.add(b, smith_period.mul(s, target))
                    polygon = verify.hull(verify.shift(pose, offset))
                    if polygon not in seen:
                        seen.add(polygon)
                        yield polygon


def search_two_tile_motifs(candidate, shapes, species, unit, *, divisions, max_motifs):
    """Try rational partial seams and motif-vertex candidate periods."""
    first, last = species[0], species[-1]
    anchor = shapes[first]
    periods = smith_period.translational_parent(((first, anchor),)) if len(species) == 1 else None
    if periods:
        return smith_period.witness_for(
            candidate, [(first, tuple(smith_period.mul(unit, p) for p in anchor))],
            tuple(smith_period.mul(unit, p) for p in periods), "shape-derived convex parent"
        ), 0
    count = 0
    for polygon in partial_seam_poses(anchor, shapes[last], divisions):
        if count >= max_motifs:
            break
        count += 1
        tiles = ((first, anchor), (last, polygon))
        periods = smith_period.translational_parent(tiles) or smith_period.vertex_periods(tiles)
        if periods:
            scaled = [(i, tuple(smith_period.mul(unit, p) for p in poly)) for i, poly in tiles]
            return smith_period.witness_for(
                candidate, scaled, tuple(smith_period.mul(unit, p) for p in periods),
                "shape-derived partial seam"
            ), count
    return None, count


def full_edge_motifs(shapes, species, max_motifs):
    anchor = ((species[0], shapes[species[0]]),)

    def extend(prefixes):
        seen = set()
        for motif in prefixes:
            for i in species:
                for extended in smith_period.motif_extensions(motif, (i, shapes[i])):
                    key = tuple(sorted(extended))
                    if key not in seen:
                        seen.add(key)
                        yield extended

    pairs = tuple(islice(extend((anchor,)), max_motifs))
    for motif in extend(pairs):
        if sorted({i for i, _ in motif}) == list(species):
            yield motif


def search_three_tile_motifs(candidate, shapes, species, unit, max_motifs):
    count = 0
    for tiles in islice(full_edge_motifs(shapes, species, max_motifs), max_motifs):
        count += 1
        periods = smith_period.translational_parent(tiles) or smith_period.vertex_periods(tiles)
        if periods:
            scaled = [(i, tuple(smith_period.mul(unit, p) for p in poly)) for i, poly in tiles]
            return smith_period.witness_for(
                candidate, scaled, tuple(smith_period.mul(unit, p) for p in periods),
                "shape-derived three-tile full-edge motif"
            ), count
    return None, count


def search_periods(candidate, *, max_tiles=8, max_index=128, max_domains=72,
                   max_placements=1024, solve_time=0.075, seam_divisions=2, max_motifs=96,
                   max_grid_span=48, max_three_tile_motifs=128,
                   inventories=((0,), (1,), (0, 1))):
    """Run each inventory from prototypes alone with a fixed normalized-grid budget."""
    verify.require(candidate["frame"] == "cartesian", "expected Cartesian polygons")
    unit, shapes = normalized_shapes(candidate)
    span = max(abs(value) for poly in shapes for point in poly for value in point)
    runs = []
    for species in inventories:
        anchor = shapes[species[0]]
        masks = [(species[0], anchor)]
        for i in species:
            masks.extend((i, polygon) for polygon in smith_period.lattice_orientations(shapes[i])
                         if (i, polygon) != masks[0])
        attempts = []
        result, motifs = search_two_tile_motifs(candidate, shapes, species, unit,
                                                divisions=seam_divisions, max_motifs=max_motifs)
        triples = 0
        if result is None and max_tiles >= 3:
            result, triples = search_three_tile_motifs(candidate, shapes, species, unit,
                                                       max_three_tile_motifs)
        areas = inventory_areas(shapes, species, max_tiles, max_index)
        grid_status = ("WITNESS_FROM_MOTIF" if result else "COORDINATE_SPAN_CAP"
                       if span > max_grid_span else "GRID_SEARCH" if areas
                       else "NO_AREA_COMPATIBLE_DOMAIN")
        if grid_status == "GRID_SEARCH":
            offsets = {(i, j): forbidden_offsets(a, b)
                       for i, (_, a) in enumerate(masks) for j, (_, b) in enumerate(masks)
                       if i <= j}
            for hnf in eligible_domains(areas):
                if len(attempts) >= max_domains:
                    break
                a, b, c = hnf
                status, tiles = solve_domain(masks, offsets, hnf,
                                             max_placements=max_placements, solve_time=solve_time,
                                             max_tiles=max_tiles)
                attempts.append({"hnf": list(hnf), "status": status})
                if tiles:
                    scaled = [(i, tuple(smith_period.mul(unit, p) for p in poly))
                              for i, poly in tiles]
                    periods = ((a * unit, 0), (b * unit, c * unit))
                    result = smith_period.witness_for(candidate, scaled, periods,
                                                      "normalized square-lattice torus")
                    break
        runs.append({"species": list(species), "attempts": attempts, "motifs_tested": motifs, "three_tile_motifs_tested": triples,
                     "grid_status": grid_status,
                     **(result or {"status": "NO_WITNESS_WITHIN_BOUNDS"})})
    return {"id": candidate["id"], "coordinate_unit": unit, "normalized_span": span,
            "limits": {"max_tiles": max_tiles, "max_index": max_index,
                       "max_domains_per_inventory": max_domains, "max_placements": max_placements,
                       "deterministic_solve_time_per_domain": solve_time,
                       "torus_orientations": "D4 in supplied Cartesian frame",
                       "seam_divisions": seam_divisions, "max_two_tile_motifs": max_motifs,
                       "max_three_tile_motifs": max_three_tile_motifs,
                       "max_grid_span": max_grid_span,
                       "anchor_phases": "shared primitive integer coordinate grid"},
            "runs": runs}
