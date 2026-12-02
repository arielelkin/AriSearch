"""Exhaust the structured twelve-face torus for one cross-index metric."""

from collections import Counter, defaultdict
from itertools import permutations, product

P = (90, 110, 116, 113, 111)
Q = (140, 131, 138, 124, 121, 123, 123)
angles = (P,) * 8 + (Q,) * 4
signs = (1, 1, -1, -1) * 2 + (1, 1, -1, -1)
PL = ('a', 'c', 'm', 'd', 'a')
QL = ('c', 'd', 'd', 'v', 'm', 'v', 'c')
length_labels = (PL,) * 8 + (QL,) * 4
darts = {(f, i) for f, word in enumerate(angles) for i in range(len(word))}
a_ports = tuple((i + x, j + x) for x in (0, 4) for i, j in ((0, 2), (1, 3)))
d_ports = tuple((i + x, j + x) for x in (0, 4) for i, j in ((0, 3), (1, 2)))
right = [((f, 0), (g, 0)) for f, g in a_ports] + [((f, 4), (g, 4)) for f, g in d_ports]
faces = tuple(range(8, 12))
q_by_sign = {s: tuple(i for i in faces if signs[i] == s) for s in (1, -1)}


def split(pairs, q_faces, p_side, first_q_side, second_q_side):
    """Attach each Q port to a P pair and record its opposite-sign P face."""
    seams, opposite = [], {}
    for (f, g), q in zip(pairs, q_faces):
        if signs[f] == signs[q]:
            f, g = g, f
        seams.extend([((f, p_side), (q, first_q_side)), ((g, p_side), (q, second_q_side))])
        opposite[q] = f
    return seams, opposite


def component(graph, root):
    seen = {root}
    stack = [root]
    while stack:
        for x in graph[stack.pop()]:
            if x not in seen:
                seen.add(x)
                stack.append(x)
    return seen


def check(gluing):
    paired = [dart for seam in gluing for dart in seam]
    assert set(paired) == darts and len(paired) == len(darts)
    face_neighbors = defaultdict(list)
    corners = defaultdict(list)
    for (f, i), (g, j) in gluing:
        assert length_labels[f][i] == length_labels[g][j]
        face_neighbors[f].append(g)
        face_neighbors[g].append(f)
        left = ((f, i), (f, (i + 1) % len(angles[f])))
        right = ((g, j), (g, (j + 1) % len(angles[g])))
        if signs[f] == signs[g]:
            right = right[::-1]
        for x, y in zip(left, right):
            corners[x].append(y)
            corners[y].append(x)
    if len(component(face_neighbors, 0)) != 12:
        return
    remaining = set(corners)
    cycles = []
    while remaining:
        cycle = component(corners, min(remaining))
        if sum(angles[f][i] for f, i in cycle) != 360:
            return
        remaining -= cycle
        cycles.append(cycle)
    return cycles


count = 0
for a_faces, d_faces in product(permutations(faces), repeat=2):
    a_seams, opposite_a = split(a_ports, a_faces, 1, 0, 6)
    d_seams, opposite_d = split(d_ports, d_faces, 3, 1, 2)
    # Each Q131 corner demands one endpoint of a central P-P seam.
    endpoint_demands = Counter(tuple(sorted((opposite_a[q], opposite_d[q]))) for q in faces)
    if any(f == g or k != 2 or signs[f] != signs[g] for (f, g), k in endpoint_demands.items()):
        continue
    paired = [f for pair in endpoint_demands for f in pair]
    if len(set(paired)) != len(paired):
        continue
    p_seams = [((f, 2), (g, 2)) for f, g in endpoint_demands]
    unused = {s: [f for f in range(8) if f not in paired and signs[f] == s] for s in (1, -1)}
    if not all(len(group) == 2 for group in unused.values()):
        continue
    for p_pos, p_neg, q_pos, q_neg in product(permutations(q_by_sign[1]), permutations(q_by_sign[-1]), repeat=2):
        middle = [((f, 2), (g, 4)) for a, b in ((unused[1], p_pos), (unused[-1], p_neg)) for f, g in zip(a, b)]
        q_seams = [((f, 3), (g, 5)) for a, b in ((q_by_sign[1], q_neg), (q_by_sign[-1], q_pos)) for f, g in zip(a, b)]
        gluing = right + a_seams + d_seams + p_seams + middle + q_seams
        count += 1
        cycles = check(gluing)
        if cycles:
            raise AssertionError(('unexpected twelve-face witness', count, gluing, cycles))
assert count == 128
print('No twelve-face quotient in', count, 'complete forced-role maps.')
