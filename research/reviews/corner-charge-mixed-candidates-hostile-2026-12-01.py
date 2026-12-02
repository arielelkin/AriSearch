"""Independent exact bounded star enumeration and 14 rational feasibility decisions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
import json
from math import gcd
from pathlib import Path

import ppl


ROOT = Path(__file__).resolve().parents[2]


def native_angles(poly):
    values = []
    for i, (x, y) in enumerate(poly):
        u, v = poly[i-1], poly[(i+1) % len(poly)]
        ax, ay = u[0]-x, u[1]-y
        bx, by = v[0]-x, v[1]-y
        c, s = ax*bx+ay*by, bx*ay-by*ax
        assert s > 0 and s > c  # Exact strict lower bound pi/4 on this corpus
        scale = gcd(c, s)
        values.append((c//scale, s//scale))
    return values


def stars(angles):
    # For every angle find floor(4*theta/pi) from its Cartesian octant.
    # The value lies in [1,4). The normalized complex product determines
    # angle sum modulo 2*pi. Each interval below has width < 2*pi, so its
    # parity and octant bounds determine the unique multiple of pi.
    octant = [(1 if c > 0 else 2 if s > -c else 3) for c, s in angles]
    result = []
    for arity in range(2, 8):
        for star in combinations_with_replacement(range(len(angles)), arity):
            real, imag, low = 1, 0, 0
            for j in star:
                c, s = angles[j]
                real, imag = real*c-imag*s, real*s+imag*c
                low += octant[j]
            if imag:
                continue
            assert real
            parity = int(real < 0)
            multiples = [k for k in range(8) if k % 2 == parity and low <= 4*k < low+arity]
            assert len(multiples) == 1
            if multiples[0] in (1, 2):
                result.append(star)
    return result


def independent_decision(record, certificate):
    words = [native_angles(p) for p in record["polygons"]]
    angles = sorted(set(words[0] + words[1]))
    assert angles == list(map(tuple, certificate["angle_types"]))
    inventory = stars(angles)
    assert len(inventory) == certificate["num_stars"]
    counts = [Counter(angles.index(a) for a in word) for word in words]
    variables = [ppl.Variable(i) for i in range(len(angles))]
    region = ppl.C_Polyhedron(len(angles), "universe")
    for star in inventory:
        region.add_constraint(sum(variables[i] for i in star) >= 0)
    for count in counts:
        region.add_constraint(sum(v*variables[i] for i, v in count.items()) <= -1)
    feasible = not region.is_empty()
    assert feasible == certificate["separated"]
    if feasible:
        weights = list(map(Fraction, certificate["charges"]))
        assert len(weights) == len(angles)
        assert all(sum(weights[i] for i in star) >= 0 for star in inventory)
        assert all(sum(v*weights[i] for i, v in count.items()) <= -1 for count in counts)
    return feasible, len(inventory)


def main():
    directory = ROOT/"research/discovery/runs/smith-pilot-2026-12-01"
    records = json.loads((directory/"candidates.json").read_text())
    records = [r for r in records if len(r["angles"]["remaining_species"]) == 2 and
               all(row["excluded_species"] for row in r["angles"]["omissions"])]
    cert_path = ROOT/"research/certificates/corner-charge-mixed-candidates-2026-12-01.json"
    cert = {row["id"]: row for row in json.loads(cert_path.read_text())}
    assert len(records) == len(cert) == 14
    winners = []
    for record in records:
        good, count = independent_decision(record, cert[record["id"]])
        print(record["id"], count, good)
        if good:
            winners.append(record["id"])
    print("Separators:", winners)
    assert winners == ["free-0-578", "free-0-1306", "free-0-2228"]


if __name__ == "__main__":
    main()
