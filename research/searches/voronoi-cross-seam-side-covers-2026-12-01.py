"""Apply the continuous-overhang side gate in the exact sqrt(3) coordinate frame."""

from fractions import Fraction as F
from itertools import permutations
from math import lcm
from pathlib import Path
import runpy
import json
from sympy import factorint

DIR = Path(__file__).parent
candidate = runpy.run_path(str(DIR / "voronoi-cross-seam-pentagons-2026-12-01.py"))
gate = runpy.run_path(str(DIR / "arbitrary-overhang-side-cover-2026-12-01.py"))
H = candidate["H"]


def words(polygons):
    result = []
    for polygon in polygons:
        word = []
        for i, p in enumerate(polygon):
            a, b = (
                H["sub"](polygon[(i + 1) % len(polygon)], p),
                H["sub"](polygon[i - 1], p),
            )
            word.append(H["unit"]((H["dot"](a, b), H["cross"](a, b))))
        result.append(word)
    return result


def relations(types):
    def half(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)

    together, at_split, overhang, compatible = set(), set(), set(), set()
    stack = [((1, 0), 0, 0, ())]
    while stack:
        (a, b), k, crossings, path = stack.pop()
        for i in range(k, len(types)):
            x, y = types[i]
            z = H["unit"]((a * x - 3 * b * y, a * y + b * x))
            n = crossings + (half(z) != half((a, b)))
            if n == 2 and z[1] != 0:
                continue
            star = (*path, types[i])
            if z[1] == 0:
                together.update(permutations(star, 2))
                compatible.update(permutations(star, 3))
                if z[0] < 0:
                    at_split.update(permutations(star, 2))
                    overhang.update(star)
            if n < 2:
                stack.append((z, i, n, star))
    for a, b in at_split:
        compatible.update(((None, a, b), (b, a, None)))
    return together, at_split, overhang, compatible


def sides(polygons):
    word = words(polygons)
    scale = lcm(*(F(x).denominator for polygon in polygons for p in polygon for x in p))
    groups = []
    for source, angles in zip(polygons, word):
        lengths = []
        for a, b in H["sides"](source):
            n = int(H["dot"](H["sub"](b, a), H["sub"](b, a)) * scale**2)
            coefficient, radicand = 1, 1
            for prime, exponent in factorint(n).items():
                coefficient *= prime ** (exponent // 2)
                radicand *= prime ** (exponent % 2)
            lengths.append((coefficient, radicand))
        groups.append(list(zip(lengths, angles, angles[1:] + angles[:1])))
    return groups, relations(sorted(set(word[0] + word[1])))


def analyze(polygons):
    from sage.all import AA

    cyclic = runpy.run_path(str(DIR / "cyclic-side-cover-2026-12-01.py"))
    groups, relations = sides(polygons)
    lengths = [[(k * AA(d).sqrt(), a, b) for (k, d), a, b in group] for group in groups]
    return {
        "uncoverable_sides": gate["examine_sides"](groups, *relations[:3]),
        "cyclic": cyclic["examine_sides"](lengths, *relations),
    }


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    polygons, _, _ = candidate["patch_case"]()
    data = {"original": analyze(candidate["proto"]), "deformed": analyze(polygons)}
    assert data["original"]["uncoverable_sides"] == [[], []]
    assert all(r["closing_endpoint_pairs"] for r in data["original"]["cyclic"])
    text = json.dumps(data, indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified original and deformed pentagon side-cover tests.")
    else:
        print(text, end="")
