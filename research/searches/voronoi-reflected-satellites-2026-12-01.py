"""Classify full-plane binary motif fields by a 512-collar Voronoi computation."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

GRID = tuple(product(range(-1, 2), repeat=2))
TWO_RING = tuple((i, j) for i, j in product(range(-2, 3), repeat=2) if max(abs(i), abs(j)) == 2)


def sites(i, j, bit):
    x, y = 13*i, 13*j
    sign = 1 if bit else -1
    return ((x, y), (x+3, y+6*sign), (x-3, y-6*sign))


def dot(p, q):
    return p[0]*q[0] + p[1]*q[1]


def minus(p, q):
    return p[0]-q[0], p[1]-q[1]


def clip(polygon, normal, bound):
    values = [dot(p, normal)-bound for p in polygon]
    result = []
    for i, p in enumerate(polygon):
        j = (i+1) % len(polygon)
        if values[i] <= 0:
            result.append(p)
        if values[i] * values[j] < 0:
            t = Fraction(values[i], values[i]-values[j])
            delta = minus(polygon[j], p)
            result.append((p[0]+t*delta[0], p[1]+t*delta[1]))
    return result


def squared_distance_word(polygon):
    def distances(points):
        return tuple(dot(s, s) for i in range(len(points)) for j in range(i)
                     for s in [minus(points[i], points[j])])
    return min(distances(p[i:]+p[:i]) for p in (polygon, polygon[::-1]) for i in range(len(p)))


def cell(p, inner):
    polygon = [(-13, -13), (13, -13), (13, 13), (-13, 13)]
    for q in sorted(inner, key=lambda q: dot(minus(q, p), minus(q, p))):
        if q != p:
            n = minus(q, p)
            polygon = clip(polygon, n, Fraction(dot(n, n), 2))
    assert len(polygon) >= 3 and all(max(abs(x), abs(y)) < 13 for x, y in polygon)
    radius2 = max(dot(v, v) for v in polygon)
    assert (3*13-2*6)**2 > 4*radius2
    # In ring two, use the crude norm bound when sufficient, otherwise
    # evaluate every vertex against both independent choices at each motif.
    if (2*13-2*6)**2 <= 4*radius2:
        for i, j in TWO_RING:
            for bit in (0, 1):
                for q in sites(i, j, bit):
                    n = minus(q, p)
                    assert max(2*dot(v, n)-dot(n, n) for v in polygon) <= 0
    return polygon


def classify():
    classes = {}
    representatives = []
    collars = {}
    for mask in range(512):
        bits = [(mask >> j) & 1 for j in range(9)]
        inner = [p for bit, (i, j) in zip(bits, GRID) for p in sites(i, j, bit)]
        shape_ids = []
        for p in sites(0, 0, bits[4]):
            polygon = cell(p, inner)
            signature = squared_distance_word(polygon)
            if signature not in classes:
                classes[signature] = len(representatives)
                representatives.append([[str(x), str(y)] for x, y in polygon])
            shape_ids.append(classes[signature])
        collars[mask] = tuple(sorted(set(shape_ids)))
    counts = Counter(map(len, collars.values()))
    assert counts == {2: 64, 3: 448} and len(classes) == 28
    masks_by_palette = defaultdict(list)
    for mask, palette in collars.items():
        if len(palette) == 2:
            masks_by_palette[palette].append(mask)
    palettes = []
    for palette, masks in sorted(masks_by_palette.items()):
        increments = {tuple(((mask >> 4) ^ (mask >> k)) & 1 for k in (1, 3, 5, 7))
                      for mask in masks}
        assert len(increments) == 1
        north, west, east, south = increments.pop()
        assert north == south and east == west
        fundamental = sum((((i*north + j*west) % 2) << k) for k, (i, j) in enumerate(GRID))
        assert (fundamental in masks) == ((511-fundamental) in masks)
        palettes.append({"classes": palette, "collars": masks, "row_parity": north,
                         "column_parity": west, "periodic_source": fundamental in masks})
    assert len(palettes) == 8 and sum(p["periodic_source"] for p in palettes) == 4
    return {"period": 13, "offset": [3, 6], "grid_order": GRID,
            "collar_class_counts": dict(sorted(counts.items())), "classes": representatives,
            "palettes": palettes}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path)
    args = parser.parse_args()
    data = json.dumps(classify(), indent=2) + "\n"
    if args.check:
        assert data == args.check.read_text()
        print("Verified 512 exact collars, 28 classes, eight palettes and four periodic sources.")
    else:
        print(data, end="")
