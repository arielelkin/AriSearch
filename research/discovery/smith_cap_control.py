"""Find unfillable sub-straight exposed sectors in the December cap patches."""

from functools import cmp_to_key
from itertools import combinations, product
from pathlib import Path
from runpy import run_path


METRIC = (
    Path(__file__).resolve().parents[1]
    / "searches"
    / "p5q7-dual-endpoint-metric-2026-12-01.sage"
)


def gap_records(patch, prototypes, cross, sign, root):
    def dot(u, v):
        value = u.conjugate() * v
        return (value + value.conjugate()) / 2

    def half(ray):
        y = sign(cross(root**0, ray))
        return 0 if y > 0 or y == 0 and sign(dot(root**0, ray)) > 0 else 1

    def compare_rays(u, v):
        return half(u) - half(v) or -sign(cross(u, v))

    def code(first, last):
        return last * first.conjugate() / (last.conjugate() * first)

    def supports(loop, vertex):
        edges = []
        orientation = sign(cross(loop[1] - loop[0], loop[2] - loop[1]))
        for i, start in enumerate(loop):
            edge = orientation * (loop[(i + 1) % len(loop)] - start)
            side = sign(cross(edge, vertex - start))
            if side < 0:
                return None
            if side == 0:
                edges.append(edge)
        return edges

    inventory = set()
    for loop in prototypes:
        for i, vertex in enumerate(loop):
            first = loop[(i + 1) % len(loop)] - vertex
            last = loop[i - 1] - vertex
            assert sign(cross(first, last)) > 0
            assert sign(dot(first, last)) <= 0
            inventory.add(code(first, last))
    degrees = {root**(2 * degree): degree for degree in range(1, 180)}
    checked = {}
    visited = set()
    for tile, loop in enumerate(patch):
        for corner, vertex in enumerate(loop):
            if vertex in visited:
                continue
            visited.add(vertex)
            incident = [edges for body in patch if (edges := supports(body, vertex)) is not None]
            rays = sorted(
                (ray for edges in incident for edge in edges for ray in (edge, -edge)),
                key=cmp_to_key(compare_rays),
            )
            unique = []
            for ray in rays:
                if not unique or compare_rays(unique[-1], ray):
                    unique.append(ray)
            # Opposite supporting rays are included in the sweep for testing
            # membership. Only actual changes in occupancy delimit whole gaps.
            sectors = []
            for first, last in zip(unique, unique[1:] + unique[:1]):
                direction = first + last if sign(cross(first, last)) > 0 else root**90 * first
                occupied = any(all(sign(cross(edge, direction)) > 0 for edge in edges)
                               for edges in incident)
                sectors.append(occupied)
            if not any(sectors):
                continue
            angles = []
            for i, occupied in enumerate(sectors):
                if occupied or not sectors[i - 1]:
                    continue
                end = (i + 1) % len(sectors)
                while not sectors[end]:
                    end = (end + 1) % len(sectors)
                first, last = unique[i], unique[end]
                if sign(cross(first, last)) <= 0:
                    continue
                angle = code(first, last)
                if angle not in inventory:
                    angles.append(degrees.get(angle, "nonintegral degree"))
            if angles:
                checked[tile, corner] = angles
    return checked


def run():
    data = run_path(str(METRIC))
    a, b = data["P"], data["Q"]
    attach, cap_options, separated = (data[key] for key in ("attach", "cap_options", "separated"))
    cross, sign, root = (data[key] for key in ("cross", "sign", "z"))
    records = {}
    for reverse in (False, True):
        start, end = (b[4], b[3]) if reverse else (b[3], b[4])
        mate = attach(b, 5, start, end, not reverse)
        far3, far4 = (mate[0], mate[4]) if reverse else (mate[4], mate[0])
        lefts = cap_options(b[3], b[2], far3)
        rights = cap_options(b[4], b[5], far4)
        results = []
        for (_, left), (_, right) in product(lefts, rights):
            patch = (b, mate, left, right)
            if all(separated(x, y) for x, y in combinations(patch, 2)):
                results.append(gap_records(patch, (a, b), cross, sign, root))
        records[reverse] = results
        print("reversed" if reverse else "preserved", results)
    return records


if __name__ == "__main__":
    run()
