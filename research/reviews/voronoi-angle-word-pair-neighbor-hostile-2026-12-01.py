"""Independent star-and-equality SAT audit of the two fixed cyclic angle words."""
from collections import defaultdict
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import runpy

import z3

HERE = Path(__file__).resolve().parent
REFERENCE = runpy.run_path(str(HERE.parent/"searches/voronoi-control-corona-ranks-2026-12-01.py"))


def angle_inventory(polys):
    angles = []
    for p in polys:
        for i, (x, y) in enumerate(p):
            (lx, ly), (rx, ry) = p[i-1], p[(i+1) % len(p)]
            a, b = lx-x, ly-y
            c, d = rx-x, ry-y
            dot, cross = a*c+b*d, b*c-a*d
            assert cross > 0 and cross > dot
            octant = 1 if dot > 0 else 2 if cross > -dot else 3
            angles.append((dot, cross, octant))
    complete, flat = [], []
    for size in range(2, 8):
        for word in combinations_with_replacement(range(len(angles)), size):
            real, imag, low = 1, 0, 0
            for j in word:
                x, y, octant = angles[j]
                real, imag = real*x-imag*y, imag*x+real*y
                low += octant
            if imag:
                continue
            assert real
            # The true phase, in eighth turns, belongs to [low,low+size).
            if real > 0 and low <= 8 < low+size:
                complete.append(word)
            if real < 0 and low <= 4 < low+size:
                flat.append(word)
    assert not flat
    assert all(len(w) == 3 and min(w) < len(polys[0]) <= max(w) for w in complete)
    return complete


def original_seams(polys, reps, period):
    segments = defaultdict(list)
    for k, (t, sign) in enumerate(reps):
        p = polys[t]
        base = 0 if t == 0 else len(polys[0])
        for a,b in product(range(-1, 2), repeat=2):
            for i, (u,v) in enumerate(zip(p, p[1:]+p[:1])):
                e = tuple((sign*x+a*period,sign*y+b*period) for x,y in (u,v))
                segments[tuple(sorted(e))].append(((k,a,b),base+i,e))
    targets = set()
    for sides in segments.values():
        if not any(site[1:] == (0,0) for site, _, _ in sides):
            continue
        ((_,i,e),(_,j,f)) = sides
        assert e == f[::-1]
        if i != j:
            targets.add(tuple(sorted((i,j))))
    return sorted(targets)


def audit(polys, reps, period):
    count = sum(map(len, polys))
    labels = [z3.Int(f"length_class_{i}") for i in range(count)]
    next_tip, prev_tip = [], []
    for p in polys:
        base = len(next_tip)
        for i in range(len(p)):
            next_tip.append(base+(i+1) % len(p))
            prev_tip.append(base+(i-1) % len(p))

    def facing(wedge, clockwise_end):
        # Clockwise traversal of a positive (CCW-indexed) tile leaves
        # its wedge on the forward native side. Reflection interchanges
        # forward and backward. Return native side and far corner pose.
        tip, positive = wedge
        if positive == clockwise_end:
            return tip, (next_tip[tip], positive)
        return prev_tip[tip], (prev_tip[tip], positive)

    solver = z3.Solver()
    observed = defaultdict(list)
    needed = defaultdict(list)
    at_corner = defaultdict(list)
    all_stars = angle_inventory(polys)
    for star in all_stars:
        for seq in set(permutations(star)):
            if seq[0] != min(seq):
                continue
            for signs in product((False, True), repeat=3):
                wedges = tuple(zip(seq, signs))
                flag = z3.Bool(str(wedges))
                for i, left in enumerate(wedges):
                    right = wedges[(i+1) % len(wedges)]
                    at_corner[left[0]].append(flag)
                    edge1, far1 = facing(left, True)
                    edge2, far2 = facing(right, False)
                    solver.add(z3.Implies(flag, labels[edge1] == labels[edge2]))
                    observed[(left,right)].append(flag)
                    needed[(far2,far1)].append(flag)
    for corner in range(count):
        solver.add(z3.Or(at_corner[corner]))
    for key, flags in needed.items():
        solver.add(z3.Implies(z3.Or(flags), z3.Or(observed[key])))
    assert solver.check() == z3.sat
    targets = original_seams(polys, reps, period)
    free = []
    for i, j in targets:
        reply = solver.check(labels[i] != labels[j])
        assert reply in (z3.sat, z3.unsat)
        if reply == z3.sat:
            free.append((i,j))
    print(tuple(map(len, polys)), "full stars", len(all_stars), "required seams",
          sorted(set(targets)-set(free)), "combinatorially optional", free)
    if len(polys[0]) == 8:
        assert len(all_stars) == 8 and free == [(0,4)]
        for i in (1,2,3):
            assert solver.check(labels[i] != labels[i+4]) == z3.unsat
        p = polys[0]
        for j in range(4):
            assert tuple(-z for z in p[j]) == p[j+4]
    else:
        assert len(all_stars) == 4 and not free


if __name__ == "__main__":
    audit(REFERENCE["SMALL"], ((0,1),(1,1),(1,-1)), 338)
    audit(REFERENCE["LARGE"], ((0,1),(1,1),(0,-1),(1,-1)), 1256640)
