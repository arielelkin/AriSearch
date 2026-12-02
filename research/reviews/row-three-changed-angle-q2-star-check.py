"""Exact native replay of the full-seam Q2 star and its endpoint fills."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product

from sage.all import AA, QQ, CyclotomicField, ZZ
from sage.version import version

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**h for h in range(20))
all_sectors = frozenset(range(20))
headings = {"P": (0, 4, 8, 12, 16), "Q": (0, 4, 5, 7, 13, 15)}


def det(u, v):
    cross = u.conjugate() * v
    return (cross - cross.conjugate()) / (2 * z**5)


@lru_cache(maxsize=131072)
def sign(x):
    return AA(x).sign()


def edges(vertices):
    return zip(vertices, vertices[1:] + vertices[:1])


def walk(lengths, directions):
    vertices = [K(0)]
    for length, h in zip(lengths, directions):
        assert sign(length) > 0
        vertices.append(vertices[-1] + length * rays[h])
    assert vertices.pop() == 0
    vertices = tuple(vertices)
    assert all(sign(det(b-a, p-a)) > 0 for a, b in edges(vertices)
               for p in vertices if p not in (a, b))
    return vertices


def sample():
    phi = z**2 + z**(-2)
    delta = QQ(1) / 1000
    g, d = 1 + phi * delta, 1 + phi * delta
    a, u, v = 1 + g*z**5 + z**7, z**4 + z**15, z**13
    b, c = -det(a, v) / det(u, v), -det(u, a) / det(u, v)
    assert all(sign(y-x) > 0 for x, y in zip((1-delta, K(1), g, c), (K(1), g, c, b)))
    assert all(sign(x) > 0 for x in (2-g, c-2, c+1-b))
    return {"P": walk((1, 1, g, 1-delta, d), headings["P"]),
            "Q": walk((1, b, g, 1, c, b), headings["Q"])}


NATIVE = sample()


def wedge(start, size):
    return frozenset((start+i) % 20 for i in range(size))


@lru_cache(maxsize=None)
def place(kind, vertex, reflected, start, point):
    native = NATIVE[kind]
    n = len(native)
    forward = (vertex-1 if reflected else vertex+1) % n
    backward = (vertex+1 if reflected else vertex-1) % n
    diffs = tuple(w-native[vertex] for w in native)
    if reflected:
        diffs = tuple(w.conjugate() for w in diffs)
    old = next(j for j, ray in enumerate(rays)
               if det(ray, diffs[forward]) == 0 and sign(diffs[forward]/ray) > 0)
    turn = (start-old) % 20
    vertices = tuple(point+rays[turn]*w for w in diffs)
    ccw = vertices[::-1] if reflected else vertices
    return ccw, vertices[forward], vertices[backward], turn


@lru_cache(maxsize=None)
def separate(f, g):
    return any(all(sign(det(b-a, p-a)) <= 0 for p in other)
               for face, other in ((f, g), (g, f)) for a, b in edges(face))


@lru_cache(maxsize=None)
def tangent(face, point):
    active = []
    for a, b in edges(face):
        side = sign(det(b-a, point-a))
        if side < 0:
            return frozenset()
        if side == 0:
            active.append(b-a)
    return frozenset(j for j in all_sectors
                     if all(sign(det(u, rays[j]+rays[(j+1) % 20])) > 0 for u in active))


def vacancies(faces, point):
    parts = [tangent(f, point) for f in faces]
    total = frozenset().union(*parts)
    assert len(total) == sum(map(len, parts))
    return all_sectors - total


def repr_gaps(missing):
    if missing == all_sectors:
        return ((0, 20),)
    return tuple((start, next(k for k in range(1, 20) if (start+k) % 20 not in missing))
                 for start in sorted(missing) if (start-1) % 20 not in missing)


def disk(faces, point, radius):
    assert not vacancies(faces, point)
    for face in faces:
        if tangent(face, point):
            for a, b in edges(face):
                height = det(b-a, point-a)
                if height:
                    assert sign(height**2 - radius**2*(b-a)*(b-a).conjugate()) > 0


def options(point, start, size):
    for kind, native in NATIVE.items():
        for vertex, hand in product(range(len(native)), (False, True)):
            label = kind + str(vertex) + ("R" if hand else "D")
            face, first, last, rot = place(kind, vertex, hand, start, point)
            if tangent(face, point) == wedge(start, size):
                yield label, face, (first, last), rot


def first_joint(point, left, right, ray):
    """First outer endpoint and exact ordering on a shared ray."""
    f, p = left
    g, q = right
    for end in (p, q):
        assert det(rays[ray], end-point) == 0
        assert sign((end-point)/rays[ray]) > 0
    order = sign((q-p)/rays[ray])
    end = p if order >= 0 else q
    a, b = tangent(f, end), tangent(g, end)
    assert a and b
    free = repr_gaps(all_sectors - (a | b))
    return order, end, len(a), len(b), free, bool(a & b)


def shared_results(point, start, size, chain, flanks):
    left, right = flanks
    _, f, (p, q), _ = chain[0]
    yield first_joint(point, left, (f, p), start)
    if len(chain) == 2:
        _, g, (r, s), _ = chain[1]
        yield first_joint(point, (f, q), (g, r), (start+4) % 20)
        yield first_joint(point, (g, s), right, (start+size) % 20)
    else:
        yield first_joint(point, (f, q), right, (start+size) % 20)


def seed():
    origin = K(0)
    q, pg, qb, hq = place("Q", 2, False, 5, origin)
    r, rb, ru, hr = place("Q", 0, True, 14, origin)
    p, pu, pp, hp = place("P", 2, True, 19, origin)
    assert (hq, hr, hp) == (0, 19, 13)
    assert qb == rb and pg == pp and ru == pu
    assert qb != pg and ru not in (qb, pg)
    assert all(separate(f, g) for f, g in combinations((q, r, p), 2))
    base = (q, r, p)
    # Recover the endpoint locations from the original native-index convention.
    Q, P = NATIVE["Q"], NATIVE["P"]
    q0, q4 = Q[0]-Q[2], Q[4]-Q[2]
    r4, r2 = (z**19*Q[j].conjugate() for j in (4, 2))
    p4, p0 = (z**13*(P[j]-P[2]).conjugate() for j in (4, 0))
    joints = ((qb, 10, 6, ((q, q0), (r, r4))),
              (pg, 1, 6, ((p, p4), (q, q4))),
              (ru, 15, 8, ((r, r2), (p, p0))))
    for at, start, size, _ in joints:
        assert vacancies(base, at) == wedge(start, size)
    disk(base, origin, QQ(1)/4000)
    return base, origin, joints


def first_round():
    base, origin, joints = seed()
    local = []
    for at, start, size, flanks in joints:
        chains = [(option,) for option in options(at, start, size)]
        if size == 8:
            chains += list(product(options(at, start, 4), options(at, (start+4) % 20, 4)))
        print("joint", (start, size), "choices", len(chains))
        legal = []
        for chain in chains:
            label = tuple(option[0] for option in chain)
            additions = tuple(option[1] for option in chain)
            joints_at_ends = tuple(shared_results(at, start, size, chain, flanks))
            packing = (all(separate(f, g) for f, g in product(base, additions))
                       and all(separate(f, g) for f, g in combinations(additions, 2)))
            viable = packing and not any(overlap or any(count < 4 for _, count in gaps)
                                         for _, _, _, _, gaps, overlap in joints_at_ends)
            if size == 8:
                print(label, "pack", packing, "frontiers",
                      [(order, l, r, gaps, overlap)
                       for order, _, l, r, gaps, overlap in joints_at_ends], "viable", viable)
            if packing:
                disk(base+additions, at, QQ(1)/4000)
                legal.append((label, additions, viable))
        local.append(legal)
    simultaneous = []
    statistics = Counter()
    sites = (origin,) + tuple(joint[0] for joint in joints)
    for choice in product(*local):
        labels = tuple(item[0] for item in choice)
        parts = tuple(item[1] for item in choice)
        if not all(separate(f, g) for left, right in combinations(parts, 2)
                   for f, g in product(left, right)):
            statistics["cross overlap"] += 1
            continue
        faces = base + sum(parts, ())
        for point in sites:
            disk(faces, point, QQ(1)/4000)
        statistics["four disks"] += 1
        if not all(item[2] for item in choice):
            statistics["shared-ray gate"] += 1
            continue
        short = []
        for point in dict.fromkeys(sum(faces, ())):
            gaps = repr_gaps(vacancies(faces, point))
            if any(k < 4 for _, k in gaps):
                short.append((point, gaps))
        if short:
            statistics["other short gap"] += 1
            print("simultaneous", labels, "short gaps", short)
        else:
            simultaneous.append((labels, faces))
    print("simultaneous totals", tuple(map(len, local)), dict(statistics))
    assert statistics == {"cross overlap": 12, "four disks": 1140, "shared-ray gate": 720}
    surviving = Counter(labels[2][0] for labels, _ in simultaneous)
    print("surviving unit choices", dict(surviving))
    assert surviving == {"Q3D": 144, "Q5D": 144, "Q5R": 132}
    return simultaneous


def compulsory_frontier(patches):
    base, _, joints = seed()
    unit_site = joints[2][0]
    p = base[2]
    native = NATIVE["P"]
    tip, p_end = (z**13*(native[j]-native[2]).conjugate() for j in (0, 4))
    assert tip == unit_site + z**3
    assert sign((p_end-tip)/z**7 - 1) > 0
    fillers = list(options(tip, 3, 4))
    assert [option[0] for option in fillers] == ["Q4D", "Q4R"]
    expected = {"Q3D": (((2, 1),), ((2, 1),)),
                "Q5D": (((5, 2),), ((3, 2),)),
                "Q5R": (((5, 2),), ((3, 2),))}
    summaries = Counter()
    witnesses = {}
    verified = set()
    for labels, faces in patches:
        label = labels[2][0]
        u = faces[-1]
        assert vacancies(faces, tip) == wedge(3, 4)
        head = max((w for w in u if det(z**3, w-unit_site) == 0),
                   key=lambda w: AA((w-unit_site)/z**3))
        assert tangent(u, tip) == wedge(13, 10)
        pair_gaps = []
        for j, (hand, f, ends, _) in enumerate(fillers):
            left, right = tuple(shared_results(tip, 3, 4, ((hand, f, ends, 0),),
                                               ((u, head), (p, p_end))))
            # Use ray 3 for Q3D and for the reflected Q4. Use ray 7 otherwise.
            bad = left if label == "Q3D" or j == 1 else right
            assert not bad[-1] and bad[-2] == expected[label][j], (label, hand, left, right)
            pair_gaps.append((left[0], left[-2], right[0], right[-2]))
            if not all(separate(f, g) for g in faces):
                summaries[label, hand, "overlap"] += 1
                continue
            grown = faces+(f,)
            disk(grown, tip, QQ(1)/4000)
            assert vacancies(grown, bad[1]) == frozenset().union(
                *(wedge(h, n) for h, n in bad[-2]))
            summaries[label, hand, "short gap"] += 1
            witnesses.setdefault((label, hand), (labels, grown))
        if label not in verified:
            print("compulsory frontier", label, pair_gaps)
            verified.add(label)
    print("next-frontier counts", dict(summaries))
    assert sum(summaries.values()) == 840
    return witnesses


def area(face):
    return sum(det(a, b) for a, b in edges(face))/2


def meeting_translates(faces, u, v):
    den = det(u, v)
    boxes = []
    for face in faces:
        x = tuple(AA(det(w, v)/den) for w in face)
        y = tuple(AA(det(u, w)/den) for w in face)
        boxes.append((min(x), max(x), min(y), max(y)))
    for i, j in product(range(len(faces)), repeat=2):
        a, b, c, d = boxes[i]
        e, f, g, h = boxes[j]
        for m in range(ZZ((a-f).ceil()), ZZ((b-e).floor())+1):
            for n in range(ZZ((c-h).ceil()), ZZ((d-g).floor())+1):
                if i != j or m or n:
                    yield i, j, m*u+n*v


def period_screen(faces):
    # Fixed inventory and exact opposing parallel side-endpoint alignments.
    directed = tuple((b-a, a, b) for face in faces for a, b in edges(face))
    shifts = set()
    for (u, a, b), (v, c, d) in combinations(directed, 2):
        if det(u, v) or sign(u/v) >= 0:
            continue
        for w in (a-c, a-d, b-c, b-d):
            if w and -w not in shifts:
                shifts.add(w)
    inventory = sum(map(area, faces))
    matches = overlaps = checks = 0
    for u, v in combinations(shifts, 2):
        if det(u, v) not in (inventory, -inventory):
            continue
        matches += 1
        for i, j, shift in meeting_translates(faces, u, v):
            checks += 1
            if not separate(faces[i], tuple(w+shift for w in faces[j])):
                overlaps += 1
                break
        else:
            raise AssertionError(("period witness", u, v, faces))
    n = len(shifts)
    return n, n*(n-1)//2, matches, overlaps, checks


if __name__ == "__main__":
    print("SageMath", version)
    patches = first_round()
    witnesses = compulsory_frontier(patches)
    inventories = {}
    for labels, faces in patches:
        inventories.setdefault(labels[2][0], (labels, faces))
    for key, (labels, faces) in (*inventories.items(), *witnesses.items()):
        print("cell", key, labels, "faces", len(faces),
              "shifts, pairs, area matches, overlaps, translate checks", period_screen(faces))
