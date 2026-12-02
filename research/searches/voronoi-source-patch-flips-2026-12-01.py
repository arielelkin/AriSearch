"""Look for exactly interchangeable finite unions inside two periodic Voronoi tilings."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.discovery.smith_refinement_controls import _VORONOI
from research.discovery.smith_transfer_control import _POLYGONS, _PERIODS


def edges(poly):
    return [tuple(sorted((p, q))) for p, q in zip(poly, poly[1:] + poly[:1])]


def normalize(cells):
    row, col = min((i, j) for i, j, k in cells)
    return tuple(sorted((i-row, j-col, k) for i, j, k in cells))


def exposed(placed):
    boundary = Counter(e for _, poly in placed for e in edges(poly))
    assert max(boundary.values()) <= 2
    lines = defaultdict(list)
    for (a, b), multiplicity in boundary.items():
        if multiplicity != 1:
            continue
        dx, dy = b[0]-a[0], b[1]-a[1]
        scale = gcd(dx, dy)
        dx, dy = dx//scale, dy//scale
        lines[dx, dy, dx*a[1]-dy*a[0]].append((a, b))
    # Domain is a closed union of cells. Its boundary as a point set does
    # not depend on straight subdivisions or incident tile labels.
    result = []
    for group in lines.values():
        group.sort()
        a, b = group[0]
        for c, d in group[1:]:
            if c == b:
                b = d
            else:
                result.append((a, b))
                a, b = c, d
        result.append((a, b))
    return result


def normalized_exteriors(placed):
    sides = exposed(placed)
    def length2(edge):
        a, b = edge
        return sum((x-y)**2 for x, y in zip(a, b))
    longest = max(map(length2, sides))
    frames = []
    for edge in sides:
        if length2(edge) != longest:
            continue
        for a, b in (edge, edge[::-1]):
            dx, dy = b[0]-a[0], b[1]-a[1]
            for sign in (-1, 1):
                def to_frame(p):
                    x, y = p[0]-a[0], p[1]-a[1]
                    return x*dx+y*dy, sign*(dx*y-dy*x)
                outside = tuple(sorted(tuple(sorted((to_frame(p), to_frame(q)))) for p, q in sides))
                # Frames with differing rotation/reflection may give the same
                # outside but different interiors, including on the same patch.
                frames.append((outside, (a, dx, dy, sign)))
    key = min(x[0] for x in frames)
    for outside, (a, dx, dy, sign) in frames:
        if outside == key:
            def to_frame(p):
                x, y = p[0]-a[0], p[1]-a[1]
                return x*dx+y*dy, sign*(dx*y-dy*x)
            inside = tuple(sorted((s, tuple(sorted(map(to_frame, poly)))) for s, poly in placed))
            yield key, inside, [a, dx, dy, sign]


def run(source, max_size):
    if source == "three":
        motifs = ((0, _VORONOI[0]), (1, _VORONOI[1]),
                  (1, tuple((-x, -y) for x, y in _VORONOI[1])))
        period = 338
    else:
        motifs = (*enumerate(_POLYGONS),
                  *((k, tuple((-x, -y) for x, y in poly)) for k, poly in enumerate(_POLYGONS)))
        period = _PERIODS[0][0]
    @lru_cache(None)
    def placed(i, j, k):
        species, poly = motifs[k]
        return species, tuple((x+i*period, y+j*period) for x, y in poly)
    adj = {}
    for k in range(len(motifs)):
        own = edges(placed(0, 0, k)[1])
        incident = Counter()
        ns = []
        for i, j, s in product(range(-2, 3), range(-2, 3), range(len(motifs))):
            if (i, j, s) != (0, 0, k):
                common = set(own).intersection(edges(placed(i, j, s)[1]))
                if common:
                    assert len(common) == 1
                    incident.update(common)
                    ns.append((i, j, s))
        assert set(incident) == set(own) and max(incident.values()) == 1
        adj[k] = ns
    current = {((0, 0, k),) for k in range(len(motifs))}
    seen = {}; rows = []
    for size in range(1, max_size+1):
        next_level = set()
        for cells in sorted(current):
            tiles = tuple(placed(*c) for c in cells)
            for outside, inside, frame in normalized_exteriors(tiles):
                previous = seen.setdefault(outside, (inside, cells, frame))
                if previous[0] != inside:
                    return {"source": source, "counts": rows, "first_flip_size": size,
                            "first": previous[1:], "second": [cells, frame]}
            if size < max_size:
                for i, j, k in cells:
                    for a, b, q in adj[k]:
                        cell = (i+a, j+b, q)
                        if cell not in cells:
                            next_level.add(normalize((*cells, cell)))
        rows.append({"tiles": size, "indexed_animals": len(current), "distinct_outsides_cumulative": len(seen)})
        current = next_level
    return {"source": source, "counts": rows, "first_flip_size": None}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=5)
    parser.add_argument("--source", choices=("three","four","both"), default="both")
    args = parser.parse_args()
    sources = ("three", "four") if args.source == "both" else (args.source,)
    print(json.dumps([run(source, args.max_size) for source in sources], indent=2))
