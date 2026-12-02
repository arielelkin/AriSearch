"""Recheck the comparison from exact saved placements, without rerunning search."""
import argparse
from collections import Counter
import json
from pathlib import Path

from .smith_period import verify_witness
from .smith_refinement_controls import controls
from .smith_refinement_run import SEEDS, frozen_pairs, measure
from .smith_transfer_control import transfer_control


def verify(directory):
    def read(name):
        return json.loads((directory / name).read_bytes())

    bank = {c["id"]: c for c in [*controls(), transfer_control(), *frozen_pairs()]}
    totals = Counter()
    cohorts = (("baseline", controls()), ("holdout", controls()), ("transfer", [transfer_control()]),
               ("candidates", frozen_pairs()))
    for folder, candidates in cohorts:
        for c in candidates:
            r = read(f"{folder}/{c['id']}.json")
            assert json.dumps(c["polygons"]) == json.dumps(r["polygons"]) and c["id"] == r["id"]
            assert [(a["seed_tile"], a["rng_seed"]) for a in r["attempts"]] == [
                (i, seed) for i in (0, 1) for seed in SEEDS]
            for a in r["attempts"]:
                assert a["placements"][0]["tile"] == a["seed_tile"]
                checks = measure(c["polygons"], a["placements"])
                assert all(a[k] == v for k, v in checks.items())
                totals[folder + "_patches"] += 1
            assert r["pass"] == all(a["pass"] for a in r["attempts"])
    for row in [*read("reference.json"), read("transfer-reference.json")]:
        if "witness" in row:
            assert verify_witness(bank[row["id"]], row["witness"], (0, 1))["valid"]
            assert all(measure(bank[row["id"]]["polygons"], p["placements"])["pass"]
                       for p in row["patches"])
            totals["reference_periods"] += 1

    def replay(study):
        for row in study:
            for run in row.get("runs", row.get("patches", [])):
                if "witness" in run:
                    assert verify_witness(bank[row["id"]], run["witness"], run.get("species", (0, 1)))["valid"]
                    totals["recovered_period_records"] += 1

    replay(read("shape-periods.json"))
    replay(read("patch-periods.json")["rows"])
    for name in ("transfer-periods.json", "candidate-periods.json"):
        studies = read(name)
        shape = studies["shape_only"]
        replay([shape] if isinstance(shape, dict) else shape)
        replay(studies["from_patches"]["rows"])
    return dict(totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    print(json.dumps(verify(parser.parse_args().directory)))
