"""Recover candidate translation periods from observed Cartesian growth patches."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import lcm
from pathlib import Path

from ortools.sat.python import cp_model

from . import smith_period, verify


MAX_VECTORS = 64
MAX_BASES = 192
MAX_TORUS_TILES = 8
SOLVE_TIME = 0.04


def repeated_vectors(tiles):
    orientations = defaultdict(list)
    for species, poly in tiles:
        anchor = poly[0]
        orientations[species, tuple(verify.sub(p, anchor) for p in poly)].append(anchor)
    return Counter(verify.sub(b, a) for anchors in orientations.values()
                   for a, b in combinations(sorted(anchors), 2))


def possible_areas(candidate, species):
    a, b = [verify.area2(candidate["polygons"][i]) for i in species]
    return {i * a + j * b for i in range(1, MAX_TORUS_TILES)
            for j in range(1, MAX_TORUS_TILES + 1 - i)}


def quotient_representatives(tiles, u, v):
    det = verify.cross(u, v)
    representatives = {}
    for species, poly in tiles:
        anchor = poly[0]
        a = Fraction(verify.cross(anchor, v)) / det
        b = Fraction(verify.cross(u, anchor)) / det
        key = (species, tuple(verify.sub(p, anchor) for p in poly), a % 1, b % 1)
        representatives.setdefault(key, (species, poly))
    return list(representatives.values())


def find_subset(tiles, u, v):
    det = verify.cross(u, v)
    available = []
    for species, poly in quotient_representatives(tiles, u, v):
        bounds = smith_period.lattice_coordinates(poly, u, v, det)
        if not smith_period.translate_overlaps(poly, poly, bounds, bounds, u, v, same=True):
            available.append((species, poly, bounds))
    if {species for species, _, _ in available} != {0, 1}:
        return "MISSING_SPECIES", []
    areas = [verify.area2(p) for _, p, _ in available]
    total = 2 * abs(det)
    if sum(areas) < total:
        return "INSUFFICIENT_AREA", []
    scale = lcm(*(Fraction(a).denominator for a in [*areas, total]))
    weights = [int(a * scale) for a in areas]
    target = int(total * scale)
    if sum(weights) >= 2**62:
        return "INTEGER_WEIGHT_CAP", []
    model = cp_model.CpModel()
    chosen = [model.new_bool_var(f"p{i}") for i in range(len(available))]
    model.add(sum(w * x for w, x in zip(weights, chosen)) == target)
    model.add(sum(chosen) <= MAX_TORUS_TILES)
    for species in (0, 1):
        model.add_bool_or([x for (kind, _, _), x in zip(available, chosen) if kind == species])
    for i, (_, poly, bounds) in enumerate(available):
        for j, (_, other, other_bounds) in enumerate(available[:i]):
            if smith_period.translate_overlaps(poly, other, bounds, other_bounds, u, v):
                model.add_at_most_one((chosen[i], chosen[j]))
    solver = cp_model.CpSolver()
    solver.parameters.max_deterministic_time = SOLVE_TIME
    solver.parameters.num_search_workers = 1
    status = solver.solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.status_name(status), [(species, poly)
                                           for (species, poly, _), x in zip(available, chosen)
                                           if solver.boolean_value(x)]
    return solver.status_name(status), []


def patch_period(candidate, patch):
    tiles = [(p["tile"], verify.hull(tuple(map(Fraction, point)) for point in p["polygon"]))
             for p in patch["placements"]]
    counts = repeated_vectors(tiles)
    vectors = sorted(counts, key=lambda p: (-counts[p], p[0]**2 + p[1]**2, p))[:MAX_VECTORS]
    allowed = possible_areas(candidate, (0, 1))
    bases = [(u, v) for u, v in combinations(vectors, 2)
             if 2 * abs(verify.cross(u, v)) in allowed]
    statuses = Counter()
    for u, v in bases[:MAX_BASES]:
        status, chosen = find_subset(tiles, u, v)
        statuses[status] += 1
        if chosen:
            result = smith_period.witness_for(candidate, chosen, (u, v), "periods from observed patch")
            break
    else:
        result = {"status": "NO_WITNESS_WITHIN_BOUNDS"}
    return {"seed_tile": patch["seed_tile"], "rng_seed": patch["rng_seed"],
            "observed_tiles": len(tiles), "distinct_vectors": len(counts),
            "area_compatible_bases": len(bases), "basis_statuses": dict(sorted(statuses.items())),
            **result}


def run(holdout):
    rows = []
    for file in sorted(holdout.glob("*.json")):
        row = json.loads(file.read_text())
        candidate = {key: row[key] for key in ("id", "polygons")}
        rows.append({"id": row["id"], "patches": [patch_period(candidate, patch)
                                                 for patch in row["attempts"]]})
    return {"limits": {"max_vectors": MAX_VECTORS, "max_bases": MAX_BASES,
                       "max_torus_tiles": MAX_TORUS_TILES,
                       "deterministic_solve_time_per_basis": SOLVE_TIME},
            "rows": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("holdout", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.holdout), indent=2))
