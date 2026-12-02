"""Frozen holdout protocol for the Cartesian Smith growth refinement."""
import argparse
from fractions import Fraction
from itertools import combinations
import json
from math import sqrt
from pathlib import Path
from time import monotonic

from .smith_growth import grow_patches, verify_patch

SEEDS = (11, 29)
TARGET_SQUARED = Fraction(9, 4)
PILOT = Path(__file__).parent / "runs/smith-pilot-2026-12-01"


def measure(polygons, placements):
    metrics = verify_patch(polygons, placements, frame="cartesian")
    depth = Fraction(metrics["depth_squared"])
    seed = tuple(map(Fraction, metrics["seed_point"]))
    diameter2 = max((x-u)**2 + (y-v)**2 for polygon in polygons
                    for (x,y), (u,v) in combinations(polygon, 2))
    radius2 = depth * diameter2
    inside = set()
    for tile in placements:
        if all(sum((Fraction(v)-s)**2 for v, s in zip(p, seed)) < radius2 for p in tile["polygon"]):
            inside.add(tile["tile"])
    seed_depth = Fraction(verify_patch(polygons, placements[:1], frame="cartesian")["depth_squared"])
    return {"depth_squared": str(depth), "seed_alone_depth_squared": str(seed_depth),
            "depth_gain": sqrt(depth)-sqrt(seed_depth), "protected_species": sorted(inside),
            "pass": depth >= TARGET_SQUARED and inside == {0, 1}}


def frozen_pairs():
    candidates = json.loads((PILOT/"candidates.json").read_text())
    selected = [c for c in candidates if len(c["angles"]["remaining_species"]) == 2
                and all(o["excluded_species"] for o in c["angles"]["omissions"])]
    assert len(selected) == 14
    return selected


def growth_attempt(polygons, tile, seed):
    from .smith_refine import refine
    start = monotonic()
    record = refine(polygons, tile, seed)
    measurements = measure(polygons, record["placements"])
    assert record["placements"][0]["tile"] == tile
    assert Fraction(record["depth_squared"]) == Fraction(measurements["depth_squared"])
    return {**record, **measurements, "seed_tile": tile, "rng_seed": seed,
            "elapsed_seconds_with_verification": round(monotonic()-start, 3)}


def baseline_attempt(polygons, tile, seed):
    # The original beam worker starts at species zero. Swapping the two
    # inputs and mapping back preserves the requested native root and RNG.
    start = monotonic()
    source = polygons if tile == 0 else list(reversed(polygons))
    record = grow_patches(source, frame="cartesian", attempts=1, max_tiles=22,
                          edge_budget=5, strategy="beam", beam_width=6, node_budget=240,
                          random_seed=seed)
    a = record["attempts"][0]
    if tile == 1:
        for placed in a["placements"]:
            placed["tile"] = 1 - placed["tile"]
    return {"seed_tile": tile, "rng_seed": seed, "placements": a["placements"],
            "termination": a["termination"], **measure(polygons, a["placements"]),
            "elapsed_seconds_with_verification": round(monotonic()-start, 3)}


def run(candidates, output, worker=growth_attempt):
    output.mkdir(parents=True, exist_ok=False)
    for c in candidates:
        record = {"id": c["id"], "polygons": c["polygons"], "attempts": []}
        for tile in (0, 1):
            for seed in SEEDS:
                result = worker(c["polygons"], tile, seed)
                record["attempts"].append(result)
                print(c["id"], tile, seed, result["depth_squared"], result["pass"], flush=True)
        record["pass"] = all(a["pass"] for a in record["attempts"])
        (output/(c["id"]+".json")).write_text(json.dumps(record, separators=(",", ":"))+"\n")


def period_reports(candidates, output):
    from .smith_refinement_audit import search_periods
    from .smith_refinement_diagnose import run as patch_periods
    from .smith_angles import screen_angles
    records = []
    for c in candidates:
        # The frozen candidate cohort already failed both single-species
        # necessary angle tests. Recheck before skipping those inventories.
        if "angles" in c and all(a["excluded_species"] for a in screen_angles(c["polygons"])["omissions"]):
            result = search_periods(c, inventories=((0, 1),))
            result["runs"][:0] = [{"species": [i], "status": "EXCLUDED_BY_ANGLE_COVER"} for i in (0, 1)]
        else:
            result = search_periods(c)
        records.append(result)
        print("Period search finished", c["id"], flush=True)
    return {"shape_only": records, "from_patches": patch_periods(output)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline", action="store_true")
    parser.add_argument("--cohort", choices=("holdout", "transfer", "candidates"), default="holdout")
    parser.add_argument("--period-output", type=Path)
    args = parser.parse_args()
    from .smith_refinement_controls import controls
    if args.cohort == "transfer":
        from .smith_transfer_control import transfer_control
        candidates = [transfer_control()]
    elif args.cohort == "candidates":
        candidates = frozen_pairs()
    else:
        candidates = controls()
    if args.period_output and args.period_output.exists():
        parser.error("period-output must be a fresh path")
    run(candidates, args.output, baseline_attempt if args.baseline else growth_attempt)
    if args.period_output:
        args.period_output.write_text(json.dumps(period_reports(candidates, args.output),
                                                 separators=(",", ":"))+"\n")
