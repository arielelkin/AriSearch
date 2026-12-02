"""Independent exact burial and translation audit for the reflected-dimer patch."""
from argparse import ArgumentParser
from itertools import combinations, product
from pathlib import Path
import json
import runpy

from sage.all import AA, ceil, floor

HERE = Path(__file__).parent
H = runpy.run_path(str(HERE.parent / "searches/voronoi-resonant-dimer-2026-12-01.py"))
K, r = H["K"], H["r3"]
a = (15 - 5 * r) / 2
P, Q, D = H["polygons"](a)
Z = (K(0), K(0))
units = ((K(1), K(0)), (r / 2, K(1) / 2), (K(1) / 2, r / 2))
units += tuple((-y, x) for x, y in units)
units += tuple((-x, -y) for x, y in units)


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def minus(p, q):
    return p[0] - q[0], p[1] - q[1]


def times(p, k):
    return p[0] * k, p[1] * k


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def sides(p):
    return tuple(zip(p, p[1:] + p[:1]))


def order(x):
    return AA(x)


def bounds(seq):
    seq = tuple(seq)
    return min(seq, key=order), max(seq, key=order)


def fetch(record):
    k, f, coord = record
    return k, f, tuple(K(v) for v in coord)


def action(pose, p):
    k, f, v = pose
    x, y = p
    if f:
        y = -y
    c, s = units[k]
    return plus(v, (c * x - s * y, s * x + c * y))


def geometry(pose, polys=(P, Q, D)):
    return tuple(tuple(action(pose, p) for p in poly[::(-1 if pose[1] else 1)]) for poly in polys)


def positive_overlap(p, q):
    for poly in (p, q):
        for x, y in sides(poly):
            dx, dy = minus(y, x)
            n = -dy, dx
            a, b = bounds(dot(v, n) for v in p)
            c, d = bounds(dot(v, n) for v in q)
            if order(b - c) <= 0 or order(d - a) <= 0:
                return False
    return True


def collision(p, q):
    return any(positive_overlap(x, y) for x, y in product(p[:2], q[:2]))


def edge_coverage(p, q, tiles):
    d = minus(q, p)
    length = dot(d, d)
    spans = []
    for tile in tiles:
        for x, y in sides(tile):
            u, v = minus(x, p), minus(y, p)
            if det(d, u) == det(d, v) == 0:
                hi, lo = dot(u, d), dot(v, d)
                if order(hi - lo) > 0:
                    spans.append((lo, hi))
    end = K(0)
    for lo, hi in sorted(spans, key=lambda span: order(span[0])):
        if order(lo - end) > 0:
            break
        end = max((end, hi), key=order)
    return order(end - length) >= 0


def interior_point(p, tiles):
    # All edge directions are among 12 rays. Test one exact direction in
    # every open 30° wedge using the incident convex support half-planes.
    supports = []
    for tile in tiles:
        values = [(minus(y, x), det(minus(y, x), minus(p, x))) for x, y in sides(tile)]
        if all(order(t) >= 0 for _, t in values):
            supports.append([e for e, t in values if not t])
    return all(any(all(order(det(e, d)) > 0 for e in active) for active in supports)
               for d in (plus(units[k], units[(k + 1) % 12]) for k in range(12)))


def shifted(g, t):
    return g[0], g[1], plus(g[2], t)


def shifts_along(p, q, u):
    uu = dot(u, u)
    l, h = bounds(dot(v, u) / uu for v in p[2])
    c, d = bounds(dot(v, u) / uu for v in q[2])
    return range(ceil(order(l - d)), floor(order(h - c)) + 1)


def audit_axis(motif, u):
    geo = tuple(map(geometry, motif))
    checks = 0
    conflicts = []
    copies = []
    for i, p in enumerate(geo):
        for j, q in enumerate(geo):
            for m in shifts_along(p, q, u):
                if not m:
                    continue
                moved = shifted(motif[j], times(u, m))
                if moved == motif[i]:
                    copies.append((i, j, m))
                    continue
                checks += 1
                if collision(p, geometry(moved)):
                    conflicts.append((i, j, m))
    return checks, copies, conflicts


def verify_lattice(motif, u, v):
    covolume = det(u, v)
    assert covolume
    dimer_area = sum(det(p, q) for p, q in sides(D)) / 2
    if covolume not in (len(motif) * dimer_area, -len(motif) * dimer_area):
        return None
    geo = tuple(map(geometry, motif))
    coords = [(bounds(det(p, v) / covolume for p in g[2]),
               bounds(det(u, p) / covolume for p in g[2])) for g in geo]
    tested = 0
    for i, p in enumerate(geo):
        for j, q in enumerate(geo):
            domains = [range(ceil(order(l - d)), floor(order(h - c)) + 1)
                       for (l, h), (c, d) in zip(coords[i], coords[j])]
            for m, n in product(*domains):
                if i == j and m == n == 0:
                    continue
                tested += 1
                t = plus(times(u, m), times(v, n))
                if collision(p, geometry(shifted(motif[j], t))):
                    return None
    return tested


def orbit_axis(motif, u):
    uu = dot(u, u)
    return tuple(dict.fromkeys(
        shifted(g, times(u, -floor(order(dot(g[2], u) / uu)))) for g in motif
    ))


def transverse_candidates(motif, u):
    # Finite vertex-contact domain plus six directions giving exact covolume.
    area = sum(det(p, q) for p, q in sides(D)) / 2
    points = {p for g in motif for p in geometry(g)[2]}
    heights = {n * area for n in range(1, len(motif) + 1)}
    deltas = {minus(p, q) for p, q in product(points, repeat=2)}
    deltas = {v for v in deltas if det(u, v) in heights}
    for size, w in product(heights, units[:6]):
        d = det(u, w)
        if d:
            deltas.add(times(w, size / d))
    uu = dot(u, u)
    return tuple(sorted({minus(v, times(u, floor(order(dot(u, v) / uu)))) for v in deltas},
                        key=lambda v: (order(det(u, v)), order(dot(u, v)))))


def fold(motif, u, v):
    d = det(u, v)
    representatives = []
    for g in motif:
        t = g[2]
        shift = plus(times(u, -floor(order(det(t, v) / d))),
                     times(v, -floor(order(det(u, t) / d))))
        representatives.append(shifted(g, shift))
    return tuple(dict.fromkeys(representatives))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=HERE.parent / "certificates/resonant-dimer-reflected-two-bank.json")
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text())
    for witness in cert["leaves"]:
        if witness["reason"] == "buried":
            result = audit_witness(witness)
            if result:
                motif, u, v, tested = result
                print("Verified lattice checks:", tested, "basis:", u, v, "motif:", motif, flush=True)
                payload = {"successor": witness["successor"],
                           "basis": [[str(x) for x in t] for t in (u, v)],
                           "poses": [[k, f, [str(x) for x in t]] for k, f, t in motif],
                           "translate_checks": tested}
                (args.certificate.parent / "resonant-dimer-reflected-plane-cell.json"
                 ).write_text(json.dumps(payload, indent=2) + "\n")


def audit_witness(witness):
    motif = tuple(map(fetch, witness["poses"]))
    assert len(set(motif)) == len(motif)
    assert motif[0] == (0, 0, Z) and motif[1][:2] == (7, 1)
    assert action(motif[1], D[1]) == D[4]
    geo = tuple(map(geometry, motif))
    assert not any(collision(p, q) for p, q in combinations(geo, 2))

    face_list = tuple(face for p, q, _ in geo for face in (p, q))
    checks = 0
    for p, q, d in geo[:2]:
        assert all(edge_coverage(x, y, face_list) for x, y in sides(d))
        root_tips = set(p + q)
        for x, y in sides(d):
            dx = minus(y, x)
            root_tips.update(v for face in face_list for v in face
                             if det(dx, minus(v, x)) == 0 and
                             order(dot(minus(v, x), minus(y, v))) >= 0)
        assert all(interior_point(p, face_list) for p in root_tips)
        checks += len(root_tips)
    print("Successor", witness["successor"])
    print("Buried dimers, checked tips, checked constituent pairs:",
          len(geo[:2]), checks, len(motif) * (len(motif) - 1) * 2)
    u = action(motif[1], motif[1][2])
    checks, copies, conflicts = audit_axis(motif, u)
    print("B^2 =", u, "; axis audit:", (checks, copies, conflicts), flush=True)
    if conflicts:
        return None
    pattern = orbit_axis(motif, u)
    vectors = transverse_candidates(pattern, u)
    area = sum(det(p, q) for p, q in sides(D)) / 2
    area_matches = 0
    for v in vectors:
        cell = fold(pattern, u, v)
        if len(cell) * area != det(u, v):
            continue
        area_matches += 1
        passed = verify_lattice(cell, u, v)
        if passed is not None:
            return cell, u, v, passed
    print("Transverse vectors:", len(vectors), "after area equality:", area_matches, flush=True)
    return None


if __name__ == "__main__":
    main()
