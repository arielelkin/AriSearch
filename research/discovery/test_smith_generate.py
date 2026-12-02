"""Independent checks for the planted Cartesian junctions."""

from itertools import combinations

from research.discovery.smith_generate import generate_candidates


def orientation(a, b, point):
    return ((b[0] - a[0]) * (point[1] - a[1])
            - (b[1] - a[1]) * (point[0] - a[0]))


def sides(loop):
    return zip(loop, loop[1:] + loop[:1])


def ordered_distances(loop):
    return [
        (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        for a, b in combinations(loop, 2)
    ]


def test_seeded_generators_and_planted_junctions():
    candidates = generate_candidates(0)
    assert [candidate["family"] for candidate in candidates] == ["joint"] * 4 + ["free"] * 4
    for candidate in candidates:
        for loop in candidate["polygons"]:
            assert 5 <= len(loop) <= 8
            for a, b in sides(loop):
                assert all(orientation(a, b, point) > 0
                           for point in loop if point not in (a, b))
        if candidate["family"] == "free":
            assert candidate["provenance"]["mixed_pi_corner_pairs"]
            assert candidate["provenance"]["mixed_two_pi_corner_triples"]
            continue
        for motif, counts in zip(candidate["motifs"], ([0, 0, 1], [1, 1, 0]), strict=True):
            assert [entry["tile"] for entry in motif] == counts
            has_partial_contact = False
            for entry in motif:
                loop = entry["polygon"]
                assert (0, 0) in loop
                source = candidate["polygons"][entry["tile"]]
                assert (ordered_distances(loop) == ordered_distances(source)
                        or ordered_distances(loop[::-1]) == ordered_distances(source))
            for a, b in combinations((entry["polygon"] for entry in motif), 2):
                opposite_sides = [
                    (u, v) for u, v in sides(a)
                    if (0, 0) in (u, v) and all(orientation(u, v, p) <= 0 for p in b)
                ]
                assert opposite_sides
                for u, v in opposite_sides:
                    ray_end = v if u == (0, 0) else u
                    for point in b:
                        if point == (0, 0) or orientation(u, v, point) != 0:
                            continue
                        assert sum(x * y for x, y in zip(point, ray_end)) > 0
                        has_partial_contact |= point != ray_end
            assert has_partial_contact
