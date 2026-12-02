"""Case-0 native Q3 stars and compulsory extensions over Q(zeta20)."""

import argparse
import json
from functools import cache
from itertools import combinations
from pathlib import Path

from sage.all import AA, CyclotomicField

K = CyclotomicField(20)
Z = K.gen()
R = tuple(Z**i for i in range(20))
WORDS = ((6,)*5, (5, 9, 4, 8, 9, 5))
NATIVE_HEADINGS = ((0, 4, 8, 12, 16), (0, 1, 7, 9, 10, 15))
L = 1 + Z**4 - Z**6
FULL = (1 << 20) - 1
HALF = tuple(sum(1 << ((h+j) % 20) for j in range(10)) for h in range(20))
ANG = (4, 5, 6, 8, 9)


def polygon(headings, lengths):
    vertices = [K(0)]
    for h, length in zip(headings, lengths):
        vertices.append(vertices[-1] + R[h]*length)
    assert vertices.pop() == 0
    return tuple(vertices)


assert AA(L) > 1
NATIVE = (polygon(NATIVE_HEADINGS[0], (1,)*5),
          polygon(NATIVE_HEADINGS[1], (1, L, 1, 1, 1, L)))
ROOT = (1, 1, 0, K(0))
CENTER = NATIVE[1][3]


@cache
def sign_real(value):
    return int(AA(value).sign())


@cache
def cross(a, b):
    value = a.conjugate()*b
    return (value - value.conjugate())/(2*R[5])


@cache
def sign_side(h, delta):
    return sign_real(cross(R[h], delta))


@cache
def shape(pose):
    tile, hand, rotation, shift = pose
    vertices = NATIVE[tile]
    hs = NATIVE_HEADINGS[tile]
    if hand == -1:
        vertices = tuple(v.conjugate() for v in vertices)
        hs = tuple((10-h) % 20 for h in hs)
    return (tuple(shift + R[rotation]*v for v in vertices),
            tuple((rotation+h) % 20 for h in hs))


@cache
def identity(pose):
    return frozenset(shape(pose)[0])


@cache
def sector(pose, point):
    vertices, hs = shape(pose)
    mask = FULL
    for v, h in zip(vertices, hs):
        side = sign_side(h, point-v)
        if side < 0:
            return 0
        if side == 0:
            mask &= HALF[h]
    return mask


def at_site(patch, point):
    taken = 0
    for pose in patch:
        part = sector(pose, point)
        assert not taken & part
        taken |= part
    return taken


def gaps(patch):
    sites = dict.fromkeys(v for p in patch for v in shape(p)[0])
    for v in sites:
        taken = at_site(patch, v)
        for h in range(20):
            if (taken >> ((h-1) % 20)) & 1 and not (taken >> h) & 1:
                size = next(i for i in range(1, 20) if taken >> ((h+i) % 20) & 1)
                yield (v, h, size)


@cache
def support_disjoint(p, q):
    for first, second in ((p, q), (q, p)):
        vertices, hs = shape(first)
        other = shape(second)[0]
        if any(all(sign_side(h, w-v) <= 0 for w in other)
               for v, h in zip(vertices, hs)):
            return True
    return False


@cache
def clipping_disjoint(p, q):
    """Clip the exact closed intersection and test whether it has area."""
    region = list(shape(p)[0])
    vertices, hs = shape(q)
    for v, h in zip(vertices, hs):
        if not region:
            return True
        values = [cross(R[h], w-v) for w in region]
        clipped = []
        for i, b in enumerate(region):
            a, fa, fb = region[i-1], values[i-1], values[i]
            sa, sb = sign_real(fa), sign_real(fb)
            if sa*sb < 0:
                clipped.append(a + (b-a)*fa/(fa-fb))
            if sb >= 0:
                clipped.append(b)
        region = clipped
    points = list(dict.fromkeys(region))
    return len(points) < 3 or all(cross(points[1]-points[0], w-points[0]) == 0
                                 for w in points[2:])


def heading(vector):
    return next(h for h in range(20)
                if cross(R[h], vector) == 0 and sign_real(vector/R[h]) > 0)


def catalogue():
    corners = {a: [] for a in ANG}
    for t, vertices in enumerate(NATIVE):
        for i, v in enumerate(vertices):
            for hand in (1, -1):
                prev = vertices[i-1]-v
                succ = vertices[(i+1) % len(vertices)]-v
                low, high = (succ, prev) if hand == 1 else (prev.conjugate(), succ.conjugate())
                first, last = heading(low), heading(high)
                size = (last-first) % 20
                pose = (t, hand, (-first) % 20, -R[-first]*(v if hand == 1 else v.conjugate()))
                assert sector(pose, K(0)) == (1 << size)-1
                if all(identity(pose) != identity(other) for _, other in corners[size]):
                    corners[size].append((i, pose))
    return corners


CAT = catalogue()


@cache
def orders(size):
    if size == 0:
        return ((),)
    return tuple((a,)+rest for a in ANG if a <= size for rest in orders(size-a))


def fans(patch, point, heading, order, disjoint):
    if not order:
        yield ()
        return
    size, *tail = order
    for _, (t, hand, r, b) in CAT[size]:
        pose = (t, hand, (r+heading) % 20, point+R[heading % 20]*b)
        if all(disjoint(pose, other) for other in patch):
            for rest in fans(patch+(pose,), point, heading+size, tail, disjoint):
                yield (pose,)+rest


def reverse_fans(patch, point, end_heading, order):
    """Independently attach from the high ray, using native edge indices."""
    if not order:
        yield ()
        return
    size = order[-1]
    seen = set()
    for t, word in enumerate(WORDS):
        hs = NATIVE_HEADINGS[t]
        for i, angle in enumerate(word):
            if angle != size:
                continue
            for hand in (1, -1):
                high = hs[i-1]+10 if hand == 1 else -hs[i]
                low = hs[i] if hand == 1 else 10-hs[i-1]
                assert (high-low) % 20 == size
                r = (end_heading-high) % 20
                v = NATIVE[t][i] if hand == 1 else NATIVE[t][i].conjugate()
                pose = (t, hand, r, point-R[r]*v)
                mask = sum(1 << ((end_heading-j-1) % 20) for j in range(size))
                assert sector(pose, point) == mask
                key = identity(pose)
                if key in seen:
                    continue
                seen.add(key)
                if all(clipping_disjoint(pose, other) for other in patch):
                    for rest in reverse_fans(patch+(pose,), point, end_heading-size, order[:-1]):
                        yield rest+(pose,)


def encode(pose):
    t, hand, r, b = pose
    return [t, hand, r, str(b)]


def run():
    root_heading, = (h for v, h, n in gaps((ROOT,)) if v == CENTER and n == 12)
    assert root_heading == 17
    assert set(orders(12)) == {(4, 4, 4), (4, 8), (6, 6), (8, 4)}
    assert not orders(12-10)
    records = []

    for order in orders(12):
        stars = tuple(fans((ROOT,), CENTER, root_heading, order, support_disjoint))
        reversed_stars = tuple(reverse_fans((ROOT,), CENTER, 9, order))
        keys = {tuple(map(identity, star)) for star in stars}
        assert keys == {tuple(map(identity, star)) for star in reversed_stars}
        if order == (6, 6):
            assert len(stars) == len(reversed_stars) == 1
            near_p, far_p = stars[0]
            assert near_p == (0, 1, 17, CENTER)
            assert identity(far_p) == identity((0, 1, 19, NATIVE[1][4]))
            assert at_site((ROOT,)+stars[0], CENTER) == FULL
            print(order, "one star, exact predecessor seed", flush=True)
            continue
        expected = 8 if order == (4, 4, 4) else 4
        assert len(stars) == len(reversed_stars) == len(keys) == expected
        for index, star in enumerate(stars, 1):
            seed = (ROOT,)+star
            assert at_site(seed, CENTER) == FULL
            assert all(clipping_disjoint(a, b) for a, b in combinations(seed, 2))
            seam_gaps = [(i, h, n) for i in (2, 4) for v, h, n in gaps(seed)
                         if v == NATIVE[1][i]]
            point = NATIVE[1][4]
            assert all(sector(pose, point) == 0 for pose in star[:-1])
            assert sector(ROOT, point).bit_count() == 9
            assert sector(star[-1], point).bit_count() in ({8, 10} if order[-1] == 4 else {4, 9})
            (_, _, size), = [gap for gap in seam_gaps if gap[0] == 4]
            assert size in ({1, 3} if order[-1] == 4 else {2, 7})
            assert not orders(size) and not orders(size-10)
            print(order, index, "seams", seam_gaps, "dead at Q4", flush=True)
            records.append(dict(order=list(order), star=index, seed=list(map(encode, seed)),
                                endpoint_gaps=[list(gap) for gap in seam_gaps],
                                status="dead", nodes=1, depth=0, leaves={"angle": 1}))
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    data = run()
    if args.certificate:
        assert data == json.loads(args.certificate.read_text())
