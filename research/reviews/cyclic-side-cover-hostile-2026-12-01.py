"""Finite endpoint chain enumeration and minimal contiguous corner contradictions."""
from itertools import permutations
import json
from pathlib import Path
import runpy

from sage.all import AA

BASE = Path(__file__).resolve().parents[2]
ANGLE = runpy.run_path(str(Path(__file__).with_name("corner-charge-mixed-candidates-hostile-2026-12-01.py")))


def inspect(polys):
    words = [ANGLE["native_angles"](p) for p in polys]
    angles = sorted(set(sum(words, [])))
    stars, half = [], []
    for ids in ANGLE["stars"](angles):
        phase = (1, 0)
        star = tuple(angles[i] for i in ids)
        for a,b in star:
            c,d = phase
            phase = (a*c-b*d,b*c+a*d)
        assert not phase[1]
        stars.append(star)
        if phase[0] < 0:
            half.append(star)
    together = {pair for star in stars for pair in permutations(star, 2)}
    flat = {pair for star in half for pair in permutations(star, 2)}
    may_over = set(sum(half, ()))
    corners = {tri for star in stars for tri in permutations(star, 3)}
    corners.update((None,a,b) for a,b in flat)
    corners.update((a,b,None) for a,b in flat)
    groups = []
    for p,w in zip(polys,words):
        edges = []
        for i, (x,y) in enumerate(p):
            xx, yy = p[(i+1) % len(p)]
            size = AA((xx-x)**2+(yy-y)**2).sqrt()
            edges.append((size,w[i],w[(i+1) % len(w)]))
        groups.append(edges)
    choices = [(s,a,b) for group in groups for s,x,y in group for a,b in ((x,y),(y,x))]
    minimum = min(size for size,_,_ in choices)

    def options(T, left, right):
        supported = set()

        def consider(chain):
            first, final = chain[0], chain[-1]
            for a in ((None,) if left in may_over else ()) + ((first[1],) if (left,first[1]) in together else ()):
                for b in ((None,) if right in may_over else ()) + ((final[2],) if (right,final[2]) in together else ()):
                    if len(chain) == 1:
                        fits = first[0] > T if None in (a,b) else first[0] == T
                    else:
                        # Subtract exact interior lengths and full endpoint edges.
                        # Each truncated endpoint contributes in (0,its length).
                        remain = T-sum(row[0] for row in chain[1:-1])
                        slack = 0
                        for value, edge in ((a,first),(b,final)):
                            if value is None:
                                slack += edge[0]
                            else:
                                remain -= edge[0]
                        fits = 0 < remain < slack if slack else remain == 0
                    if fits:
                        supported.add((a,b))
        pending = [(row,) for row in choices]
        while pending:
            chain = pending.pop()
            consider(chain)
            # At least len(new)-2 entire edges in any extended chain.
            if (len(chain)-1)*minimum < T:
                pending.extend(chain + (row,) for row in choices if (chain[-1][2],row[1]) in flat)
        return supported

    result = []
    for sides in groups:
        n = len(sides)
        states = [options(*s) for s in sides]
        local = []
        for i in range(n):
            prev = {b for _,b in states[(i-1)%n]}
            nxt = {a for a,_ in states[i]}
            root = sides[i][1]
            combos = [(b,root,a) for b in prev for a in nxt if (b,root,a) in corners]
            if not combos:
                local.append((i, root, prev, nxt))
        short = []
        for length in range(1,n):
            for start in range(n):
                supported = set(states[start])
                for step in range(1,length+1):
                    j = (start+step) % n
                    root = sides[j][1]
                    supported = {(a,d) for a,b in supported for c,d in states[j] if (b,root,c) in corners}
                if not supported:
                    short.append((start,length))
            if short:
                break
        result.append((list(map(len,states)),local,short))
    return words,stars,half,result


if __name__ == "__main__":
    path = BASE/"research/discovery/runs/smith-pilot-2026-12-01/candidates.json"
    rec, = [r for r in json.loads(path.read_text()) if r["id"] == "free-0-2743"]
    words, stars, half, result = inspect(rec["polygons"])
    for counts, local, _ in result:
        print("side option counts", counts, "impossible corner indices", [row[0] for row in local])
    print("half stars", half)
    print("full stars", [s for s in stars if s not in half])
    assert [row[0] for row in result] == [[3,1,4,1,1,1],[4,1,4,4,3]]
    assert all(row[2] for row in result)
    assert (3, (1,2), {None}, {None}) in result[0][1]
    assert (0, (-1,2), {None,(-3,4)}, {None}) in result[1][1]
    assert set(half) == {((-1,2),(1,2)), ((0,1),(0,1))}
    pairs = {pair for star in stars for pair in permutations(star,2)}
    assert not any(((-2,1),ang) in pairs for ang in [(1,2),(-2,1),(-11,2)])
    assert {ang for first,ang in pairs if first == (-3,1)} == {(-1,3),(0,1)}
    assert not any((-4,17) in star and set(star) <= set(words[1]) for star in stars)
