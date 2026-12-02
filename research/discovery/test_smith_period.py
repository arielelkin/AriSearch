from copy import deepcopy

import pytest

from research.discovery import smith_period, verify


def test_replay_historical_eight_face_controls():
    results = smith_period.calibrate_eight_face()
    assert len(results) == 4
    for result in results:
        assert result["witness"]["domain_hnf"] == (2, 0, 4)
        assert result["verification"]["seam_checks"] == 48


def test_search_mixed_period_and_both_omissions():
    candidate = {
        "id": "triangle-rectangle-control",
        "polygons": [
            [(0, 0), (1, 0), (1, 1)],
            [(0, 0), (2, 0), (2, 1), (0, 1)],
        ],
    }
    result = smith_period.hunt_periods(candidate, max_index=4, solve_seconds=1,
                                      max_grown_motifs=0)
    assert result["status"] == "PERIODIC_WITNESS"
    assert [r["species"] for r in result["runs"]] == [[0], [1], [0, 1]]
    for run in result["runs"]:
        assert smith_period.verify_witness(candidate, run["witness"], run["species"])["valid"]
    mixed = result["runs"][2]["witness"]
    assert mixed["method"] == "integer HNF"
    with pytest.raises(verify.VerificationError, match="species inventory"):
        smith_period.verify_witness(candidate, mixed, [0])
    tampered = deepcopy(mixed)
    tampered["period_vectors"] = [[2, 0], [4, 0]]
    with pytest.raises(verify.VerificationError, match="dependent period"):
        smith_period.verify_witness(candidate, tampered, [0, 1])


def test_period_search_uses_supplied_fractional_three_tile_motif():
    candidate = {
        "id": "fractional-motif-control",
        "polygons": [[(0, 0), (1, 0), (1, 1)], [(0, 0), (2, 0), (2, 1), (0, 1)]],
        "motifs": [[
            {"tile": 0, "polygon": [("1/2", 0), ("3/2", 0), ("3/2", 1)]},
            {"tile": 0, "polygon": [("1/2", 0), ("3/2", 1), ("1/2", 1)]},
            {"tile": 1, "polygon": [("3/2", 0), ("7/2", 0), ("7/2", 1), ("3/2", 1)]},
        ]],
    }
    run = smith_period.hunt_periods(candidate, max_index=1)["runs"][2]
    assert run["supplied_motifs_tested"] == [0]
    assert run["witness"]["method"] == "supplied motif"
    assert run["witness"]["motif_index"] == 0
    assert run["witness"]["coordinate_scale"] == 2
    assert smith_period.verify_witness(candidate, run["witness"], [0, 1])["valid"]


def test_full_edge_growth_finds_period_outside_hnf_area_cutoff():
    candidate = {
        "id": "large-growing-control",
        "polygons": [[(0, 0), (10, 0), (10, 10)], [(0, 0), (20, 0), (20, 10), (0, 10)]],
    }
    run = smith_period.hunt_periods(candidate, max_index=1)["runs"][2]
    assert run["area_compatible_hnf_domains"] == 0
    assert run["grown_motifs_tested"] == {"3": 1, "4": 1}
    assert run["witness"]["method"] == "grown full-edge motif"
    assert smith_period.verify_witness(candidate, run["witness"], [0, 1])["valid"]
