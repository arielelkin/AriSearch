"""Conservative flank proof at the reversed metric, independent of coordinates."""

from collections import Counter
from functools import cache
from itertools import product

from sage.all import AA, QQ, CyclotomicField, PolynomialRing

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**(-2)
R = PolynomialRing(K, "delta")
delta = R.gen()
sample = -QQ(1)/1000
g = 1+phi*delta
a, u, v = 1+g*z**5+z**7, z**4+z**15, z**13
abar = R([coefficient.conjugate() for coefficient in a.list()])
den = u*v.conjugate() - u.conjugate()*v
b = (abar*v - a*v.conjugate())/den
c = (a*u.conjugate() - abar*u)/den
angles = {"P": (6,)*5, "Q": (5, 6, 9, 8, 4, 8)}
lengths = {"P": (R(1), R(1), g, 1-delta, g),
           "Q": (R(1), b, g, R(1), c, b)}
native = {size: tuple((kind, i, step)
                      for kind, word in angles.items()
                      for i, angle in enumerate(word) if size == angle
                      for step in (1, -1))
          for size in (4, 5, 6, 8, 9)}


def label(corner):
    kind, vertex, step = corner
    return f"{kind}{vertex}{'D' if step == 1 else 'R'}"


@cache
def fans(size):
    if size == 0:
        return ((),)
    return tuple((head,)+tail for head in (*native, 10) if head <= size
                 for tail in fans(size-head))


def directed(kind, vertex, step):
    end = (vertex+step) % len(angles[kind])
    edge = vertex if step == 1 else end
    return lengths[kind][edge], kind, end, step


def trailing(corner):
    kind, vertex, step = corner
    return directed(kind, vertex, -step)


def main():
    assert fans(11) == ((5, 6), (6, 5))
    assert not any(6*m+10*n == 20 for m in range(1, 4) for n in range(3))
    assert b*u+c*v == -a
    inequalities = set()

    @cache
    def compare(expr):
        assert expr.degree() <= 1
        sign = AA(expr(sample)).sign()
        if sign == 0:
            assert expr == 0
        else:
            inequalities.add(sign*expr)
        return sign

    @cache
    def joint(left, right):
        L, lk, li, ld = left
        S, rk, ri, rd = right
        relation = compare(S-L)
        if relation > 0:
            return 10-angles[lk][li], directed(lk, li, ld), (S-L, rk, ri, rd)
        if relation < 0:
            return 10-angles[rk][ri], (L-S, lk, li, ld), directed(rk, ri, rd)
        return 20-angles[lk][li]-angles[rk][ri], directed(lk, li, ld), directed(rk, ri, rd)

    def continues(left, right, word, depth):
        if 10 in word:
            # Give the branch every possible position of a straight sector.
            return True
        for corners in product(*(native[size] for size in word)):
            left_flanks = (left, *map(trailing, corners))
            right_flanks = (*(directed(*corner) for corner in corners), right)
            pairs = zip(left_flanks, right_flanks)
            if all(possible(joint(l, r), depth) for l, r in pairs):
                return True
        return False

    @cache
    def possible(state, depth):
        size, left, right = state
        if size == 0:
            return True
        if depth == 0:
            return bool(fans(size))
        return any(continues(left, right, word, depth-1) for word in fans(size))

    host = ("Q", 2, 1)
    counts, late = Counter(), []
    for order, corner, hand in product((False, True), native[6], (1, -1)):
        q0 = ("Q", 0, hand)
        star = (host, corner, q0) if order else (host, q0, corner)
        flanks = tuple(joint(trailing(left), directed(*right))
                       for left, right in zip(star, star[1:]+star[:1]))
        depth = next((d for d in range(4) if not all(possible(state, d) for state in flanks)), None)
        counts[depth] += 1
        if depth == 3:
            late.append(tuple(map(label, star)))
        print(" ".join(map(label, star)), tuple(state[0] for state in flanks), depth)
    assert counts == {0: 40, 1: 6, 3: 2}
    assert late == [("Q2D", "Q0R", "P0D"), ("Q2D", "Q0R", "P2R")]

    # The proof tree is invariant while its queried affine signs stay strict.
    lo, hi = -1/phi, K(1)
    for expr in inequalities:
        if expr.degree() == 0:
            assert AA(expr[0]) > 0
        else:
            root = -expr[0]/expr[1]
            if AA(expr[1]) > 0 and AA(root-lo) > 0:
                lo = root
            if AA(expr[1]) < 0 and AA(root-hi) < 0:
                hi = root
    expected = -4*z**7+4*z**6+z**5-4*z**4+2*z**3+2*z-3
    assert (lo, hi) == (expected, 0), (lo, hi)
    assert AA(lo) < sample < AA(hi)
    # Affine side lengths are positive even on the closed interval tested.
    for word in lengths.values():
        for length in word:
            for endpoint in (lo, hi):
                val = length(endpoint)
                assert val == val.conjugate() and AA(val) > 0
    print("depth counts", dict(counts), "late", late)
    print("signed comparisons", len(inequalities), "interval", lo, hi, AA(lo))


if __name__ == "__main__":
    main()
