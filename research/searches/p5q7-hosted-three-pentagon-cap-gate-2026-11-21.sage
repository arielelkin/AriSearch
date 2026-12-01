"""Exact forced-cap and outward-clearance gate for fixed pentagon/heptagon shapes."""

from itertools import combinations, product
from sage.all import AA, QQbar, matrix, vector


root = QQbar.zeta(72)
P_ANGLES = (90, 105, 110, 110, 125)
Q_ANGLES = (90, 120, 120, 140, 145, 145, 140)
middle = sum(root**k for k in (15, 29, 43))
a, b = -middle.real(), middle.imag()
residual = 2*a - sum(root**k for k in (9, 21, 29, 43))
s_direction, t_direction = root**(-3), root**51
system = matrix(AA, [[s_direction.real(), t_direction.real()],
                     [s_direction.imag(), t_direction.imag()]])
s, t = system.solve_right(vector(AA, [residual.real(), residual.imag()]))
assert 0 < t < b < 1 < a < 2*a < s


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


p = polygon((0, 15, 29, 43, 54), (a, 1, 1, 1, b))
q = polygon((-3, 9, 21, 29, 36, 43, 51), (s, 1, 1, 1, 2*a, 1, t))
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


def same_tile(first, second):
    return len(first) == len(second) and all(point in second for point in first)


def place(native, vertex, target, reflected, turn):
    base = [point.conjugate() for point in native] if reflected else native
    return [target + root**turn*(point-base[vertex]) for point in base]


fixed = seed_angles + (P_ANGLES,) * 3
for right_spec, extra_spec in (((p, 2, False, 36), (q, 4, False, 36)),
                              ((p, 3, True, 58), (p, 4, False, 22))):
    native, vertex, reflected, turn = right_spec
    right = place(native, vertex, seed[0][1], reflected, turn)
    left = place(p, 2, seed[1][1], False, 64)
    tip = place(p, 2, seed[0][4], False, 50)
    native, vertex, reflected, turn = extra_spec
    extra = place(native, vertex, seed[0][2], reflected, turn)
    assert all(separate(x, y) for x, y in combinations(seed+(right, left, tip, extra), 2))
    options = complete(seed+(right, left, tip), fixed, 0, 2, 3, right.index(seed[0][2]))
    assert any(same_tile(extra, candidate) for candidate, _ in options)

assert all(separate(x, y) for x, y in combinations(seed, 2))
first_sites = ((0, 1, 2, 4), (1, 1, 2, 5), (0, 4, 1, 4))
caps = [complete(seed, seed_angles, *site) for site in first_sites]
assert [len(options) for options in caps] == [4, 4, 4]
survivors = []
for state_id, (right, left, tip) in enumerate(product(*caps)):
    chosen = (right[0], left[0], tip[0])
    assert all(separate(x, y) for x, y in combinations(chosen, 2))
    placed = seed + chosen
    sites = (
        (0, 2, 3, right[1]),
        (2, 3, 3, right[0].index(seed[2][3])),
        (1, 2, 4, left[1]),
        (2, 6, 4, left[0].index(seed[2][6])),
        (0, 3, 5, tip[0].index(seed[0][3])),
        (1, 3, 5, tip[0].index(seed[1][3])),
    )
    domains = []
    for site in sites:
        values = complete(placed, fixed, *site)
        if not values:
            break
        domains.append([tile for tile, _ in values])
    if len(domains) != 6:
        continue
    conflicts = []
    for i, j in combinations(range(6), 2):
        if not any(same_tile(x, y) or separate(x, y) for x, y in product(domains[i], domains[j])):
            conflicts.append((i, j))
    assert conflicts
    survivors.append(state_id)
    print(state_id, list(map(len, domains)), conflicts, flush=True)

assert survivors == [4, 5, 9, 11, 52, 54, 58, 59]
print("Both seven-tile placements and all 64 first-cap states verified."
      " The eight individually complete states each have an incompatible site pair.")
