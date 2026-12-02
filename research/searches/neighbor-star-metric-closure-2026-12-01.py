"""Enumerate corner/flank compatibility for two fixed angle-word pairs.

Run at the repository root with PYTHONPATH=. and the locked arisearch Python.
All metric conclusions use integer angles encoded by rays, set operations
and the reference surface. No numerical feasibility calculation is used.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd
import json

from research.discovery.smith_generate import corner_angles, multiply_angles
from research.discovery.smith_period import witness_for
from research.discovery.smith_refinement_controls import _VORONOI
from research.discovery.smith_transfer_control import _POLYGONS


def argument_sum(indices, angles):
    """Return winding count and primitive signed ray. Each added angle is in (0,π)."""
    ray = (1, 0)
    turns = 0

    def lower(z):
        return z[1] < 0 or (z[1] == 0 and z[0] < 0)

    for i in indices:
        nxt = multiply_angles(ray, angles[i])
        divisor = gcd(*nxt)
        nxt = (nxt[0] // divisor, nxt[1] // divisor)
        turns += lower(ray) and not lower(nxt)
        ray = nxt
    return turns, ray


def angle_stars(polygons):
    angles = [angle for poly in polygons for angle in corner_angles(poly)]
    assert all(imag > 0 for real, imag in angles)
    for i in range(len(angles)):
        wraps, ray = argument_sum([i] * 5, angles)
        assert wraps >= 2 or (wraps == 1 and ray != (1, 0))  # every angle > 2π/5
    stars = []
    for n in range(1, 5):
        for ids in combinations_with_replacement(range(len(angles)), n):
            value = argument_sum(ids, angles)
            assert value != (0, (-1, 0))  # no possible flat-host subdivision
            if value == (1, (1, 0)):
                stars.append(ids)
    assert all(len(s) == 3 for s in stars)
    return stars


def oriented_stars(polygons, stars):
    before, after = {}, {}
    for polygon in polygons:
        base = len(before)
        for i in range(len(polygon)):
            before[base+i] = base + (i-1) % len(polygon)
            after[base+i] = base + (i+1) % len(polygon)

    def sector(i, sign):
        # At a counterclockwise face corner the interior sector starts on the
        # outgoing side and ends on the incoming side. Also give their far tips.
        if sign == 1:
            return i, before[i], after[i], before[i]
        return before[i], i, before[i], after[i]

    result = []
    for star in stars:
        for indices in sorted(set(permutations(star))):
            if indices[0] != min(indices):
                continue
            for signs in product((-1, 1), repeat=len(star)):
                wedges = tuple(zip(indices, signs))
                equalities, here, there = set(), set(), set()
                for x, y in zip(wedges, wedges[1:] + wedges[:1]):
                    _, e, _, far_x = sector(*x)
                    f, _, far_y, _ = sector(*y)
                    if e != f:
                        equalities.add(tuple(sorted((e, f))))
                    here.add((x, y))
                    there.add(((far_y, y[1]), (far_x, x[1])))
                result.append((wedges, frozenset(equalities), here, there))
    return result


def identify(partition, equations):
    labels = list(partition)
    for a, b in equations:
        lo, hi = sorted((labels[a], labels[b]))
        if lo != hi:
            labels = [lo if x == hi else x for x in labels]
    return tuple(labels)


def possible_partitions(stars, side_count):
    """Enumerate all equivalence relations supporting some star at every corner."""
    requirements = [set() for _ in range(side_count)]
    for wedges, equations, _, _ in stars:
        for i, _ in wedges:
            requirements[i].add(equations)
    # A weaker necessary disjunction suffices here. The full stars return
    # in the opposite-end test, so every discarded redundant option is covered.
    minimal = [[x for x in options if not any(y < x for y in options)]
               for options in requirements]
    seen, leaves = set(), set()

    def visit(partition):
        if partition in seen:
            return
        seen.add(partition)
        unfilled = []
        for options in minimal:
            children = {identify(partition, eqs) for eqs in options}
            if partition not in children:
                unfilled.append(children)
        if unfilled:
            for child in min(unfilled, key=len):
                visit(child)
        else:
            leaves.add(partition)

    visit(tuple(range(side_count)))
    complete = set()
    for leaf in leaves:
        coarser = {leaf}
        for a, b in combinations(sorted(set(leaf)), 2):
            coarser.update(identify(p, [(a, b)]) for p in tuple(coarser))
        complete.update(coarser)
    return complete, len(leaves)


def far_end_support(stars, partition):
    allowed = [(wedges, here, there) for wedges, eqs, here, there in stars
               if all(partition[a] == partition[b] for a, b in eqs)]
    while allowed:
        occurrences = set.union(*(here for _, here, _ in allowed))
        survivors = [s for s in allowed if s[2] <= occurrences]
        if len(allowed) == len(survivors):
            break
        allowed = survivors
    return {i for wedges, _, _ in allowed for i, _ in wedges}


def reference(polygons, faces, period):
    placed, seams = [], defaultdict(list)
    for species, sign in faces:
        base = sum(len(p) for p in polygons[:species])
        poly = tuple((sign*x, sign*y) for x, y in polygons[species])
        placed.append((species, poly))
        for i, (a, b) in enumerate(zip(poly, poly[1:] + poly[:1])):
            delta = (b[0]-a[0], b[1]-a[1])
            start = (a[0] % period, a[1] % period)
            end = (b[0] % period, b[1] % period)
            key = min((start, delta), (end, (-delta[0], -delta[1])))
            seams[key].append((base+i, delta))
    pairs = set()
    for slots in seams.values():
        assert len(slots) == 2
        (a, u), (b, v) = slots
        assert u == (-v[0], -v[1])
        if a != b:
            pairs.add(tuple(sorted((a, b))))
    certificate = witness_for({"id":"reference", "polygons":polygons},
                              placed, ((period, 0), (0, period)), "reference")
    assert certificate["verification"]["valid"]
    return sorted(pairs)


def audit(polygons, faces, period):
    angle_words = angle_stars(polygons)
    stars = oriented_stars(polygons, angle_words)
    target = reference(polygons, faces, period)
    total = sum(map(len, polygons))
    partitions, leaf_count = possible_partitions(stars, total)
    missing = Counter()
    for p in partitions:
        if len(far_end_support(stars, p)) == total:
            missing[tuple((a, b) for a, b in target if p[a] != p[b])] += 1
    if len(polygons[0]) == 8:
        assert set(missing) == {(), ((0, 4),)}
        # Opposite octagon sides have opposite directions. The three
        # reference equalities linking sides i and i+4 via pentagon flanks
        # for i in {1,2,3} leave only sides 0,4 in vector closure.
        assert all((polygons[0][i][0]+polygons[0][i+4][0],
                    polygons[0][i][1]+polygons[0][i+4][1]) == (0, 0) for i in range(4))
        labels = identify(tuple(range(total)), [p for p in target if p != (0, 4)])
        assert all(labels[i] == labels[i+4] for i in (1, 2, 3))
    else:
        assert set(missing) == {()}
    return {"sides":list(map(len, polygons)), "angle_stars":angle_words, "reference_seams":target,
            "corner_leaves":leaf_count, "corner_partitions":len(partitions),
            "far_end_survivors":[{"missing":key,"count":value} for key,value in sorted(missing.items())]}


if __name__ == "__main__":
    print(json.dumps([
        audit(_VORONOI, ((0,1),(1,1),(1,-1)), 338),
        audit(_POLYGONS, ((0,1),(0,-1),(1,1),(1,-1)), 1256640),
    ], indent=2))
