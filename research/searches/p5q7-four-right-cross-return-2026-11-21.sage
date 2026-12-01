"""Exact four-right cross fixtures, periodic certificate, and reflected port gate."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product

from sage.all import CyclotomicField, QQ, QQbar, matrix, vector


field = CyclotomicField(360)
z = field.gen()
embedding = field.hom([QQbar.zeta(360)], QQbar)
unit_i = z**90


def real(v):
    return (v+v.conjugate())/2


def imag(v):
    return (v-v.conjugate())/(2*unit_i)


def cross(x, y):
    return imag(x.conjugate()*y)


@lru_cache(maxsize=int(16000))
def sign(real_value):
    if not real_value:
        return 0
    return embedding(real_value).real().sign()


def directions(word):
    heading = 0
    result = [field(1)]
    for angle in word[1:]:
        heading += 180-angle
        result.append(z**heading)
    assert heading + 180 - word[0] == 360
    return result


def polygon(headings, lengths):
    assert all(sign(length) > 0 for length in lengths)
    sides = [length*heading for length, heading in zip(lengths, headings)]
    assert sum(sides) == 0
    corners = [field(0)]
    for side in sides[:-1]:
        corners.append(corners[-1]+side)
    for i, side in enumerate(sides):
        assert all(sign(cross(side, point-corners[i])) > 0
                   for j, point in enumerate(corners) if j not in (i, (i+1) % len(sides)))
    return corners


def triple_stars(left, right):
    return {word for word in combinations_with_replacement(sorted(set(left+right)), 3)
            if sum(word) == 360}


initial_p = (90, 105, 110, 110, 125)
initial_q = (150, 130, 110, 110, 110, 110)
initial_p_directions = directions(initial_p)
initial_q_directions = directions(initial_q)
flank = sum(initial_p_directions[2:4])
c = -(real(flank)+imag(flank))/(real(initial_p_directions[1])+imag(initial_p_directions[1]))
a = -(c*initial_p_directions[1]+flank)
assert -real(a) == imag(a)
a = real(a)
residual = -(c*(initial_q_directions[0]+initial_q_directions[5])+
             initial_q_directions[1]+initial_q_directions[2])
u, v = initial_q_directions[3:5]
denominator = cross(u, v)
d, e = cross(residual, v)/denominator, cross(u, residual)/denominator
polygon(initial_p_directions, (a, c, 1, 1, a))
polygon(initial_q_directions, (c, 1, 1, d, e, c))
assert all(length != 2*a for length in (a,c,1,d,e))
assert all(90 not in word for word in triple_stars(initial_p, initial_q))
assert not triple_stars(initial_q, initial_q)

first_q7 = (150,130,110,QQ(255)/2,QQ(255)/2,QQ(255)/2,QQ(255)/2)
assert triple_stars(initial_p, first_q7) == {
    (105,105,150),(105,125,130),(105,QQ(255)/2,QQ(255)/2),(110,125,125)}

residual_p = (90,107,110,120,113)
residual_q = (146,118,134,122,140,118,122)
assert triple_stars(residual_p, residual_q) == {
    (107,107,146),(107,113,140),(110,110,140),(113,113,134),(118,120,122),(120,120,120)}

P = (90, 110, 116, 113, 111)
Q_EQUAL_INDEX = (140, 131, 138, 123, 124, 121, 123)
Q_LITERAL_SWAP = (140, 131, 138, 123, 121, 124, 123)
Q_CROSS_INDEX = (140, 131, 138, 124, 121, 123, 123)
P_LABELS = ("a", "c", "m", "d", "a")
Q_LABELS = ("c", "d", "d", "v", "m", "v", "c")
STARS = {(110,110,140),(111,111,138),(113,116,131),(113,123,124),(116,121,123)}


def solve_metric(q_angles):
    p, q = directions(P), directions(q_angles)
    columns = ((p[0]+p[4], field(0)), (p[1], q[0]+q[6]),
               (p[2], q[4]), (field(0), q[3]+q[5]))
    matrix_rows = [tuple(part(col[i]) for col in columns) for i in range(2) for part in (real, imag)]
    rhs = vector(field, [-part(value) for value in (p[3], q[1]+q[2]) for part in (real, imag)])
    solution = matrix(field, matrix_rows).solve_right(rhs)
    return solution, p, q


for word in (Q_EQUAL_INDEX, Q_LITERAL_SWAP, Q_CROSS_INDEX):
    assert triple_stars(P, word) == STARS
    (a,c,m,v), p_directions, q_directions = solve_metric(word)
    if word == Q_LITERAL_SWAP:
        assert sign(a) < 0 and sign(m) < 0
        continue
    assert all(length != 2*a for length in (a,c,m,1,v))
    assert len({a,c,m,field(1),v}) == 5
    corners_p = polygon(p_directions, (a,c,m,1,a))
    corners_q = polygon(q_directions, (c,1,1,v,m,v,c))
    if word == Q_CROSS_INDEX:
        cross_fixture = (a, corners_p, corners_q)
    print("Exact positive metric", word, [embedding(x).real().n(20) for x in (a,c,m,v)])


def available_private_seams(q_angles):
    """Endpoint tests on all equal-v Q edge orientations."""
    p_corner_pairs = {(P[i], frozenset((P_LABELS[i-1], P_LABELS[i]))) for i in range(5)}
    matches = set()
    for i, j, reverse in product((3,5), (3,5), (False,True)):
        left = [(q_angles[i], Q_LABELS[i-1]), (q_angles[i+1], Q_LABELS[i+1])]
        right = [(q_angles[j], Q_LABELS[j-1]), (q_angles[j+1], Q_LABELS[j+1])]
        if reverse:
            right.reverse()
        if all((360-x-y, frozenset((s,t))) in p_corner_pairs for (x,s),(y,t) in zip(left,right)):
            matches.add((i,j,reverse))
    return matches


assert available_private_seams(Q_EQUAL_INDEX) == {(3,3,True),(5,5,True)}
assert available_private_seams(Q_CROSS_INDEX) == {(3,5,False),(5,3,False)}

seams = (
    ((0,0),(2,0)), ((1,0),(3,0)), ((0,4),(3,4)), ((1,4),(2,4)),
    ((2,1),(4,0)), ((0,1),(4,6)), ((3,1),(5,0)), ((1,1),(5,6)),
    ((3,3),(4,1)), ((0,3),(4,2)), ((2,3),(5,1)), ((1,3),(5,2)),
    ((2,2),(3,2)), ((4,3),(5,3)), ((4,5),(5,5)), ((0,2),(5,4)), ((1,2),(4,4)),
)
signs = (1,1,-1,-1,1,1)
angles = (P,)*4+(Q_EQUAL_INDEX,)*2
labels = (P_LABELS,)*4+(Q_LABELS,)*2
darts = {(f,i) for f, word in enumerate(angles) for i in range(len(word))}
paired = [dart for seam in seams for dart in seam]
assert set(paired) == darts and len(paired) == len(darts)
links, face_graph = defaultdict(list), defaultdict(list)
for (f,i),(g,j) in seams:
    assert labels[f][i] == labels[g][j]
    left = ((f,i),(f,(i+1)%len(angles[f])))
    right = ((g,j),(g,(j+1)%len(angles[g])))
    if signs[f] == signs[g]:
        right = right[::-1]
    for corner_a, corner_b in zip(left,right):
        links[corner_a].append(corner_b)
        links[corner_b].append(corner_a)
    face_graph[f].append(g)
    face_graph[g].append(f)


def component(graph, root):
    seen, stack = {root}, [root]
    while stack:
        for neighbor in graph[stack.pop()]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return seen


assert component(face_graph,0) == set(range(6))
assert all(len(links[dart]) == 2 for dart in darts)
counts = {3:0,4:0}
pending = set(darts)
while pending:
    link = component(links, min(pending))
    assert sum(angles[f][i] for f,i in link) == 360
    counts[len(link)] += 1
    pending.difference_update(link)
assert counts == {3:10,4:1} and sum(counts.values())-len(seams)+len(angles) == 0
print("Exact six-face torus for the same-index family verified.")


def separate(first, second):
    for polygon in (first, second):
        for i, start in enumerate(polygon):
            axis = polygon[(i+1) % len(polygon)]-start
            x = [cross(axis, p) for p in first]
            y = [cross(axis, p) for p in second]
            if all(sign(b-a) >= 0 for a,b in product(x,y)):
                return True
            if all(sign(a-b) >= 0 for a,b in product(x,y)):
                return True
    return False


a, corners_p, corners_q = cross_fixture
seeds = []
for quadrant in range(4):
    base = corners_p if quadrant % 2 == 0 else [unit_i*p.conjugate() for p in corners_p]
    seeds.append([unit_i**quadrant*p for p in base])
assert all(separate(x,y) for x,y in combinations(seeds,2))
ports = []
port_maps = []
for direction in range(4):
    anchor = a*unit_i**direction
    root_ray = []
    for root_tile in (seeds[direction-1],seeds[direction]):
        vertex = root_tile.index(anchor)
        assert vertex == (1 if direction % 2 == 0 else 4)
        other = 2 if vertex == 1 else 3
        root_ray.append(root_tile[other]-anchor)
    native_vertex = 0 if direction % 2 == 0 else 2
    orientations = []
    maps = []
    for reflected, swap in product((False,True), repeat=2):
        base = [p.conjugate() for p in corners_q] if reflected else corners_q
        wings = [base[(native_vertex+1) % 7]-base[native_vertex],
                 base[native_vertex-1]-base[native_vertex]]
        if swap:
            wings.reverse()
        factor = root_ray[0]/wings[0]
        if factor*wings[1] != root_ray[1]:
            continue
        assert factor*factor.conjugate() == 1
        placed = [anchor+factor*(p-base[native_vertex]) for p in base]
        if all(separate(placed, root_tile) for root_tile in seeds):
            orientations.append(placed)
            maps.append((placed, factor, reflected))
    ports.append(orientations)
    port_maps.append(maps)
accepted = [tiles for tiles in product(*ports)
            if all(separate(x,y) for x,y in combinations(tiles,2))]
assert list(map(len, ports)) == [2, 2, 2, 2] and len(accepted) == 16
print("Cross-index four-port orientation counts", list(map(len,ports)),
      "simultaneous eight-tile patches", len(accepted))


# Continue across one specific Q joining an A port to a C port. The
# common chain axis is a necessary consequence of disjoint QQ chains.
factor = (corners_q[4]-corners_q[3])/(corners_q[6]-corners_q[5]).conjugate()
shift = corners_q[3]-factor*corners_q[5].conjugate()
glide = shift+factor*shift.conjugate()
assert glide != 0


def linear_map(value, factor, reflected):
    return factor*(value.conjugate() if reflected else value)


east, east_factor, east_reflected = port_maps[0][0]
chain_axis = linear_map(glide, east_factor, east_reflected)
selected = [
    [placed for placed, factor, reflected in options
     if cross(chain_axis, linear_map(glide, factor, reflected)) == 0]
    for options in port_maps
]
assert list(map(len,selected)) == [1,1,1,1]
canonical = seeds + [options[0] for options in selected]
# The C-port direction from the Q vertex to the cross center is 340°.
offset = east[2] + linear_map(a*z**340, east_factor, east_reflected)
second = [[point+offset for point in tile] for tile in canonical]
assert any(len(tile) == len(east) and all(p in east for p in tile) for tile in second)
def coincident(first, last):
    return len(first) == len(last) and all(p in last for p in first)


assert all(coincident(first,last) or separate(first,last) for first,last in product(canonical,second))
overlap = sum(coincident(first,last) for first,last in product(canonical,second))
assert overlap == 2
assert cross(offset, chain_axis) == 0
assert (offset/chain_axis).is_rational()
print("Single aligned two-cross patch has disjoint interiors and", 16-overlap, "distinct tiles.")
print("Parallel center spacing and chain period:", cross(offset, chain_axis) == 0)
print("Exact ratio if parallel:", (offset/chain_axis).is_rational())
