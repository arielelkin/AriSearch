"""Fixed-heading rational deformation of a four-junction mixed-parent seam."""

from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import runpy, sys, json
from argparse import ArgumentParser
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
H = runpy.run_path(
    str(Path(__file__).with_name("voronoi-hexagon-independent-flips-2026-12-01.py"))
)
spin = H["spin"]
dot = H["dot"]
sub = H["sub"]
cross = H["cross"]
sites = [spin(p, k) for p, k in product(H["SITES"], (0, 2, 4))]
proto = [H["voronoi_cell"](p, sites) for p in H["SITES"]]


def orient(p, k, f):
    x, y = p
    return spin((x, -y if f else y), k)


def tilepos(s, k, f, center):
    return tuple(
        (x + center[0], y + center[1]) for x, y in [orient(p, k, f) for p in proto[s]]
    )


def tiles():
    ret = []
    for i, j in product(range(-1, 2), repeat=2):
        pos = (9 * i, 3 * i + 6 * j)
        k, f = (
            (0, 0)
            if (i, j) == (0, 0)
            else (1, 0)
            if (i, j) == (0, 1)
            else ((i + 2 * j) % 2, (i - j) % 2)
        )
        for s, a in product(range(2), (0, 2, 4)):
            k2 = (k + (-a if f else a)) % 6
            ret.append((s, k2, f, pos, tilepos(s, k2, f, pos)))
    return ret


def onseg(p, a, b):
    v, w = sub(b, a), sub(p, a)
    if cross(v, w):
        return
    k = int(not v[0])
    t = F(w[k], v[k])
    return t if 0 <= t <= 1 else None


def covers(poly, p):
    return all(
        cross(sub(b, a), sub(p, a)) * H["area2"](poly) >= 0 for a, b in H["sides"](poly)
    )


def selection(ts, centers):
    return sorted(
        {i for i, t in enumerate(ts) if any(covers(t[4], p) for p in centers)}
    )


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
                    for axis in (0, 1):
                        coeff = [0] * n
                        for l, cs in (
                            (1, v(h, i, axis)),
                            (t - 1, v(g, j, axis)),
                            (-t, v(g, (j + 1) % 5, axis)),
                        ):
                            for var, num in cs.items():
                                coeff[var] += l * num
                        eqs.append(coeff)
    return sp.Matrix(eqs) if eqs else sp.zeros(0, n)


def offsets(dir):
    return [tuple([0, 0] + list(dir[8 * s : 8 * s + 8])) for s in range(2)]


def deform(v, t=F(1, 17)):
    q = []
    for s, P in enumerate(proto):
        d = offsets(v)[s]
        q.append(
            [
                tuple(x + t * F(z) for x, z in zip(p, d[2 * i : 2 * i + 2]))
                for i, p in enumerate(P)
            ]
        )
    return q


def seam_lengths(p):
    return [[dot(sub(b, a), sub(b, a)) for a, b in H["sides"](q)] for q in p]


def fail_old(p):
    new = seam_lengths(p)
    # Original six-cell macro has three distinct mixed native seam pairings, plus A side 2/3.
    # Determine actual pairings from exact reference positions.
    prev = [
        (sp, tuple(spin(v, k) for v in proto[sp]))
        for sp, k in product(range(2), (0, 2, 4))
    ]
    for (s, a), (t, b) in combinations(prev, 2):
        for i, e in enumerate(H["sides"](a)):
            for j, f in enumerate(H["sides"](b)):
                if set(e) == set(f) and new[s][i] != new[t][j]:
                    return (s, i, t, j)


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


def patch_case():
    T = tiles()
    pts = [(F(-13, 5), 3), (-1, 3), (1, 3), (F(13, 5), 3)]
    inds = selection(T, pts)
    ts = [T[i] for i in inds]
    v = fixed_basis(ts)[0]
    base = F(1, 17)
    polys = deform(v, base)
    placements = []
    for i, (species, k, f, pos, p) in enumerate(ts):
        X, Y = (base * F(a) for a in v[16 + 2 * i : 18 + 2 * i])
        coord = [
            (x + X + pos[0], y + Y + pos[1])
            for x, y in [orient(q, k, f) for q in polys[species]]
        ]
        if f:
            coord.reverse()
        placements.append({"tile": species, "polygon": coord})
    return polys, placements, ts


def certificate():
    from research.discovery.smith_growth import verify_patch

    polys, placements, original = patch_case()
    metrics = verify_patch(polys, placements, frame="sqrt3")
    assert metrics["tile_count"] == 6
    assert [H["uncovered"](q) for q in polys] == [[1, 2], [3, 4]]
    assert fail_old(polys) == (0, 2, 0, 3)
    T = tiles()
    pts = [(-3, 3), (F(-13, 5), 3), (-1, 3), (1, 3), (F(13, 5), 3), (3, 3)]
    full = [T[i] for i in selection(T, pts)]
    assert (
        len(full) == 8
        and len(fixed_basis(full)) == 1
        and len(fixed_basis(original)) == 2
    )
    # Each listed star's incident boundary rays preserve direction in its tiles
    # and each incidence preserves its original barycentric parameter.
    vertices = []
    for old in pts[1:-1]:
        images = []
        for tile, place in zip(original, placements):
            native = place["polygon"] if tile[2] == 0 else place["polygon"][::-1]
            for j, (a, b) in enumerate(H["sides"](tile[4])):
                t = onseg(old, a, b)
                if t is not None:
                    lo, hi = native[j], native[(j + 1) % 5]
                    images.append(tuple(x + t * (y - x) for x, y in zip(lo, hi)))
        assert images and len(set(images)) == 1
        vertices.append([str(x) for x in images[0]])
    return {
        "metric": "x^2+3y^2",
        "polygons": [H["encoded"](p) for p in polys],
        "placements": [
            {"tile": t["tile"], "polygon": H["encoded"](t["polygon"])}
            for t in placements
        ],
        "four_complete_stars": vertices,
        "dimensions": [2, 1],
        "broken_old_seam": ["P2", "P3"],
        "old_seam_squared_lengths": [str(seam_lengths(polys)[0][i]) for i in (2, 3)],
        "monohedral_uncovered": [[1, 2], [3, 4]],
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    text = json.dumps(certificate(), indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified six-tile deformation and four simultaneous completed stars.")
    else:
        print(text, end="")
