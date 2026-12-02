"""Exact simultaneous B/G/Y/Z fills for the Q[3]=g metric."""

from collections import Counter
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from json import dumps
import argparse
from pathlib import Path

from sage.all import AA, QQ
from sage.version import version

spec = spec_from_file_location("geometry", Path(__file__).with_name(
    "row-three-compulsory-q2.py"))
geometry = module_from_spec(spec)
spec.loader.exec_module(geometry)
native = geometry.previous
K, z = native.K, native.z
delta = QQ(1)/1000
g = 1+(z**2+z**(-2))*delta
a, u, v = 1+g*(z**5+z**7), z**4+z**15, z**13
b = -native.det(a, v)/native.det(u, v)
c = -native.det(u, a)/native.det(u, v)
native.NATIVE = {
    "P": native.walk((K(1), K(1), g, 1-delta, g), native.headings["P"]),
    "Q": native.walk((K(1), b, g, g, c, b), native.headings["Q"]),
}
O, U = K(0), z**19
X = U+z**3
Y, Z = X+g*z**7, U+c*z**3
B, G = b*z**14, g*z**5
radius = QQ(1)/4000
gaps, packing, fills = geometry.gaps, geometry.packing, geometry.native_fills
labels = geometry.label


@lru_cache(None)
def face(pose):
    return geometry.face_at(*pose)


def pose(kind, i, reflected, start, point):
    return ((kind, i, reflected), start, point)


def bad_gaps(faces):
    return [(point, start, size) for point in dict.fromkeys(sum(faces, ()))
            for start, size in gaps(faces, point) if not geometry.compositions(size)]


def unique_faces(poses):
    representatives = {}
    for p in poses:
        representatives.setdefault(frozenset(face(p)), p)
    return tuple(representatives.values())


def certificate_pose(p):
    return [labels(p), [str(coef) for coef in p[2].list()]]


def base_patch():
    seed = (pose("Q", 2, False, 5, O), pose("Q", 0, True, 14, O),
            pose("P", 2, True, 19, O), pose("Q", 5, False, 15, U),
            pose("Q", 4, False, 3, X))
    base = tuple(map(face, seed))
    assert packing((), base)
    for point in O, U, X:
        native.disk(base, point, radius)
    assert 0 < AA(c-1) < AA(c)
    assert [len(native.tangent(f, Y)) for f in base] == [0, 0, 6, 0, 8]
    assert [len(native.tangent(f, Z)) for f in base] == [0, 0, 0, 4, 10]
    return seed, base


def main():
    print("SageMath", version, "lengths", g, b, c)
    seed, base = base_patch()
    sites = {"B": B, "G": G, "Y": Y, "Z": Z}
    point_names = {point: [(labels(p), i) for p in seed
                           for i, vtx in enumerate(face(p)) if vtx == point]
                   for point in dict.fromkeys(sum(base, ()))}
    print("base vertices", [(name, gaps(base, pt)) for pt, name in point_names.items()])
    print("base impossible", bad_gaps(base))
    pools = []
    for name, point in sites.items():
        frontier = gaps(base, point)
        print(name, point, frontier, flush=True)
        assert len(frontier) == 1 and frontier[0][1] == 6
        options = []
        for chain in fills(*frontier[0], point):
            p, = chain
            added = face(p)
            if packing(base, (added,)):
                local = base+(added,)
                native.disk(local, point, radius)
                obstructions = bad_gaps(local)
                options.append((p, obstructions))
                print(name, labels(p), "pack", [(h, n, str(q)) for q, h, n in obstructions])
            else:
                print(name, labels(p), "overlap")
        pools.append(options)
    print("legal pools", tuple(map(len, pools)), flush=True)
    stats, clusters = Counter(), Counter()
    witnesses = {}
    open_patches = []
    packed = {}
    for selection in product(*pools):
        chosen = unique_faces(tuple(item[0] for item in selection))
        geometry_key = frozenset(frozenset(face(p)) for p in chosen)
        if geometry_key not in packed:
            added = tuple(map(face, chosen))
            if not packing((), added):
                packed[geometry_key] = None
            else:
                grown = base+added
                for point in (O, U, X, *sites.values()):
                    native.disk(grown, point, radius)
                packed[geometry_key] = grown, bad_gaps(grown)
        result = packed[geometry_key]
        if result is None:
            stats["cross overlap"] += 1
            continue
        grown, failures = result
        stats["seven disks"] += 1
        stats["merged G/Y"] += len(chosen) == 3
        if not failures:
            stats["viable"] += 1
            open_patches.append((seed+chosen, grown))
        key = tuple((labels(p), tuple(sorted({(h, n) for _, h, n in bad})))
                    for p, bad in selection[2:])
        clusters[key] += 1
        if key not in witnesses:
            witnesses[key] = {"poses": list(map(certificate_pose, seed+chosen)),
                              "impossible": [[[str(t) for t in s.list()], h, n]
                                             for s, h, n in failures]}
    print("simultaneous", dict(stats), "clusters", list(clusters.items()), flush=True)
    exact = {"candidates_per_site": 12, "local_legal": list(map(len, pools)),
             "simultaneous": stats, "geometric_packings": sum(
                 result is not None for result in packed.values()),
             "clusters": [{"key": key, "count": n, **witnesses[key]}
                          for key, n in clusters.items()]}
    viable = {frozenset(map(frozenset, faces)): (poses, faces)
              for poses, faces in open_patches}
    return tuple(viable.values()), exact


def next_joint(faces):
    """Choose one compulsory vertex gap, conservatively skipping straight fans."""
    best = None
    for point in dict.fromkeys(sum(faces, ())):
        for start, size in gaps(faces, point):
            if any(10 in sizes for sizes in geometry.compositions(size)):
                continue
            legal = {}
            n_options = n_packed = 0
            for chain in fills(start, size, point):
                n_options += 1
                added = tuple(map(face, chain))
                if not packing(faces, added):
                    continue
                n_packed += 1
                next_faces = faces+added
                if bad_gaps(next_faces):
                    continue
                key = frozenset(map(frozenset, added))
                legal.setdefault(key, (chain, next_faces))
            site = (point, start, size, n_options, n_packed)
            if best is None or (len(legal), size) < (len(best[1]), best[0][2]):
                best = (site, tuple(legal.values()))
            if not legal:
                return best
    return best


def grow(initial, limit=48, depth_cap=4):
    pending = [(poses, faces, 0) for poses, faces in initial]
    records, seen = [], set()
    deepest = max(initial, key=lambda x: len(x[0]))
    deepest_covered = ()
    while pending and len(records) < limit:
        poses, faces, depth = pending.pop()
        key = frozenset(map(frozenset, faces))
        if key in seen:
            continue
        seen.add(key)
        if len(poses) > len(deepest[0]):
            deepest = (poses, faces)
            deepest_covered = tuple(point for point in dict.fromkeys(sum(faces, ()))
                                    if not gaps(faces, point))
            for point in deepest_covered:
                native.disk(faces, point, radius)
            print("grew", len(poses), "faces", len(deepest_covered), "disks", flush=True)
        best = next_joint(faces) if depth < depth_cap else None
        status = "depth cap" if depth == depth_cap else "no corner-only gap"
        record = {"poses": list(map(certificate_pose, poses)), "status": status}
        if best:
            (point, start, size, count, n_packed), options = best
            record.update(point=[str(coef) for coef in point.list()], sector=[start, size],
                          native_choices=count, separated_choices=n_packed,
                          geometric_viable=len(options), status="expanded" if options else "dead")
            for chain, following in options:
                pending.append((poses+chain, following, depth+1))
        records.append(record)
    print("growth", Counter(record["status"] for record in records),
          "pending", len(pending), flush=True)
    return deepest, deepest_covered, records, len(pending)


def period(faces):
    # Fixed whole-patch inventory with endpoint alignments of opposing edges.
    try:
        n, pairs, matches, overlaps, checks = native.period_screen(faces)
    except AssertionError as error:
        tag, u, v, witnesses = error.args[0]
        if tag != "period witness":
            raise
        assert tuple(witnesses) == faces
        assert abs(AA(native.det(u, v))) == AA(sum(map(native.area, faces)))
        meeting = tuple(native.meeting_translates(faces, u, v))
        assert all(native.separate(faces[i], tuple(w+shift for w in faces[j]))
                   for i, j, shift in meeting)
        return {"period": [[str(coef) for coef in w.list()] for w in (u, v)],
                "meeting_checks": len(meeting)}
    return {"shifts": n, "bases": pairs, "area_matches": matches,
            "overlaps": overlaps, "meeting_checks": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path)
    parser.add_argument("--growth-limit", type=int, default=48)
    parser.add_argument("--depth-cap", type=int, default=4)
    args = parser.parse_args()
    patches, record = main()
    print("geometric viable", len(patches), flush=True)
    record["geometric_viable"] = len(patches)
    if args.certificate:
        with args.certificate.open("x") as stream:
            stream.write(dumps(record, indent=2)+"\n")
    if patches:
        (poses, faces), disks, growth, pending = grow(patches, args.growth_limit, args.depth_cap)
        record["growth"] = growth
        record["pending"] = pending
        record["deepest"] = {"poses": list(map(certificate_pose, poses)),
                             "disk_centers": [[str(coef) for coef in w.list()] for w in disks]}
        record["period_screen"] = period(faces)
        print("period screen", record["period_screen"], flush=True)
        if args.certificate:
            args.certificate.write_text(dumps(record, indent=2)+"\n")
