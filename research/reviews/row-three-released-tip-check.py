"""Reconstruct the released row-3 contact from native endpoints over Q(zeta20)."""

from itertools import combinations

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**h for h in range(20))
phi = z**2 + z**(-2)
alpha = (phi - 1) / phi
assert phi**2 == phi + 1 and AA(phi) > 1

P_HEADS = (0, 4, 8, 12, 16)
Q_HEADS = (0, 1, 2, 4, 10, 15)
FULL = (1 << 20) - 1


def cross(a, b):
    v = a.conjugate() * b
    return (v - v.conjugate()) / (2 * z**5)


def sides(face):
    return tuple(zip(face, face[1:] + face[:1]))


def native(lengths, headings):
    vertices = [K(0)]
    for length, h in zip(lengths, headings):
        vertices.append(vertices[-1] + length * rays[h])
    assert vertices.pop() == 0
    return tuple(vertices)


def anchored(face, index, at, heading):
    return tuple(at + rays[heading] * (w - face[index]) for w in face)


def metric(t, delta):
    g = t + phi * delta
    d = phi * (t + delta) + 1 - phi
    c = phi**2 + phi * g
    a = 1 + g * z**2 + z**4
    b = -cross(a, z**10) / cross(z + z**15, z**10)
    return (1, t, g, 1 - delta, d), (1, b, g, 1, c, b)


def patch(t, delta):
    p, q = metric(t, delta)
    P = native(p, P_HEADS)
    Q = native(q, Q_HEADS)
    R = tuple(w.conjugate() for w in reversed(Q))
    f1 = anchored(Q, 3, P[1], 6)
    f2 = anchored(P, 2, P[1], 10)
    f3 = anchored(R, 5, f1[2], 2)
    f4 = anchored(P, 0, f1[1], 16)
    tip = f2[4]
    direct = anchored(Q, 4, tip, 12)
    reflected = anchored(R, 1, tip, 16)
    return P, f1, f2, f3, f4, direct, reflected


def ray(v):
    h, = (h for h, u in enumerate(rays) if not cross(u, v) and AA(v / u) > 0)
    return h


def sector(heading, width):
    return sum(1 << ((heading + i) % 20) for i in range(width))


def corner(face, k):
    here = face[k]
    outgoing = ray(face[(k + 1) % len(face)] - here)
    previous = ray(face[k - 1] - here)
    return outgoing, (previous - outgoing) % 20


def occupied(face, point):
    active = []
    for a, b in sides(face):
        side = AA(cross(b - a, point - a))
        if side < 0:
            return 0
        if side == 0:
            active.append(ray(b - a))
    result = FULL
    for heading in active:
        result &= sector(heading, 10)
    return result


def gaps(faces, point):
    mask = 0
    for f in faces:
        s = occupied(f, point)
        assert not mask & s
        mask |= s
    return tuple((h, next(k for k in range(1, 20) if mask & sector(h + k, 1)))
                 for h in range(20) if mask & sector(h - 1, 1)
                 and not mask & sector(h, 1))


# Each entry lists two faces and a CCW support edge on one of them.
SUPPORTS = (
    (0, 1, 0, 0), (0, 2, 0, 1), (0, 3, 0, 1), (0, 4, 0, 0),
    (1, 2, 1, 2), (1, 3, 1, 1), (1, 4, 1, 0), (2, 3, 2, 3),
    (2, 4, 2, 3), (3, 4, 3, 0),
    (0, 5, 0, 1), (1, 5, 1, 1), (2, 5, 2, 4), (3, 5, 3, 4), (4, 5, 4, 4),
    (0, 6, 6, 0), (1, 6, 1, 1), (2, 6, 2, 4), (3, 6, 3, 4), (4, 6, 4, 4),
)


def verify_supports(sample):
    assert {(i, j) for i, j, _, _ in SUPPORTS} == set(combinations(range(7), 2)) - {(5, 6)}
    vertices = (patch(0, alpha), patch(alpha, 0), patch(0, 1))
    start, end = patch(0, 0), patch(1, 0)
    for i, j, host, k in SUPPORTS:
        other = i + j - host
        a, b = sides(sample[host])[k]
        u = rays[ray(b - a)]

        def signed_distances(geometry):
            return tuple(cross(u, w - geometry[host][k]) for w in geometry[other])

        for geometry in vertices:
            assert all(AA(w) <= 0 for w in signed_distances(geometry))
        assert all(AA(b - a) <= 0 for a, b in zip(signed_distances(start),
                                                 signed_distances(end)))


def verify_disk(faces, point, radius):
    mask = 0
    for face in faces:
        tangent = occupied(face, point)
        if not tangent:
            continue
        assert not (mask & tangent)
        mask |= tangent
        for a, b in sides(face):
            d = b - a
            height = cross(d, point - a)
            if not height:
                continue
            assert AA(height) > 0
            assert AA(height**2 - radius**2 * d * d.conjugate()) > 0
    assert mask == FULL


def verify_contact_vectors(t, delta):
    """These identities are affine, so the three basis evaluations suffice."""
    p, q = metric(t, delta)
    faces = patch(t, delta)
    for i, k, j, ell in ((0, 0, 1, 3), (0, 1, 2, 1), (1, 0, 4, 0),
                        (1, 1, 3, 5), (1, 2, 2, 2)):
        assert sides(faces[i])[k] == sides(faces[j])[ell][::-1]
    _, f1, f2, f3, f4, direct, reflected = faces
    assert f4[0] == f3[0] and f4[4] == f3[0] + p[4] * rays[2]
    assert f3[1] == f3[0] + q[4] * rays[2]
    assert f2[3] == f3[5] == f1[2]
    tip = f2[4]
    assert tip - f2[3] == (1 - delta) * rays[2]
    assert f3[4] == f3[5] + rays[2] == tip + delta * rays[2]
    assert direct[5] == tip + q[4] * rays[2]
    assert reflected[2] == tip + rays[2]
    assert direct[3] == tip + rays[6]
    assert reflected[0] == tip + q[4] * rays[6]


def verify():
    t, delta = QQ(1), QQ(1) / 1000
    p, q = metric(t, delta)
    assert all(AA(w) > 0 for w in p + q)
    assert q[4] - p[4] == 2 * phi + delta
    faces = patch(t, delta)
    for face in faces:
        assert all(AA(cross(b - a, w - a)) > 0
                   for a, b in sides(face) for w in face if w not in (a, b))
    verify_supports(faces)
    for s, residual in ((0, 0), (1, 0), (0, 1)):
        verify_contact_vectors(s, residual)
    _, f1, f2, f3, _, direct, reflected = faces
    short_tip, host_tip = f2[4], f3[4]
    assert corner(f2, 4) == (6, 6) and corner(f3, 4) == (12, 9)
    assert gaps(faces[:5], short_tip) == ((2, 4),)
    for site in f1[1:3]:
        verify_disk(faces[:5], site, QQ(1) / 10)

    assert corner(direct, 4) == corner(reflected, 1) == (2, 4)
    assert corner(direct, 5) == (7, 5)
    assert corner(reflected, 2) == (4, 8)
    # Formal equality and longer-residual cases, outside the strict cone.
    assert FULL ^ (sector(12, 9) | sector(*corner(direct, 5))) == sector(1, 6)
    assert FULL ^ (sector(12, 9) | sector(*corner(reflected, 2))) == sector(1, 3)
    assert FULL ^ (sector(12, 10) | sector(*corner(direct, 5))) == sector(2, 5)
    assert FULL ^ (sector(12, 10) | sector(*corner(reflected, 2))) == sector(2, 2)
    assert 0 < AA(delta) < 1 < AA(q[4])
    for hand, k, ell, flank_gaps in (
        (direct, 3, 5, (((4, 2),), ((12, 15),), ((16, 14),))),
        (reflected, 0, 2, (((1, 15),), ((12, 12),), ((6, 4),))),
    ):
        grown = faces[:5] + (hand,)
        verify_disk(grown, short_tip, delta / 4)
        assert occupied(f3, host_tip) == sector(12, 9)
        assert occupied(hand, host_tip) == sector(2, 10)
        assert gaps(grown, host_tip) == ((1, 1),)
        assert tuple(gaps(grown, w) for w in (hand[k], hand[ell], f2[0])) == flank_gaps
        poses = []
        for face in grown:
            center = sum(face) / len(face)
            poses.append(frozenset(w - center for w in face))
        assert len(set(poses)) == 6

    assert tuple((10 - (b - a) % 20) for a, b in zip(P_HEADS[-1:] + P_HEADS, P_HEADS)) == (6,) * 5
    assert tuple((10 - (b - a) % 20) for a, b in zip(Q_HEADS[-1:] + Q_HEADS, Q_HEADS)) == (5, 9, 9, 8, 4, 5)
    print("20 uniform supporting lines; five full seams and retained overhang")
    print("both initial fan disks: 1/10; both new tip disks: 1/4000")
    print("both hands: same fatal 18-degree gap; zero observed equal-pose differences")


if __name__ == "__main__":
    verify()
