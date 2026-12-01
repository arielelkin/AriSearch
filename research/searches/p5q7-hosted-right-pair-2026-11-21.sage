"""Exact metric and six-tile patch around a forced hosted right pair."""

from itertools import combinations, combinations_with_replacement

from sage.all import AA, QQbar, matrix, vector


root = QQbar.zeta(72)


def direction(angle):
    step, remainder = divmod(angle, 5)
    assert remainder == 0
    return root**step


middle = sum(direction(t) for t in (70, 140, 205))
a, b = -middle.real(), middle.imag()
column_0, column_6 = direction(-10), direction(260)
residual = 2*a - sum(direction(t) for t in (40, 90, 140, 220))
system = matrix(AA, [[column_0.real(), column_6.real()],
                     [column_0.imag(), column_6.imag()]])
q0, q6 = system.solve_right(vector(AA, [residual.real(), residual.imag()]))
assert 1 < q6 < b < a < 2*a < q0


def polygon(headings, lengths):
    edges = [direction(t)*length for t, length in zip(headings, lengths)]
    assert sum(edges) == 0
    vertices = [QQbar(0)]
    for edge in edges[:-1]:
        vertices.append(vertices[-1] + edge)
    for i, edge in enumerate(edges):
        for j, point in enumerate(vertices):
            if j not in (i, (i+1) % len(edges)):
                assert (edge.conjugate()*(point-vertices[i])).imag() > 0
    return vertices


p = polygon((0, 70, 140, 205, 270), (a, 1, 1, 1, b))
q = polygon((-10, 40, 90, 140, 180, 220, 260), (q0, 1, 1, 1, 2*a, 1, q6))
assert [values for values in combinations_with_replacement((90,110,115,130,140), 3)
        if sum(values) == 360] == [(90,130,140),(110,110,140),(115,115,130)]


def place(points, native_vertex, target, angle):
    turn = direction(angle)
    return [target + turn*(point-points[native_vertex]) for point in points]


tiles = (
    p,
    [-point.conjugate() for point in p],
    place(q, 4, a, 0),
    place(p, 2, a, 180),
    place(p, 2, -a, -30),
    place(q, 2, b*direction(90), -65),
)

# The first three pieces share a hosted right pair and a whole b seam.
assert tiles[0][0] == tiles[1][0] == (tiles[2][4]+tiles[2][5])/2
assert tiles[0][1] == tiles[2][4] == tiles[3][2]
assert tiles[1][1] == tiles[2][5] == tiles[4][2]
assert tiles[0][4] == tiles[1][4] == tiles[5][2]

# Each cap completes both rays at its intended endpoint.
assert tiles[3][1] == tiles[0][2]
assert tiles[3][3] == tiles[2][3]
assert tiles[4][1] == tiles[2][6]
assert tiles[4][3] == tiles[1][2]
assert tiles[5][1] == tiles[1][3]
assert tiles[5][3] == tiles[0][3]


def separating_axis(first, second):
    for polygon_vertices in (first, second):
        for i, point in enumerate(polygon_vertices):
            edge = (polygon_vertices[(i+1) % len(polygon_vertices)]-point).conjugate()
            a_projected = [(edge*point).imag() for point in first]
            b_projected = [(edge*point).imag() for point in second]
            if max(a_projected) <= min(b_projected) or max(b_projected) <= min(a_projected):
                return True
    return False


assert all(separating_axis(first, second) for first, second in combinations(tiles, 2))
print("Lengths a,b,q0,q6:", a, b, q0, q6)
print("Six exact placements, six matched endpoint rays, and 15 interior separations verified.")

repaired_residual = residual + (1-a)*direction(220)
repaired_s, repaired_t = system.solve_right(
    vector(AA, [repaired_residual.real(), repaired_residual.imag()]))
assert 0 < repaired_t < 1 < b < a < 2*a < repaired_s
q_repaired = polygon((-10, 40, 90, 140, 180, 220, 260),
                     (repaired_s, 1, 1, 1, 2*a, a, repaired_t))
repaired_tiles = (
    tiles[0], tiles[1], place(q_repaired, 4, a, 0), tiles[3],
    place(p, 1, -a, 40), place(q_repaired, 2, b*direction(90), -65),
)

assert repaired_tiles[3][1] == repaired_tiles[0][2]
assert repaired_tiles[3][2] == repaired_tiles[2][4] == repaired_tiles[0][1]
assert repaired_tiles[3][3] == repaired_tiles[2][3]
assert repaired_tiles[4][0] == repaired_tiles[2][6]
assert repaired_tiles[4][1] == repaired_tiles[2][5] == repaired_tiles[1][1]
assert repaired_tiles[4][2] == repaired_tiles[1][2]
assert repaired_tiles[5][1] == repaired_tiles[1][3]
assert repaired_tiles[5][2] == repaired_tiles[0][4] == repaired_tiles[1][4]
assert repaired_tiles[5][3] == repaired_tiles[0][3]
assert all(separating_axis(first, second) for first, second in combinations(repaired_tiles, 2))
print("Repaired s,t:", repaired_s, repaired_t)
print("The repaired six-tile patch also passes exact full ray and separation checks.")
