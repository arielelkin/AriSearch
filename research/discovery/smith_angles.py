"""Exact necessary corner-angle coverage for convex Cartesian lattice tiles."""
from functools import cmp_to_key
from math import gcd

from research.discovery.smith_generate import corner_angles, cross, multiply_angles


def _primitive(pair):
    real, imag = pair
    divisor = gcd(real, imag)
    return real // divisor, imag // divisor


def _descending_angle(left, right):
    cross = left[0] * right[1] - left[1] * right[0]
    return (cross > 0) - (cross < 0)


def _half(pair):
    """The first half is [0, pi), the second is [pi, 2*pi)."""
    real, imag = pair
    return imag < 0 or (imag == 0 and real < 0)


def _cover(words, node_cap):
    angles = sorted({angle for word in words for angle in word},
                    key=cmp_to_key(_descending_angle))
    index = {angle: i for i, angle in enumerate(angles)}
    first_witness = {}
    nodes = 0
    complete = True
    # Enumerate nondecreasing index sequences, so each multiset occurs once.
    # The continuation frame retains the next sibling without eager expansions.
    stack = [((1, 0), 0, (), 0)]
    while stack and len(first_witness) < len(angles):
        if nodes == node_cap:
            complete = False
            break
        product, half_turns, path, i = stack.pop()
        if i + 1 < len(angles):
            stack.append((product, half_turns, path, i + 1))
        nodes += 1
        new_product = _primitive(multiply_angles(product, angles[i]))
        new_turns = half_turns + (_half(product) != _half(new_product))
        if new_turns >= 2 and new_product[1]:
            continue
        new_path = (*path, i)
        if new_product[1] == 0:
            for j in set(new_path):
                first_witness.setdefault(j, tuple(angles[k] for k in new_path))
        if new_turns < 2:
            stack.append((new_product, new_turns, new_path, i))
    return [
        [{"status": "covered" if j in first_witness else "uncovered" if complete else "unknown",
          "angle": angle, "witness": first_witness.get(j)}
         for angle in word for j in [index[angle]]]
        for word in words
    ], nodes, complete


def screen_angles(polygons, *, node_cap=100_000):
    """Screen a family and its single-species omissions by local angle sums.

    At each native corner a tiling supplies native corners summing to 2*pi,
    or native corners plus one straight side whose other angles sum to pi.
    Repetition of angles from any allowed species is permitted. An uncovered
    corner rules out the use of its species in that round. A supported local
    corner inventory is only a necessary condition for tiling.
    A round resolves once every angle has a witness or the search is
    exhausted. The node cap applies separately to each active inventory.
    """
    if type(node_cap) is not int or node_cap < 1:
        raise ValueError("node_cap must be a positive integer")
    words = []
    for polygon in polygons:
        if len(polygon) < 3 or any(len(p) != 2 or any(type(v) is not int for v in p)
                                    for p in polygon):
            raise ValueError("expected integer Cartesian polygon vertices")
        polygon = tuple(map(tuple, polygon))
        if len(set(polygon)) != len(polygon) or any(
            cross(a, b, point) <= 0 for a, b in zip(polygon, polygon[1:] + polygon[:1])
            for point in polygon if point not in (a, b)
        ):
            raise ValueError("expected a strictly convex counterclockwise polygon")
        words.append(tuple(map(_primitive, corner_angles(polygon))))
    if not words:
        raise ValueError("expected at least one polygon")

    cache = {}

    def record(active):
        if active not in cache:
            rows, nodes, complete = _cover([words[i] for i in active], node_cap)
            excluded = [i for i, row in zip(active, rows)
                        if any(corner["status"] == "uncovered" for corner in row)]
            cache[active] = {
                "active_species": active,
                "species": dict(zip(active, rows)),
                "nodes": nodes,
                "complete": complete,
                "excluded_species": excluded,
            }
        return cache[active]

    active = tuple(range(len(words)))
    rounds = []
    while active:
        step = record(active)
        rounds.append(step)
        excluded = step["excluded_species"]
        if not excluded:
            break
        active = tuple(i for i in active if i not in excluded)
    return {
        "status": "excluded" if not active else "survives" if rounds[-1]["complete"] else "unknown",
        "remaining_species": active,
        "rounds": rounds,
        "omissions": [record((i,)) for i in range(len(words))],
        "node_cap": node_cap,
    }
