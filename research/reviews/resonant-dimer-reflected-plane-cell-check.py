"""Standalone exact check of the four-dimer square-hole periodic cell."""
from itertools import product

from sage.all import AA, QQ, QuadraticField

K = QuadraticField(3, "r")
r = K.gen()
a = (15 - 5 * r) / 2
b, c = a / r, 15 * r / 2
z = (K(0), K(0))
U, V = (c - QQ(15) / 2, -c - QQ(15) / 2), (2 * c + 15, 2 * c - 15)


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def minus(p, q):
    return p[0] - q[0], p[1] - q[1]


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def scale(p, n):
    return p[0] * n, p[1] * n


def edges(p):
    return zip(p, p[1:] + p[:1])


def walk(vecs):
    points = [z]
    for v in vecs:
        points.append(plus(points[-1], v))
    assert points.pop() == z
    return tuple(points)


def orient(p, k, f):
    unit = {0: (1, 0), 1: (r / 2, QQ(1) / 2), 4: (-QQ(1) / 2, r / 2),
            6: (-1, 0), 7: (-r / 2, -QQ(1) / 2)}[k]
    co, si = unit
    x, y = p
    if f:
        y = -y
    return co * x - si * y, si * x + co * y


def place(poly, k, f, t):
    return tuple(plus(t, orient(p, k, f)) for p in (poly[::-1] if f else poly))


def sign(x):
    return AA(x).sign()


def separates(p, q):
    return any(all(sign(det(minus(y, x), minus(v, x))) <= 0 for v in q)
               for x, y in edges(p))


P = walk(((-3 - 6 * b, 0), (3, -5 * r), (3 * b, -a), (3 * b, a), (0, 5 * r)))
Q0 = walk(((-a, a * r), (-15 + 2 * a, 0), (0, -5 * r), (9, -r), (6 - a, (6 - a) * r)))
Q = place(Q0, 4, 0, minus(P[2], orient(Q0[3], 4, 0)))
assert (Q[3], Q[4]) == (P[2], P[1])
for poly in (P, Q):
    assert all(sign(det(minus(y, x), minus(v, x))) > 0
               for x, y in edges(poly) for v in poly if v not in (x, y))
assert separates(P, Q)

D = (P[0], Q[0], Q[1], Q[2], P[2], P[3], P[4])
tB = (-c - 15, -2 * c + QQ(15) / 2)
assert plus(tB, orient(D[1], 7, 1)) == D[4]
assert plus(tB, orient(tB, 7, 1)) == U
spec = ((0, 0, z), (7, 1, (c, -QQ(15) / 2)),
        (6, 0, (c + QQ(45) / 2, c - QQ(45) / 2)), (1, 1, (QQ(45) / 2, c - 15)))
assert minus(spec[1][2], V) == tB
faces = tuple(place(poly, *pose) for pose in spec for poly in (P, Q))
area = sum(det(x, y) for poly in faces for x, y in edges(poly)) / 2
assert det(U, V) == area == 900

def bounds(poly, form):
    values = tuple(form(p) for p in poly)
    return min(values, key=AA), max(values, key=AA)


boxes = tuple((bounds(p, lambda v: det(v, V) / 900),
               bounds(p, lambda v: det(U, v) / 900)) for p in faces)
assert all(sign(lo + 1) >= 0 and sign(2 - hi) >= 0 for box in boxes for lo, hi in box)
tested = 0
for i, j, m, n in product(range(8), range(8), range(-3, 4), range(-3, 4)):
    if i == j and m == n == 0:
        continue
    if any(sign(hi - left - shift) <= 0 or sign(right + shift - lo) <= 0
           for (lo, hi), (left, right), shift in zip(boxes[i], boxes[j], (m, n))):
        continue
    moved = tuple(plus(p, plus(scale(U, m), scale(V, n))) for p in faces[j])
    assert separates(faces[i], moved) or separates(moved, faces[i]), (i, j, m, n)
    tested += 1
print("Four P and four Q; area and covolume 900; native polygon translate tests:", tested)
