"""Exact necessary gate for the symmetric two-junction Penrose compiler."""

from pathlib import Path
from itertools import permutations
from sage.all import PolynomialRing, QuadraticField


# Reuse the exact source patch without executing the separate Voronoi gate.
source = Path(__file__).with_name("penrose-center-voronoi-quadrilateral-2026-10-19.py")
exec(source.read_text().split("centers=", 1)[0])
rhombs = [
    points if sign(cross(points[1] - points[0], points[2] - points[1])) > 0
    else points[::-1]
    for _, points in rh
]
assert len(rhombs) == 430
neighbors = defaultdict(set)
seams = defaultdict(list)
for i, points in enumerate(rhombs):
    for j, start in enumerate(points):
        end = points[(j + 1) % 4]
        neighbors[start].add(end)
        neighbors[end].add(start)
        seams[frozenset((start, end))].append((i, j))

first = rhombs[0][0]
color = {first: 0}
stack = [first]
while stack:
    start = stack.pop()
    for end in neighbors[start]:
        if end not in color:
            color[end] = 1 - color[start]
            stack.append(end)
        assert color[end] != color[start]
assert set(color) == set(neighbors)


def sector_tail(i, j, phase):
    points = rhombs[i]
    short = next(k for k in range(2) if color[points[k]] == phase)
    start, next_point, _, prior_point = (
        points[(short + k) % 4] for k in range(4)
    )
    u, v = next_point - start, prior_point - start
    near = start + u / 2 + v / 4
    far = start + u / 2 + 3 * v / 4
    corners = (near, near, far, far)
    k = (j - short) % 4
    after_end, before_start = corners[(k + 1) % 4], corners[k]
    if after_end == before_start:
        return (after_end,)
    return after_end, before_start


witnesses = ((24, 3, 26, 3), (25, 0, 328, 2), (25, 1, 374, 1))
for phase in (0, 1):
    interior = {}
    parallel_contacts = 0
    pair_types = Counter()
    type_witnesses = {}
    mixed_long_types = set()
    for incidences in seams.values():
        if len(incidences) != 2:
            assert len(incidences) == 1
            continue
        (i, j), (k, l) = incidences
        start, end = rhombs[i][j], rhombs[i][(j + 1) % 4]
        assert (rhombs[k][l], rhombs[k][(l + 1) % 4]) == (end, start)
        tile_types = tuple(sorted((rh[i][0], rh[k][0])))
        pair_types[tile_types] += 1
        type_witnesses.setdefault(tile_types, (i, j, k, l))
        if tile_types == (0, 1):
            mixed_long_types.add(rh[k if color[start] == phase else i][0])
        generator = rhombs[i][(j - 1) % 4] - start
        if set(rhombs[i]) == {x - generator for x in rhombs[k]}:
            parallel_contacts += 1
        if set(rhombs[i]) == {x + generator for x in rhombs[k]}:
            parallel_contacts += 1
        polygon = (end,) + sector_tail(i, j, phase) + (start,) + sector_tail(k, l, phase)
        assert len(polygon) == 5
        edges = [polygon[(t + 1) % 5] - polygon[t] for t in range(5)]
        assert all(sign(cross(edges[t - 1], edges[t])) > 0 for t in range(5))
        if sign(norm((start + end) / 2) - 4) < 0:
            word = tuple(tuple(vec(norm(edge))) for edge in edges)
            interior[i, j, k, l] = min(
                order[t:] + order[:t] for order in (word, word[::-1]) for t in range(5)
            )
    assert parallel_contacts == 0
    assert pair_types == {(0, 0): 60, (0, 1): 510, (1, 1): 245}
    assert mixed_long_types == {0, 1}
    assert len(interior) == 25 and len(set(interior.values())) == 5
    assert len({interior[witness] for witness in witnesses}) == 3
    print(f"Phase {phase} yields convex pentagons and five distinct length words"
          " on 25 near-center seams.")
    print("Contact type witnesses:", sorted(type_witnesses.items()))

field = QuadraticField(5)
polynomials = PolynomialRing(field, "x")
x = polynomials.gen()
y = QQ(2) / 3 - x


def long_squared_lengths(inset, cosine):
    center = QQ(1) / 4 + inset**2
    return center + inset * cosine, center - inset * cosine, (1 - 2 * inset)**2


thin = long_squared_lengths(x, (field.gen() + 1) / 4)
thick = long_squared_lengths(y, (field.gen() - 1) / 4)
for matched_thick in permutations(thick):
    first, second, third = (a - b for a, b in zip(thin, matched_thick))
    assert first.gcd(second).gcd(third) == 1
print("All six distinct-inset long-multiset matchings have unit polynomial gcd.")
