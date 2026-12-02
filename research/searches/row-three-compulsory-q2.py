"""Exact native Q2 corona search at t=1, delta=1/1000."""

from collections import Counter
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path
from json import dumps

from sage.all import QQ

native_spec = spec_from_file_location(
    "native_q2",
    Path(__file__).resolve().parents[1] / "reviews" /
    "row-three-changed-angle-q2-star-check.py",
)
previous = module_from_spec(native_spec)
native_spec.loader.exec_module(previous)
K, z, rays = previous.K, previous.z, previous.rays
all_sectors = previous.all_sectors
place, separate, sign = previous.place, previous.separate, previous.sign
vacancies, repr_gaps, disk = previous.vacancies, previous.repr_gaps, previous.disk
first_joint, wedge = previous.first_joint, previous.wedge
angles = {"P": (6,)*5, "Q": (5, 6, 9, 8, 4, 8)}
corners = {
    size: tuple((kind, i, hand) for kind, word in angles.items()
                for i, angle in enumerate(word) if angle == size
                for hand in (False, True))
    for size in (4, 5, 6, 8, 9)
}


@lru_cache(None)
def compositions(size):
    if size == 0:
        return ((),)
    return tuple((head,)+tail for head in (*corners, 10) if head <= size
                 for tail in compositions(size-head))


def face_at(label, start, point):
    return place(*label, start, point)[0]


def gaps(faces, pt):
    return repr_gaps(vacancies(faces, pt))


def viable(frontier):
    return all(compositions(size) for _, size in frontier)


def seeds():
    origin = K(0)
    host_label = ("Q", 2, False)
    host = place(*host_label, 5, origin)
    for order, corner, hand90 in product((False, True), corners[6], (False, True)):
        q0 = ("Q", 0, hand90)
        labels = (host_label, corner, q0) if order else (host_label, q0, corner)
        starts = (5, 14, 0 if order else 19)
        poses = tuple((label, start, origin) for label, start in zip(labels, starts))
        tiles = tuple(place(*label, start, point) for label, start, point in poses)
        faces = tuple(tile[0] for tile in tiles)
        assert all(separate(f, g) for f, g in combinations(faces, 2))
        disk(faces, origin, QQ(1)/4000)
        joints = []
        for i in range(3):
            j = (i+1) % 3
            f, _, end, _ = tiles[i]
            g, begin, _, _ = tiles[j]
            comp, pt, a, b, _, overlap = first_joint(
                origin, (f, end), (g, begin), starts[j])
            assert not overlap
            frontier = gaps(faces, pt)
            joints.append((comp, pt, a, b, frontier))
        assert len({row[1] for row in joints}) == 3
        yield poses, faces, tuple(joints)


def label(pose):
    kind, i, hand = pose[0]
    return f"{kind}{i}{'R' if hand else 'D'}@{pose[1]}"


def native_fills(start, size, point):
    for sizes in compositions(size):
        if 10 in sizes:
            raise ValueError(("straight sector requires a sliding family", start, size, point))
        pools = []
        heading = start
        for angle in sizes:
            pools.append(tuple((corner, heading, point) for corner in corners[angle]))
            heading = (heading + angle) % 20
        yield from product(*pools)


def packing(base, additions):
    return all(separate(f, g) for f, g in product(base, additions)) and all(
        separate(f, g) for f, g in combinations(additions, 2))


def obstructed(faces, relevant):
    points = tuple(dict.fromkeys(sum(relevant, ())))
    for pt in points:
        frontier = gaps(faces, pt)
        if not viable(frontier):
            return pt, frontier
    return None


def fill_one(faces, pt, frontier):
    assert len(frontier) == 1
    placed = []
    clear = []
    for chain in native_fills(*frontier[0], pt):
        additions = tuple(face_at(*pose) for pose in chain)
        if not packing(faces, additions):
            continue
        grown = faces+additions
        disk(grown, pt, QQ(1)/4000)
        placed.append((chain, additions))
        if obstructed(grown, grown) is None:
            clear.append((chain, additions))
    return placed, clear


def main():
    counts = Counter()
    witnesses = []
    for poses, faces, joints in seeds():
        counts["seeds"] += 1
        name = tuple(label(pose) for pose in poses[1:])
        if not all(viable(row[-1]) for row in joints):
            counts["seed rejected"] += 1
            print(name, "seed rejected", [(comp, a, b, front) for comp, _, a, b, front in joints])
            continue
        assert all(len(row[-1]) == 1 and row[-1][0][1] in (4, 5, 6, 8)
                   for row in joints)
        local = [fill_one(faces, pt, front) for _, pt, _, _, front in joints]
        sizes = [(len(placed), len(clear)) for placed, clear in local]
        rounds = Counter()
        for choice in product(*(placed for placed, _ in local)):
            chain = sum((item[0] for item in choice), ())
            additions = sum((item[1] for item in choice), ())
            if not packing(faces, additions):
                continue
            grown = faces+additions
            rounds["four disks"] += 1
            for _, pt, _, _, _ in joints:
                disk(grown, pt, QQ(1)/4000)
            if obstructed(grown, grown) is None:
                rounds["clear"] += 1
                witnesses.append((poses+chain, grown))
        print(name, sizes, dict(rounds))
        counts.update(rounds)
    print("first endpoint gate:", counts)
    assert counts == {"seeds": 48, "seed rejected": 16,
                      "four disks": 3808, "clear": 1128}
    return witnesses


def continuation(witnesses):
    tallies = Counter()
    inventories = {}
    for poses, faces in witnesses:
        arm = label(poses[2])
        middle = label(next(pose for pose in poses[3:] if pose[1] in (15, 19)))
        key = (arm, middle)
        inventories.setdefault(key, (poses, faces))
        if arm in ("P0D@19", "P2R@19"):
            pt = z**19+z**3
            sector = (3, 4)
        else:
            assert arm in ("P3D@19", "P4R@19") and middle == "Q4R@19"
            pt = z**19
            sector = (15, 4)
        assert gaps(faces, pt) == (sector,)
        for chain in native_fills(*sector, pt):
            additions = tuple(face_at(*pose) for pose in chain)
            hand = label(chain[0])
            next_key = (*key, hand)
            if not packing(faces, additions):
                tallies[next_key, "overlap"] += 1
                continue
            grown = faces+additions
            disk(grown, pt, QQ(1)/4000)
            bad = obstructed(grown, grown)
            assert bad is not None, (next_key, poses)
            assert any(n < 4 for _, n in bad[1])
            tallies[next_key, "short gap"] += 1
            inventories.setdefault(next_key, (poses+chain, grown))
    for (key, result), count in tallies.items():
        print(key, result, count)
    assert sum(tallies.values()) == 2256
    witnesses = []
    for key, (poses, faces) in inventories.items():
        cell = previous.period_screen(faces)
        print("cell", key, cell)
        witnesses.append({
            "class": key,
            "poses": [[label(pose), [str(c) for c in pose[2].list()]] for pose in poses],
            "lattice_screen": cell,
        })
    return witnesses


if __name__ == "__main__":
    records = continuation(main())
    print(dumps(records, indent=2))
