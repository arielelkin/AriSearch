"""Smith-style source-free complete-corona search on a resonant hexagon pair."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json

from research.discovery.smith_growth import verify_patch

STEP = ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))


def ports(angles, labels, state):
    shift, mirrored = state % 6, state >= 6
    edges = []
    for k in range(6):
        i = (shift-k if mirrored else shift+k) % 6
        edges.append((labels[i], angles[(i+mirrored)%6], angles[(i+1-mirrored)%6]))
    return tuple(edges)


class Honeycomb:
    def __init__(self, alpha, beta, a_labels, b_labels):
        self.options = [[ports(angles, labels, i) for i in range(12)]
                        for angles, labels in ((alpha, a_labels),
                                               ([-i//2 for i in beta], b_labels))]
        self.masks = {}
        for a,b,k in product(range(2), range(2), range(6)):
            values = []
            for state in self.options[a]:
                label, start, end = state[k]
                values.append(sum(1 << j for j, neighbor in enumerate(self.options[b])
                                  if neighbor[(k+3)%6] == (label, end, start)))
            self.masks[a,b,k] = values

    def solve(self, radius=None, hnf=None):
        if hnf is not None:
            a,b,c = hnf
            vertices = [(i,j) for i in range(a) for j in range(c)]
            def reduce(i,j):
                return ((i-(j//c)*b)%a, j%c)
        else:
            r = radius
            vertices = [(i,j) for i in range(-r,r+1) for j in range(-r,r+1) if abs(i+j)<=r]
            def reduce(i,j):
                return i,j
        ids = {v:k for k,v in enumerate(vertices)}
        types = [int((i-j)%3 == 0) for i,j in vertices]
        adjacent = [[] for _ in vertices]
        for v,(i,j) in enumerate(vertices):
            for k,(di,dj) in enumerate(STEP):
                w = ids.get(reduce(i+di,j+dj))
                if w is not None:
                    adjacent[v].append((w, (types[v], types[w], k)))
        cache = {}

        def visit(initial, queue):
            domains = initial[:]
            while queue:
                v = queue.pop()
                for w, key in adjacent[v]:
                    domain = domains[v]
                    if (key, domain) not in cache:
                        allowed = 0
                        for i, mask in enumerate(self.masks[key]):
                            if (1 << i) & domain:
                                allowed |= mask
                        cache[key,domain] = allowed
                    possible = domains[w] & cache[key,domain]
                    if not possible:
                        return None
                    if possible != domains[w]:
                        domains[w] = possible
                        queue.append(w)
            pending = [(d.bit_count(),k) for k,d in enumerate(domains) if d & (d-1)]
            if not pending:
                return [d.bit_length()-1 for d in domains]
            _, v = min(pending)
            for i in range(12):
                if (1 << i) & domains[v]:
                    child = domains[:]
                    child[v] = 1 << i
                    solution = visit(child,[v])
                    if solution is not None:
                        return solution
            return None

        initial = [4095]*len(vertices)
        if hnf is None:
            initial[ids[0,0]] = 1
        solution = visit(initial,list(range(len(initial))))
        if solution is None:
            return None
        return [(v, t, s) for v,t,s in zip(vertices,types,solution)]


def mul(z, w):
    return z[0]*w[0]-3*z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def add(p,q):
    return p[0]+q[0],p[1]+q[1]


def sub(p,q):
    return p[0]-q[0],p[1]-q[1]


def polygon(word, labels, lengths):
    h = (F(1), F(0))
    p = [(F(0), F(0))]
    for i,label in enumerate(labels):
        p.append(add(p[-1], (h[0]*lengths[label],h[1]*lengths[label])))
        h = mul(h, (F(1,2),F(1,2)))
        exponent = word[(i+1)%6]
        delta = (F(397,403), F(40 if exponent<0 else -40,403))
        for _ in range(abs(exponent)):
            h = mul(h,delta)
    assert p.pop() == (0,0) and h == (1,0)
    return tuple(p)


def develop(polygons, mapping):
    roles = {coord:(species, state) for coord,species,state in mapping}
    def base(coord):
        species,state = roles[coord]
        j = state%6
        poly = polygons[species]
        if state<6:
            return tuple(poly[(j+k)%6] for k in range(6))
        return tuple((x,-y) for x,y in (poly[(j+1-k)%6] for k in range(6)))
    placed = {(0,0):base((0,0))}
    queue = [(0,0)]
    while queue:
        x,y = queue.pop()
        p = placed[x,y]
        for k,(dx,dy) in enumerate(STEP):
            other = x+dx,y+dy
            if other not in roles:
                continue
            q = base(other)
            i = (k+3)%6
            ux,uy = sub(q[(i+1)%6],q[i])
            norm = ux*ux + 3*uy*uy
            rot = mul(sub(p[k],p[(k+1)%6]), (ux/norm, -uy/norm))
            assert rot[0]**2+3*rot[1]**2 == 1
            q = tuple(add(p[(k+1)%6],mul(rot,sub(w,q[i]))) for w in q)
            if other in placed:
                assert q == placed[other]
            else:
                placed[other] = q
                queue.append(other)
    return {k:{"tile":roles[k][0],"polygon":p} for k,p in placed.items()}


def example():
    a, b = (-1,-1,-1,1,1,1), (-2,-2,-2,2,2,2)
    u, v = (0,1,2,3,4,5), (4,4,2,0,0,2)
    lengths = [F(35057305038,43691201879),F(427603533,108414893),
               F(170872000,108414893),F(1),F(2),F(3)]
    assert min(lengths)>0 and len(set(lengths)) == 6
    polygons = [polygon(a,u,lengths),polygon(b,v,lengths)]
    honeycomb = Honeycomb(a,b,u,v)
    radius2 = honeycomb.solve(radius=2)
    placements = develop(polygons,radius2)
    verified = verify_patch(polygons,list(placements.values()),frame="sqrt3")
    assert verified["tile_count"] == 19 and verified["seed_depth"] == 2
    torus = honeycomb.solve(hnf=(3,2,2))
    assert torus is not None and Counter(t for _,t,_ in torus)=={0:4,1:2}
    roles = {coord:(species, state) for coord,species,state in torus}
    lift = [((i,j),*roles[(i-2*(j//2))%3,j%2]) for i in range(5) for j in range(4)]
    chart = develop(polygons,lift)
    seed = chart[0,0]["polygon"]
    vectors = []
    for period in ((3,0),(2,2)):
        translated = chart[period]["polygon"]
        vector = sub(translated[0],seed[0])
        assert all(sub(y,x)==vector for x,y in zip(seed, translated))
        vectors.append(vector)
    (px,py),(qx,qy) = vectors
    lattice_area = abs(px*qy-py*qx)
    def area(poly):
        return abs(sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])))/2
    assert lattice_area == 4*area(polygons[0])+2*area(polygons[1]) > 0
    return {"period_vectors_sqrt3_frame":[list(map(str,v)) for v in vectors],
            "lattice_area_over_sqrt3":str(lattice_area),
            "angle_offsets":[a,b],"side_labels":[u,v],"lengths":list(map(str,lengths)),
            "radius_2_map":radius2,"patch_geometry":verified,
            "periodic_hnf":[3,2,2],"periodic_roles":torus}


def census():
    alpha = sorted({min(w[i:]+w[:i] for i in (0,2,4))
                    for w in permutations((-1,)*3+(1,)*3)})
    beta = sorted({min(v[i:]+v[:i] for v in (w,w[::-1]) for i in range(6))
                   for w in permutations((-2,)*3+(2,)*3)})
    odd_labels = ((1,1,1),(1,3,1),(1,1,5),(1,3,3),(1,3,5))
    b_labels = sorted(set(permutations((0,0,2,2,4,4))))
    totals = Counter()
    for a,b,odd,v in product(alpha,beta,odd_labels,b_labels):
        u = (0,odd[0],2,odd[1],4,odd[2])
        h = Honeycomb(a,b,u,v)
        for radius in (1,2):
            if h.solve(radius=radius) is None:
                totals[f"fails_radius_{radius}"] += 1
                break
        else:
            for hnf in ((3,1,1),(3,2,2),(6,1,1),(6,4,1)):
                if h.solve(hnf=hnf) is not None:
                    totals[f"torus_{hnf[0]*hnf[2]}"] += 1
                    break
            else:
                totals["open"] += 1
    assert sum(totals.values()) == 10800
    return dict(sorted(totals.items()))


if __name__ == "__main__":
    print(json.dumps({"example": example(), "profile_census": census()},indent=2))
