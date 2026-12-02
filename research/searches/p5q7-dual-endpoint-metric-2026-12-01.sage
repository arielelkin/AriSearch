"""One exact c=m repair of the November four-right metric, including seam caps."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from sage.all import CyclotomicField, QQbar

K = CyclotomicField(360)
z = K.gen()
ii = z**90
embed = K.hom([QQbar.zeta(360)], QQbar)


def real(x):
    return (x + x.conjugate()) / 2


def imag(x):
    return (x - x.conjugate()) / (2 * ii)


def cross(x, y):
    return imag(x.conjugate() * y)


@lru_cache(maxsize=int(16384))
def sign(x):
    return embed(x).real().sign() if x else 0


def polygon(edges):
    vertices = [K(0)]
    for edge in edges[:-1]:
        vertices.append(vertices[-1] + edge)
    assert sum(edges) == 0
    for i, edge in enumerate(edges):
        assert all(sign(cross(edge, w - vertices[i])) > 0
                   for j, w in enumerate(vertices) if j not in (i, (i+1) % len(edges)))
    return vertices


# Fix d=1. The native P headings are obtained from (90,110,116,113,111).
p_dirs = [z**j for j in (0, 70, 134, 201, 270)]
u = p_dirs[0] + p_dirs[4]
w = p_dirs[1] + p_dirs[2]
a = cross(-p_dirs[3], w) / cross(u, w)
c = cross(u, -p_dirs[3]) / cross(u, w)
P = polygon([l*h for l,h in zip((a,c,c,1,a), p_dirs)])

# t=exp(ik), 122<k<124 degrees. Q closure is C + v*t*D + E*t² = 0.
C = c * (1 + z**320) + z**49 + z**91
D = z**24 + z**140
E = c * z**(-40)
R, S = C / z**82, E / z**82
# After rotating by -82 degrees and dividing by t, the v term is real.
# Imaginary part: Im(R+S) cos(k) + Re(S-R) sin(k) = 0.
ray = -real(S-R) + ii*imag(R+S)
if sign(imag(ray)) < 0:
    ray = -ray
assert sign(cross(z**122, ray)) == sign(cross(ray, z**124)) == 1
# Compare 10k with 1228 and 1229 degrees on the arc selected above.
assert sign(cross(z**1228, ray**10)) == sign(cross(ray**10, z**1229)) == 1
t_squared = ray / ray.conjugate()
v_times_t = -(C + E*t_squared) / D
assert imag(v_times_t / ray) == 0 and sign(real(v_times_t / ray)) > 0
v_squared = v_times_t*v_times_t.conjugate()
q_edges = [c, z**49, z**91, z**24*v_times_t, E*t_squared,
           z**140*v_times_t, c*z**320]
Q = polygon(q_edges)
squared_lengths = [a*a, c*c, K(1), v_squared]
assert sign(a) > 0 and sign(c) > 0
assert len(set(squared_lengths)) == 4 and 4*a*a not in squared_lengths
print("Positive four-right metric. Both native v sides have one exclusive length.")

# Record doubled interior-angle directions; their products test angle sums
# modulo 180 degrees. A triple in [270,540) can only attain 360 there.


def angle_codes(points):
    edges = [points[(i+1) % len(points)] - w for i,w in enumerate(points)]
    rays = [edge/edge.conjugate() for edge in edges]
    return [rays[i-1]/rays[i] for i in range(len(rays))]


points_by_name = dict(P=P, Q=Q)
codes = {(name,i): code for name,points in points_by_name.items()
         for i,code in enumerate(angle_codes(points))}
stars = [s for s in combinations_with_replacement(codes, 3)
         if codes[s[0]] * codes[s[1]] * codes[s[2]] == 1]
labels = {tuple(f"{name}{i}" for name,i in triple) for triple in stars}
assert labels == {
    ("P1","P1","Q0"), ("P2","P3","Q1"), ("P4","P4","Q2"),
    ("P2","Q4","Q5"), ("P2","Q4","Q6"),
    ("P3","Q3","Q5"), ("P3","Q3","Q6"),
}
print("The unique trivalent Q0 star is P1/P1/Q0; P0 belongs to no trivalent star.")


def attach(points, i, start, end, reflected):
    raw = [w.conjugate() if reflected else w for w in points]
    factor = (end-start)/(raw[(i+1) % len(raw)] - raw[i])
    assert factor*factor.conjugate() == 1
    return [start + factor*(w-raw[i]) for w in raw]


def separated(left, right):
    for body, other in ((left,right),(right,left)):
        orientation = sign(cross(body[1]-body[0], body[2]-body[1]))
        for i, start in enumerate(body):
            edge = body[(i+1) % len(body)] - start
            if all(orientation*sign(cross(edge,w-start)) <= 0 for w in other):
                return True
    return False


def cap_options(corner, flank, other_flank):
    # A native P corner visits the two outer flank endpoints in either order.
    result = []
    for i in range(5):
        for first,last in ((flank,other_flank),(other_flank,flank)):
            delta, target = P[i]-P[i-1], corner-first
            if delta*delta.conjugate() != target*target.conjugate():
                continue
            for reflected in (False,True):
                placed = attach(P,(i-1)%5,first,corner,reflected)
                if placed[(i+1)%5] == last:
                    result.append((i,placed))
    return result


for reverse in (False,True):
    start,end = (Q[4],Q[3]) if reverse else (Q[3],Q[4])
    mate = attach(Q,5,start,end,not reverse)
    assert separated(Q,mate)
    far3,far4 = (mate[0],mate[4]) if reverse else (mate[4],mate[0])
    caps3 = cap_options(Q[3],Q[2],far3)
    caps4 = cap_options(Q[4],Q[5],far4)
    assert {i for i,_ in caps3} == {3}
    assert {i for i,_ in caps4} == {2}
    successful = 0
    for (_,left),(_,right) in product(caps3,caps4):
        patch = (Q,mate,left,right)
        if all(separated(x,y) for x,y in combinations(patch,2)):
            successful += 1
    assert successful == 2
    print("Reverse native ends:", reverse, "interior-disjoint double caps:", successful)
