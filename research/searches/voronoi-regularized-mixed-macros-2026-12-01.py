"""Exact contacts between the three- and four-dimer macrotiles at the critical metric."""

from pathlib import Path
from collections import defaultdict
from itertools import product, combinations
import runpy
import json

D = runpy.run_path(
    str(Path(__file__).with_name("voronoi-resonant-dimer-2026-12-01.py"))
)
M = runpy.run_path(
    str(Path(__file__).with_name("voronoi-mixed-notch-paths-2026-12-01.py"))
)
K, sub, add, spin, compose, sign, edges, cross, dot = [
    D[k]
    for k in ("K", "sub", "add", "spin", "compose", "sign", "edges", "cross", "dot")
]
I = M["I"]
a = (15 - 5 * D["r3"]) / 2


def outline(polys):
    lines = defaultdict(list)
    for p in polys:
        for x, y in edges(p):
            k = D["heading"](sub(y, x))
            r = D["rotation"](k % 6)
            lines[k % 6, cross(r, x)].append((dot(r, x), dot(r, y)))
    rim = []
    for (k, c), segments in lines.items():
        r = D["rotation"](k)
        perp = (-r[1], r[0])

        def convert(t):
            return (t * r[0] + c * perp[0], t * r[1] + c * perp[1])

        vals = sorted(set(v for e in segments for v in e), key=D["AA"])
        for x, y in zip(vals, vals[1:]):
            t = (x + y) / 2
            mult = 0
            for u, v in segments:
                if sign((t - u) * (t - v)) < 0:
                    mult += sign(v - u)
            assert abs(mult) <= 1
            if mult:
                rim.append(
                    (convert(x), convert(y)) if mult == 1 else (convert(y), convert(x))
                )
    outgoing = dict(rim)
    assert len(outgoing) == len(rim)
    path = [rim[0][0]]
    while (q := outgoing[path[-1]]) != path[0]:
        path.append(q)
    assert len(path) == len(rim)
    return tuple(
        p
        for i, p in enumerate(path)
        if cross(sub(p, path[i - 1]), sub(path[(i + 1) % len(path)], p))
    )


def generators():
    moves = M["checker"](a)[0]
    poses = D["poly_poses"](a)
    groups = []
    for kind in (0, 2):
        m = moves[kind]
        members = []
        p = I
        while p not in members:
            members.append(p)
            p = compose(p, m)
        assert p == I
        units = [D["placed"](poses, p) for p in members]
        rim = outline([u[2] for u in units])
        groups.append((rim, tuple(v for u in units for v in u[:2])))
    return groups


def transform(poly, pose):
    k, f, t = pose
    q = tuple(add(spin(v, k, f), t) for v in poly)
    return q[::-1] if f else q


def mates(central, partner):
    host, pieces = central
    guest, parts = partner
    matches = {}
    host_shapes = {}
    qposes = {}
    for k, f in product(range(12), range(2)):
        pose = (k, f, (K(0), K(0)))
        poly = transform(guest, pose)
        qposes[k, f] = poly
        for i, (u, v) in enumerate(edges(host)):
            for j, (x, y) in enumerate(edges(poly)):
                if sub(v, u) != sub(x, y):
                    continue
                t = sub(v, x)
                p = (k, f, t)
                mark = tuple(
                    sorted(
                        (add(pt, t) for pt in poly),
                        key=lambda pt: (D["AA"](pt[0]), D["AA"](pt[1])),
                    )
                )
                if mark not in host_shapes:
                    shapes = [transform(q, p) for q in parts]
                    host_shapes[mark] = (
                        None
                        if any(
                            D["interior_overlap"](a, b) for a in pieces for b in shapes
                        )
                        else p
                    )
                if host_shapes[mark] is not None:
                    matches.setdefault(i, {})[mark] = host_shapes[mark]
    return matches


def cluster():
    groups = generators()
    H, T = groups
    r = H[0]
    lengths = [dot(sub(b, a), sub(b, a)) for a, b in edges(r)]
    short = min(lengths, key=D["AA"])
    inds = [i for i, z in enumerate(lengths) if z == short]
    assert len(inds) == 3
    contacts = mates(H, T)
    choices = [[m for m in contacts.get(i, {}).values()] for i in inds]
    print(
        "short side options",
        list(map(len, choices)),
        flush=True,
        file=__import__("sys").stderr,
    )
    results = []
    for ps in product(*choices):
        sheets = [[transform(q, p) for q in T[1]] for p in ps]
        if any(
            D["interior_overlap"](p, q)
            for i, j in combinations(range(3), 2)
            for p in sheets[i]
            for q in sheets[j]
        ):
            continue
        outlines = [H[0]] + [transform(T[0], p) for p in ps]
        # All macro vertex angles lie on the dimer angular palette.
        valid = macro_gaps(outlines)
        results.append((ps, valid))
    return groups, results


def macro_gaps(polygons):
    bad = []
    for p in set(v for poly in polygons for v in poly):
        mask = 0
        for q in polygons:
            if p in q:
                i = q.index(p)
                u = D["heading"](sub(q[(i + 1) % len(q)], p))
                v = D["heading"](sub(q[i - 1], p))
            else:
                h = [
                    D["heading"](sub(b, a))
                    for a, b in edges(q)
                    if D["belongs"](p, a, b)
                ]
                if not h:
                    continue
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
                bad.append((p, n * 30))
    return bad


def label(p):
    return [p[0], p[1], D["repr_point"](p[2])]


def footprint(poly):
    return frozenset(poly)


def surrounding(groups, results):
    H, T = groups
    t = T[0]
    short = min((dot(sub(y, x), sub(y, x)) for x, y in edges(H[0])), key=D["AA"])
    inds = [
        i for i, (x, y) in enumerate(edges(t)) if dot(sub(y, x), sub(y, x)) == short
    ]
    assert len(inds) == 4
    contact = mates(T, H)
    required = [list(contact[i].values()) for i in inds]
    assert all(len(q) == 1 for q in required)
    generated = []
    for ps, bad in results:
        assert not bad
        base = [(0, I), *((1, p) for p in ps)]
        by_shape = {footprint(H[0]): I}
        for p, (r,) in product(ps, required):
            pose = compose(p, r)
            by_shape.setdefault(footprint(transform(H[0], pose)), pose)
        extended = base + [(0, p) for p in by_shape.values() if p != I]
        pieces = [[transform(q, p) for q in groups[s][1]] for s, p in extended]
        conflicts = []
        for i, j in combinations(range(len(extended)), 2):
            if any(D["interior_overlap"](u, v) for u in pieces[i] for v in pieces[j]):
                conflicts.append([i, j])
        # Every indicated H is forced at that T side under the prescribed full
        # short-side pairing. A single conflicting pair closes this extension.
        gaps = (
            []
            if conflicts
            else macro_gaps([transform(groups[s][0], p) for s, p in extended])
        )
        generated.append(
            {
                "H_plus_three_T": [label(p) for p in ps],
                "required_next_H": [label(p) for s, p in extended[4:]],
                "obligate_overlaps": conflicts,
                "angular_defects": [[D["repr_point"](p), n] for p, n in gaps],
            }
        )
        print(
            "shell",
            len(extended),
            "conflicts",
            conflicts,
            "bad angles",
            len(gaps),
            flush=True,
            file=__import__("sys").stderr,
        )
    return generated


if __name__ == "__main__":
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    groups, results = cluster()
    data = {
        "metric": "a=(15-5 sqrt(3))/2, b=a/sqrt(3), u=sqrt(3)+sqrt(7)",
        "root": "three-dimer hexagon",
        "short_side_full_contact_nonoverlap": len(results),
        "macro_outlines": [[D["repr_point"](p) for p in g[0]] for g in groups],
        "shells": surrounding(groups, results),
    }
    text = json.dumps(data, indent=2) + "\n"
    if args.check:
        assert args.check.read_text() == text
        print("Verified triad/tetrad shell geometry.")
    else:
        print(text, end="")
