"""Check the asymmetric-range metric, seam axes, and periodic carrier."""

from collections import defaultdict
from itertools import product
from sage.all import QQbar


P = (-7, 0, 7, 14, 21)
Q = (-7, -2, 3, 7, 11, 15, 20, 25)
P_ANGLES = (100, 110, 110, 110, 110)
Q_ANGLES = (140, 130, 130, 140, 140, 140, 130, 130)
P_WORD = ("S", "H", "S", "R", "L")
Q_WORD = ("S", "V", "L", "S", "S", "L", "V", "S")
z = QQbar.zeta(36)


def sine(k):
    return (z**k).imag()


def cotangent(k):
    return (z**k).real() / sine(k)


length = {"S": 1/sine(7), "H": cotangent(4) + QQbar(3).sqrt() - 2*cotangent(7),
          "R": 1/sine(4), "L": QQbar(2), "V": 1/sine(2)}
assert 0 < length["S"] < length["R"] < length["L"] < length["H"] < length["V"]


def polygon(angles, word, increments):
    edges = tuple(length[c] * z**k for c, k in zip(word, angles))
    assert sum(edges) == 0
    assert tuple(edge.imag() for edge in edges) == increments
    vertices = [QQbar(0)]
    for edge in edges[:-1]:
        vertices.append(vertices[-1] + edge)
    for i, edge in enumerate(edges):
        for j, vertex in enumerate(vertices):
            if j not in (i, (i + 1) % len(vertices)):
                assert (edge.conjugate() * (vertex - vertices[i])).imag() > 0
    return vertices


polygon(P, P_WORD, (-1, 0, 1, 1, -1))
q = polygon(Q, Q_WORD, (-1, -1, 1, 1, 1, 1, -1, -1))
assert all(q[i].conjugate() == q[-i % 8] for i in range(8))
assert q[1] + q[2] - q[6] - q[7] == -6*z**9

# On each entry, the second boolean indicates reversed native endpoints.
# Such placements preserve orientation. The other placements reflect.
contacts = (
    (P, 0, Q, 0, True), (P, 0, Q, 7, False),
    (P, 2, Q, 3, True), (P, 2, Q, 4, False),
    (P, 4, Q, 2, True), (P, 4, Q, 5, False),
    (P, 1, P, 1, False), (P, 3, P, 3, True),
)
contacts += tuple((Q, i, Q, j, i == j) for i, j in product((1, 6), repeat=2))
for left, i, right, j, reverse in contacts:
    assert (left[i] - (right[j] if reverse else -right[j])) % 18 == 0

seams = (
    ((0, 3), (1, 3)), ((2, 3), (3, 3)),
    ((0, 1), (2, 1)), ((1, 1), (3, 1)),
    ((0, 0), (4, 0)), ((1, 0), (5, 7)), ((2, 0), (4, 7)), ((3, 0), (5, 0)),
    ((0, 2), (4, 3)), ((1, 2), (5, 4)), ((2, 2), (4, 4)), ((3, 2), (5, 3)),
    ((0, 4), (5, 5)), ((1, 4), (4, 2)), ((2, 4), (5, 2)), ((3, 4), (4, 5)),
    ((4, 1), (5, 6)), ((4, 6), (5, 1)),
)
signs = (1, 1, -1, -1, 1, -1)
angles = (P_ANGLES,) * 4 + (Q_ANGLES,) * 2
words = (P_WORD,) * 4 + (Q_WORD,) * 2
darts = {(f, i) for f, word in enumerate(words) for i in range(len(word))}
paired = [dart for seam in seams for dart in seam]
assert set(paired) == darts and len(paired) == len(darts)
links, adjacency = defaultdict(list), defaultdict(list)
for (f, i), (g, j) in seams:
    assert words[f][i] == words[g][j]
    adjacency[f].append(g)
    adjacency[g].append(f)
    endpoints = ((g, j), (g, (j+1) % len(words[g])))
    if signs[f] == signs[g]:
        endpoints = endpoints[::-1]
    for a, b in zip(((f, i), (f, (i+1) % len(words[f]))), endpoints):
        links[a].append(b)
        links[b].append(a)


def component(graph, root):
    seen, stack = {root}, [root]
    while stack:
        for neighbor in graph[stack.pop()]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return seen


assert component(adjacency, 0) == set(range(6))
assert all(len(links[dart]) == 2 for dart in darts)
unseen = set(darts)
vertices = 0
while unseen:
    corners = component(links, min(unseen))
    assert len(corners) == 3 and sum(angles[f][i] for f, i in corners) == 360
    unseen.difference_update(corners)
    vertices += 1
assert vertices == 12 and vertices - len(seams) + len(angles) == 0
print("Exact convex metric, integral heights, axes, six-face torus and Q return verified.")
