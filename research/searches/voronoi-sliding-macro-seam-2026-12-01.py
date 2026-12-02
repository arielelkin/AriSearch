"""Slide four T junctions, retaining two alternating-hexagon half-fills."""

from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import json
import runpy
import sympy as sp

DIR = Path(__file__).parent
d = runpy.run_path(str(DIR / "voronoi-cross-seam-pentagons-2026-12-01.py"))
H = d["H"]
orient, onseg, sub, proto, spin = [
    d[k] for k in ("orient", "onseg", "sub", "proto", "spin")
]


def system(ts):
    # Fix the shapes' first vertices at zero; poses differ by translations in each tile.
    n = 16 + 2 * len(ts)

    def v(t, k, axis):
        s, rot, f, _, _ = ts[t]
        coeff = {16 + 2 * t + axis: 1}
        if k:
            off = 8 * s + 2 * (k - 1)
            coeff[off] = orient((1, 0), rot, f)[axis]
            coeff[off + 1] = orient((0, 1), rot, f)[axis]
        return coeff

    eqs = []
    for h, (s, k, f, pos, p) in enumerate(ts):
        for g, (_, _, _, _, q) in enumerate(ts):
            if h == g:
                continue
            for i, point in enumerate(p):
                for j, (a, b) in enumerate(H["sides"](q)):
                    t = onseg(point, a, b)
                    if t is None:
                        continue
                    incident = []
                    for axis in (0, 1):
                        coeff = [0] * n
                        for l, cs in (
                            (1, v(h, i, axis)),
                            (t - 1, v(g, j, axis)),
                            (-t, v(g, (j + 1) % 5, axis)),
                        ):
                            for var, num in cs.items():
                                coeff[var] += l * num
                        incident.append(coeff)
                    if t in (0, 1):
                        eqs.extend(incident)
                    else:
                        dx, dy = sub(b, a)
                        eqs.append([dx * y - dy * x for x, y in zip(*incident)])
    return sp.Matrix(eqs) if eqs else sp.zeros(0, n)


def fixed_basis(ts):
    M = system(ts)
    rows = []
    for sp0, p in enumerate(proto):
        for i, q in enumerate(p):
            j = (i + 1) % 5
            dx, dy = sub(p[j], q)
            r = [0] * M.cols
            for ii, op in [(i, -1), (j, 1)]:
                if ii:
                    r[sp0 * 8 + 2 * (ii - 1)] = -op * dy
                    r[sp0 * 8 + 2 * (ii - 1) + 1] = op * dx
            rows.append(r)
    ns = M.col_join(sp.Matrix(rows)).nullspace()
    V = sp.Matrix.hstack(*[b[:16, :] for b in ns]).rref()[1]
    return [ns[i] for i in V]


def add(p, q):
    return tuple(x + y for x, y in zip(p, q))


def shapes(choice=1):
    _, _, tiles = d["patch_case"]()
    basis = sp.Matrix.hstack(*fixed_basis(tiles))
    assert basis.cols == 4
    # The two center-facing P edges have lengths proportional to their positive dx.
    constraint = []
    for vec in basis.columnspace():
        p = d["deform"](vec, 1)[0]
        constraint.append((p[3][0] - p[2][0]) - (p[4][0] - p[3][0]))
    null = sp.Matrix([constraint]).nullspace()
    assert len(null) == 3
    return d["deform"](basis * null[choice])


def parent(polygons):
    # Recover translations by transporting one shared native vertex across every
    # internal full edge of the source parent, then check every old incidence.
    poses = list(product(range(2), (0, 2, 4)))
    old = [tuple(spin(v, k) for v in proto[s]) for s, k in poses]
    new = [tuple(spin(v, k) for v in polygons[s]) for s, k in poses]
    adjacency = [[] for _ in old]
    for i, j in combinations(range(len(old)), 2):
        matches = set(old[i]) & set(old[j])
        if len(matches) < 2:
            continue
        for p in matches:
            delta = sub(new[i][old[i].index(p)], new[j][old[j].index(p)])
            adjacency[i].append((j, delta))
            adjacency[j].append((i, sub((0, 0), delta)))
    shift = {0: (0, 0)}
    stack = [0]
    while stack:
        i = stack.pop()
        for j, delta in adjacency[i]:
            offset = add(shift[i], delta)
            if j in shift:
                assert shift[j] == offset
            else:
                shift[j] = offset
                stack.append(j)
    assert len(shift) == 6
    return [
        {"tile": s, "polygon": tuple(add(p, shift[i]) for p in new[i])}
        for i, (s, _) in enumerate(poses)
    ]


def double(polygons):
    from research.discovery.smith_growth import verify_patch

    one = parent(polygons)
    verify_patch(polygons, one)
    points = [p for t in one for p in t["polygon"]]
    max_y = max(y for x, y in points)
    top = sorted({x for x, y in points if y == max_y})
    assert len(top) == 4
    twice_center = (top[0] + top[-1], 2 * max_y)
    return one + [
        {
            "tile": t["tile"],
            "polygon": tuple(sub(twice_center, p) for p in t["polygon"]),
        }
        for t in one
    ]


def certificate():
    from research.discovery.smith_growth import verify_patch

    gate = runpy.run_path(str(DIR / "voronoi-cross-seam-side-covers-2026-12-01.py"))
    polygons = shapes()
    patch = double(polygons)
    rooted = []
    for i, t in enumerate(patch):
        metrics = verify_patch(polygons, [t] + patch[:i] + patch[i + 1 :])
        if metrics["seed_depth"]:
            rooted.append([i, t["tile"], metrics["depth_squared"]])
    one = patch[:6]
    pts = sorted({p for t in one for p in t["polygon"]})
    # Enumerate the support edges by testing each possible ordered pair. This
    # keeps the boundary exact and discards collinear subdivision vertices.
    corners = set()
    for a, b in combinations(pts, 2):
        vals = [H["cross"](sub(b, a), sub(p, a)) for p in pts]
        if min(vals) < 0 < max(vals):
            continue
        line = [p for v, p in zip(vals, pts) if v == 0]
        corners.update([min(line), max(line)])
    # Use a rational half-plane/slope key to order rays around the centroid.
    from functools import cmp_to_key

    center = tuple(sum(p[i] for p in corners) / len(corners) for i in [0, 1])

    def compare(p, q):
        a, b = sub(p, center), sub(q, center)
        half = lambda z: z[1] < 0 or (z[1] == 0 and z[0] < 0)
        if half(a) != half(b):
            return 1 if half(a) else -1
        z = H["cross"](a, b)
        return -1 if z > 0 else 1 if z < 0 else 0

    hull = sorted(corners, key=cmp_to_key(compare))
    assert len(hull) == 6
    assert H["area2"](hull) == sum(H["area2"](t["polygon"]) for t in one)
    assert gate["words"]([hull]) == [[(-1, 1)] * 6]
    lengths = [H["dot"](sub(b, a), sub(b, a)) for a, b in H["sides"](hull)]
    assert lengths in ([36, F(101, 17) ** 2] * 3, [F(101, 17) ** 2, 36] * 3)
    result = gate["analyze"](polygons)
    assert all(r["closing_endpoint_pairs"] > 0 for r in result["cyclic"])
    return {
        "metric": "x²+3y²",
        "polygons": [H["encoded"](p) for p in polygons],
        "parent": H["encoded"](hull),
        "alternating_lengths": ["6", "101/17"],
        "double": [
            {"tile": t["tile"], "polygon": H["encoded"](t["polygon"])} for t in patch
        ],
        "surrounded_seeds": rooted,
        "tests": result,
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    text = json.dumps(certificate(), indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified sliding seam and alternating hexagon parent.")
    else:
        print(text, end="")
