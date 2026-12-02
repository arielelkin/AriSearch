"""Find exact separating corner charges for the fourteen frozen Smith pairs."""
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys

import z3

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from research.discovery.smith_angles import _primitive
from research.discovery.smith_generate import corner_angles, multiply_angles
from research.discovery.smith_refinement_run import frozen_pairs


def star_counts(angles):
    # All input corner angles lie strictly between 0 and pi. Adding one angle
    # crosses 2*pi precisely when a lower-half-plane product returns to the
    # upper half, including the positive real axis. Treat pi as lower half.
    result = set()
    def lower(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)
    def visit(product, path, start):
        for j in range(start, len(angles)):
            v = _primitive(multiply_angles(product, angles[j]))
            new = path + (j,)
            if not v[1]:
                result.add(new)
            if not (lower(product) and not lower(v)):
                visit(v, new, j)
    visit((1, 0), (), 0)
    return sorted(result)


def analyze(record):
    words = [[_primitive(z) for z in corner_angles(p)] for p in record["polygons"]]
    angles = sorted(set(words[0]+words[1]))
    stars = star_counts(angles)
    y = [z3.Real(f"charge_{i}") for i in range(len(angles))]
    solver = z3.Solver()
    for star in stars:
        solver.add(sum(y[j] for j in star) >= 0)
    for word in words:
        solver.add(sum(y[angles.index(a)] for a in word) <= -1)
    status = solver.check()
    out = {"id":record["id"], "angle_types":angles, "num_stars":len(stars), "separated":status == z3.sat}
    if status == z3.sat:
        m = solver.model()
        weights = [Fraction(str(m.eval(v,model_completion=True))) for v in y]
        assert all(sum(weights[j] for j in star) >= 0 for star in stars)
        assert all(sum(weights[angles.index(a)] for a in word) <= -1 for word in words)
        out["charges"] = list(map(str,weights))
    else:
        assert status == z3.unsat
    return out


if __name__ == "__main__":
    print(json.dumps([analyze(c) for c in frozen_pairs()], indent=2))
