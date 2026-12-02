"""Exact simultaneous growth of the prescribed changed-tip mixed seed."""

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

native = run_path(str(Path(__file__).resolve().parents[1] /
                      "reviews/row-three-changed-angle-q2-star-check.py"))
K, z, QQ = (native[key] for key in ("K", "z", "QQ"))
det, sign = native["det"], native["sign"]
place, separate = native["place"], native["separate"]
disk, options = native["disk"], native["options"]
t = QQ(1001)/1000
phi = z**2 + z**-2
b = -z**7 + z**6 - z**4 + z**3
g = 1+b
lengths = {"P": (1,t,g,1+(t-g)/phi,g+(t-1)/phi), "Q": (1,b,g,1,1,b)}
directions = {"P": (0,4,8,12,16), "Q": (0,4,8,11,17,18)}
a, u, v = 1+z**11+z**17, z**4+z**18, z**8
assert det(u,v)
assert b == -det(a,v)/det(u,v)
assert g == -det(u,a)/det(u,v)
assert all(sign(x)>0 for x in (b,1-b,g-t,t-1))
for kind, word in lengths.items():
    native["NATIVE"][kind] = native["walk"](word, directions[kind])

O = K(0)
U, B, G = z**2, b*z**14, g*z**8
A, E = U+b*z**18, t*U
radius = QQ(1)/4000


def gaps(faces, at):
    return native["repr_gaps"](native["vacancies"](faces, at))


def possible(size):
    return size == 0 or any(angle <= size and possible(size-angle)
                            for angle in (4,6,7,8,9,10))


def impossible_frontier(faces):
    return {at: tuple(gap for gap in gaps(faces, at) if not possible(gap[1]))
            for at in dict.fromkeys(sum(faces, ()))
            if any(not possible(gap[1]) for gap in gaps(faces, at))}


def distinct(faces):
    unique = {}
    for face in faces:
        unique.setdefault(frozenset(face), face)
    return tuple(unique.values())


def overlaps(faces):
    return tuple((i,j) for i,j in combinations(range(len(faces)),2)
                 if not separate(faces[i],faces[j]))


def report_bad(faces):
    bad = impossible_frontier(faces)
    return [(tuple((i,j) for i,f in enumerate(faces) for j,p in enumerate(f) if p == at),
             free) for at, free in bad.items()]


def check_patch():
    q, qg, qb, hq = place("Q", 2, False, 8, O)
    r, rb, ru, hr = place("Q", 0, True, 14, O)
    p, pe, pg, hp = place("P", 2, True, 2, O)
    assert (hq,hr,hp) == (0,2,16)
    assert (qg,qb,rb,ru,pe,pg) == (G,B,B,U,E,G)
    base = (q,r,p)
    assert not overlaps(base)
    disk(base,O,radius)
    base_gaps = tuple(gaps(base,v) for v in (U,B,G))
    assert base_gaps == (((18,4),), ((10,5),), ((4,7),))
    print("base gaps", base_gaps)
    stats = Counter()
    geometric = set()
    for hand, f, ends, _ in options(U,18,4):
        assert ends == (U+z**18,U+U)
        unit_patch = base+(f,)
        assert not overlaps(unit_patch)
        disk(unit_patch,U,radius)
        print("U fill",hand,"A and E gaps",gaps(unit_patch,A),gaps(unit_patch,E),
              "bad frontier", report_bad(unit_patch))
        ((ha,sa),), ((he,se),) = gaps(unit_patch,A), gaps(unit_patch,E)
        assert (ha,sa,he,se) == (14,4,2,4)
        for oa, oe in product(options(A,ha,sa),options(E,he,se)):
            faces = distinct(unit_patch+(oa[1],oe[1]))
            clashes = overlaps(faces)
            key = (len(faces),bool(clashes))
            stats[key] += 1
            if clashes:
                print(hand,oa[0],oe[0],len(faces),"overlap",clashes)
                continue
            for point in (O,U,A,E):
                disk(faces,point,radius)
            geometric.add(frozenset(map(frozenset,faces)))
            assert oa[2] == (A+z**14,A+z**18) and oe[2] == (E+z**2,E+z**6)
            a_ends, e_ends = (tuple(gaps(faces,v) for v in option[2]) for option in (oa,oe))
            assert a_ends == {
                "Q4D": (((14,1),), ((15,13),)),
                "Q4R": (((14,3),), ((17,11),)),
            }[oa[0]]
            assert e_ends == {
                "Q4D": (((12,11),), ((3,7),)),
                "Q4R": (((12,13),), ((5,5),)),
            }[oe[0]]
            u_ends = tuple(gaps(faces,v) for v in ends)
            assert u_ends == {
                "Q4D": (((18,1),), ((19,3),)),
                "Q4R": (((18,3),), ((1,1),)),
            }[hand]
            assert impossible_frontier(faces)[B] == ((10,5),)
            print(hand,oa[0],oe[0],len(faces),"four disks",
                  "remote ends", (u_ends,a_ends,e_ends), "bad frontier", report_bad(faces))
    assert stats == {(6, False): 8} and len(geometric) == 8
    print("simultaneous census",dict(stats))


def check_compulsory_geometry():
    """Confirm the compulsory flank loss directly from polygon supports."""
    host, tip, _, _ = place("Q",5,False,0,O)
    assert tip == b
    tested = 0
    for first, last in ((4,7), (7,4)):
        for one, two in product(options(O,9,first), options(O,9+first,last)):
            faces = (host, one[1], two[1])
            assert not overlaps(faces)
            disk(faces,O,radius)
            assert two[2][1] in (K(1),g)
            assert gaps(faces,tip) == ((0,2),)
            tested += 1
    assert tested == 8
    print("eight compulsory Q5 stars pack at the center and leave the same 36-degree gap")


if __name__ == "__main__":
    check_patch()
    check_compulsory_geometry()
