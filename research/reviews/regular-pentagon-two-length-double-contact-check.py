"""Verify the case-0 double-pentagon seed with exact interval and fan tests."""
from functools import cache
from itertools import combinations
from sage.all import AA, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**i for i in range(20))
words = ((6,)*5, (5,9,4,8,9,5))
long = 1 + z**4 - z**6
assert AA(long) > 0 and long != 1
lengths = ((1,)*5, (1,long,1,1,1,long))


def native_polygon(word, sides):
    points = [K(0)]
    heading = 0
    for i, length in enumerate(sides):
        points.append(points[-1] + length*rays[heading])
        heading = (heading + 10 - word[(i+1) % len(word)]) % 20
    assert points.pop() == 0 and heading == 0
    return tuple(points)


native = tuple(native_polygon(w, s) for w, s in zip(words, lengths))


@cache
def sign(x):
    return int(AA(x).sign())


@cache
def wedge(a, b):
    value = a.conjugate()*b
    return (value-value.conjugate())/(2*z**5)


@cache
def edges(polygon):
    return tuple((v, w-v) for v, w in zip(polygon, polygon[1:]+polygon[:1]))


@cache
def bounds(polygon, axis):
    values = [wedge(axis, point) for point in polygon]
    return min(values, key=AA), max(values, key=AA)


@cache
def intersection_kind(first, second):
    # A positive-area intersection has strict projection overlap on all axes.
    touching = False
    for _, direction in edges(first) + edges(second):
        a,b = bounds(first, direction)
        c,d = bounds(second, direction)
        margin = min(sign(b-c), sign(d-a))
        if margin < 0:
            return -1
        touching |= margin == 0
    return 0 if touching else 1


@cache
def sectors(polygon, point):
    occupied = (1 << 20) - 1
    for origin, direction in edges(polygon):
        position = sign(wedge(direction, point-origin))
        if position < 0:
            return 0
        if position == 0:
            occupied &= sum(1 << j for j in range(20)
                            if sign(wedge(direction, rays[j]+rays[(j+1)%20])) > 0)
    return occupied


def gaps(patch, sites=None):
    if sites is None:
        sites = dict.fromkeys(point for face in patch for point in face)
    for point in sites:
        occupied = 0
        for face in patch:
            mask = sectors(face, point)
            assert occupied & mask == 0
            occupied |= mask
        for h in range(20):
            if occupied >> ((h-1)%20) & 1 and not (occupied >> h & 1):
                size = next(i for i in range(1,20) if occupied >> ((h+i)%20) & 1)
                yield point, h, size


def rotate(face, power, shift):
    return tuple(shift+rays[power%20]*point for point in face)


catalogue = {}
for face, word in zip(native, words):
    for oriented, angles in ((face, word), (tuple(v.conjugate() for v in face[::-1]), word[::-1])):
        for i, size in enumerate(angles):
            point = oriented[i]
            vector = oriented[(i+1)%len(oriented)]-point
            h, = (j for j in range(20) if wedge(rays[j],vector) == 0 and sign(vector/rays[j]) > 0)
            grounded = rotate(oriented, -h, -rays[-h]*point)
            assert sectors(grounded, K(0)) == (1 << size)-1
            catalogue.setdefault(size, {})[frozenset(grounded)] = grounded


@cache
def corner_sum(n):
    return n == 0 or any(a <= n and corner_sum(n-a) for a in catalogue)


def fans(patch, point, heading, size):
    if size == 0:
        yield ()
    for angle, poses in catalogue.items():
        if not corner_sum(size-angle):
            continue
        for face in poses.values():
            new = rotate(face, heading, point)
            if all(intersection_kind(new, old) <= 0 for old in patch):
                for rest in fans(patch+(new,), point, heading+angle, size-angle):
                    yield (new,)+rest


def exclude(patch, budget=1200):
    nodes = 0

    def visit(placed):
        nonlocal nodes
        nodes += 1
        assert nodes <= budget, "node budget exhausted"
        forced = [gap for gap in gaps(placed) if not corner_sum(gap[2]-10)]
        assert forced, "open leaf with no compulsory corner fan"
        if any(not corner_sum(gap[2]) for gap in forced):
            return
        gap = min(forced, key=lambda gap: (gap[2], gap[1]))
        for completion in fans(placed, *gap):
            visit(placed+completion)

    visit(patch)
    return nodes


pent, hexa = native
seed = (hexa, rotate(pent,17,hexa[3]), rotate(pent,19,hexa[4]))
assert seed[1][1] == hexa[2] and seed[2][1] == hexa[3]
assert all(intersection_kind(a,b) == 0 for a,b in combinations(seed,2))
assert list(gaps(seed, [hexa[2],hexa[3],hexa[4]])) == [
    (hexa[2],11,10), (hexa[4],5,5)]
right_fans = list(fans(seed, hexa[4], 5, 5))
assert len(right_fans) == 4
example = seed + (rotate(hexa,5,hexa[4]), rotate(pent,11,hexa[2]),
                  rotate(hexa,10,hexa[2]-rays[10]*hexa[2]))
assert all(intersection_kind(a,b) <= 0 for a,b in combinations(example,2))
assert not list(gaps(example, hexa[2:5]))
seed_midpoints = [(origin + direction/2) for face in seed for origin, direction in edges(face)]
q_midpoints = seed_midpoints[:len(hexa)]
exposed = [i for i, point in enumerate(q_midpoints) if list(gaps(example, [point]))]
assert exposed
assert any(intersection_kind(a,b) == -1 for a,b in combinations(example,2))

right_poses = {}
for corner, handedness, heading in ((0,1,5), (0,-1,10), (5,1,10), (5,-1,5)):
    oriented = hexa if handedness == 1 else tuple(v.conjugate() for v in hexa)
    face = rotate(oriented, heading, hexa[4]-rays[heading]*oriented[corner])
    right_poses[frozenset(face)] = (corner, handedness, heading)
assert {frozenset(fan[0]) for fan in right_fans} == set(right_poses)

counts = {}
for right_fan in right_fans:
    placed = seed+right_fan
    q2_gap, = gaps(placed, [hexa[2]])
    assert q2_gap == (hexa[2],11,10)
    compatible_corners = list(fans(placed, *q2_gap))
    keys = {frozenset(frozenset(face) for face in fan) for fan in compatible_corners}
    assert len(keys) == 20
    assert all(not list(gaps(placed+fan, hexa[2:5])) for fan in compatible_corners)
    for fan in compatible_corners:
        assert next(gaps(placed+fan, seed_midpoints), None) is not None, "possible collar"
    counts[right_poses[frozenset(right_fan[0])]] = exclude(placed)

print("Q4 poses: 4; simultaneous corner completions at Q2 per pose: 20", flush=True)
print("All 80 six-tile corner patches expose a seed side midpoint.")
print("The explicit example exposes Q side midpoints", exposed)
print("Compulsory-fan subtree sizes:", counts, "open leaves: 0", flush=True)
