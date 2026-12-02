"""Verify the four-pentagon omission cell for the free and tied Q6 collars.

Run with Sage from the repository root. Coordinates use the source's physical
Cartesian embedding. All comparisons, including overlap tests, are exact.
"""
import json
from itertools import product
from pathlib import Path

certificates = Path("research/certificates")
def pentagon_lengths(sample):
    path = certificates / ("changed-angle-q6-%s-collar.json" % sample)
    return json.loads(path.read_text())[0]["lengths"][0]

coefficients = pentagon_lengths("free")
assert coefficients == pentagon_lengths("tied")
root = QQbar.zeta(24)
d = QQbar(2).sqrt() + QQbar(3).sqrt()
lengths = [sum(QQ(c) * d^i for i, c in enumerate(row)) for row in coefficients]
assert all(AA(length) > 0 for length in lengths)
p = [QQbar(0)]
for length, heading in zip(lengths, (0, 5, 13, 14, 18)):
    p.append(p[-1] + length * root^heading)
assert p.pop() == p[0]

# Reflect P so edge 3 matches edge 1, with their starts coinciding.
q = [p[1] + root^19 * (z - p[3]).conjugate() for z in p]
assert q[3] == p[1] and q[4] == p[2]
# Add the half-turn of the entire dimer about the midpoint of P edge 0.
center_twice = p[0] + p[1]
motif = [p, q, [center_twice-z for z in p], [center_twice-z for z in q]]
periods = [p[3] - motif[3][0], q[1] - p[3]]

def xy(z):
    return vector(AA, [z.real(), z.imag()])

def cross(v, w):
    return v[0]*w[1] - v[1]*w[0]

def edges(f):
    return list(zip(f, f[1:]+f[:1]))

# Work in period coordinates so bounding boxes give exact, finite integer
# ranges for potentially intersecting translates of each pair of faces.
basis = matrix(AA, [xy(v) for v in periods])
assert basis.det() != 0
inverse = basis.inverse()
faces = []
for face in motif:
    f = [xy(z) * inverse for z in face]
    if cross(f[1]-f[0], f[2]-f[1]) < 0:
        f.reverse()
    assert all(cross(b-a, z-a) > 0 for a,b in edges(f) for z in f if z != a and z != b)
    faces.append(f)
assert sum(cross(a,b) for f in faces for a,b in edges(f)) == 2

def interiors_disjoint(f,g):
    for one,other in ((f,g),(g,f)):
        for a,b in edges(one):
            if all(cross(b-a, z-a) <= 0 for z in other):
                return True
    return False

bounds = [[(min(z[k] for z in f), max(z[k] for z in f)) for k in (0,1)] for f in faces]
for i,f in enumerate(faces):
    for j,g in enumerate(faces):
        ranges = [range(ceil(lo-hi2), floor(hi-lo2)+1)
                  for (lo,hi),(lo2,hi2) in zip(bounds[i],bounds[j])]
        for m,n in product(*ranges):
            if i == j and m == n == 0:
                continue
            shift = vector(AA,[m,n])
            assert interiors_disjoint(f, [z+shift for z in g])

# Disjoint interiors of total area one cover the torus: an uncovered point
# would lie in an open complement of positive area.
print("PASS: free/tied Q6 pentagon alone, four isometric faces, full lattice coverage")
