"""Check the hosted resonance metric and its complete correlated cap gate."""

from itertools import combinations, product

from sage.all import QQ, QQbar


root = QQbar.zeta(16)
P_ANGLES = (90, QQ(225)/2, QQ(225)/2, QQ(225)/2, QQ(225)/2)
Q_ANGLES = (90, 135, 135, 135, 135, 135, 135)
a = root.real() - root.imag() + QQbar(2).sqrt()/2
s, t = 2*a + QQbar(2).sqrt()/2, 1 + QQbar(2).sqrt()/2
assert 1 < a < t < 2*a < s


def polygon(headings, lengths):
    edges = [root**exponent * length for exponent, length in zip(headings, lengths)]
    assert sum(edges) == 0
    corners = [QQbar(0)]
    for edge in edges[:-1]:
        corners.append(corners[-1]+edge)
    for i, edge in enumerate(edges):
        assert all((edge.conjugate() * (point-corners[i])).imag() > 0
                   for j, point in enumerate(corners) if j not in (i, (i+1) % len(edges)))
    return corners


p = polygon((0, 3, 6, 9, 12), (a, 1, 1, 1, a))
q = polygon((0, 2, 4, 6, 8, 10, 12), (s, 1, 1, 1, 2*a, 1, t))
seed = (p, [-point.conjugate() for point in p], [a+point-q[4] for point in q])
seed_angles = (P_ANGLES, P_ANGLES, Q_ANGLES)
assert seed[0][0] == seed[1][0] == (seed[2][4]+seed[2][5])/2
assert seed[0][1] == seed[2][4] and seed[1][1] == seed[2][5]
assert seed[0][4] == seed[1][4]


def edge_rays(points, i):
    return [(points[j]-points[i], j) for j in ((i+1) % len(points), (i-1) % len(points))]


def edges(points):
    for i, start in enumerate(points):
        yield start, points[(i+1) % len(points)] - start


def same_ray(left, right):
    ratio = left/right
    return ratio.imag() == 0 and ratio.real() > 0


def magnitude(v):
    return (v*v.conjugate()).real().sqrt()


def separate(first, second):
    for corners in (first, second):
        for _, edge in edges(corners):
            axis = edge.conjugate()
            aa = [(axis*point).imag() for point in first]
            bb = [(axis*point).imag() for point in second]
            if max(aa) <= min(bb) or max(bb) <= min(aa):
                return True
    return False


def outside(point, corners):
    signs = [(edge.conjugate()*(point-start)).imag() for start, edge in edges(corners)]
    return min(signs) < 0 < max(signs)


def free_rays(first, i, second, j):
    left, right = edge_rays(first, i), edge_rays(second, j)
    a_ray = [item for item in left if not any(same_ray(item[0], other[0]) for other in right)]
    b_ray = [item for item in right if not any(same_ray(item[0], other[0]) for other in left)]
    assert len(a_ray) == len(b_ray) == 1
    return a_ray[0], b_ray[0]


def complete(available, angles, f, i, g, j):
    center = available[f][i]
    assert center == available[g][j]
    assert all(outside(center, tile) for k, tile in enumerate(available) if k not in (f, g))
    (first, first_end), (second, second_end) = free_rays(available[f], i, available[g], j)
    target = 360-angles[f][i]-angles[g][j]
    assert target < 180
    placements = []
    for native, wall in ((p, P_ANGLES), (q, Q_ANGLES)):
        for v, value in enumerate(wall):
            if value != target:
                continue
            for reflected, swap in product((False, True), repeat=2):
                base = [point.conjugate() for point in native] if reflected else native
                wings = edge_rays(base, v)
                (a_ray, a_end), (b_ray, b_end) = wings[::-1] if swap else wings
                turn = first/a_ray
                turn /= magnitude(turn)
                if not same_ray(turn*b_ray, second):
                    continue
                comparisons = (
                    (first, a_ray, angles[f][first_end], wall[a_end]),
                    (second, b_ray, angles[g][second_end], wall[b_end]),
                )
                for prior, new, prior_angle, new_angle in comparisons:
                    if magnitude(prior) < magnitude(new) and prior_angle != 90:
                        break
                    if magnitude(new) < magnitude(prior) and new_angle != 90:
                        break
                else:
                    moved = [center+turn*(point-base[v]) for point in base]
                    if not all(separate(moved, other) for other in available):
                        continue
                    if any(all(point in prior for point in moved) for prior, _ in placements):
                        continue
                    placements.append((moved, a_end))
    return placements


assert all(separate(left, right) for left, right in combinations(seed, 2))
right = complete(seed, seed_angles, 0, 1, 2, 4)
left = complete(seed, seed_angles, 1, 1, 2, 5)
top = complete(seed, seed_angles, 0, 4, 1, 4)
assert (len(right), len(left), len(top)) == (2, 2, 4)
assert all(all(separate(left, right) for left, right in combinations((aa, bb, cc), 2))
           for (aa, _), (bb, _), (cc, _) in product(right, left, top))

for right_cap, right_end in right:
    assert len(complete(seed+(right_cap,), seed_angles+(P_ANGLES,), 0, 2, 3, right_end)) == 4
    for top_cap, _ in top:
        setup = seed+(right_cap, top_cap)
        assert all(separate(a, b) for a, b in combinations(setup, 2))
        assert not complete(setup, seed_angles+(P_ANGLES,Q_ANGLES), 0, 2, 3, right_end)
print("Verified 16 six-tile patches and all eight blocked right-cap/top-cap pairs.")
