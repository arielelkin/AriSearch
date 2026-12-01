"""Exact periodic witness for a two-star convex P5/Q8 pair."""

from collections import defaultdict
from sage.all import QQbar, matrix, vector


P_ANGLES = (100, 110, 110, 110, 110)
Q_ANGLES = (140, 140, 130, 130, 140, 140, 130, 130)
P_LENGTH_LABELS = ("L", "R", "T", "R", "L")
Q_LENGTH_LABELS = ("T", "L", "V", "L", "T", "L", "V", "L")

# Faces 0 and 1 are P; face 2 is Q. All native boundary orientations agree,
# so each seam pairs the start endpoint of one dart with the end of the other.
SEAMS = (
    ((0, 1), (1, 1)),
    ((0, 3), (1, 3)),
    ((0, 2), (2, 0)),
    ((1, 2), (2, 4)),
    ((0, 0), (2, 5)),
    ((0, 4), (2, 3)),
    ((1, 0), (2, 1)),
    ((1, 4), (2, 7)),
    ((2, 2), (2, 6)),
)


def connected_components(graph):
    remaining = set(graph)
    result = []
    while remaining:
        start = next(iter(remaining))
        stack = [start]
        component = {start}
        while stack:
            item = stack.pop()
            for neighbor in graph[item]:
                if neighbor not in component:
                    component.add(neighbor)
                    stack.append(neighbor)
        result.append(component)
        remaining.difference_update(component)
    return result


def exact_polygons():
    # z is a primitive 36th root, so z^k points at angle 10k degrees.
    z = QQbar.zeta(36)
    directions = {
        "P": tuple(z**k for k in (0, 7, 14, 21, 28)),
        "Q": tuple(z**k for k in (0, 4, 9, 14, 18, 22, 27, 32)),
    }
    cosine = lambda k: (z**k + z**(-k)) / 2
    T = 2 * cosine(4) - 2 * cosine(7)
    assert T > 0
    lengths = {"L": QQbar(1), "R": QQbar(1), "T": T, "V": QQbar(1)}
    polygons = {}
    for name, labels in (("P", P_LENGTH_LABELS), ("Q", Q_LENGTH_LABELS)):
        edge_vectors = [lengths[label] * direction
                        for label, direction in zip(labels, directions[name])]
        assert sum(edge_vectors) == 0
        vertices = [QQbar(0)]
        for edge in edge_vectors[:-1]:
            vertices.append(vertices[-1] + edge)
        for i, edge in enumerate(edge_vectors):
            for j, point in enumerate(vertices):
                if j in (i, (i + 1) % len(vertices)):
                    continue
                signed_cross = (edge.conjugate() * (point - vertices[i])).imag()
                assert signed_cross > 0
        polygons[name] = {"angles": P_ANGLES if name == "P" else Q_ANGLES,
                          "labels": labels, "vertices": vertices}
    return polygons


def verify_torus():
    polygons = exact_polygons()
    face_names = ("P", "P", "Q")
    faces = [polygons[name] for name in face_names]
    darts = {(f, i) for f, face in enumerate(faces)
             for i in range(len(face["angles"]))}
    paired_darts = [dart for seam in SEAMS for dart in seam]
    assert set(paired_darts) == darts
    assert len(paired_darts) == len(darts)

    vertex_link = defaultdict(list)
    face_graph = defaultdict(set)
    for left, right in SEAMS:
        lf, li = left
        rf, ri = right
        assert faces[lf]["labels"][li] == faces[rf]["labels"][ri]
        face_graph[lf].add(rf)
        face_graph[rf].add(lf)
        left_ends = ((lf, li), (lf, (li + 1) % len(faces[lf]["angles"])))
        right_ends = ((rf, (ri + 1) % len(faces[rf]["angles"])), (rf, ri))
        for a, b in zip(left_ends, right_ends):
            vertex_link[a].append(b)
            vertex_link[b].append(a)

    assert all(len(vertex_link[corner]) == 2 for corner in darts)
    vertex_cycles = connected_components(vertex_link)
    assert len(vertex_cycles) == 6
    assert all(len(cycle) == 3 for cycle in vertex_cycles)
    assert all(sum(faces[f]["angles"][i] for f, i in cycle) == 360
               for cycle in vertex_cycles)
    assert len(SEAMS) == 9
    assert len(vertex_cycles) - len(SEAMS) + len(faces) == 0

    seen = {0}
    stack = [0]
    while stack:
        face = stack.pop()
        for neighbor in face_graph[face]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    assert seen == set(range(len(faces)))

    print("Exact shared length T = 2 cos(40°) - 2 cos(70°) > 0.")
    print("Exact strict-convex polygon checks passed for P and Q.")
    print("Verified 3-face torus: 9 seams, 6 flat vertex links, Euler characteristic 0.")
    for cycle in vertex_cycles:
        print(sorted(cycle))


verify_torus()
