"""Exact parameter y=112: positive atoms and an exhaustive cap-angle obstruction."""

from itertools import product

from sage.all import CyclotomicField, QQbar


field = CyclotomicField(360)
z = field.gen()
imaginary_unit = z**90
evaluate = field.hom([QQbar.zeta(360)], QQbar)


def real(v):
    return (v+v.conjugate())/2


def imag(v):
    return (v-v.conjugate())/(2*imaginary_unit)


def cross(x, y):
    return imag(x.conjugate()*y)


def positive(x):
    return x != 0 and evaluate(x).real() > 0


middle = sum(z**k for k in (78, 146, 214))
a, b = -real(middle), imag(middle)
residual = 2*a - sum(z**k for k in (45, 105, 146, 214))
u, v = z**(-15), z**255
denominator = cross(u, v)
s, t = cross(residual, v)/denominator, cross(u, residual)/denominator
assert all(positive(d) for d in (t, b-t, 1-b, a-1, s-2*a))


def convex(headings, lengths):
    edge = [z**exponent * value for exponent, value in zip(headings, lengths)]
    assert sum(edge) == 0
    vertices = [field(0)]
    for direction in edge[:-1]:
        vertices.append(vertices[-1]+direction)
    for i, direction in enumerate(edge):
        for j, point in enumerate(vertices):
            if j not in (i, (i+1) % len(vertices)):
                assert positive(cross(direction, point-vertices[i]))


p_angles = (90, 102, 112, 112, 124)
q_angles = (90, 120, 120, 139, 146, 146, 139)
convex((0, 78, 146, 214, 270), (a, 1, 1, 1, b))
convex((-15, 45, 105, 146, 180, 214, 255), (s, 1, 1, 1, 2*a, 1, t))
assert 360-q_angles[4]-p_angles[1] == 112
assert 360-2*p_angles[4] == 112

caps = tuple(product((2, 3), (-1, 1)))
assert len(caps)**3 == 64
remaining = {360-q_angles[3]-p_angles[vertex+step] for vertex, step in caps}
assert remaining == {97, 109, 119}
assert max(remaining) < 180
assert remaining.isdisjoint(p_angles+q_angles)
print("y=112: exact positive convex atoms and all 64 nominal cap states excluded.")
