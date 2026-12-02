from fractions import Fraction

from research.discovery.smith_growth import grow_patches, verify_patch


SQUARE = ((0, 0), (1, 0), (1, 1), (0, 1))


def square_at(x, y):
    return {"tile": 0, "polygon": [(x + a, y + b) for a, b in SQUARE]}


def test_hole_is_counted_in_seed_depth():
    seed = (3, 3)
    hole = (3, 1)
    occupied = [seed] + [(x, y) for x in range(7) for y in range(7)
                         if (x, y) not in (seed, hole)]
    patch = verify_patch([SQUARE], [square_at(x, y) for x, y in occupied],
                         frame="cartesian")
    assert patch["seed_depth"] == 1
    assert patch["depth_squared"] == "9/8"
    assert len(patch["exposed_segments"]) == 4 * 7 + 4


def test_partial_edge_cancels_only_its_covered_interval():
    placements = [square_at(0, 0), square_at(Fraction(1, 2), 1)]
    patch = verify_patch([SQUARE], placements, frame="cartesian")
    shared_line = [edge for row in patch["exposed_segments"] for edge in [row["edge"]]
                   if edge[0][1] == edge[1][1] == 1]
    assert shared_line == [[["1/2", 1], [0, 1]], [[1, 1], ["3/2", 1]]]


def test_bounded_square_growth_has_verified_interior_seed():
    result = grow_patches([SQUARE], attempts=2, max_tiles=12, frame="cartesian")
    assert all(row["tile_count"] == 12 for row in result["attempts"])
    assert result["best"]["seed_depth"] >= 1
    patch = verify_patch([SQUARE], result["best"]["placements"], frame="cartesian")
    assert patch["depth_squared"] == result["best"]["depth_squared"]


def test_beam_opens_house_seed_clearance_with_same_seeds():
    houses = (
        ((-2, 0), (2, 0), (2, 2), (0, 3), (-2, 2)),
        ((-1, 0), (1, 0), (1, 1), (0, 2), (-1, 1)),
    )
    bounds = {"frame": "cartesian", "attempts": 2, "random_seed": 0}
    greedy = grow_patches(houses, **bounds)
    beam = grow_patches(houses, **bounds, strategy="beam", node_budget=240)
    for old, new in zip(greedy["attempts"], beam["attempts"]):
        assert old["random_seed"] == new["random_seed"]
        assert old["seed_source"] == new["seed_source"]
        assert 0 < new["evaluated_nodes"] <= 240
        assert Fraction(new["depth_squared"]) > Fraction(old["depth_squared"])
        measured = verify_patch(houses, new["placements"], frame="cartesian")
        assert measured["depth_squared"] == new["depth_squared"]
