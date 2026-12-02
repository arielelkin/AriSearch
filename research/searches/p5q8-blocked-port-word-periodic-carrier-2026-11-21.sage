"""Verify the exact metric and flat torus for the blocked-port P5/Q8 word."""

from collections import Counter, defaultdict

from sage.all import AA, CyclotomicField, QQbar


field = CyclotomicField(36)
z = field.gen()
embed = field.hom([QQbar.zeta(36)])


def cross(left, right):
    value = left.conjugate() * right
    return (value - value.conjugate()) / (2 * z**9)


p_word = "tascr"
q_word = "styrstyr"
p_directions = [z**k for k in (0, 7, 14, 21, 28)]
q_directions = [z**k for k in (0, 4, 9, 14, 18, 22, 27, 32)]
lengths = {label: field(value) for label, value in zip("trsy", (1, 3, 2, 4))}

# Solve a*u + c*v = -known for the two missing P lengths by determinants.
known = sum(lengths[p_word[i]] * p_directions[i] for i in (0, 2, 4))
u, v = p_directions[1], p_directions[3]
lengths["a"] = cross(-known, v) / cross(u, v)
lengths["c"] = cross(u, -known) / cross(u, v)
assert len(set(lengths.values())) == 6
assert all(AA(embed(value)) > 0 for value in lengths.values())


def verify_polygon(word, directions):
    vertices = [field(0)]
    for label, direction in zip(word, directions):
        vertices.append(vertices[-1] + lengths[label] * direction)
    assert vertices.pop() == 0
    for i, direction in enumerate(directions):
        for j, vertex in enumerate(vertices):
            if j not in (i, (i + 1) % len(word)):
                assert AA(embed(cross(direction, vertex - vertices[i]))) > 0


verify_polygon(p_word, p_directions)
verify_polygon(q_word, q_directions)

# Faces 0 and 1 are P, face 2 is Q. Every seam reverses the CCW boundary.
seams = [
    ((0, 0), (2, 1)), ((1, 0), (2, 5)), ((0, 4), (2, 7)),
    ((1, 4), (2, 3)), ((0, 2), (2, 4)), ((1, 2), (2, 0)),
    ((0, 1), (1, 1)), ((0, 3), (1, 3)), ((2, 2), (2, 6)),
]
words = (p_word, p_word, q_word)
p_angles = (100, 110, 110, 110, 110)
angles = (p_angles, p_angles, (140, 140, 130, 130, 140, 140, 130, 130))
darts = {(f, i) for f, word in enumerate(words) for i in range(len(word))}
assert Counter(dart for seam in seams for dart in seam) == Counter(darts)

links = defaultdict(list)
adjacency = defaultdict(set)
for (f, i), (g, j) in seams:
    assert words[f][i] == words[g][j]
    adjacency[f].add(g)
    adjacency[g].add(f)
    for left, right in (
        ((f, i), (g, (j + 1) % len(words[g]))),
        ((f, (i + 1) % len(words[f])), (g, j)),
    ):
        links[left].append(right)
        links[right].append(left)


def component(graph, start):
    stack = [start]
    seen = {start}
    while stack:
        for neighbor in graph[stack.pop()]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return seen


assert component(adjacency, 0) == {0, 1, 2}
assert all(len(links[dart]) == 2 for dart in darts)
unseen = set(darts)
cycles = Counter()
while unseen:
    corners = component(links, min(unseen))
    unseen.difference_update(corners)
    assert len(corners) == 3 and sum(angles[f][i] for f, i in corners) == 360
    # Each corner records the two seam labels meeting there, in either order.
    cycles[tuple(sorted("".join(sorted((words[f][i-1], words[f][i])))
                        for f, i in corners))] += 1

assert cycles == {("cr", "cs", "rs"): 2, ("as", "at", "st"): 2, ("rt", "ry", "ty"): 2}
assert sum(cycles.values()) - len(seams) + len(words) == 0
print("Exact strict-convex metric and connected flat torus verified.")
for label in ("a", "c"):
    print(label, "=", lengths[label], "≈", AA(embed(lengths[label])))
print("Nine equal-length seams and six flat links, two of each endpoint cycle.")
