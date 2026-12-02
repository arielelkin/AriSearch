"""Exact regression checks for the held-out Cartesian controls."""
from fractions import Fraction

from research.discovery.smith_refinement_controls import calibrations, controls


def test_frozen_inputs_and_calibration():
    inputs = {record["id"]: record for record in controls()}
    assert all(set(record) == {"id", "frame", "polygons"} for record in inputs.values())
    assert all(record["frame"] == "cartesian" for record in inputs.values())
    results = {record["id"]: record for record in calibrations()}
    assert set(inputs) == set(results)

    expected = {
        "059dd2ba3149": ((5, 5), 2, 3),
        "844ef332f391": ((8, 5), 3, 0),
        "b48195ee4603": ((5, 6), 2, 2),
    }
    for key, (sides, motif_size, partial_contacts) in expected.items():
        row = results[key]
        assert tuple(map(len, inputs[key]["polygons"])) == sides
        assert row["verification"]["valid"]
        assert row["verification"]["placements"] == motif_size
        assert row["partial_side_contacts"] == partial_contacts
        assert row["angles"]["status"] == "survives"
        assert [p["root_species"] for p in row["patches"]] == [0, 1]
        for patch in row["patches"]:
            assert patch["interior_species"] == [0, 1]
            assert Fraction(patch["verification"]["depth_squared"]) >= Fraction(9, 4)

    voronoi = results["844ef332f391"]["angles"]
    assert [row["excluded_species"] for row in voronoi["omissions"]] == [[0], [1]]
    for key in ("7754e1f5cc9d", "d6789a65d4e0"):
        angles = results[key]["angles"]
        assert angles["status"] == "excluded"
        assert angles["rounds"][0]["complete"]
        assert angles["rounds"][0]["excluded_species"] == [0, 1]
