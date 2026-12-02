from fractions import Fraction

from research.discovery.smith_growth import verify_patch
from research.discovery.smith_pilot import analyze, cluster_key


def test_two_geometric_shells_and_reflection():
    square = ((0, 0), (1, 0), (1, 1), (0, 1))
    poses = [{"tile": 0, "polygon": [(x+i, y+j) for x, y in square]}
             for i in range(-2, 3) for j in range(-2, 3)]
    result = verify_patch([square], poses, frame="cartesian")
    profile, shells = analyze(dict(result, placements=poses))
    assert profile == [(0, 0, True, True)]
    assert sorted(map(len, shells[0].values())) == [9]
    assert list(shells[1].values()) == [[12]]
    polygons = [tuple(tuple(map(Fraction, p)) for p in t["polygon"]) for t in poses[:3]]
    mirrored = [tuple((3-x, 7+y) for x, y in reversed(poly)) for poly in polygons]
    args = (0, {0, 1, 2})
    assert cluster_key(*args, polygons, [1, 0, 0]) == cluster_key(*args, mirrored, [1, 0, 0])
