"""Regression checks for exact Cartesian refinement."""
from fractions import Fraction

import pytest

from research.discovery.smith_growth import _boundary, _polygon, verify_patch
from research.discovery.smith_refine import _extend, refine


def test_incremental_boundary_matches_full_sweep_at_multiple_contacts():
    rectangles = [
        ((0, 0), (1, 0), (1, 1), (0, 1)),
        ((2, 0), (3, 0), (3, 1), (2, 1)),
        ((4, 0), (5, 0), (5, 1), (4, 1)),
        ((-1, 1), (6, 1), (6, 2), (-1, 2)),
    ]
    frontier = ()
    placements = []
    for raw in rectangles:
        poly = _polygon(raw)
        placements.append((0, poly))
        frontier = _extend(frontier, poly, (Fraction(1, 2), Fraction(1, 2)))
        assert {(a, b) for a, b, *_ in frontier} == {
            (a, b) for _, a, b in _boundary(placements)[0]
        }


@pytest.mark.parametrize("tile,seed", [(0, 11), (0, 29), (1, 11), (1, 29)])
def test_house_calibration(tile, seed):
    polygons = [
        ((-2, 0), (2, 0), (2, 2), (0, 3), (-2, 2)),
        ((-1, 0), (1, 0), (1, 1), (0, 2), (-1, 1)),
    ]
    result = refine(polygons, tile, seed)
    assert result["placements"][0] == {"tile": tile, "polygon": list(map(list, polygons[tile]))}
    verified = verify_patch(polygons, result["placements"], frame="cartesian")
    assert result["depth_squared"] == verified["depth_squared"]
    assert Fraction(result["depth_squared"]) >= Fraction(9, 4)
    assert result["buried_species"] == [0, 1]
    assert result["termination"] == "target-depth"
