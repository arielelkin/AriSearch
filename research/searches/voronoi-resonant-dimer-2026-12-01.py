"""Exact 30-degree dimer poses in the P2=Q0 resonance of the sliding family."""

from functools import lru_cache
from itertools import product
from pathlib import Path
from argparse import ArgumentParser
import json
import runpy

from sage.all import AA, QQ, PolynomialRing, NumberField

DIR = Path(__file__).parent
x = PolynomialRing(QQ, "z").gen()
root = AA(3).sqrt() + AA(7).sqrt()
K = NumberField(x**4 - 20 * x**2 + 16, "u", embedding=root)
u = K.gen()
r3 = (u - 4 / u) / 2
r7 = (u + 4 / u) / 2
r21 = r3 * r7
assert (r3**2, r7**2) == (3, 7)


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def neg(p):
    return -p[0], -p[1]


def cross(p, q):
    return p[0] * q[1] - p[1] * q[0]


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1]


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def area(poly):
    return sum(cross(a, b) for a, b in edges(poly))


def magnitude(p):
    return dot(p, p)


@lru_cache(maxsize=60000)
def sign(v):
    if not v:
        return 0
    return 1 if AA(v) > 0 else -1


def shape(vectors):
    p = [(K(0), K(0))]
    for v in vectors:
        p.append(add(p[-1], v))
    assert p.pop() == (0, 0)
    return tuple(p)


@lru_cache(None)
def rotation(k):
    if k == 0:
        return K(1), K(0)
    x, y = rotation(k - 1)
    return (r3 * x - y) / 2, (x + r3 * y) / 2


def spin(p, k, f=0):
    c, s = rotation(k % 12)
    x, y = p
    if f:
        y = -y
    return c * x - s * y, s * x + c * y


def polygons(a):
    b = a / r3
    P = shape(
        ((-3 - 6 * b, 0), (3, -5 * r3), (3 * b, -b * r3), (3 * b, b * r3), (0, 5 * r3))
    )
    Q0 = shape(
        ((-a, a * r3), (-15 + 2 * a, 0), (0, -5 * r3), (9, -r3), (6 - a, (6 - a) * r3))
    )
    Q = tuple(spin(v, 4) for v in Q0)
    shift = sub(P[2], Q[3])
    Q = tuple(add(v, shift) for v in Q)
    assert Q[3] == P[2] and Q[4] == P[1]
    dimer = (P[0], Q[0], Q[1], Q[2], P[2], P[3], P[4])
    assert area(P) + area(Q) == area(dimer)
    assert cross(sub(Q[0], P[1]), sub(P[1], P[0])) == 0
    return P, Q, dimer


def poly_poses(a):
    pair = polygons(a)
    out = {}
    for k, f in product(range(12), range(2)):
        out[k, f] = [tuple(spin(p, k, f) for p in shape) for shape in pair]
    return out


def interior_overlap(p, q):
    # Polygons supplied counterclockwise, each is convex.
    def separated(p, q):
        return any(
            all(sign(cross(sub(b, a), sub(v, a))) <= 0 for v in q) for a, b in edges(p)
        )

    return not (separated(p, q) or separated(q, p))


def notch_moves(poses):
    P, Q, D = poses[0, 0]
    anchor = D[4]
    lo, hi = sub(D[3], anchor), sub(D[5], anchor)
    # The unoccupied 120° sector at the reflex corner is [lo, hi] CCW.
    # A neighbor's departing/arriving rays must be these exact rays.
    rays = lambda p, q: cross(p, q) == 0 and sign(dot(p, q)) > 0
    choices = []
    for (k, f), (R, S, E) in poses.items():
        for j in (1, 2, 5, 6):
            outgoing, incoming = sub(E[(j + 1) % 7], E[j]), sub(E[j - 1], E[j])
            if f:
                outgoing, incoming = incoming, outgoing
            if not rays(lo, outgoing) or not rays(hi, incoming):
                continue
            shift = sub(anchor, E[j])
            partners = [tuple(add(v, shift) for v in shape) for shape in (R, S)]
            if f:
                partners = [q[::-1] for q in partners]
            if any(interior_overlap(p, q) for p in (P, Q) for q in partners):
                continue
            choices.append((k, f, shift, j))
    return choices


def compose(base, move):
    k, f, p = base
    h, g, t = move[:3]
    return (k + (-h if f else h)) % 12, f ^ g, add(p, spin(t, k, f))


def belongs(p, a, b):
    # The source edge is a closed straight segment.
    v = sub(b, a)
    w = sub(p, a)
    return not cross(v, w) and sign(dot(w, v)) >= 0 and sign(dot(sub(b, p), v)) >= 0


def heading(v):
    for k in range(12):
        direction = rotation(k)
        if cross(v, direction) == 0 and sign(dot(v, direction)) > 0:
            return k
    raise AssertionError("unexpected dimer ray")


def uncovered_gaps(polygons):
    # Each bit represents an open 30° sector. Every occupied sector must be
    # disjoint and every remaining sector must admit a sum of 90°,120°,180°.
    bad = []
    for p in set(v for poly in polygons for v in poly):
        mask = 0
        for q in polygons:
            if p in q:
                i = q.index(p)
                u = heading(sub(q[(i + 1) % 7], p))
                v = heading(sub(q[i - 1], p))
            else:
                h = [heading(sub(b, a)) for a, b in edges(q) if belongs(p, a, b)]
                if not h:
                    continue
                assert len(h) == 1
                u = h[0]
                v = (u + 6) % 12
            arc = sum(1 << ((u + t) % 12) for t in range((v - u) % 12))
            assert mask & arc == 0
            mask |= arc
        for j in range(12):
            if (mask >> j) & 1 or not (mask >> ((j - 1) % 12)) & 1:
                continue
            n = 0
            while not (mask >> ((j + n) % 12)) & 1:
                n += 1
            if n in (1, 2, 5):
                bad.append((p, 30 * n))
    return bad


def placed(poses, pose):
    k, f, t = pose
    return tuple(tuple(add(v, t) for v in (p[::-1] if f else p)) for p in poses[k, f])


def repr_point(p):
    return [str(v) for v in p]


def report(a):
    p, q, d = polygons(a)
    poses = poly_poses(a)
    h = runpy.run_path(str(DIR / "voronoi-cross-seam-pentagons-2026-12-01.py"))
    v = runpy.run_path(str(DIR / "sliding-pentagon-reciprocal-covers-2026-12-01.py"))
    rays, _, nxt, half, full = v["inventory"](h["proto"])
    b = a / r3
    lengths = [
        3 + 6 * b,
        2 * r21,
        2 * r3 * b,
        2 * r3 * b,
        5 * r3,
        2 * a,
        15 - 2 * a,
        5 * r3,
        2 * r21,
        12 - 2 * a,
    ]
    counts, forced, profiles = v["profile_closure"](
        rays, list(map(AA, lengths)), nxt, half, full
    )
    moves = notch_moves(poses)
    return {
        "a": str(a),
        "b": str(b),
        "profile_counts": counts,
        "forced": forced,
        "P2_neighbors": [key[1] for key in profiles if key[0] == 2],
        "dimer": [repr_point(p) for p in d],
        "notch_mates": [
            [
                k,
                f,
                repr_point(t),
                j,
                [g for _, g in uncovered_gaps((d, placed(poses, (k, f, t))[2]))],
            ]
            for k, f, t, j in moves
        ],
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    data = {
        "field": "u=sqrt(3)+sqrt(7), Cartesian coordinates",
        "metrics": [report(a) for a in (K(15) / 2 - r21, 6 - r21, K(3), K(15) / 4)],
    }
    text = json.dumps(data, indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified four resonant metrics and physical notch poses.")
    else:
        print(text, end="")
