"""Exact simultaneous growth from the exceptional hexagon's old center."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

native = run_path(str(Path(__file__).resolve().parents[1] /
                      "reviews/row-three-changed-angle-q2-star-check.py"))
K, z, QQ = (native[key] for key in ("K", "z", "QQ"))
det, sign = native["det"], native["sign"]
place, separate = native["place"], native["separate"]
disk, options = native["disk"], native["options"]
phi = z**2 + z**-2
u = z**4 + z**15
a = 1 + z**7 + z**13
g = -det(u, a) / det(u, z**5)
b = -(a + g*z**5) / u
t = QQ(1001)/1000
d = (g-t)/phi
lengths = {"P": (1,t,g,1-d,g+(t-1)/phi), "Q": (1,b,g,1,1,b)}
assert g == g.conjugate() and b == b.conjugate()
assert a + g*z**5 + b*u == 0
for kind, word in lengths.items():
    native["NATIVE"][kind] = native["walk"](word, native["headings"][kind])

O = K(0)
U, B, G = z**19, b*z**14, g*z**5
q, qg, qb, rq = place("Q", 2, False, 5, O)
r, rb, ru, rr = place("Q", 0, True, 14, O)
assert (rq, rr) == (0, 19)
assert (qg, qb, rb, ru) == (G, B, B, U)
radius = QQ(1)/4000


def gaps(faces, at):
    return native["repr_gaps"](native["vacancies"](faces, at))


@cache
def angle_possible(size):
    return size == 0 or any(angle <= size and angle_possible(size-angle)
                            for angle in (4, 5, 6, 8, 9, 10))


def impossible_frontier(faces):
    return tuple((at, gap) for at in dict.fromkeys(sum(faces, ()))
                 for gap in gaps(faces, at) if not angle_possible(gap[1]))


def pack(faces):
    return all(separate(f, h) for f, h in combinations(faces, 2))


def check_star(corner, hand, overrun):
    p, e, pg, turn = place("P", corner, hand, 19, O)
    assert turn == (13 if hand else 7)
    faces = (q, r, p)
    assert e == overrun*z**19 and pg == G
    assert sign(overrun-1) > 0 and sign(2-overrun) > 0
    assert pack(faces)
    assert [gaps(faces, v) for v in (U, e, B, G)] == [
        ((15, 4),), ((9, 14),), ((10, 6),), ((1, 6),)]
    disk(faces, O, radius)
    x, y = U+z**15, U+z**19
    terminal = U+b*z**15
    assert sign(b) > 0 and sign(1-b) > 0
    assert r[3] == terminal
    u_fills = tuple(options(U, 15, 4))
    assert tuple(label for label, *_ in u_fills) == ("Q4D", "Q4R")
    for label, f, ends, _ in u_fills:
        assert ends == (x, y)
        unit_patch = faces+(f,)
        assert pack(unit_patch)
        disk(unit_patch, U, radius)
        assert [gaps(unit_patch, v) for v in (x, y, e)] == [
            ((5, 12),), ((17, 12),), ((19, 4),)]
        # The shorter Q0R edge ends strictly inside the Q4 flank.
        assert native["tangent"](r, terminal) == native["wedge"](5, 9)
        assert native["tangent"](f, terminal) == native["wedge"](15, 10)
        assert impossible_frontier(unit_patch) == ((terminal, (14, 1)),)

        totals = Counter()
        b_fills, g_fills = tuple(options(B, 10, 6)), tuple(options(G, 1, 6))
        assert len(b_fills) == len(g_fills) == 12
        for (_, fb, _, _), (_, fg, _, _) in product(b_fills, g_fills):
            grown = unit_patch+(fb, fg)
            if not pack(grown):
                totals["overlap"] += 1
                continue
            for point in (O, U, B, G):
                disk(grown, point, radius)
            assert (terminal, (14, 1)) in impossible_frontier(grown)
            totals["four disks with terminal gap"] += 1
        assert totals == {"four disks with terminal gap": 144}
        print(corner, hand, label, dict(totals))

        # Construct a seven-tile packing for each hand at the overrun.
        fb = place("P", 0, False, 10, B)[0]
        fg = place("P", 0, False, 1, G)[0]
        e_fills = tuple(options(e, 19, 4))
        assert tuple(label for label, *_ in e_fills) == ("Q4D", "Q4R")
        for elabel, fe, _, _ in e_fills:
            grown = unit_patch+(fe, fb, fg)
            assert pack(grown)
            for point in (O, U, e, B, G):
                disk(grown, point, radius)
            assert set(impossible_frontier(grown)) == {(terminal, (14, 1)), (y, (17, 2))}
            print("seven-tile packing with five disks", corner, hand, label, elabel)


if __name__ == "__main__":
    print("g", g, "b", b)
    check_star(2, True, t)
    check_star(3, False, 1-d)
