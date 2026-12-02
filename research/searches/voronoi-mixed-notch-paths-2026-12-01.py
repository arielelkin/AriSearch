"""Enumerate finite paths of compulsory physical notch mates on resonant heptagons."""

from argparse import ArgumentParser
from functools import lru_cache
from pathlib import Path
import runpy
import json

D = runpy.run_path(
    str(Path(__file__).with_name("voronoi-resonant-dimer-2026-12-01.py"))
)
K, sub, add, spin, compose, sign = [
    D[k] for k in ("K", "sub", "add", "spin", "compose", "sign")
]
I = (0, 0, (K(0), K(0)))


def relative(p, q):
    k, f, t = p
    h, g, s = q
    return ((k - h if f else h - k) % 12, f ^ g, spin(sub(s, t), k if f else -k, f))


def checker(a):
    poses = D["poly_poses"](a)
    moves = [
        move
        for move in D["notch_moves"](poses)
        if not D["uncovered_gaps"]([poses[0, 0][2], D["placed"](poses, move[:3])[2]])
    ]

    @lru_cache(None)
    def placed(p):
        return D["placed"](poses, p)

    @lru_cache(None)
    def bbox(k, f):
        poly = poses[k, f][2]
        return tuple(
            v
            for i in [0, 1]
            for v in [
                min((p[i] for p in poly), key=D["AA"]),
                max((p[i] for p in poly), key=D["AA"]),
            ]
        )

    @lru_cache(None)
    def compatible(q):
        k, f, t = q
        if q == I:
            return False
        b = bbox(k, f)
        s = bbox(0, 0)
        if any(
            sign(b[2 * i] + t[i] - s[2 * i + 1]) > 0
            or sign(s[2 * i] - b[2 * i + 1] - t[i]) > 0
            for i in range(2)
        ):
            return True
        v = placed(q)
        p = poses[0, 0]
        if any(D["interior_overlap"](P, Q) for P in p[:2] for Q in v[:2]):
            return False
        return not D["uncovered_gaps"]([p[2], v[2]])

    return moves, compatible, placed


def enumerate_paths(a, max_depth):
    moves, compatible, placed = checker(a)
    codes = {
        (4, 0, 6): "A",
        (7, 1, 1): "B",
        (9, 0, 2): "C",
        (0, 1, 5): "D",
        (2, 1, 6): "E",
        (6, 0, 5): "F",
        (9, 1, 2): "G",
        (11, 0, 1): "H",
    }
    names = [codes[k, f, j] for k, f, t, j in moves]
    paths = [([I], "")]
    cycles = {}
    levels = []
    forbidden = []
    for depth in range(1, max_depth + 1):
        next_paths = []
        for path, word in paths:
            for j, move in enumerate(moves):
                q = compose(path[-1], move)
                s = word + names[j]
                if q in path:
                    if q == I:
                        can = min(s[i:] + s[:i] for i in range(len(s)))
                        cycles.setdefault(can, path)
                    continue
                if all(compatible(relative(p, q)) for p in path):
                    next_paths.append((path + [q], s))
                elif not any(w in s for w in forbidden):
                    forbidden.append(s)
        levels.append(len(next_paths))
        paths = next_paths
        print(
            "depth",
            depth,
            "paths",
            len(paths),
            "cycles",
            list(cycles)[:20],
            flush=True,
            file=__import__("sys").stderr,
        )
    return {
        "a": str(a),
        "path_counts": levels,
        "minimal_forbidden_words": forbidden,
        "cycle_words": list(cycles),
        "examples_at_max_depth": [w for _, w in paths[:10]],
    }


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--depth", type=int, default=5)
    p.add_argument(
        "--a", choices=["rad1", "rad2", "3", "15/4", "5", "exceptional"], default="3"
    )
    args = p.parse_args()
    roots = {
        "rad1": K(15) / 2 - D["r21"],
        "rad2": 6 - D["r21"],
        "3": K(3),
        "15/4": K(15) / 4,
        "5": K(5),
        "exceptional": (15 - 5 * D["r3"]) / 2,
    }
    print(json.dumps(enumerate_paths(roots[args.a], args.depth), indent=2))
