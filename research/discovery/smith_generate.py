"""Exact Cartesian candidate generation for a bounded discovery pilot."""

from itertools import combinations_with_replacement
from math import gcd
from random import Random


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def hull(points):
    points = sorted(set(points))
    if len(points) < 3:
        return points
    chains = []
    for order in (points, reversed(points)):
        chain = []
        for point in order:
            while len(chain) >= 2 and cross(*chain[-2:], point) <= 0:
                chain.pop()
            chain.append(point)
        chains.append(chain[:-1])
    return chains[0] + chains[1]


def add(point, direction, length):
    return tuple(value + length * step for value, step in zip(point, direction))


def squared_distance(a, b):
    return sum((x - y)**2 for x, y in zip(a, b))


def distance_signature(polygon):
    """Complete similarity invariant up to cyclic order and reflection."""
    variants = []
    for order in (polygon, polygon[::-1]):
        for shift in range(len(order)):
            shifted = order[shift:] + order[:shift]
            distances = [
                squared_distance(a, b)
                for i, a in enumerate(shifted)
                for b in shifted[i + 1:]
            ]
            divisor = gcd(*distances)
            variants.append(tuple(distance // divisor for distance in distances))
    return min(variants)


def wedge_hull(rng, wedges):
    """Solve two ordered corner constraints with integer points in their intersection."""
    required = []
    for origin, first, last in wedges:
        required.extend([
            origin,
            add(origin, first, rng.randint(1, 4)),
            add(origin, last, rng.randint(1, 4)),
        ])

    def inside(point):
        return all(
            cross(origin, add(origin, first, 1), point) >= 0
            and cross(origin, point, add(origin, last, 1)) >= 0
            for origin, first, last in wedges
        )

    if not all(map(inside, required)):
        return None
    origins = [origin for origin, _, _ in wedges]
    lower_x = min(point[0] for point in origins) - 12
    upper_x = max(point[0] for point in origins) + 12
    lower_y = min(point[1] for point in origins) - 12
    upper_y = max(point[1] for point in origins) + 12
    extras = [(rng.randint(lower_x, upper_x), rng.randint(lower_y, upper_y))
              for _ in range(rng.randint(1, 7))]
    return hull(required + list(filter(inside, extras)))


def placed(polygon, tile, origin=(0, 0), reflect=False, half_turn=False):
    sign = -1 if half_turn else 1
    x_sign = -sign if reflect else sign
    points = [(x_sign * (x - origin[0]), sign * (y - origin[1]))
              for x, y in polygon]
    return {"tile": tile, "polygon": points[::-1] if reflect else points}


def ray_lengths(polygon, corner):
    index = polygon.index(corner)
    lengths = {}
    neighbors = (polygon[index - 1], polygon[(index + 1) % len(polygon)])
    for x, y in neighbors:
        dx, dy = x - corner[0], y - corner[1]
        length = gcd(dx, dy)
        lengths[dx // length, dy // length] = length
    return lengths


def junction_contacts(motif):
    lengths = {}
    for tile in motif:
        for ray, length in ray_lengths(tile["polygon"], (0, 0)).items():
            lengths.setdefault(ray, []).append(length)
    assert len(lengths) == 3 and all(len(pair) == 2 for pair in lengths.values())
    return [{"ray": ray, "lengths": pair, "partial": pair[0] != pair[1]}
            for ray, pair in sorted(lengths.items())]


def joint_trials(rng, trials):
    origin = (0, 0)
    for trial in range(trials):
        u, v = rng.choice([(2, 1), (3, 1), (3, 2), (4, 3)])
        s, t = rng.choice([(1, 1), (1, 2), (2, 3), (3, 4)])
        a_tip = (rng.randint(6, 12), rng.randint(25, 38))
        b_tip_x = rng.randint(12, 19)
        b_tip_y = rng.randrange(v * b_tip_x // u + 2, t * b_tip_x // s)
        b_tip = (-b_tip_x, -b_tip_y)
        a = wedge_hull(rng, [
            (origin, (u, -v), (0, 1)),
            (a_tip, (-s, -t), (s, -t)),
        ])
        b = wedge_hull(rng, [
            (origin, (-u, -v), (u, -v)),
            (b_tip, (0, -1), (s, t)),
        ])
        if not a or not b or not all(5 <= len(poly) <= 8 for poly in (a, b)):
            continue
        motifs = [
            [placed(a, 0), placed(a, 0, reflect=True), placed(b, 1)],
            [placed(b, 1, b_tip), placed(b, 1, b_tip, reflect=True),
             placed(a, 0, a_tip, half_turn=True)],
        ]
        contacts = [junction_contacts(motif) for motif in motifs]
        if all(any(contact["partial"] for contact in junction) for junction in contacts):
            yield trial, (a, b), {
                "junction_parameters": [u, v, s, t],
                "junction_contacts": contacts,
            }, motifs


def corner_angles(polygon):
    angles = []
    for i, point in enumerate(polygon):
        after = polygon[(i + 1) % len(polygon)]
        before = polygon[i - 1]
        ax, ay = (after[0] - point[0], after[1] - point[1])
        bx, by = (before[0] - point[0], before[1] - point[1])
        angles.append((ax * bx + ay * by, ax * by - ay * bx))
    return angles


def multiply_angles(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def angular_opportunities(polygons):
    """Find mixed T and three-corner sums using integer complex multiplication."""
    a, b = map(corner_angles, polygons)
    flat = [(i, j) for i, x in enumerate(a) for j, y in enumerate(b)
            if (product := multiply_angles(x, y))[1] == 0 and product[0] < 0]
    triples = []
    for tile, repeated, lone in ((0, a, b), (1, b, a)):
        for i, j in combinations_with_replacement(range(len(repeated)), 2):
            pair = multiply_angles(repeated[i], repeated[j])
            for k, angle in enumerate(lone):
                real, imag = multiply_angles(pair, angle)
                if imag == 0 and real > 0:
                    triples.append((tile, i, j, k))
    return flat, triples


def free_trials(rng, trials):
    for trial in range(trials):
        polygons = tuple(hull((rng.randint(-5, 5), rng.randint(-5, 5))
                              for _ in range(10)) for _ in range(2))
        if not all(5 <= len(poly) <= 8 for poly in polygons):
            continue
        flat, triples = angular_opportunities(polygons)
        if flat and triples:
            yield trial, polygons, {
                "mixed_pi_corner_pairs": flat,
                "mixed_two_pi_corner_triples": triples,
            }, []


def generate_candidates(seed=0, *, per_family=4, trials=3000):
    """Return pairs with exact data and deterministic trial numbers."""
    candidates = []
    signatures = set()
    for family, search in (("joint", joint_trials), ("free", free_trials)):
        if per_family <= 0:
            continue
        count = 0
        for trial, polygons, provenance, motifs in search(Random(seed), trials):
            signature = tuple(sorted(map(distance_signature, polygons)))
            if signature[0] == signature[1] or signature in signatures:
                continue
            signatures.add(signature)
            candidates.append({
                "id": f"{family}-{seed}-{trial}",
                "family": family,
                "polygons": polygons,
                "frame": "cartesian",
                "motifs": motifs,
                "provenance": {"seed": seed, "trial": trial, **provenance},
            })
            count += 1
            if count == per_family:
                break
    return candidates


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--per-family", type=int, default=4)
    parser.add_argument("--trials", type=int, default=3000)
    args = parser.parse_args()
    print(json.dumps(generate_candidates(
        args.seed, per_family=args.per_family, trials=args.trials,
    ), indent=2))
