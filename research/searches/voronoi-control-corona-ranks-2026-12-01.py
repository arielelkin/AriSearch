"""Audit the fixed-angle and unrestricted corona equations of two specific flat tori.

Usage from repository root:
mise exec -- conda run --no-capture-output -n arisearch python research/searches/voronoi-control-corona-ranks-2026-12-01.py

Each 5x5 finite lift contains all tiles needed to determine the exact mates
of root sides and the contacts in the complete one-corona patches.  Each root
side must actually find exactly one mate.  The rows for all roots therefore
contain every seam type in the given translation quotient.  Native coordinates
are fixed as in the two calibration records, including the indexing.
"""
from collections import defaultdict
from itertools import product

from sympy import Matrix, zeros


SMALL = (
    ((169, -13), (169, 13), (-11, 103), (-151, 43), (-169, 13),
     (-169, -13), (11, -103), (151, -43)),
    ((151, 295), (11, 235), (-11, 103), (169, 13), (187, 43)),
)
LARGE = (
    ((600270, 618970), (231693, 782782), (-231693, 473858),
     (-63525, 25410), (63525, -25410), (439110, 189210)),
    ((439110, 189210), (63525, -25410), (231693, -473858),
     (600270, -637670), (656370, -618970), (817530, -189210)),
)


def audit(polygons, representatives, period, expected):
    """A representative (species, sign) maps vertex v to sign*v."""
    offsets = (0, len(polygons[0]))
    n = sum(map(len, polygons))
    closure = zeros(4, n)
    segments = defaultdict(list)
    vertex_stars = defaultdict(list)
    quotient_stars = defaultdict(list)
    for t, poly in enumerate(polygons):
        for j, (u, v) in enumerate(zip(poly, poly[1:] + poly[:1])):
            slot = offsets[t] + j
            closure[2*t, slot] = v[0] - u[0]
            closure[2*t+1, slot] = v[1] - u[1]
    for k, (t, sign) in enumerate(representatives):
        poly = polygons[t]
        for a, b in product(range(-2, 3), repeat=2):
            for j, (u, v) in enumerate(zip(poly, poly[1:] + poly[:1])):
                pair = tuple((sign*x + a*period, sign*y + b*period)
                             for x, y in (u, v))
                site = (k, a, b)
                corner = offsets[t] + j
                vertex_stars[pair[0]].append((site, corner))
                if (a, b) == (0, 0):
                    residue = tuple(z % period for z in pair[0])
                    quotient_stars[residue].append((k, corner))
                segments[tuple(sorted(pair))].append(((k, a, b), offsets[t]+j, pair))
    assert all(len(sides) <= 2 for sides in segments.values())
    seams = [sides for sides in segments.values() if len(sides) == 2]
    assert all(left[2] == right[2][::-1] for left, right in seams)

    def constraints(selected):
        pairs = sorted({tuple(sorted((left[1], right[1]))) for left, right in selected})
        rows = []
        for i, j in pairs:
            row = [0]*n
            row[i] += 1
            row[j] -= 1
            rows.append(row)
        return Matrix(rows)

    def angle_rows(stars):
        rows = [[int(offsets[t] <= j < offsets[t]+len(poly)) for j in range(n)]
                for t, poly in enumerate(polygons)]
        for star in stars:
            row = [0]*n
            for _, corner in star:
                row[corner] += 1
            rows.append(row)
        return Matrix(rows)

    # Work with angle deviations from the known tiling.  This makes both
    # native polygon angle sums and flat star sums homogeneous equations.
    assert all(len(star) == 3 for star in quotient_stars.values())
    angle_torus = angle_rows(quotient_stars.values())

    roots = {(k, 0, 0) for k in range(len(representatives))}
    torus = constraints([(left, right) for left, right in seams
                         if left[0] in roots or right[0] in roots])
    rank = closure.col_join(torus).rank()
    results = []
    for k, (t, _) in enumerate(representatives):
        root = (k, 0, 0)
        spokes = [(left, right) for left, right in seams if root in (left[0], right[0])]
        assert len(spokes) == len(polygons[t])
        patch = {side[0] for seam in spokes for side in seam}
        corona = [(left, right) for left, right in seams
                  if left[0] in patch and right[0] in patch]
        spoke_matrix, corona_matrix = constraints(spokes), constraints(corona)
        assert corona_matrix.col_join(torus).rank() == corona_matrix.rank()
        stars_in_patch = []
        for point, star in vertex_stars.items():
            if not all(site in patch for site, _ in star):
                continue
            residue = tuple(z % period for z in point)
            actual = sorted((site[0], corner) for site, corner in star)
            # Check against the entire quotient star.  No finite-window
            # truncation can turn a partial star into a closed one.
            if actual == sorted(quotient_stars[residue]):
                stars_in_patch.append(star)
        angle_patch = angle_rows(stars_in_patch)
        assert angle_patch.col_join(angle_torus).rank() == angle_patch.rank()
        results.append((len(patch), closure.col_join(spoke_matrix).rank(),
                        closure.col_join(corona_matrix).rank(), corona_matrix.rank(),
                        angle_patch.rank()))
    assert (n, rank, results) == expected
    print(f"{len(roots)} representatives, {n} native scales, torus rank {rank}")
    for k, (size, spoke_rank, corona_rank, length_rank, angle_rank) in enumerate(results):
        print(f"  root {k}: {size} tiles, fixed-angle spoke/corona {spoke_rank}/{corona_rank}, "
              f"general length/angle {length_rank}/{angle_rank}")
    assert (torus.rank(), angle_torus.rank()) == results[0][-2:]


if __name__ == "__main__":
    audit(SMALL, ((0, 1), (1, 1), (1, -1)), 338,
          (13, 9, [(9, 9, 9, 7, 7), (6, 7, 9, 7, 7), (6, 7, 9, 7, 7)]))
    audit(LARGE, ((0, 1), (1, 1), (0, -1), (1, -1)), 1256640,
          (12, 8, [(7, 8, 8, 4, 5)]*4))
