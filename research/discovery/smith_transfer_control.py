"""Single frozen control for transfer beyond the original blind controls."""
from .smith_angles import screen_angles
from .smith_period import congruent, witness_for
from .smith_refinement_controls import _encode, _partial_side_contacts, _patch


# Four ordinary Voronoi site cosets on a square period lattice, at
# ±(1/8, 5/16), ±(3/8, -1/8). Inversion relates each pair of cosets.
# The displayed representatives are the positive-site cells, scaled by the
# common vertex denominator 1,256,640. The period is checked directly.
_POLYGONS = (
    ((600270, 618970), (231693, 782782), (-231693, 473858),
     (-63525, 25410), (63525, -25410), (439110, 189210)),
    ((439110, 189210), (63525, -25410), (231693, -473858),
     (600270, -637670), (656370, -618970), (817530, -189210)),
)
_EMBEDDINGS = ((1, True, 90073, -70111), (2, False, -83239, 71597))
_PERIODS = ((1256640, 0), (0, 1256640))


def transfer_control():
    """Return only the opaque ID, Cartesian frame and blinded polygons."""
    return _encode(_POLYGONS, _EMBEDDINGS)


def transfer_calibration():
    """Replay the independent four-tile witness and the two root patches."""
    candidate = transfer_control()
    if congruent(*_POLYGONS):
        raise ValueError("transfer control requires two distinct species")
    tiles = tuple(enumerate(_POLYGONS)) + tuple(
        (species, tuple((-x, -y) for x, y in poly))
        for species, poly in enumerate(_POLYGONS)
    )
    certificate = witness_for(candidate, tiles, _PERIODS, "control construction")
    angles = screen_angles(candidate["polygons"])
    if angles["status"] != "survives" or [
        row["excluded_species"] for row in angles["omissions"]
    ] != [[0], [1]]:
        raise ValueError("transfer control failed its angle calibration")
    return {"id": candidate["id"], "witness": certificate["witness"],
            "verification": certificate["verification"], "angles": angles,
            "partial_side_contacts": _partial_side_contacts(tiles, _PERIODS),
            "patches": [_patch(candidate, tiles, _PERIODS, root) for root in (0, 1)]}
