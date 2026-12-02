"""Native replay of the changed-angle two-fan patch, including finite period tests."""

from functools import lru_cache
from itertools import combinations, product

from sage.all import AA, QQ, ZZ, CyclotomicField
from sage.version import version

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**h for h in range(20))
all_sectors = frozenset(range(20))
phi = z**2 + z**(-2)
P_HEADS = (0, 4, 8, 12, 16)
Q_HEADS = (0, 4, 5, 7, 13, 15)


def det(u, v):
    w = K(u).conjugate() * v
    return (w - w.conjugate()) / (2 * z**5)


@lru_cache(maxsize=32768)
def sign(x):
    return AA(x).sign()


def solve(base, u, v):
    den = det(u, v)
    assert den
    return -det(base, v) / den, -det(u, base) / den


def sides(face):
    return tuple(zip(face, face[1:] + face[:1]))


def native(lengths, headings):
    walk = [K(0)]
    for length, h in zip(lengths, headings):
        assert sign(length) > 0
        walk.append(walk[-1] + length * rays[h])
    assert walk.pop() == 0
    assert all(sign(det(b - a, w - a)) > 0
               for a, b in sides(walk) for w in walk if w not in (a, b))
    return tuple(walk)


def anchor(face, at, k, h):
    return tuple(at + rays[h % 20] * (w - face[k]) for w in face)


def reflect(face):
    return tuple(w.conjugate() for w in reversed(face))


def separate(face, other):
    for p, q in ((face, other), (other, face)):
        for a, b in sides(p):
            if all(sign(det(b - a, w - a)) <= 0 for w in q):
                return True
    return False


def tangent(face, at):
    active = []
    for a, b in sides(face):
        side = sign(det(b - a, at - a))
        if side < 0:
            return frozenset()
        if side == 0:
            active.append(b - a)
    return frozenset(j for j in all_sectors
                     if all(sign(det(u, rays[j] + rays[(j + 1) % 20])) > 0
                            for u in active))


def wedge(h, n):
    return frozenset((h + j) % 20 for j in range(n))


def missing(faces, at):
    parts = [tangent(f, at) for f in faces]
    coverage = frozenset().union(*parts)
    assert len(coverage) == sum(map(len, parts))
    return all_sectors - coverage


def disk(faces, point, radius):
    assert not missing(faces, point)
    for f in faces:
        if tangent(f, point):
            for a, b in sides(f):
                u = b - a
                height = det(u, point - a)
                if height:
                    assert sign(height) > 0
                    assert sign(height**2 - radius**2 * u * u.conjugate()) > 0


def fits(faces):
    assert all(separate(f, g) for f, g in combinations(faces, 2))


def only_fillers(Q, at, h):
    # The gap is 72 degrees. The only possible native corner is Q4.
    options = []
    for face, k in ((Q, 4), (reflect(Q), 1)):
        accepted = [(j, f) for j in range(20)
                    if tangent(f := anchor(face, at, k, j), at) == wedge(h, 4)]
        (j, f), = accepted
        options.append((j, f))
    return tuple(options)


def q_coefficients():
    u, v = z**4 + z**15, z**13
    b0, c0 = solve(1 + z**7, u, v)
    b1, c1 = solve(z**5, u, v)
    assert sign(c0) > 0 and sign(c1 - 1) > 0 and sign(phi - 1) > 0
    return b0, b1, c0, c1


def sample():
    assert 1 + z**12 + (1 - phi) * z**16 == 0
    assert z**4 + z**8 + phi * z**16 == 0
    assert -z**12 + phi * z**8 + phi * z**16 == 0
    t, delta = QQ(1), QQ(1) / 1000
    g, d = solve(1 + t * z**4 + (1 - delta) * z**12, z**8, z**16)
    assert g == t + phi * delta and d == phi * (t + delta) + 1 - phi
    b, c = solve(1 + g * z**5 + z**7, z**4 + z**15, z**13)
    b0, b1, c0, c1 = q_coefficients()
    assert b == b0 + b1 * g and c == c0 + c1 * g
    assert 0 < AA(delta) < 1 < AA(d) < AA(c) < AA(b)
    P = native((1, t, g, 1 - delta, d), P_HEADS)
    Q = native((1, b, g, 1, c, b), Q_HEADS)
    assert [len(tangent(P, w)) for w in P] == [6] * 5
    assert [len(tangent(Q, w)) for w in Q] == [5, 6, 9, 8, 4, 8]

    f1 = anchor(Q, P[1], 3, 3)
    f2 = anchor(P, P[1], 2, 10)
    f3 = anchor(reflect(Q), f1[2], 5, 2)
    f4 = anchor(P, f1[1], 0, 13)
    base = (P, f1, f2, f3, f4)
    for i, k, j, l in ((0, 0, 1, 3), (0, 1, 2, 1), (1, 0, 4, 0),
                       (1, 1, 3, 5), (1, 2, 2, 2)):
        assert sides(base[i])[k] == sides(base[j])[l][::-1]
    assert f4[0] == f3[0] and f4[4] == f3[0] + d * z**19
    assert f3[1] == f3[0] + c * z**19
    assert f2[3] == f3[5] == f1[2]
    S, H = f2[4], f3[4]
    assert S == f1[2] + (1 - delta) * z**2 and H == S + delta * z**2
    assert f3[3] == H + b * z**18
    assert tangent(f3, H) == wedge(12, 6)
    assert tangent(f3, f3[3]) == wedge(8, 9)
    fits(base)
    for site in f1[1:3]:
        disk(base, site, QQ(1) / 10)
    assert missing(base, S) == wedge(2, 4)
    grown = []
    for hand, (rot, first) in enumerate(only_fillers(Q, S, 2)):
        assert rot == (9, 19)[hand]
        patch = base + (first,)
        fits(patch)
        disk(patch, S, delta / 4)
        assert tangent(first, H) == wedge(2, 10)
        assert missing(patch, H) == wedge(18, 4)
        for hand2, (rot2, second) in enumerate(only_fillers(Q, H, 18)):
            assert rot2 == (5, 15)[hand2]
            faces = patch + (second,)
            fits(faces)
            disk(faces, S, delta / 4)
            disk(faces, H, delta / 4)
            # On the shared outward ray of host and second filler, host overruns.
            tip = second[(5, 2)[hand2]]
            assert tip == H + (c, K(1))[hand2] * z**18
            host_side = tangent(f3, (H + f3[3]) / 2)
            host_corner = tangent(f3, f3[3])
            filler_side = tangent(second, (H + tip) / 2)
            filler_corner = tangent(second, tip)
            for a, b, expected in (
                (host_side, filler_corner, wedge(18, 2)),
                (host_corner, filler_corner, wedge(17, 3)),
                (host_corner, filler_side, wedge(17, 1)),
            ):
                assert not a & b and all_sectors - (a | b) == expected
            assert missing(faces, tip) == wedge(18, 2)
            # Other ray of the second filler: compare its endpoint to first filler's.
            first_tip = first[(5, 2)[hand]]
            second_tip = second[(3, 0)[hand2]]
            assert first_tip == S + (c, K(1))[hand] * z**2
            assert second_tip == H + (K(1), c)[hand2] * z**2
            earlier, later = sorted((first_tip, second_tip), key=lambda w: AA((w - S) / z**2))
            assert earlier != later and len(missing(faces, earlier)) == 2
            print("hands", hand, hand2, "both tip disks 1/4000",
                  "far gaps", sorted(missing(faces, earlier)), sorted(missing(faces, tip)))
            grown.append(faces)
    return grown


def area(face):
    return sum(det(a, b) for a, b in sides(face)) / 2


def axis_box(face, u, v):
    den = det(u, v)
    xs = [AA(det(w, v) / den) for w in face]
    ys = [AA(det(u, w) / den) for w in face]
    return min(xs), max(xs), min(ys), max(ys)


def meeting_translates(faces, u, v):
    """Exhaust closed-box meetings in period coordinates."""
    boxes = [axis_box(f, u, v) for f in faces]
    for i, j in product(range(len(faces)), repeat=2):
        a, b, c, d = boxes[i]
        e, f, g, h = boxes[j]
        for m in range(ZZ((a - f).ceil()), ZZ((b - e).floor()) + 1):
            for n in range(ZZ((c - h).ceil()), ZZ((d - g).floor()) + 1):
                if i != j or m or n:
                    yield i, j, m * u + n * v


def period_test(faces):
    # Candidate vectors align endpoints of oppositely directed,
    # parallel native sides. Either matched pair may use the same face orbit.
    edges = [(b - a, a, b) for face in faces for a, b in sides(face)]
    shifts = set()
    for (u, a, b), (v, c, d) in combinations(edges, 2):
        if det(u, v) or sign(u / v) >= 0:
            continue
        for w in (a - c, a - d, b - c, b - d):
            if w and -w not in shifts:
                shifts.add(w)
    inventory = sum(map(area, faces))
    matches = overlaps = cover = 0
    for u, v in combinations(shifts, 2):
        covolume = det(u, v)
        if covolume != inventory and covolume != -inventory:
            continue
        matches += 1
        for i, j, shift in meeting_translates(faces, u, v):
            if not separate(faces[i], tuple(w + shift for w in faces[j])):
                overlaps += 1
                break
        else:
            cover += 1
    assert matches == overlaps and cover == 0
    return len(shifts), len(shifts) * (len(shifts) - 1) // 2, matches, overlaps


if __name__ == "__main__":
    print("SageMath", version)
    for i, f in enumerate(sample()):
        print("cell", divmod(i, 2), "shifts, pairs, area matches, overlaps", period_test(f))
