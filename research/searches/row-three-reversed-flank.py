"""Exact simultaneous packing and overlap witnesses for the reversed flank."""

from argparse import ArgumentParser
from collections import Counter
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from json import dump
from pathlib import Path

from sage.all import QQ

spec = spec_from_file_location("geometry", Path(__file__).with_name(
    "row-three-compulsory-q2.py"))
geometry = module_from_spec(spec)
spec.loader.exec_module(geometry)
native = geometry.previous
K, z = native.K, native.z
delta = -QQ(1)/1000
s, g = 1-delta, 1+(z**2+z**(-2))*delta
a, u, v = 1+g*z**5+z**7, z**4+z**15, z**13
b = -native.det(a, v)/native.det(u, v)
c = -native.det(u, a)/native.det(u, v)
O, U = K(0), z**19
X = U+z**3
Y, Z = X+g*z**7, U+c*z**3
B, G = b*z**14, g*z**5
radius = QQ(1)/4000

gaps, packing, fills = geometry.gaps, geometry.packing, geometry.native_fills


@cache
def face(pose):
    return geometry.face_at(*pose)


def coefficients(w):
    return [str(coef) for coef in K(w).list()]


def exact_pose(pose):
    return [geometry.label(pose), coefficients(pose[2])]


def bad_gaps(faces):
    return [(point, start, size) for point in dict.fromkeys(sum(faces, ()))
            for start, size in gaps(faces, point) if not geometry.compositions(size)]


def endpoint(face, point, ray):
    direction = z**ray
    end, = (w for w in face if native.det(direction, w-point) == 0
            and native.sign((w-point)/direction) > 0)
    return end


def strict_heights(face, point):
    heights = tuple(native.det(e-a, point-a) for a, e in native.edges(face))
    assert all(native.sign(h) > 0 for h in heights)
    return list(map(coefficients, heights))


def next_fillers(base):
    records, shapes = [], set()
    for chain in fills(7, 4, Y):
        p, = chain
        added = face(p)
        key = frozenset(added)
        if key in shapes:
            continue
        shapes.add(key)
        failed = [i for i, f in enumerate(base) if not native.separate(f, added)]
        assert failed == [0]
        reflected = p[0][2]
        # Vertex indices here use the CCW tuple returned by place().
        inside = added[0]+radius*z**2 if reflected else added[2]+radius
        heights = [strict_heights(f, inside) for f in (base[0], added)]
        endpoints = []
        for ray, owner, host_first in ((7, 4, True), (11, 2, False)):
            host_end = endpoint(base[owner], Y, ray)
            filler_end = endpoint(added, Y, ray)
            ends = ((base[owner], host_end), (added, filler_end))
            order, near, alpha, beta, free, overlap = native.first_joint(
                Y, *(ends if host_first else ends[::-1]), ray)
            assert not overlap
            if ray == 7:
                assert host_end == near == X+z**7
                assert filler_end == Y+(1 if reflected else c)*z**7
                assert order == 1 and (alpha, beta) == (8, 10) and free == ((5, 2),)
            else:
                assert free == (((11, 4),) if reflected else ((9, 2),))
                assert host_end == G == Y+s*z**11
                assert filler_end == Y+(c if reflected else 1)*z**11
                assert near == (G if reflected else filler_end)
            endpoints.append({"ray": ray, "host_end": coefficients(host_end),
                              "filler_end": coefficients(filler_end),
                              "first": coefficients(near), "free": free})
        tangents = [sorted(native.tangent(added, pt)) for pt in (B, G, Z)]
        assert tangents == ([[], list(range(1, 11)), []] if reflected else [[], [], []])
        records.append({"pose": exact_pose(p), "both_flanks": endpoints,
                        "overlap_point": coefficients(inside), "strict_heights": heights,
                        "tangent_sectors_at_B_G_Z": tangents})
    assert len(shapes) == 2
    return records


def other_joints(seed, base):
    pools = []
    for point in (B, G, Z):
        sector, = gaps(base, point)
        options = [chain[0] for chain in fills(*sector, point)
                   if packing(base, (face(chain[0]),))]
        pools.append(options)
    assert tuple(map(len, pools)) == (12, 9, 12)
    shapes, counts, clusters = set(), Counter(), Counter()
    representative = None
    for choice in product(*pools):
        additions = {}
        for pose in choice:
            additions.setdefault(frozenset(face(pose)), pose)
        poses = tuple(additions.values())
        added = tuple(map(face, poses))
        if not packing((), added):
            continue
        counts["labeled packings"] += 1
        key = frozenset(additions)
        if key in shapes:
            continue
        shapes.add(key)
        patch = base+added
        counts["geometric packings"] += 1
        assert len(added) == 3
        for point in (O, U, X, B, G, Z):
            native.disk(patch, point, radius)
        if bad_gaps(patch):
            continue
        counts["angularly admissible"] += 1
        assert gaps(patch, Y) == ((7, 4),)
        clusters[tuple(map(geometry.label, poses[1:]))] += 1
        if representative is None:
            representative = list(map(exact_pose, seed+poses))
    assert counts == {"labeled packings": 1296, "geometric packings": 245,
                      "angularly admissible": 63}
    assert len(clusters) == 9 and set(clusters.values()) == {7}
    print("B/G/Z fills", dict(counts), "representative", [p[0] for p in representative])
    return {"local_counts": list(map(len, pools)), "counts": counts,
            "representative": representative,
            "clusters": [{"G_Z": cluster, "count": n} for cluster, n in clusters.items()]}


def main():
    native.NATIVE = {
        "P": native.walk((K(1), K(1), g, s, g), native.headings["P"]),
        "Q": native.walk((K(1), b, g, K(1), c, b), native.headings["Q"]),
    }
    assert all(native.sign(t) > 0 for t in (g, 1-g, s-1, c-s, b-c))
    seed = ((("Q", 2, False), 5, O), (("Q", 0, True), 14, O),
            (("P", 2, True), 19, O), (("Q", 5, False), 15, U),
            (("Q", 4, False), 3, X))
    base = tuple(map(face, seed))
    assert packing((), base)
    for point in (O, U, X):
        native.disk(base, point, radius)
    sites = {"O": O, "U": U, "X": X, "Y": Y, "B": B, "G": G, "Z": Z}
    frontier = {name: gaps(base, pt) for name, pt in sites.items()}
    assert frontier == {"O": (), "U": (), "X": (), "Y": ((7, 4),),
                        "B": ((10, 6),), "G": ((1, 6),), "Z": ((17, 6),)}
    assert not bad_gaps(base)
    terminal = next_fillers(base)
    print("Y", [(item["pose"][0], "strict overlap with Q2D@5") for item in terminal])
    return {"delta": str(delta), "radius": str(radius),
            "lengths_g_b_c": list(map(coefficients, (g, b, c))),
            "seed": list(map(exact_pose, seed)),
            "sites": {name: {"point": coefficients(pt), "frontier": frontier[name]}
                      for name, pt in sites.items()},
            "Y_fillers": terminal, "B_G_Z": other_joints(seed, base)}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    record = main()
    if args.certificate:
        with args.certificate.open("x") as stream:
            dump(record, stream, indent=2)
            stream.write("\n")
