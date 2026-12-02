"""Fold the forced Q2 cluster using translations from its rigid motions."""

from collections import Counter
from json import dumps
from pathlib import Path
from runpy import run_path
import argparse

from sage.all import AA

folder = Path(__file__).resolve().parent
geom = run_path(str(folder / "row-three-flank-equality.py"))
audit = run_path(str(folder.parent / "reviews" / "row-three-flank-equality-recursion.py"))
native, pose, face = (geom[k] for k in ("native", "pose", "face"))
K, z = geom["K"], geom["z"]
labels, record = geom["labels"], geom["certificate_pose"]


def cluster():
    a, _ = geom["base_patch"]()
    B, G, Y, Z = (geom[k] for k in ("B", "G", "Y", "Z"))
    b = pose("P", 1, False, 10, B)
    g = pose("P", 3, False, 1, G)
    h = pose("P", 0, True, 17, Z)
    assert Y-G == (1-geom["delta"])*z
    for p, q in [(b, pose("P", 1, True, 10, B)),
                 (g, pose("P", 4, True, 1, G)),
                 (g, pose("P", 4, False, 5, Y)),
                 (h, pose("P", 2, False, 17, Z))]:
        assert frozenset(face(p)) == frozenset(face(q))
    assert geom["packing"]((), tuple(map(face, a+(b,g,h))))
    return a+(b,g,h)


def copy_at(template, parent):
    (species, j, reflected), start, location = parent
    assert species == "Q"
    vertices = native.NATIVE["Q"]
    shift = vertices[2]-vertices[j]
    turn = native.place(species, j, reflected, start, location)[3]
    if reflected:
        shift = shift.conjugate()
    center = location+z**turn*shift
    for (kind, i, hand), ray, point in template:
        if reflected:
            new_ray = turn-ray-geom["geometry"].angles[kind][i]
            point = point.conjugate()
        else:
            new_ray = turn+ray
        yield pose(kind, i, hand ^ reflected, new_ray % 20, center+z**turn*point)


def periodic_cell():
    template = cluster()
    identity, reflection, _, translation, half_turn = template[:5]

    def image(p, q):
        return next(copy_at((q,), p))

    # Each Q pose determines the unique isometry of the centered Q template.
    reflection_half_turn = image(reflection, half_turn)
    half_turn_reflection = image(half_turn, reflection)
    double_glide = image(half_turn_reflection, half_turn_reflection)
    translation_pose = image(translation, identity)
    glide_pose = image(double_glide, identity)
    assert translation_pose[:2] == glide_pose[:2] == identity[:2]
    u, v = translation_pose[2], glide_pose[2]
    determinant = native.det(u, v)
    assert AA(determinant) > 0
    representatives = {}
    for q in (identity, reflection, half_turn, reflection_half_turn):
        for p in copy_at(template, q):
            f = face(p)
            center = sum(f)/len(f)
            i = AA(native.det(center, v)/determinant).floor()
            j = AA(native.det(u, center)/determinant).floor()
            shift = i*u+j*v
            key = frozenset(w-shift for w in f)
            representatives.setdefault(key, p)
    poses = tuple(representatives.values())
    faces = tuple(map(face, poses))
    assert Counter(p[0][0] for p in poses) == {"P": 4, "Q": 4}
    assert determinant == sum(map(native.area, faces))
    checks = tuple(native.meeting_translates(faces, u, v))
    for i, j, shift in checks:
        assert native.separate(faces[i], tuple(w+shift for w in faces[j]))
    return {"periods": [[str(coef) for coef in w.list()] for w in (u, v)],
            "representatives": list(map(record, poses)),
            "forced_cluster": list(map(record, template)),
            "meeting_checks": len(checks)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    audit["main"]()
    result = periodic_cell()
    print(dumps(result, indent=2))
    if args.certificate:
        with args.certificate.open("x") as stream:
            stream.write(dumps(result, indent=2)+"\n")
