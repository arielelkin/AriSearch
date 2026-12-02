"""Independent native-side coverage as a reachable set of split coordinates."""
from itertools import permutations
import json
from pathlib import Path
import runpy
import sys

from sage.all import AA

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE))
from research.discovery.smith_refinement_controls import _POSITIVES
from research.discovery.smith_transfer_control import _POLYGONS

ANGLE = runpy.run_path(str(Path(__file__).with_name("corner-charge-mixed-candidates-hostile-2026-12-01.py")))


def relations(angles):
    inventory = ANGLE["stars"](angles)
    pairs, flat_pairs, flat_angles, used = set(), set(), set(), set()
    for star in inventory:
        xs = [angles[k] for k in star]
        real, imag = 1, 0
        for c, s in xs:
            real, imag = real*c-imag*s, real*s+imag*c
        assert imag == 0 and real
        used.update(xs)
        pairs.update(permutations(xs, 2))
        if real < 0:
            flat_pairs.update(permutations(xs, 2))
            flat_angles.update(xs)
    return pairs, flat_pairs, flat_angles, used


def overlaps(a, b, c, d):
    """Intersection of (a,b) and (c,d), treating collapsed intervals as singletons."""
    if a == b:
        return c < a < d if c != d else a == c
    if c == d:
        return a < c < b
    return max(a, c) < min(b, d)


def examine(polys, check_omission):
    words = [ANGLE["native_angles"](p) for p in polys]
    if check_omission:
        for w in words:
            _, _, _, used = relations(sorted(set(w)))
            assert set(w) - used
    both, adjacent, over, _ = relations(sorted(set(words[0]+words[1])))
    sides = []
    for p, w in zip(polys, words):
        edges = []
        for i, (x, y) in enumerate(p):
            xx, yy = p[(i+1) % len(p)]
            size = AA((xx-x)**2+(yy-y)**2).sqrt()
            edges.append((size, w[i], w[(i+1) % len(p)]))
        sides.append(edges)
    choices = [(s,a,b) for edges in sides for s,u,v in edges for a,b in [(u,v),(v,u)]]

    def can_cover(host, left, right):
        stack = []
        for size, x, y in choices:
            # First edge starts at a point in (-size,0), or exactly 0.
            starts = []
            if left in over:
                starts.append((-size, 0))
            if (left,x) in both:
                starts.append((0,0))
            for a,b in starts:
                # The first edge itself reaches the other end of the host.
                if (right,y) in both and overlaps(a,b,host-size,host-size):
                    return True
                if right in over and overlaps(a,b,host-size,host):
                    return True
                # Its right endpoint is a possible first interior split.
                lo, hi = a+size, b+size
                if overlaps(lo, hi, 0, host):
                    stack.append((lo,hi,y))
        # lo..hi is the current last split coordinate. It is an open interval
        # or a point. Adding an entire next edge translates these coordinates.
        # All positive increments ensure that an earlier split was inside
        # whenever the first and final splits are. This permits deferred clipping.
        while stack:
            lo,hi,previous = stack.pop()
            for size,x,y in choices:
                if (previous,x) not in adjacent:
                    continue
                if (right,y) in both and overlaps(lo,hi,host-size,host-size):
                    return True
                if right in over and overlaps(lo,hi,host-size,host):
                    return True
                nxt, end = lo+size, hi+size
                if overlaps(nxt, end, 0, host):
                    stack.append((nxt,end,y))
        return False

    return [[j for j, edge in enumerate(group) if not can_cover(*edge)] for group in sides]


def main():
    directory = BASE/"research/discovery/runs/smith-pilot-2026-12-01"
    records = json.loads((directory/"candidates.json").read_text())
    rows = [r for r in records if len(r["angles"]["remaining_species"]) == 2 and
            all(k["excluded_species"] for k in r["angles"]["omissions"])]
    expected = json.loads((BASE/"research/certificates/arbitrary-overhang-side-cover-2026-12-01.json").read_text())
    assert len(rows) == len(expected) == 14
    passed = []
    for row in rows:
        result = examine(row["polygons"], check_omission=True)
        assert result == expected[row["id"]], (row["id"], result)
        if result == [[], []]:
            passed.append(row["id"])
        print(row["id"], result)
    assert passed == ["free-0-2743"]
    for name,p in [(r[0],r[1]) for r in _POSITIVES] + [("transfer", _POLYGONS)]:
        assert examine(p, check_omission=False) == [[],[]]
        print(name, "passed")


if __name__ == "__main__":
    main()
