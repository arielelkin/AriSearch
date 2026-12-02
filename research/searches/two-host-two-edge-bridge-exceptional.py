"""Exact angular audit of the exceptional 165-degree two-host bridge."""

from collections import Counter
from itertools import product

from sage.all import CyclotomicField, matrix, vector


P_ANGLES = (6, 8, 5, 10, 7)
P_HEADS = (0, 4, 11, 13, 18)
HOST_SIDES = (2, 3, 4, 5)
K = CyclotomicField(24)
z = K.gen()


def heads(angles):
    result = [0]
    for angle in angles[1:]:
        result.append((result[-1] + 12 - angle) % 24)
    assert (result[-1] + 12 - angles[0]) % 24 == 0
    return tuple(result)


def native_arm(directions, v, side):
    if side == v:
        return directions[side], (v + 1) % len(directions)
    assert side == (v - 1) % len(directions)
    return (directions[side] + 12) % 24, side


def arm(tile_pose, v, side):
    rotation, sign = tile_pose
    ray, tip = native_arm(P_HEADS, v, side)
    return (rotation + sign * ray) % 24, tip


def arc(start, width):
    return {(start + step) % 24 for step in range(width)}


def corner(angles, directions, pose, v):
    rotation, sign = pose
    if sign == 1:
        start = rotation + directions[v]
    else:
        start = rotation - directions[v - 1] - 12
    return arc(start, angles[v])


def p_corner(pose, v):
    return corner(P_ANGLES, P_HEADS, pose, v)


def gap(*sectors):
    occupied = set().union(*sectors)
    if len(occupied) != sum(map(len, sectors)) or len(occupied) == 24:
        return None
    unfilled = set(range(24)) - occupied
    starts = [d for d in unfilled if (d - 1) % 24 in occupied]
    if len(starts) == 1:
        return starts[0], len(unfilled)
    return None


def overhang_gap(wedge, ray):
    return gap(wedge, arc(ray, 12)) or gap(wedge, arc(ray + 12, 12))


def host(poses, primary_v, other_v, side, other_side, other_tile):
    ray, tip = arm(poses[0], primary_v, side)
    other_ray, other_tip = arm(poses[other_tile], other_v, other_side)
    assert (other_ray - ray) % 24 == 12
    a, b = (0, tip), (other_tile, other_tip)
    if primary_v == side:
        return (ray + 12) % 24, (a, b)
    return ray, (b, a)


def seeds():
    root = (0, 1)
    for s0, s1, cs, crossed in product((4, 0), (2, 1), (3, 4), (True, False)):
        d0, _ = arm(root, 0, s0)
        d1, _ = arm(root, 2, s1)
        if (d0 - d1) % 12 == 0:
            continue
        cs0 = 4 - s0 if crossed else s0
        mirror_sign = 1 if crossed else -1
        cd0, _ = arm(root, 0, cs0)
        m = ((d0 + 12 - mirror_sign * cd0) % 24, mirror_sign)
        seam, c_seam = 3 - s1, 7 - cs
        d, p_tip = arm(root, 2, seam)
        cr, _ = arm(root, 4, cs)
        nr, n_tip = arm(root, 4, c_seam)
        n_poses = [((d1 + 12 - sign * cr) % 24, sign)
                   for sign in (1, -1) if (d1 + 12 + sign * (nr - cr) - d) % 24 == 0]
        assert len(n_poses) == 1
        n = n_poses[0]
        poses = root, m, n
        f0, e0 = host(poses, 0, 0, s0, cs0, 1)
        f1, e1 = host(poses, 2, 4, s1, cs, 2)
        ends = e0 + e1
        if len(set(ends)) != 4:
            continue
        right_ray, right_p = arm(root, 0, 4 - s0)
        _, right_m = arm(m, 0, s0 if crossed else 4 - s0)
        for right_tile in (0, 1) if crossed else (0,):
            right = (right_tile, (right_p, right_m)[right_tile])
            if crossed:
                right_gap = overhang_gap(p_corner(poses[right_tile], right[1]), right_ray)
            else:
                if (1, right_m) in ends:
                    continue
                right_gap = gap(p_corner(root, right_p), p_corner(m, right_m))
            if right in ends or right_gap is None or not 4 <= right_gap[1] <= 11:
                continue
            for short, seam_order in [((0, p_tip), (seam, c_seam)),
                                      ((2, n_tip), (c_seam, seam))]:
                if seam == c_seam or short in ends + (right,):
                    continue
                if not crossed and short == (1, right_m):
                    continue
                short_gap = overhang_gap(p_corner(poses[short[0]], short[1]), d)
                if short_gap is not None and short_gap[1] >= 4:
                    yield poses, (s0, cs0, s1, cs), f0, f1, ends, right, short, seam_order, short_gap


def words():
    result = set()
    for tail in product(range(5, 12), repeat=5):
        if sum(tail) != 49 or max(tail) != 11:
            continue
        for five in range(7):
            for six in ((five - 1) % 7, (five + 1) % 7):
                it = iter(tail)
                result.add(tuple(5 if i == five else 6 if i == six else next(it)
                                 for i in range(7)))
    return sorted(result)


def bridge_arms(angles, directions, ray, left_boundary, far_angle):
    # A corner on a left boundary lies counterclockwise from the ray.
    # Reflections interchange the forward and backward native arms.
    for v, angle in enumerate(angles):
        if angle != 6:
            continue
        for side in (v, (v - 1) % len(angles)):
            native_ray, tip = native_arm(directions, v, side)
            if angles[tip] != far_angle:
                continue
            sign = 1 if (side == v) == left_boundary else -1
            rotation = (ray - sign * native_ray) % 24
            assert corner(angles, directions, (rotation, sign), v) == arc(
                ray if left_boundary else ray - 6, 6)
            yield v, tip, side, rotation, sign


def cartesian(w):
    return (w + w.conjugate()) / 2, (w - w.conjugate()) / (2 * z**6)


def apply(pose, w):
    rotation, sign = pose
    return z**rotation * (w if sign == 1 else w.conjugate())


def displacement(poses, a, b):
    # Build both sites from native side vectors, then take coefficients
    # of each length. These are complex rows representing both coordinates.
    vertices = [vector(K, 5)]
    for i, d in enumerate(P_HEADS):
        edge = vector(K, [z**d if k == i else 0 for k in range(5)])
        vertices.append(vertices[-1] + edge)
    anchors = ((0, 0), (0, 0), (2, 4))

    def point(site):
        tile, v = site
        at, own = anchors[tile]
        delta = vertices[v] - vertices[own]
        return vertices[at] + vector(K, [apply(poses[tile], w) for w in delta])

    return point(b) - point(a), vertices[-1]


def audit():
    angles = words()
    assert heads(P_ANGLES) == P_HEADS and len(angles) == 2835
    headings = {aq: heads(aq) for aq in angles}
    candidates = tuple(seeds())
    assert len(candidates) == 9
    facing = Counter()
    compatible = Counter()
    orders = Counter()
    angle_rows = set()

    for poses, arms, f0, f1, ends, right, a, seams, ga in candidates:
        if ga[1] != 6:
            continue
        i, v = ends[0]
        q0 = 18 - P_ANGLES[v]
        # At Q0 the forward host edge starts its native corner sector.
        gb = gap(p_corner(poses[i], v), arc(f0, q0))
        assert gb is not None and gb[1] == 6
        rays = tuple(d for d in (ga[0], (ga[0] + 6) % 24)
                     if (d + 12) % 24 in (gb[0], (gb[0] + 6) % 24))
        angle_rows.add((arms, poses[1:], right, a, ends[0], ga, gb, rays))
        for d in rays:
            group = poses[1:], a, ends[0], d
            facing[group] += 1
            delta, closure = displacement(poses, a, ends[0])
            eq = matrix(K, list(zip(*(cartesian(w) for w in closure))))
            perpendicular = vector(K, [cartesian(w / z**d)[1] for w in delta])
            assert perpendicular in eq.row_space()
            assert a == (2, 0) and ends[0] == (0, 1) and d == 16 and seams == (4, 1)
            along = vector(K, [cartesian(w / z**d)[0] for w in delta])
            assert along - vector(K, [0, 1, 0, 0, -1]) in eq.row_space()

            for aq, hostside in product(angles, HOST_SIDES):
                if aq[0] != q0:
                    continue
                hq = headings[aq]
                qposes = ((f0, 1), ((f1 - hq[hostside]) % 24, 1))
                flanks = tuple(gap(p_corner(poses[t], j),
                                   corner(aq, hq, qposes[k // 2], qv))
                               for k, ((t, j), qv) in enumerate(
                                   zip(ends, (0, 1, hostside, hostside + 1))))
                assert flanks[0] == gb
                if any(g is None or not 5 <= g[1] <= 11 for g in flanks):
                    continue
                compatible[group, right] += 1
                for p_first in (True, False):
                    dp, dq = (d, (d + 12) % 24) if p_first else ((d + 12) % 24, d)
                    p_arms = bridge_arms(P_ANGLES, P_HEADS, dp, p_first, 7)
                    q_arms = bridge_arms(aq, hq, dq, not p_first, 5)
                    for pa, qa in product(p_arms, q_arms):
                        # Directly reconstruct each placed join using native side
                        # vectors, so a reflected join gets the opposite exponent.
                        split_width_left, split_width_right = (7, 5) if p_first else (5, 7)
                        split_ray = (d + split_width_right) % 24
                        for directed, (v, tip, side, r, sign), ray in (
                                (P_HEADS, pa, dp), (hq, qa, dq)):
                            step = z**directed[side] * (1 if v == side else -1)
                            assert cartesian(apply((r, sign), step)) == cartesian(z**ray)
                            other = (tip - 1) % len(directed) if side == tip else tip
                            tip_ray, _ = native_arm(directed, tip, other)
                            assert (r + sign * tip_ray) % 24 == split_ray
                        assert pa[2] == 4
                        left = arc((d + 12) - split_width_left, split_width_left)
                        right_split = arc(d, split_width_right)
                        assert not left & right_split and left | right_split == arc(d, 12)
                        orders[p_first, pa[-1], qa[-1]] += 1

    assert list(sorted(facing.values())) == [1, 2]
    assert list(sorted(compatible.values())) == [716, 716, 747]
    assert len(angle_rows) == 7
    assert orders == {
        (False, 1, -1): 1069, (False, 1, 1): 1131,
        (True, -1, -1): 1131, (True, -1, 1): 1069,
    }
    for row in sorted(angle_rows):
        print("angular row", row)
    print("group sizes", dict(facing))
    print("compatible word/hostside counts", dict(compatible))
    print("orders by (P first, P sign, Q sign)", dict(sorted(orders.items())))
    print("nonautomatic facing groups: 0")


if __name__ == "__main__":
    audit()
