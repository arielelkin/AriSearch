"""Check the exact four- and eight-face carriers for the pentagon/heptagon palette."""

from collections import defaultdict


P_ANGLES = (1008, 1152, 1152, 1080, 1008)
Q_ANGLES = (1296, 1224, 1296, 1296, 1296, 1296, 1296)
ALTERNATE_P_ANGLES = (1008, 1152, 1152, 1008, 1080)
ALTERNATE_Q_ANGLES = (1296, 1296, 1296, 1224, 1296, 1296, 1296)
P_LENGTHS = ("X", "R", "Z", "Y", "W")
FIRST_Q_LENGTHS = ("Z", "U", "Y", "U", "W", "V", "X")
SECOND_Q_LENGTHS = ("Z", "U", "Y", "L", "W", "V", "X")

# Each pair lists a face and its outgoing native edge at each end of the seam.
FIRST_SEAMS = (
    ((0, 1), (1, 1)), ((2, 1), (3, 1)),
    ((0, 0), (6, 6)), ((1, 0), (7, 6)), ((2, 0), (4, 6)), ((3, 0), (5, 6)),
    ((0, 3), (4, 2)), ((1, 3), (5, 2)), ((2, 3), (6, 2)), ((3, 3), (7, 2)),
    ((0, 2), (7, 0)), ((1, 2), (6, 0)), ((2, 2), (5, 0)), ((3, 2), (4, 0)),
    ((0, 4), (7, 4)), ((1, 4), (6, 4)), ((2, 4), (5, 4)), ((3, 4), (4, 4)),
    ((4, 1), (7, 3)), ((5, 1), (6, 3)), ((6, 1), (5, 3)), ((7, 1), (4, 3)),
    ((4, 5), (5, 5)), ((6, 5), (7, 5)),
)

SECOND_SEAMS = (
    ((0, 1), (1, 1)),
    ((2, 1), (3, 1)), ((2, 3), (3, 3)), ((2, 5), (3, 5)),
    ((0, 0), (2, 6)), ((1, 0), (3, 6)),
    ((0, 2), (3, 0)), ((1, 2), (2, 0)),
    ((0, 3), (2, 2)), ((1, 3), (3, 2)),
    ((0, 4), (3, 4)), ((1, 4), (2, 4)),
)


def component(graph, start):
    remaining = [start]
    seen = {start}
    while remaining:
        for neighbor in graph[remaining.pop()]:
            if neighbor not in seen:
                remaining.append(neighbor)
                seen.add(neighbor)
    return seen


def verify(p_angles, q_angles, q_lengths, orientation, seams):
    copies = len(orientation) // 2
    angles = (p_angles,) * copies + (q_angles,) * copies
    lengths = (P_LENGTHS,) * copies + (q_lengths,) * copies
    darts = {(face, i) for face, word in enumerate(angles) for i in range(len(word))}
    paired = [dart for seam in seams for dart in seam]
    assert set(paired) == darts and len(paired) == len(darts)

    vertex_link = defaultdict(list)
    face_graph = defaultdict(list)
    for left, right in seams:
        lf, li = left
        rf, ri = right
        assert lengths[lf][li] == lengths[rf][ri]
        face_graph[lf].append(rf)
        face_graph[rf].append(lf)

        left_vertices = (left, (lf, (li + 1) % len(angles[lf])))
        right_vertices = (right, (rf, (ri + 1) % len(angles[rf])))
        # Opposite native polygon parities reverse whether native indices
        # agree along a seam that reverses induced boundary orientation.
        if orientation[lf] == orientation[rf]:
            right_vertices = right_vertices[::-1]
        for u, v in zip(left_vertices, right_vertices):
            vertex_link[u].append(v)
            vertex_link[v].append(u)

    assert component(face_graph, 0) == set(range(len(angles)))
    assert all(len(vertex_link[dart]) == 2 for dart in darts)
    remaining = set(darts)
    vertices = []
    while remaining:
        corners = component(vertex_link, min(remaining))
        assert len(corners) == 3
        assert sum(angles[face][i] for face, i in corners) == 3600
        vertices.append(sorted(corners))
        remaining.difference_update(corners)
    assert len(vertices) - len(seams) + len(angles) == 0
    return vertices


def verify_alternate_metric():
    """Construct the listed alternate P and Q coordinates in an exact field."""
    from sage.all import AA, QQ, QQbar, matrix, vector

    root = QQbar.zeta(50)

    def directions(angles):
        exponents = [0]
        for angle in angles[1:]:
            turn, remainder = divmod(1800 - angle, 72)
            assert remainder == 0
            exponents.append(exponents[-1] + turn)
        directions = [root**exponent for exponent in exponents]
        return [vector(AA, [v.real(), v.imag()]) for v in directions]

    p = directions(ALTERNATE_P_ANGLES)
    q = directions(ALTERNATE_Q_ANGLES)
    x, z, y, v = QQ(1), QQ(19) / 20, QQ(101) / 100, QQ(1) / 10
    r, w = matrix(AA, [p[1], p[4]]).transpose().solve_right(
        -(x * p[0] + z * p[2] + y * p[3]))
    u, ell = matrix(AA, [q[1], q[3]]).transpose().solve_right(
        -(z * q[0] + y * q[2] + w * q[4] + v * q[5] + x * q[6]))
    for basis, values in ((p, (x, r, z, y, w)), (q, (z, u, y, ell, w, v, x))):
        origin = vector(AA, [0, 0])
        assert all(value > 0 for value in values)
        vertices = [origin]
        for edge, value in zip(basis, values):
            vertices.append(vertices[-1] + edge * value)
        assert vertices.pop() == origin
        for i, start in enumerate(vertices):
            j = (i + 1) % len(vertices)
            dx, dy = vertices[j] - start
            for k, point in enumerate(vertices):
                if k not in (i, j):
                    px, py = point - start
                    assert dx * py - dy * px > 0
    return r, w, u, ell


if __name__ == "__main__":
    carriers = (
        (P_ANGLES, Q_ANGLES, FIRST_Q_LENGTHS, (1, 1, -1, -1, 1, 1, -1, -1), FIRST_SEAMS),
        (P_ANGLES, Q_ANGLES, SECOND_Q_LENGTHS, (1, 1, -1, -1), SECOND_SEAMS),
        (ALTERNATE_P_ANGLES, ALTERNATE_Q_ANGLES, SECOND_Q_LENGTHS, (1, 1, -1, -1), SECOND_SEAMS),
    )
    for p_angles, q_angles, q_lengths, orientation, seams in carriers:
        vertices = verify(p_angles, q_angles, q_lengths, orientation, seams)
        print(f"Verified carrier: {len(orientation)} faces, {len(seams)} seams,"
              f" {len(vertices)} flat vertex links.")
        for cycle in vertices:
            print(cycle)
    print("Exact alternate metric R,W,U,L:", verify_alternate_metric())
