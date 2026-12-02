"""Independent length-and-angle replay in units of 18 degrees.

A directed flank records length, angle at its far vertex, native side identity
and walking direction. No Euclidean coordinates or support tests enter this
necessary-condition check.
"""

from collections import Counter
from functools import lru_cache
from itertools import product

from sage.all import AA, QQ, CyclotomicField, PolynomialRing
from sage.version import version

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**(-2)
sample = QQ(1)/1000
R = PolynomialRing(K, "delta")
delta = R.gen()
g = 1+phi*delta

# Project closure onto the real and imaginary axes using conjugation.
u, v, w = z**4+z**15, z**13, -(1+g*z**5+z**7)
wbar = R([coefficient.conjugate() for coefficient in w.list()])
inverse = 1/(u*v.conjugate()-u.conjugate()*v)
b = (w*v.conjugate()-wbar*v)*inverse
c = (u*wbar-u.conjugate()*w)*inverse
lengths = {"P": (K(1), K(1), g, 1-delta, g),
           "Q": (K(1), b, g, K(1), c, b)}
angles = {"P": (6,)*5, "Q": (5, 6, 9, 8, 4, 8)}
native = {a: tuple((s, i, reflected) for s, word in angles.items()
                   for i, size in enumerate(word) if a == size
                   for reflected in (False, True))
          for a in (4, 5, 6, 8, 9)}


@lru_cache(None)
def sign(x):
    x = R(x)
    assert x.degree() <= 1
    value = AA(x(sample)).sign()
    if value == 0:
        assert x == 0, ("isolated tie at the sample", x)
    else:
        inequalities.add(value*x)
    return value


inequalities = set()


def comparison_interval():
    lower, upper = K(0), K(1)
    for p in inequalities:
        if p.degree() == 0:
            assert AA(p[0]) > 0
            continue
        root = -p[0]/p[1]
        if AA(p[1]) > 0 and AA(root-lower) > 0:
            lower = root
        if AA(p[1]) < 0 and AA(upper-root) > 0:
            upper = root
    assert AA(sample-lower) > 0 and AA(upper-sample) > 0
    return lower, upper


@lru_cache(None)
def compositions(total):
    if total == 0:
        return ((),)
    return tuple((first,)+rest for first in (*native, 10) if first <= total
                 for rest in compositions(total-first))


def name(tile):
    kind, vertex, reflected = tile
    return f"{kind}{vertex}{'R' if reflected else 'D'}"


def flank(tile, begin):
    kind, vertex, reflected = tile
    step = 1 if begin != reflected else -1
    n = len(angles[kind])
    end = (vertex+step) % n
    side = vertex if step == 1 else end
    return (lengths[kind][side], angles[kind][end], kind, end, step)


def shorten(flank, amount):
    length, angle, kind, end, step = flank
    assert sign(length-amount) > 0
    return (length-amount, angle, kind, end, step)


def advance(flank):
    _, _, kind, vertex, step = flank
    return flank_at(kind, vertex, step)


def flank_at(kind, vertex, step):
    return flank((kind, vertex, step == -1), True)


def joint(left, right):
    dl, al = left[:2]
    dr, ar = right[:2]
    order = sign(dr-dl)
    if order > 0:
        return 10-al, advance(left), shorten(right, dl), order
    if order < 0:
        return 10-ar, shorten(left, dr), advance(right), order
    return 20-al-ar, advance(left), advance(right), order


def chains(size):
    for sizes in compositions(size):
        if 10 in sizes:
            yield None
        else:
            yield from product(*(native[a] for a in sizes))


def children(left, right, chain):
    return tuple(joint(f, h) for f, h in zip(
        (left,)+tuple(flank(tile, False) for tile in chain),
        tuple(flank(tile, True) for tile in chain)+(right,)))


@lru_cache(None)
def possible(size, left, right, depth):
    if size == 0:
        return True
    if size < 0 or not compositions(size):
        return False
    if depth == 0:
        return True
    for chain in chains(size):
        # Keep every family with a straight sector as potentially viable.
        if chain is None or all(possible(a, l, r, depth-1)
                                for a, l, r, _ in children(left, right, chain)):
            return True
    return False


def main():
    assert compositions(11) == ((5, 6), (6, 5))
    assert not any(6*m+10*n == 20 for m in range(1, 4) for n in range(3))
    outcomes = Counter()
    survivor = []
    for order, corner, reflected in product((False, True), native[6], (False, True)):
        host, q0 = ("Q", 2, False), ("Q", 0, reflected)
        tiles = (host, corner, q0) if order else (host, q0, corner)
        root = tuple(joint(flank(tiles[i], False), flank(tiles[(i+1) % 3], True))
                     for i in range(3))
        earliest = next((depth for depth in range(3)
                         if any(not possible(a, l, r, depth) for a, l, r, _ in root)), None)
        outcomes[earliest] += 1
        print(*(name(tile) for tile in tiles[1:]), [r[0] for r in root],
              [r[3] for r in root], earliest)
        if earliest is None:
            survivor.append((tiles, root))
    print("SageMath", version, "obstruction depth", dict(outcomes))
    assert outcomes == {0: 16, 1: 28, 2: 4}
    lo, hi = comparison_interval()
    assert len(inequalities) == 26 and lo == 0 and hi == z**3-z**7-1
    print("comparison interval", len(inequalities), lo, hi, AA(lo), AA(hi))
    return survivor


if __name__ == "__main__":
    main()
