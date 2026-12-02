"""Frozen Cartesian controls with a separate exact construction replay."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json

from .smith_angles import screen_angles
from .smith_growth import _diameter_squared, _distance_squared, _edges, _seed_point, verify_patch
from .smith_period import verify_witness, witness_for


_SPLIT = (
    ((2, 0), (8, 0), (12, 6), (9, 12), (6, 12)),
    ((2, 0), (6, 12), (1, 12), (-3, 6), (0, 0)),
)
_STRIP = (
    ((0, 0), (2, 0), (4, 1), (4, 6), (0, 6)),
    ((4, 1), (6, 0), (8, 0), (8, 6), (6, 7), (4, 6)),
)
# The sites in the square cell are 0 and ±(3, 6)/13. These are the
# central and positive-site Voronoi polygons, scaled by 338.
_VORONOI = (
    ((169, -13), (169, 13), (-11, 103), (-151, 43), (-169, 13),
     (-169, -13), (11, -103), (151, -43)),
    ((151, 295), (11, 235), (-11, 103), (169, 13), (187, 43)),
)
_NEGATIVES = (
    (((2, 0), (8, -1), (12, 6), (9, 12), (6, 12)),
     ((2, 0), (6, 12), (0, 11), (-3, 6), (0, 0))),
    (_VORONOI[0], ((154, 295), (11, 235), (-11, 103), (169, 13), (187, 43))),
)
_POSITIVES = (
    ("split asymmetric centrally symmetric hexagon", _SPLIT,
     tuple(enumerate(_SPLIT)), ((1, 12), (-11, 6))),
    ("staggered sawtooth strip", _STRIP, tuple(enumerate(_STRIP)), ((8, 0), (2, 6))),
    ("inversion-symmetric Voronoi cells", _VORONOI,
     (*enumerate(_VORONOI), (1, tuple((-x, -y) for x, y in _VORONOI[1]))),
     ((338, 0), (0, 338))),
)
# Each matrix is a different D4 transform within its pair. The translation
# is independent of every motif location. Reflections reverse vertex order.
_EMBEDDINGS = (
    ((1, True, 17, -23), (3, False, -11, 9)),
    ((2, True, -19, 13), (0, True, 23, -8)),
    ((3, True, 31, 12), (2, False, -8, 27)),
    ((0, False, 14, 11), (1, False, -8, 23)),
    ((2, False, -21, 14), (3, True, 14, -15)),
)


def _embed(poly, embedding):
    turns, reflected, tx, ty = embedding
    transformed = []
    for x, y in reversed(poly) if reflected else poly:
        if reflected:
            x = -x
        for _ in range(turns):
            x, y = -y, x
        transformed.append((x + tx, y + ty))
    offset = turns % len(poly)
    return tuple(transformed[offset:] + transformed[:offset])


def _encode(polys, embeddings):
    polys = tuple(map(_embed, polys, embeddings))
    return {"id": sha256(json.dumps(polys).encode()).hexdigest()[:12],
            "frame": "cartesian", "polygons": polys}


def controls():
    """Return only exact polygons, frame and opaque ID, in ID order."""
    shapes = (*[record[1] for record in _POSITIVES], *_NEGATIVES)
    return tuple(sorted(map(_encode, shapes, _EMBEDDINGS), key=lambda row: row["id"]))


def _cross(a, b, point):
    return (b[0] - a[0]) * (point[1] - a[1]) - (b[1] - a[1]) * (point[0] - a[0])


def _patch(candidate, tiles, periods, root):
    root_poly = tuple(tuple(map(Fraction, p)) for p in tiles[root][1])
    center = _seed_point(root_poly)
    maximum_distance = Fraction(9, 4) * _diameter_squared(candidate["polygons"], 1)
    chosen = [tiles[root]]
    u, v = periods
    for m, n in product(range(-8, 9), repeat=2):
        sx, sy = m*u[0] + n*v[0], m*u[1] + n*v[1]
        for index, (species, vertices) in enumerate(tiles):
            if (m, n, index) == (0, 0, root):
                continue
            poly = tuple((Fraction(x + sx), Fraction(y + sy)) for x, y in vertices)
            sides = tuple(_edges(poly))
            if all(_cross(a, b, center) >= 0 for a, b in sides) or any(
                _distance_squared(center, a, b, 1) <= maximum_distance for a, b in sides
            ):
                chosen.append((species, tuple((int(x), int(y)) for x, y in poly)))
    placements = [{"tile": species, "polygon": poly} for species, poly in chosen]
    metrics = verify_patch(candidate["polygons"], placements, frame=candidate["frame"])
    exposed = {side["placement"] for side in metrics["exposed_segments"]}
    interior = sorted({species for j, (species, _) in enumerate(chosen) if j not in exposed})
    if Fraction(metrics["depth_squared"]) < Fraction(9, 4) or interior != [0, 1]:
        raise ValueError("control does not meet the independent patch depth and inventory")
    return {"root_species": chosen[0][0], "interior_species": interior,
            "placements": placements, "verification": metrics}


def _partial_side_contacts(tiles, periods):
    """Count different side pairs with a positive, strictly partial overlap."""
    count = 0
    u, v = periods
    for m, n in product(range(-1, 2), repeat=2):
        sx, sy = m*u[0] + n*v[0], m*u[1] + n*v[1]
        for i, (_, poly) in enumerate(tiles):
            for j, (_, other) in enumerate(tiles):
                if (m, n, j) <= (0, 0, i):
                    continue
                moved = tuple((x + sx, y + sy) for x, y in other)
                for a, b in _edges(poly):
                    dim = int(a[0] == b[0])
                    start, end = sorted((a[dim], b[dim]))
                    for c, d in _edges(moved):
                        if _cross(a, b, c) or _cross(a, b, d):
                            continue
                        lo, hi = sorted((c[dim], d[dim]))
                        count += max(start, lo) < min(end, hi) and (lo, hi) != (start, end)
    return count


def calibrations():
    """Replay exact independent ground truth for the blind polygon inputs."""
    rows = []
    for (name, polys, tiles, periods), embeddings in zip(_POSITIVES, _EMBEDDINGS):
        candidate = _encode(polys, embeddings)
        witness = witness_for(candidate, tiles, periods, "control construction")["witness"]
        verification = verify_witness(candidate, witness, (0, 1))
        roots = [next(j for j, (s, _) in enumerate(tiles) if s == i) for i in (0, 1)]
        rows.append({"id": candidate["id"], "name": name, "witness": witness,
                     "verification": verification, "angles": screen_angles(candidate["polygons"]),
                     "partial_side_contacts": _partial_side_contacts(tiles, periods),
                     "patches": [_patch(candidate, tiles, periods, root) for root in roots]})
    for polys, embeddings in zip(_NEGATIVES, _EMBEDDINGS[len(_POSITIVES):]):
        candidate = _encode(polys, embeddings)
        angles = screen_angles(candidate["polygons"])
        if angles["status"] != "excluded":
            raise ValueError("negative control is not excluded by the exact angle screen")
        rows.append({"id": candidate["id"], "name": "perturbed corner control", "angles": angles})
    return tuple(sorted(rows, key=lambda row: row["id"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", action="store_true", help="emit only the blind inputs")
    args = parser.parse_args()
    print(json.dumps(controls() if args.inputs else calibrations(), sort_keys=True))
