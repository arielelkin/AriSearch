"""Length-and-angle audit of the Q[3]=g metric, independent of coordinates."""

from collections import Counter
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path

from sage.all import AA
from sage.version import version

spec = spec_from_file_location("flanks", Path(__file__).with_name(
    "row-three-compulsory-q2-flanks.py"))
f = module_from_spec(spec)
spec.loader.exec_module(f)
z, K = f.z, f.K
g = K(f.g(f.sample))
u, v = z**4+z**15, z**13
w = -(1+g*(z**5+z**7))
det = lambda a, b: a*b.conjugate()-a.conjugate()*b
b = det(w, v)/det(u, v)
c = det(u, w)/det(u, v)
assert b == b.conjugate() and c == c.conjugate() and b*u+c*v == w
assert AA(b) > AA(c) > 2 and 0 < AA(1-f.sample) < 1 < AA(g)
f.lengths = {"P": (K(1), K(1), g, K(1-f.sample), g),
             "Q": (K(1), b, g, g, c, b)}
f.sign = lru_cache(None)(lambda x: AA(x).sign())


def root(tiles):
    return tuple(f.joint(f.flank(a, False), f.flank(b, True))
                 for a, b in zip(tiles, tiles[1:]+tiles[:1]))


def surviving_chains(joint, depth):
    size, left, right, _ = joint
    return tuple(chain for chain in f.chains(size)
                 if chain is None or all(f.possible(a, l, r, depth)
                                         for a, l, r, _ in f.children(left, right, chain)))


def forced_core():
    roots = root((("Q", 2, False), ("Q", 0, True), ("P", 2, True)))
    B, U, G = [surviving_chains(j, 2) for j in roots]
    assert B == ((("P", 1, False),), (("P", 1, True),))
    assert U == ((("Q", 5, False),),)
    assert G == ((("P", 3, False),), (("P", 4, True),))
    _, left, right, _ = roots[1]
    endpoints = f.children(left, right, U[0])
    assert tuple(j[0] for j in endpoints) == (6, 4)
    X = surviving_chains(endpoints[1], 0)
    assert X == ((("Q", 4, False),),)
    print("forced B/U/G/X", [tuple(tuple(map(f.name, chain)) for chain in choices)
                              for choices in (B, U, G, X)])
    _, left, right, _ = endpoints[1]
    endpoints = f.children(left, right, X[0])
    assert tuple(j[0] for j in endpoints) == (6, 6)
    assert [surviving_chains(j, 2) for j in endpoints] == [
        ((("P", 0, True),), (("P", 2, False),)),
        ((("P", 3, True),), (("P", 4, False),))]
    print("X endpoints", [j[0] for j in endpoints],
          [[tuple(map(f.name, chain)) if chain else None
            for chain in surviving_chains(j, 2)] for j in endpoints])


def main():
    assert f.compositions(11) == ((5, 6), (6, 5))
    assert not any(6*m+10*n == 20 for m in range(1, 4) for n in range(3))
    host = ("Q", 2, False)
    remaining = []
    for order, corner, reflected in product((False, True), f.native[6], (False, True)):
        q0 = ("Q", 0, reflected)
        tiles = (host, corner, q0) if order else (host, q0, corner)
        remaining.append((tiles, root(tiles)))
    print("SageMath", version, "lengths", g, b, c)
    print("sample lengths", AA(g), AA(b), AA(c))
    expected = (16, 28, 2, 0, 0)
    for depth in range(5):
        losses = Counter()
        survivors = []
        for tiles, roots in remaining:
            bad = [i for i, (a, l, r, _) in enumerate(roots)
                   if not f.possible(a, l, r, depth)]
            if bad:
                losses[tuple(bad)] += 1
                print("loss", depth, tuple(map(f.name, tiles)), bad,
                      tuple((a, cmp) for a, _, _, cmp in roots))
            else:
                survivors.append((tiles, roots))
        print("depth", depth, "lost", sum(losses.values()), "survivors", len(survivors),
              "loss sites", dict(losses), flush=True)
        assert sum(losses.values()) == expected[depth]
        remaining = survivors
        if not remaining:
            break
    survivors = [tuple(map(f.name, tiles)) for tiles, _ in remaining]
    assert survivors == [("Q2D", "Q0R", "P0D"), ("Q2D", "Q0R", "P2R")]
    print("surviving labels", survivors)
    forced_core()


if __name__ == "__main__":
    main()
