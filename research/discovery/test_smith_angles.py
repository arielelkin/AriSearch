from math import atan2, isclose, pi

from research.discovery.smith_angles import screen_angles
from research.discovery.smith_generate import generate_candidates


def test_repeated_corners_cover_square():
    square = ((0, 0), (1, 0), (1, 1), (0, 1))
    result = screen_angles([square])
    assert result["status"] == "survives"
    assert result["remaining_species"] == (0,)
    witness = result["rounds"][0]["species"][0][0]["witness"]
    assert witness == ((0, 1), (0, 1))


def test_node_cap_preserves_unknown():
    triangle = ((0, 0), (3, 0), (0, 1))
    result = screen_angles([triangle], node_cap=1)
    assert result["status"] == "unknown"
    assert result["remaining_species"] == (0,)
    assert result["rounds"][0]["nodes"] == 1
    assert {row["status"] for row in result["rounds"][0]["species"][0]} == {"unknown"}


def test_exclusion_cascades_and_witnesses_sum_to_a_half_or_full_turn():
    candidate = next(c for c in generate_candidates() if c["id"] == "joint-0-3")
    result = screen_angles(candidate["polygons"])
    assert result["status"] == "excluded"
    assert [row["excluded_species"] for row in result["rounds"]] == [[1], [0]]
    for step in result["rounds"]:
        for corners in step["species"].values():
            for row in corners:
                witness = row["witness"]
                if witness:
                    assert row["angle"] in witness
                    real, imag = 1, 0
                    for a, b in witness:
                        real, imag = real * a - imag * b, real * b + imag * a
                    assert imag == 0
                    total = sum(atan2(imag, real) for real, imag in witness)
                    assert isclose(total, pi) or isclose(total, 2 * pi)
