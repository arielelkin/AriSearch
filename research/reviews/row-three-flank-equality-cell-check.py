"""Independent algebraic replay of the eight-tile flank-equality period."""

from collections import Counter
from itertools import product
from json import loads
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
g = 1+(z**2+z**18)/1000
s = QQ(999)/1000
u0, v0, w0 = z**4+z**15, z**13, -1-g*z**5-g*z**7
den = u0*v0.conjugate()-v0*u0.conjugate()
b = (w0*v0.conjugate()-v0*w0.conjugate())/den
c = (u0*w0.conjugate()-w0*u0.conjugate())/den


def decode(coeffs):
    return sum((QQ(a)*z**i for i, a in enumerate(coeffs)), K(0))


def cross(u, v):
    return (u.conjugate()*v-u*v.conjugate())/(2*z**5)


def sides(vertices):
    return tuple(zip(vertices, vertices[1:]+vertices[:1]))


def native(lengths, headings):
    pt = K(0)
    vertices = []
    for length, h in zip(lengths, headings):
        assert AA(length) > 0
        vertices.append(pt)
        pt += length*z**h
    assert pt == 0
    assert all(AA(cross(y-x, w-x)) > 0 for x, y in sides(vertices)
               for w in vertices if w not in (x, y))
    return tuple(vertices)


spec = {
    "P": ((1, 1, g, s, g), (0, 4, 8, 12, 16)),
    "Q": ((1, b, g, g, c, b), (0, 4, 5, 7, 13, 15)),
}
vertices = {kind: native(*data) for kind, data in spec.items()}


def polygon(entry):
    label, coeffs = entry
    kind, index, hand, _, *ray = label
    index, ray = int(index), int("".join(ray))
    points = vertices[kind]
    headings = spec[kind][1]
    anchor = decode(coeffs)
    diffs = tuple(w-points[index] for w in points)
    if hand == "D":
        return tuple(anchor+z**((ray-headings[index]) % 20)*w for w in diffs)
    assert hand == "R"
    rotation = (ray+headings[index-1]+10) % 20
    return tuple(anchor+z**rotation*w.conjugate() for w in diffs[::-1])


def separate(first, second):
    # A full signed projection interval on every edge normal of either polygon.
    for a, b in sides(first)+sides(second):
        left = [AA(cross(b-a, p)) for p in first]
        right = [AA(cross(b-a, p)) for p in second]
        if max(left) <= min(right) or max(right) <= min(left):
            return True
    return False


def check_disk(faces, center):
    sectors = set()
    for f in faces:
        supporting = [(b-a, cross(b-a, center-a)) for a, b in sides(f)]
        if min(AA(height) for _, height in supporting) < 0:
            continue
        active = []
        for edge, height in supporting:
            if height == 0:
                active.append(edge)
            else:
                assert AA(height**2-edge*edge.conjugate()/4000**2) > 0
        used = {h for h in range(20)
                if all(AA(cross(edge, z**h+z**((h+1) % 20))) > 0 for edge in active)}
        assert sectors.isdisjoint(used)
        sectors.update(used)
    assert sectors == set(range(20))


def main():
    source = Path(__file__).resolve().parents[1] / "certificates"
    witness = loads((source / "row-three-flank-equality-cell.json").read_text())
    u, v = map(decode, witness["periods"])
    U = z**19
    X = U+z**3
    Y, Z = X+g*z**7, U+c*z**3
    B, G = b*z**14, g*z**5
    W, J = U+b*z**15, X+g*(z**5+z**7)
    assert u == U-g*(z**5+z**7)-c*z**13
    assert v == J-W-z**19*(J-W).conjugate()
    assert Y-G == s*z
    volume = cross(u, v)
    assert AA(volume) > 0
    entries = witness["representatives"]
    assert Counter(entry[0][0] for entry in entries) == {"P": 4, "Q": 4}
    faces = tuple(map(polygon, entries))
    total_area = sum(cross(a, b) for f in faces for a, b in sides(f))/2
    assert total_area == volume

    def lattice_coordinates(p):
        return AA(cross(p, v)/volume), AA(cross(u, p)/volume)

    def normalize(f):
        i, j = lattice_coordinates(sum(f)/len(f))
        return frozenset(p-i.floor()*u-j.floor()*v for p in f)

    keys = set(map(normalize, faces))
    assert len(keys) == len(faces)
    cluster_entries = witness["forced_cluster"]
    assert [(label, decode(anchor)) for label, anchor in cluster_entries] == [
        ("Q2D@5", 0), ("Q0R@14", 0), ("P2R@19", 0), ("Q5D@15", U),
        ("Q4D@3", X), ("P1D@10", B), ("P3D@1", G), ("P0R@17", Z)]
    cluster = tuple(map(polygon, cluster_entries))
    assert all(normalize(f) in keys for f in cluster)
    boxes = []
    for f in faces:
        x, y = zip(*map(lattice_coordinates, f))
        boxes.append((min(x), max(x), min(y), max(y)))
    lowx, highx = min(b[0] for b in boxes), max(b[1] for b in boxes)
    lowy, highy = min(b[2] for b in boxes), max(b[3] for b in boxes)
    dx, dy = int((highx-lowx).floor()), int((highy-lowy).floor())
    checks = 0
    for i, j, m, n in product(range(len(faces)), range(len(faces)),
                              range(-dx, dx+1), range(-dy, dy+1)):
        if i == j and m == n == 0:
            continue
        xlo, xhi, ylo, yhi = boxes[i]
        txlo, txhi, tylo, tyhi = boxes[j]
        if xhi < txlo+m or txhi+m < xlo or yhi < tylo+n or tyhi+n < ylo:
            continue
        checks += 1
        assert separate(faces[i], tuple(w+m*u+n*v for w in faces[j])), (i, j, m, n)
    assert checks == witness["meeting_checks"] == 48
    for point in (K(0), U, X, B, G, Y, Z):
        check_disk(cluster, point)
    print("verified exact area", volume)
    print("verified 4 P, 4 Q;", checks, "meeting translates;",
          len(cluster), "cluster tiles modulo periods; seven closed disks")


if __name__ == "__main__":
    main()
