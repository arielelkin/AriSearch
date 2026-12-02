"""Enumerate the two seam-end continuations of the second two-length Q1 star."""
import argparse
import json
from functools import cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import runpy

from sage.all import AA, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**h for h in range(20))
words = ((6,)*5, (5, 9, 4, 9, 5, 8))
b = (2*z + z**3 + z**5 - 3*z**7)/5
assert 0 < AA(b) < 1
lengths = ((1,)*5, (1, b, b, 1, b, b))
headings = ((0, 4, 8, 12, 16), (0, 1, 7, 8, 13, 15))
full = (1 << 20) - 1
halfplanes = tuple(sum(1 << ((h+j) % 20) for j in range(10)) for h in range(20))


def polygon(word, sides, hs):
    vertices = [K(0)]
    for length, h in zip(sides, hs):
        vertices.append(vertices[-1] + length*rays[h])
    assert vertices.pop() == 0
    assert tuple((hs[i-1]+10-h) % 20 for i, h in enumerate(hs)) == word
    return tuple(vertices)


native = tuple(polygon(*data) for data in zip(words, lengths, headings))
P, Q = native


@cache
def sign(value):
    return int(AA(value).sign())


@cache
def cross(a, b):
    c = a.conjugate()*b
    return (c-c.conjugate())/(2*z**5)


@cache
def side(h, displacement):
    return sign(cross(rays[h], displacement))


@cache
def face(pose):
    t, hand, rotation, shift = pose
    vertices = native[t]
    if hand == -1:
        vertices = tuple(v.conjugate() for v in vertices)
    return tuple(shift+rays[rotation]*v for v in vertices)


@cache
def edge_data(pose):
    t, hand, rotation, _ = pose
    vs = face(pose)
    return tuple((vs[i if hand == 1 else (i+1) % len(vs)],
                  (rotation + (h if hand == 1 else 10-h)) % 20)
                 for i,h in enumerate(headings[t]))


@cache
def key(pose):
    return frozenset(face(pose))


@cache
def mask(pose, point):
    """Use every active supporting edge, including relative edge interiors."""
    occupied = full
    for origin,h in edge_data(pose):
        value = side(h, point-origin)
        if value < 0:
            return 0
        if value == 0:
            occupied &= halfplanes[h]
    return occupied


@cache
def heading(direction):
    return next(h for h in range(20)
                if cross(rays[h], direction) == 0 and sign(direction/rays[h]) > 0)


@cache
def incidence_mask(pose, point):
    """Independent vertex/relative-edge-interior calculation for a packing."""
    vs = face(pose)
    if point in vs:
        i = vs.index(point)
        _, hand, _, _ = pose
        h = heading(vs[(i+hand) % len(vs)]-point)
        size = (heading(vs[(i-hand) % len(vs)]-point)-h) % 20
    else:
        for i,v in enumerate(vs):
            w = vs[(i+pose[1]) % len(vs)]
            edge = w-v
            if cross(edge, point-v) == 0:
                position = (point-v)/edge
                if sign(position) > 0 and sign(1-position) > 0:
                    h, size = heading(edge), 10
                    break
        else:
            return 0
    return sum(1 << ((h+j) % 20) for j in range(size))


def gaps(patch, points, incidence=mask):
    for point in points:
        occupied = 0
        for pose in patch:
            part = incidence(pose, point)
            assert not (occupied & part)
            occupied |= part
        assert occupied
        for h in range(20):
            if occupied >> ((h-1) % 20) & 1 and not (occupied >> h & 1):
                size = next(i for i in range(1,20) if occupied >> ((h+i) % 20) & 1)
                yield point, h, size


@cache
def separated(p, q):
    return any(all(side(h, w-v) <= 0 for w in face(other))
               for pose,other in ((p,q), (q,p)) for v,h in edge_data(pose))


@cache
def projection(pose, h):
    coordinates = tuple(cross(rays[h], w) for w in face(pose))
    return min(coordinates, key=AA), max(coordinates, key=AA)


@cache
def projection_separated(p, q):
    axes = {(h % 10) for pose in (p,q) for _,h in edge_data(pose)}
    for h in axes:
        a, b = projection(p, h)
        c, d = projection(q, h)
        if sign(b-c) <= 0 or sign(d-a) <= 0:
            return True
    return False


angles = tuple(sorted(set(words[0]+words[1])))
# Independent unordered test of all corner sums within one turn.
corner_totals = {sum(parts) for k in range(6)
                 for parts in combinations_with_replacement(angles, k)}


@cache
def orders(size):
    if size == 0:
        return ((),)
    return tuple((a,)+rest for a in angles if a <= size for rest in orders(size-a))


def corner_poses(point, ray, angle, reverse, labelled):
    seen = set()
    for t,word in enumerate(words):
        for i,a in enumerate(word):
            if a != angle:
                continue
            for hand in (1, -1):
                v = native[t][i]
                if reverse:
                    hs = headings[t]
                    high = hs[i-1]+10 if hand == 1 else -hs[i]
                    rotation = (ray-high) % 20
                else:
                    adjacent = native[t][(i+hand) % len(word)]-v
                    low = heading(adjacent if hand == 1 else adjacent.conjugate())
                    rotation = (ray-low) % 20
                w = v if hand == 1 else v.conjugate()
                pose = (t, hand, rotation, point-rays[rotation]*w)
                identity = (i, hand) if labelled and t == 1 else key(pose)
                if identity not in seen:
                    seen.add(identity)
                    yield (i, pose)


def fans(patch, point, h, order, reverse=False, labelled=False):
    if not order:
        yield ()
        return
    angle = order[-1] if reverse else order[0]
    check = projection_separated if reverse else separated
    for label,pose in corner_poses(point, h, angle, reverse, labelled):
        if all(check(pose, other) for other in patch):
            if reverse:
                for rest in fans(patch+(pose,), point, h-angle, order[:-1], True, labelled):
                    yield rest+((label, pose),)
            else:
                for rest in fans(patch+(pose,), point, h+angle, order[1:], labelled=labelled):
                    yield ((label, pose),)+rest


def encode(pose):
    t, hand, rotation, shift = pose
    return [t, hand, rotation, str(shift)]


def gap_record(gap):
    v,h,n = gap
    return [str(v), h, n]


def encode_gaps(patch, points):
    first = tuple(gaps(patch, points))
    assert first == tuple(gaps(patch, points, incidence_mask))
    return list(map(gap_record, first))


def search(seed, budget, depth):
    """Branch on complete compulsory fans, retaining the first unresolved leaf."""
    stats = dict(nodes=0, angle_dead=0, empty_fan=0, open=0, capped=0, max_tiles=0)
    restart = None
    deepest = seed
    terminal_angles = []

    def visit(patch):
        nonlocal restart, deepest
        if stats["nodes"] == budget or len(patch) > depth:
            stats["capped"] += 1
            if restart is None:
                restart = patch
            return
        stats["nodes"] += 1
        stats["max_tiles"] = max(stats["max_tiles"], len(patch))
        if len(patch) > len(deepest):
            deepest = patch
        points = tuple(dict.fromkeys(v for pose in patch for v in face(pose)))
        vacancies = tuple(gaps(patch, points))
        assert vacancies == tuple(gaps(patch, points, incidence_mask))
        forced = tuple(gap for gap in vacancies if not orders(gap[2]-10))
        dead = tuple(gap for gap in forced if not orders(gap[2]))
        assert dead == tuple(gap for gap in vacancies
                             if gap[2] not in corner_totals and gap[2]-10 not in corner_totals)
        if dead:
            stats["angle_dead"] += 1
            terminal_angles.append(dict(patch=list(map(encode,patch)), gap=gap_record(dead[0])))
            return
        if not forced:
            stats["open"] += 1
            if restart is None:
                restart = patch
            return
        point,h,n = min(forced, key=lambda gap: (gap[2], str(gap[0]), gap[1]))
        first = {}
        second = set()
        for order in orders(n):
            for fan in fans(patch, point, h, order):
                poses = tuple(pose for _,pose in fan)
                first[tuple(map(key,poses))] = poses
            for fan in fans(patch, point, h+n, order, True):
                second.add(tuple(key(pose) for _,pose in fan))
        assert set(first) == second
        if not first:
            stats["empty_fan"] += 1
        for extension in first.values():
            visit(patch+extension)

    visit(seed)
    stats["largest_patch"] = list(map(encode, deepest))
    stats["angular_leaves"] = terminal_angles
    if restart is not None:
        stats["first_open_or_capped_patch"] = list(map(encode, restart))
    return stats


def run(budget, depth):
    for t,vertices in enumerate(native):
        for i,h in enumerate(headings[t]):
            adjacent = {i, (i+1) % len(vertices)}
            assert all(side(h, v-vertices[i]) > 0
                       for j,v in enumerate(vertices) if j not in adjacent)
    root = (1, 1, 0, K(0))
    point,h,n = next(gaps((root,), (Q[1],)))
    assert (point,h,n) == (Q[1],10,11)
    assert orders(1) == () and set(orders(11)) == {(5,6), (6,5)}
    assert tuple(Q[4] + rays[18]*v.conjugate() for v in Q) == tuple(
        Q[(4-i) % 6] for i in range(6))
    results = {}
    base_stars = []
    distinct_searches = {}

    for order in ((5,6), (6,5)):
        first = tuple(fans((root,), point, h, order, labelled=True))
        second = tuple(fans((root,), point, h+n, order, True, True))
        assert len(first) == len(second) == 4
        keyed = {tuple(key(p) for _,p in fan) for fan in first}
        assert len(keyed) == 2
        assert set(first) == set(second)
        assert keyed == {tuple(key(p) for _,p in fan) for fan in second}
        for fan in first:
            seed = (root,)+tuple(p for _,p in fan)
            assert not encode_gaps(seed, (Q[1],))
            assert all(separated(p,q) and projection_separated(p,q) for p,q in combinations(seed,2))
            if order == (6,5):
                # Apply the half-turn x -> 1-x to the predecessor (P, 1-Q).
                assert key(seed[1]) == frozenset(1-v for v in P)
                base_stars.append(list(map(encode, seed)))
                continue
            q_corner, other = fan[0]
            p_pose = seed[2]
            assert key(p_pose) == key((0, 1, 15, Q[1]))
            assert sign((face(p_pose)[4]-Q[2])/rays[1]) > 0
            far_unit = (Q[0], face(other)[(q_corner+other[1]) % 6])
            far_short = (Q[2], face(p_pose)[4])
            sites = tuple(dict.fromkeys(far_unit+far_short))
            assert mask(p_pose,Q[2]).bit_count() == 10
            label = f"{q_corner},{other[1]:+d}"
            endpoints = encode_gaps(seed, sites)
            print(label, "endpoint gaps", endpoints, flush=True)
            patch_key = tuple(map(key,seed))
            if patch_key in distinct_searches:
                results[label] = dict(seed=list(map(encode,seed)), endpoint_gaps=endpoints,
                                      duplicate_of=distinct_searches[patch_key])
                continue
            distinct_searches[patch_key] = label
            unit_flank = heading(face(other)[(q_corner+other[1]) % 6]-Q[1])
            assert unit_flank == 10
            right_short_tip = face(other)[5]
            flank = heading(right_short_tip-Q[1])
            assert right_short_tip == Q[1]+b*rays[flank]
            long_neighbor = p_pose if flank == 15 else root
            assert flank in (10,15)
            assert mask(other,right_short_tip).bit_count() == 8
            assert mask(long_neighbor,right_short_tip).bit_count() == 10
            dead_gap, = encode_gaps(seed,(right_short_tip,))
            assert dead_gap == [str(right_short_tip), 13 if flank == 15 else 10, 2]
            both_filled = []
            if flank == 15:
                end0, = tuple(gaps(seed, (Q[0],)))
                end2, = tuple(gaps(seed, (Q[2],)))
                assert end0[2] == end2[2] == 6
                for ((_,first_p),) in fans(seed, end0[0], end0[1], (6,)):
                    for ((_,second_p),) in fans(seed+(first_p,), end2[0], end2[1], (6,)):
                        filled = seed+(first_p, second_p)
                        assert all(projection_separated(p,q) for p,q in combinations(filled,2))
                        assert not encode_gaps(filled, (Q[0], Q[1], Q[2]))
                        assert encode_gaps(filled,(right_short_tip,)) == [dead_gap]
                        exposed = []
                        for i,v in enumerate(Q):
                            midpoint = (v+Q[(i+1) % 6])/2
                            if encode_gaps(filled,(midpoint,)):
                                exposed.append(i)
                        assert exposed
                        both_filled.append(dict(patch=list(map(encode,filled)),
                                                tip_gaps=encode_gaps(filled,(far_short[1],)),
                                                exposed_root_side_midpoints=exposed))
            result = search(seed, budget, depth)
            results[label] = dict(seed=list(map(encode,seed)), endpoint_gaps=endpoints,
                                  short_flank_dead_gap=dead_gap,
                                  simultaneous_endpoint_patches=both_filled,
                                  compulsory_search=result)
            print(label, "joint endpoint patches", len(both_filled), flush=True)
            print(label, {k:v for k,v in result.items() if isinstance(v,int)}, flush=True)

    assert set(results) == {"0,+1","0,-1","4,+1","4,-1"}
    base = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                             "reviews/regular-pentagon-two-length-crown-full-fans.py"))
    previous_word, previous_codes, previous_b = base["cases"][1]
    previous_P = base["polygon"](words[0], lengths[0])
    previous_Q = base["polygon"](previous_word, tuple(previous_b if c else 1 for c in previous_codes))
    assert previous_P == P and previous_Q == Q and previous_b == b
    prior_seed = (previous_P, tuple(previous_P[1]-v for v in previous_Q))
    rebuilt_seed = (root, (0,1,10,Q[1]))
    assert {frozenset(1-v for v in tile) for tile in prior_seed} == set(map(key,rebuilt_seed))
    base_nodes = base["proof"](base["cases"][1], 1)
    assert base_nodes == 19
    base_rebuild = search(rebuilt_seed, budget, depth)
    print("base replay", base_nodes,
          {k:v for k,v in base_rebuild.items() if isinstance(v,int)}, flush=True)
    return dict(budget_per_seed=budget, tile_cap=depth,
                base_stars=base_stars, predecessor_nodes=base_nodes, base_rebuild=base_rebuild,
                short_side_stars=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, default=1200)
    parser.add_argument("--tile-cap", type=int, default=32)
    parser.add_argument("--certificate", type=Path)
    parser.add_argument("--write-certificate", action="store_true")
    args = parser.parse_args()
    report = run(args.budget, args.tile_cap)
    if args.certificate:
        if args.write_certificate:
            with args.certificate.open("x") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
        else:
            assert report == json.loads(args.certificate.read_text())
