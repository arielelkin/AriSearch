"""Exact metric and axis matching for the intrinsic tile-crossing height."""

from itertools import product

from sage.all import QQbar


z = QQbar.zeta(36)
P = (4, 11, 18, 25, 32)
Q = (0, 4, 9, 14, 18, 22, 27, 32)
L, R, V = 1 / (z**4).imag(), 1 / (z**7).imag(), QQbar(1)
T = 2 * (L * (z**4).real() - R * (z**7).real())
assert 0 < V < R < L < T


def check_polygon(directions, lengths, expected_heights):
    edges = tuple(length * z**direction for direction, length in zip(directions, lengths))
    assert sum(edges) == 0
    assert tuple(edge.imag() for edge in edges) == expected_heights
    corners = [QQbar(0)]
    for edge in edges[:-1]:
        corners.append(corners[-1] + edge)
    for i, edge in enumerate(edges):
        for j, corner in enumerate(corners):
            if j not in (i, (i + 1) % len(corners)):
                assert (edge.conjugate() * (corner - corners[i])).imag() > 0
    return corners


p_vertices = check_polygon(P, (L, R, T, R, L), (1, 1, 0, -1, -1))
q_vertices = check_polygon(Q, (T, L, V, L, T, L, V, L), (0, 1, 1, 1, 0, -1, -1, -1))
axis_p = P[2]
axis_q = Q[0]

# Native directions are in 10° units. A seam with reversed native endpoints
# uses an orientation-preserving relative placement. The other choice is
# reflected, so its edge-to-axis angle changes sign.
def aligned(left_heading, right_heading, left_axis, right_axis, reversed_ends):
    right_offset = right_axis - right_heading
    if not reversed_ends:
        right_offset = -right_offset
    return (left_axis - left_heading - right_offset) % 18 == 0


for left, right in product((1, 3), repeat=2):
    assert aligned(P[left], P[right], axis_p, axis_p, left == right)

for left, right in product((0, 4), (1, 3, 5, 7)):
    reversed_ends = (left == 0) == (right in (1, 5))
    assert aligned(P[left], Q[right], axis_p, axis_q, reversed_ends)

for left, right, reversed_ends in product((2, 6), (2, 6), (False, True)):
    assert aligned(Q[left], Q[right], axis_q, axis_q, reversed_ends)

for right, reversed_ends in product((0, 4), (False, True)):
    assert aligned(P[2], Q[right], axis_p, axis_q, reversed_ends)

assert all(any(point == T - corner.conjugate() for point in q_vertices)
           for corner in q_vertices)
assert all(any(point == corner.conjugate() + 3*z**9 for point in q_vertices)
           for corner in q_vertices)
assert all(any(point == -corner.conjugate() for point in p_vertices)
           for corner in p_vertices)
assert q_vertices[2] - q_vertices[7] == T + 2*L*(z**4).real()
print("Exact strict support, integral height increments, axis matching and Q width verified.")
