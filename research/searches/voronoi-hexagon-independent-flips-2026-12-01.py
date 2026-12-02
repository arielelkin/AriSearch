"""Exact clipped Voronoi hexagon with two chiral, nonmonohedral pentagon classes."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product, combinations
import json
from math import gcd, lcm
from pathlib import Path

HEX = ((6, 0), (3, 3), (-3, 3), (-6, 0), (-3, -3), (3, -3))
SITES = ((0, 1), (2, 1))


def spin(p, k):
    x, y = p
    for _ in range(k):
        x, y = F(x-3*y, 2), F(x+y, 2)
    return x, y


def dot(p, q):
    return p[0]*q[0] + 3*p[1]*q[1]


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def cross(p, q):
    return p[0]*q[1]-q[0]*p[1]


def sides(poly):
    return zip(poly, poly[1:]+poly[:1])


def area2(poly):
    return sum(cross(a, b) for a, b in sides(poly))


def voronoi_cell(p, sites):
    poly = list(HEX)
    for q in sites:
        if p == q:
            continue
        n = sub(q, p)
        c = F(dot(q, q)-dot(p, p), 2)
        vals = [dot(v, n)-c for v in poly]
        cut = []
        for i, a in enumerate(poly):
            j = (i+1) % len(poly)
            if vals[i] <= 0:
                cut.append(a)
            if vals[i]*vals[j] < 0:
                t = F(vals[i], vals[i]-vals[j])
                u, v = sub(poly[j], a)
                cut.append((a[0]+t*u, a[1]+t*v))
        poly = cut
    return tuple(poly)


def unit(p):
    scale = lcm(*(F(a).denominator for a in p))
    x, y = (int(a*scale) for a in p)
    g = gcd(x, y)
    return x//g, y//g


def uncovered(poly):
    # A direction (x,y) represents x+i*sqrt(3)*y. Enumerate multisets
    # of angles until their sums exceed one positive turn.
    atoms = []
    for i, q in enumerate(poly):
        a, b = sub(poly[(i+1) % len(poly)], q), sub(poly[i-1], q)
        atoms.append(unit((dot(a, b), cross(a, b))))
    assert all(y > 0 for x, y in atoms)
    def half(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)
    stack = [((1, 0), 0, 0, ())]
    witnessed = set()
    while stack:
        (a, b), k, turns, path = stack.pop()
        for i in range(k, len(atoms)):
            x, y = atoms[i]
            z = unit((a*x-3*b*y, a*y+b*x))
            n = turns + (half(z) != half((a,b)))
            if n == 2 and z[1] != 0:
                continue
            if z[1] == 0:
                witnessed.update((*path, i))
            if n < 2:
                stack.append((z, i, n, (*path, i)))
    return sorted(set(range(len(poly)))-witnessed)


def face_signatures(patch):
    return tuple(sorted((s, tuple(sorted(poly))) for s, poly in patch))


def variants(proto):
    results = {}
    for rotation, flip in product(range(6), (0, 1)):
        patch = []
        for s, k in product(range(2), (0, 2, 4)):
            points = [spin(p, k) for p in proto[s]]
            if flip:
                points = [(x,-y) for x,y in points]
            poly = tuple(spin(p, rotation) for p in points)
            patch.append((s, poly))
        results[rotation, flip] = patch
    return results


def encoded(poly):
    return [[str(x), str(y)] for x, y in poly]


def inspect():
    sites = [spin(p, k) for p, k in product(SITES, (0, 2, 4))]
    proto = [voronoi_cell(p, sites) for p in SITES]
    assert all(len(p) == 5 for p in proto)
    assert all(all(cross(sub(b,a),sub(p,a))>0 for a,b in sides(poly)
                   for p in poly if p not in (a,b)) for poly in proto)
    assert area2(proto[0]) != area2(proto[1])
    assert 3*sum(map(area2, proto)) == area2(HEX)
    inv = [uncovered(p) for p in proto]
    assert all(inv)
    blocks = variants(proto)
    classes = {face_signatures(patch) for patch in blocks.values()}
    assert len(classes) == 4
    # Neighbor across top side has center (0,6). Select unlike internal
    # subdivisions with a strict T-junction on the shared side.
    upper = sorted({x for _, poly in blocks[0,0] for x,y in poly if y == 3})
    lower = sorted({x for _, poly in blocks[1,0] for x,y in poly if y == -3})
    assert upper[0] == lower[0] == -3 and upper[-1] == lower[-1] == 3 and upper != lower
    return {"metric": "x^2+3y^2", "hexagon": HEX, "site_orbit_representatives": SITES,
            "polygons": [encoded(p) for p in proto], "uncovered_corner_indices": inv,
            "twice_chart_areas": [str(area2(p)) for p in proto], "same_boundary_fillings": len(classes),
            "bottom_block_top_seam": list(map(str,upper)), "top_block_bottom_seam": list(map(str,lower))}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    text = json.dumps(inspect(),indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified two individually obstructed pentagons and four distinct hexagon fillings.")
    else:
        print(text,end="")
