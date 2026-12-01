"""Reconstruct one marked Sturmian macro and its boundary exactly."""

from itertools import combinations, product

from sage.all import AA, QQ


alpha = AA(2).sqrt() - 1
rho = (QQ(1)/7, QQ(2)/7, -QQ(3)/7)


def source(axis, index):
    return index + (index*alpha+rho[axis]).floor() + QQ(1)/2


def center(index):
    values = [source(axis, n) for axis, n in enumerate(index)]
    return tuple(3*value-sum(values) for value in values[:2])


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def edges(vertices):
    return list(zip(vertices, vertices[1:]+vertices[:1]))


def cell(key):
    *base, fixed = key
    assert sum(base) == -1
    j, k = [axis for axis in range(3) if axis != fixed]
    vertices = []
    for first, second in ((0, 0), (1, 0), (1, 1), (0, 1)):
        node = base[:]
        node[j] += first
        node[k] += second
        vertices.append(center(node))
    if cross(*vertices[:3]) < 0:
        vertices.reverse()
    widths = [source(d, base[d]+1) - source(d, base[d]) for d in (j, k)]
    assert set(widths) <= {1, 2}
    assert all(cross(vertices[i-1], point, vertices[(i+1)%4]) > 0
               for i, point in enumerate(vertices))
    return {2: "S", 3: "M", 4: "L"}[sum(widths)], vertices


def separated(first, second):
    for boundary in (first, second):
        for u, v in edges(boundary):
            a, b = ([cross(u, v, p) for p in polygon] for polygon in (first, second))
            if max(a) <= min(b) or max(b) <= min(a):
                return True
    return False


keys = ((-2, 0, 1, 2), (-1, 0, 0, 0), (-1, 0, 0, 1), (-1, -1, 1, 2))
definitions = [cell(key) for key in keys]
assert tuple(name for name, _ in definitions) == ("S", "S", "M", "L")
polygons = [vertices for _, vertices in definitions]
assert all(separated(a, b) for a, b in combinations(polygons, 2))
edge_sets = [{frozenset(edge) for edge in edges(polygon)} for polygon in polygons]
assert [(i, j) for i, j in combinations(range(4), 2) if edge_sets[i] & edge_sets[j]] == [
    (0, 1), (1, 2), (2, 3)]

oriented = set()
for polygon in polygons:
    for u, v in edges(polygon):
        if (v, u) in oriented:
            oriented.remove((v, u))
        else:
            oriented.add((u, v))
successor = dict(oriented)
assert len(successor) == len(oriented)
ring = [min(successor)]
while successor[ring[-1]] != ring[0]:
    ring.append(successor[ring[-1]])
assert len(ring) == len(oriented)
ring = [point for i, point in enumerate(ring) if cross(ring[i-1], point, ring[(i+1)%len(ring)])]
assert ring == [(-7,5),(-6,3),(-4,2),(-2,-2),(2,-4),(0,0),(1,1),(-3,3),(-4,5),(-5,4)]
reflex = [i for i, p in enumerate(ring) if cross(ring[i-1], p, ring[(i+1)%len(ring)]) < 0]
assert reflex == [2, 5, 7, 9]
assert [(reflex[(i+1)%4]-j)%len(ring) for i, j in enumerate(reflex)] == [3, 2, 2, 3]


def coordinate(point, axis):
    return (point+(-sum(point),))[axis]


ports = {}
# The source offsets strictly increase at least one unit per index.
# The outer lines below bracket all three coordinate ranges of the macro.
for axis in range(3):
    levels = [coordinate(p, axis) for p in ring]
    assert 3*source(axis, -8) < min(levels) and max(levels) < 3*source(axis, 8)
for axis, index in product(range(3), range(-8, 9)):
    level = 3*source(axis, index)
    intersection = []
    for u, v in edges(ring):
        x, y = coordinate(u, axis), coordinate(v, axis)
        if min(x, y) < level < max(x, y):
            fraction = (level-x)/(y-x)
            intersection.append(tuple(a+fraction*(b-a) for a, b in zip(u, v)))
    if intersection:
        ports[axis, index] = sorted(intersection)
assert sorted(len(points) for points in ports.values()) == [2, 2, 2, 2, 2, 4]
for key, cells in zip(keys, definitions):
    print(key, cells)
for key, points in sorted(ports.items()):
    print("bar", key, points)
print("Complete S–S–M–L path, ten boundary corners and four reflex vertices verified.")
