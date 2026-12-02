"""Recheck the retained Smith pilot geometries and scores without new searches."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

from . import kite_grid as grid
from .boundary_verify import verify_periodic
from .screen import wrap_cell
from .smith_blind import CENTER, clearance, mask_id
from .smith_growth import verify_patch
from .smith_period import verify_witness


def verify_mesh(row):
    mask = frozenset(map(tuple, row["mask"]))
    assert mask_id(mask) == row["id"]
    orientations = set(grid.grid_orientations(mask))

    def poses(items):
        result = [frozenset(map(tuple, p)) for p in items]
        assert all(grid.normalize_cells(p) in orientations for p in result)
        return result

    counts = Counter(c for p in poses(row["patch"]) for c in p)
    assert CENTER in counts and max(counts.values()) == 1
    assert clearance(counts, mask) == Fraction(row["depth_squared"])
    if row["period_witness"]:
        w = row["period_witness"]
        hnf = w["hnf"]
        wrapped = Counter(wrap_cell(c, hnf) for p in poses(w["placements"]) for c in p)
        assert wrapped == Counter(iter(grid.finite_cells(0, hnf[0], 0, hnf[2])))


def verify(path):
    def read(name):
        return json.loads((path/name).read_text())
    total, periods = 0, 0
    for candidate in [*read("candidates.json"), read("house-control.json")]:
        for row in candidate["rounds"]:
            for a in row["growth"]["attempts"]:
                result = verify_patch(candidate["polygons"], a["placements"], frame=candidate["frame"])
                assert all(a[k] == value for k, value in result.items())
                total += 1
            assert Fraction(row["depth_squared"]) == max(
                Fraction(a["depth_squared"]) for a in row["growth"]["attempts"])
            for p in row["period"]["runs"]:
                if "witness" in p:
                    assert verify_witness(candidate, p["witness"], p["species"])["valid"]
                    periods += 1
    mesh = read("blind.json")
    for row in mesh:
        verify_mesh(row)
    old = read("eight-face-controls.json")
    for row in old:
        assert verify_periodic(row["witness"])["placements"] == 8
    return {"convex_patches": total, "cartesian_period_records": periods,
            "mesh_patches": len(mesh), "mesh_periods": sum(bool(r["period_witness"]) for r in mesh),
            "historical_eight_face_periods": len(old)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    print(json.dumps(verify(parser.parse_args().directory)))
