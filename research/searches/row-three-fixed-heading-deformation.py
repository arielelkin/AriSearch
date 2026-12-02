"""Exact marked-incidence comparison for the row-three five-face patch."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
import json
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField, matrix, vector

K = CyclotomicField(20)
z = K.gen()
rays = tuple(z**i for i in range(20))
words = ((0, 4, 8, 12, 16), (0, 1, 2, 4, 10, 15))
# (species, reverse-and-conjugate, heading)
heads = ((0, False, 0), (1, False, 6), (0, False, 10),
         (1, True, 2), (0, False, 16), (1, True, 12),
         (0, False, 2), (1, False, 16))
# (host face, host vertex, guest vertex)
anchors = ((0, 1, 3), (0, 1, 2), (1, 2, 5), (1, 1, 0),
           (4, 4, 1), (3, 1, 0), (2, 0, 4))


def re(a):
    return (a+a.conjugate())/2


def im(a):
    return (a-a.conjugate())/(2*z**5)


@cache
def det(a, b):
    return im(a.conjugate()*b)


@cache
def sign(a):
    return int(AA(a).sign())


def ring_parts(a):
    if hasattr(a, 'degree') and a.parent() == K:
        return re(a), im(a)
    return vector(K, [re(w) for w in a]), vector(K, [im(w) for w in a])


def edges(f):
    return tuple(zip(f, f[1:]+f[:1]))


def native(lengths):
    prototypes, closures = [], []
    offset = 0
    for word in words:
        f = [0*lengths[0]]
        for k, h in enumerate(word):
            f.append(f[-1]+lengths[offset+k]*rays[h])
        offset += len(word)
        closures.append(f.pop())
        prototypes.append(tuple(f))
    return prototypes, closures


def oriented(prototypes, spec):
    k, mirror, h = spec
    f = prototypes[k]
    if mirror:
        f = tuple(w.conjugate() if w in K else
                  vector(K, [c.conjugate() for c in w]) for w in reversed(f))
    return tuple(rays[h]*w for w in f)


def anchored(prototypes, size):
    faces = [oriented(prototypes, heads[0])]
    for spec, (i, j, k) in zip(heads[1:size], anchors):
        g = oriented(prototypes, spec)
        t = faces[i][j]-g[k]
        faces.append(tuple(t+w for w in g))
    return tuple(faces)


A, L, T = 1+z**2+z**4, z+z**15, z**10
B, C = -det(A, T)/det(L, T), -det(L, A)/det(L, T)
old = vector(K, [1]*5+[1, B, 1, 1, C, B])
old_u = -2*z**2-z**4-2*z**6
old_v = (-34+8*z**2-17*z**4+26*z**6)/5
old_faces = anchored(native(old)[0], 8)


@cache
def box(f, u, v, d):
    coords = [(AA(det(w, v)/d), AA(det(u, w)/d)) for w in f]
    return tuple((min(col), max(col)) for col in zip(*coords))


def meeting_boxes(a, b):
    return product(*(range((lo-bhi).ceil(), (hi-blo).floor()+1)
                     for (lo, hi), (blo, bhi) in zip(a, b)))


def shift(f, t):
    return tuple(w+t for w in f)


def convex(f):
    return all(sign(det(b-a, w-a)) > 0
               for a, b in edges(f) for w in f if w not in (a, b))


@cache
def projections(f, d):
    vals = [det(d, w) for w in f]
    return min(vals, key=AA), max(vals, key=AA)


@cache
def intersection(f, g):
    touch = False
    for a, b in edges(f)+edges(g):
        d = b-a
        lo, hi = projections(f, d)
        glo, ghi = projections(g, d)
        s = min(sign(hi-glo), sign(ghi-lo))
        if s < 0:
            return -1
        touch |= s == 0
    return 0 if touch else 1


def covers(faces, u, v, complete):
    if complete:
        d = det(u, v)
        boxes = tuple(box(f, u, v, d) for f in faces)
    hits, checks = [], 0
    for i, f in enumerate(faces):
        neighbors = []
        for j, g in enumerate(faces):
            shifts = meeting_boxes(boxes[i], boxes[j]) if complete else [(0, 0)]
            for m, n in shifts:
                if i == j and m == n == 0:
                    continue
                t = shift(g, m*u+n*v)
                assert intersection(f, t) <= 0, (i, j, m, n)
                checks += 1
                neighbors.append((j, m, n, t))
        for k, (a, b) in enumerate(edges(f)):
            d = b-a
            parts = []
            for j, m, n, t in neighbors:
                for l, (c, e) in enumerate(edges(t)):
                    if det(d, c-a) or det(d, e-a):
                        continue
                    epos, cpos = AA((e-a)/d), AA((c-a)/d)
                    if epos > cpos:
                        assert min(AA(1), epos) <= max(AA(0), cpos)
                        continue
                    lo, hi = max(AA(0), epos), min(AA(1), cpos)
                    if lo < hi:
                        # Compare the native endpoints at both ends of this overlap.
                        hit = (i, k, j, l, m, n, sign((e-a)/d), sign((c-b)/d))
                        parts.append((lo, hi, hit))
            end = 0
            for lo, hi, hit in sorted(parts):
                assert lo >= end
                if complete:
                    assert lo == end
                end = hi
                hits.append(hit)
            if complete:
                assert end == 1
    return tuple(hits), checks


def local_contacts(faces):
    contacts = []
    for i, f in enumerate(faces):
        for j, g in enumerate(faces):
            if i == j:
                continue
            for k, w in enumerate(f):
                if w in g:
                    contacts.append((i, k, j, g.index(w), 'V'))
                    continue
                for l, (a, b) in enumerate(edges(g)):
                    if not det(b-a, w-a) and 0 < AA((w-a)/(b-a)) < 1:
                        contacts.append((i, k, j, l, 'E'))
    return tuple(contacts)


def line_row(w, d):
    return ring_parts(w/d)[1]


def coordinates(rows, w):
    rows.extend(ring_parts(w))


def patch_matrix(contacts):
    variables = matrix.identity(K, 11)
    proto, closure = native(variables.rows())
    faces = anchored(proto, 5)
    rows = []
    for w in closure:
        coordinates(rows, w)
    for i, k, j, l, kind in contacts:
        w = faces[i][k]-faces[j][l]
        if kind == 'V':
            coordinates(rows, w)
        else:
            d = old_faces[j][(l+1) % len(faces[j])]-old_faces[j][l]
            rows.append(line_row(w, d))
    return matrix(K, rows), faces


def cell_matrix(hits):
    variables = matrix.identity(K, 31)
    proto, closure = native(variables.rows()[:11])
    variables = variables.rows()[11:]
    motions = [a+z**5*b for a, b in zip(variables[::2], variables[1::2])]
    faces = tuple(shift(oriented(proto, spec), t)
                  for spec, t in zip(heads, motions))
    u, v = motions[-2:]
    rows = []
    for w in closure:
        coordinates(rows, w)
    # Anchor face 0 solely to eliminate global translation.
    coordinates(rows, motions[0])
    for i, k, j, l, m, n, low, high in hits:
        a, b = edges(faces[i])[k]
        c, e = edges(faces[j])[l]
        c, e = c+m*u+n*v, e+m*u+n*v
        oa, ob = edges(old_faces[i])[k]
        rows.append(line_row(a-c, ob-oa))
        if low == 0:
            coordinates(rows, a-e)
        if high == 0:
            coordinates(rows, b-c)
    return matrix(K, rows), faces, u, v


def evaluate(faces, w):
    return tuple(tuple(p.dot_product(w) for p in f) for f in faces)


def audit():
    contacts = local_contacts(old_faces[:5])
    local_hits, _ = covers(old_faces[:5], K(0), K(0), False)
    torus_hits, checks = covers(old_faces, old_u, old_v, True)
    assert checks == 76 and len(torus_hits) == 48
    assert len({(i, k) for i, k, *_ in torus_hits}) == 44
    local, patch = patch_matrix(contacts)
    torus, faces, u, v = cell_matrix(torus_hits)
    L = local.right_kernel()
    M = torus.right_kernel()
    P = matrix(K, [w[:11] for w in M.basis()]).row_space()
    assert old in L and old in P
    assert P.is_subspace(L)
    assert len(contacts) == 27 and len(local_hits) == 14
    print("five-face incidence counts", len(contacts), len(local_hits))
    print("dimensions", L.dimension(), M.dimension(), P.dimension())
    print("local normalized generators:")
    for w in L.basis():
        print(w)
    print("cell projected:")
    for w in P.basis():
        print(w)
    print("torus split sides", tuple(sorted({(i,k) for i,k,*_ in torus_hits
          if sum((i,k) == (e[0], e[1]) for e in torus_hits)>1})))
    return L, P, patch, M, faces, u, v


@cache
def sectors(f, w):
    result = (1 << 20)-1
    for a, b in edges(f):
        side = sign(det(b-a, w-a))
        if side < 0:
            return 0
        if side == 0:
            result &= sum(1 << k for k in range(20)
                          if sign(det(b-a, rays[k]+rays[(k+1)%20])) > 0)
    return result


def gaps(faces, sites=None):
    if sites is None:
        sites = dict.fromkeys(w for f in faces for w in f)
    for w in sites:
        occupied = 0
        for f in faces:
            val = sectors(f, w)
            assert not (val & occupied)
            occupied |= val
        for h in range(20):
            if occupied & (1 << ((h-1)%20)) and not occupied & (1 << h):
                size = next(j for j in range(1, 20) if occupied & (1 << ((h+j)%20)))
                yield w, h, size


def corner_catalogue(prototypes):
    catalogue = {}
    for species in range(2):
        for mirror in (False, True):
            f = oriented(prototypes, (species, mirror, 0))
            for k, (a, b) in enumerate(edges(f)):
                h, = (h for h in range(20) if not det(rays[h], b-a)
                      and sign((b-a)/rays[h]) > 0)
                g = tuple((w-a)/rays[h] for w in f)
                mask = sectors(g, K(0))
                size = mask.bit_count()
                assert mask == (1 << size)-1
                catalogue.setdefault(size, {})[frozenset(g)] = (g, (species, mirror, k, h))
    return catalogue


def grow_one(faces, catalogue, gap):
    point, h, width = gap

    @cache
    def sums(n):
        return n == 0 or any(a <= n and sums(n-a) for a in catalogue)

    assert not sums(width-10), "a straight contributor could fit"

    def fill(patch, heading, remaining):
        if not remaining:
            yield (), ()
        for angle, poses in catalogue.items():
            if not sums(remaining-angle):
                continue
            for g, label in poses.values():
                new = tuple(point+rays[heading%20]*w for w in g)
                if all(intersection(new, f) <= 0 for f in patch):
                    for fan, labels in fill(patch+(new,), heading+angle, remaining-angle):
                        yield (new,)+fan, (label+(heading%20,),)+labels

    return list(fill(faces, h, width))


def disk_clearance(faces, sites, radius):
    # At a site, every active supporting line gives its tangent sector.
    # All other supporting lines of incident faces stay outside the disk.
    for site in sites:
        occupied = 0
        for f in faces:
            mask = sectors(f, site)
            if not mask:
                continue
            assert not (occupied & mask)
            occupied |= mask
            for a, b in edges(f):
                d = b-a
                w = det(d, site-a)
                if w:
                    assert sign(w) > 0
                    assert sign(w*w-radius*radius*(d*d.conjugate())) > 0
        assert occupied == (1 << 20)-1


def perturbation(local, projected, patch):
    a, b = local.basis()
    assert a[:2] == vector(K, [1, 0]) and b[:2] == vector(K, [0, 1])
    assert projected.dimension() == 1
    lengths = a+(1+QQ(1)/1000)*b
    assert min(map(sign, lengths)) > 0 and lengths not in projected
    proto, closing = native(lengths)
    assert closing == [0, 0]
    faces = evaluate(patch, lengths)
    assert faces == anchored(proto, 5)
    assert all(map(convex, faces))
    base_contacts = local_contacts(old_faces[:5])
    assert local_contacts(faces) == base_contacts
    assert covers(faces, K(0), K(0), False) == covers(old_faces[:5], K(0), K(0), False)
    assert all(intersection(f,g) == intersection(p,q)
               for (f,g),(p,q) in zip(combinations(faces,2), combinations(old_faces[:5],2)))
    disk_clearance(faces, faces[1][1:3], QQ(1)/10)
    # Independent endpoint proof of the lost equation: compare complete
    # edge vectors on the two native seams in the recorded old lifts.
    assert edges(old_faces[3])[1] == edges(old_faces[6])[4][::-1]
    assert edges(old_faces[0])[0] == edges(old_faces[1])[3][::-1]
    assert lengths[8] == lengths[0] and lengths[4] != lengths[0]
    print("perturbation", lengths)
    print("fan clearance at both sites is at least 1/10")
    return proto, faces


def compulsory_gaps(faces, catalogue):
    @cache
    def sums(n):
        return n == 0 or any(a <= n and sums(n-a) for a in catalogue)

    records = {w: (i,k) for i in reversed(range(len(faces)))
               for k,w in enumerate(faces[i])}
    return sorted(((records[w], h, n, w) for w,h,n in gaps(faces)
                   if not sums(n-10)), key=lambda g: (g[2],g[0],g[1]))


def growth(proto, faces):
    catalogue = corner_catalogue(proto)
    candidates = compulsory_gaps(faces, catalogue)
    print("compulsory gaps", [g[:3] for g in candidates])
    site, h, width, w = candidates[0]
    fans = grow_one(faces, catalogue, (w,h,width))
    print("first compulsory gap", site, h, width,
          "completions", [labels for _,labels in fans])
    for fan, labels in fans:
        enlarged = faces+fan
        disk_clearance(enlarged, (w,), QQ(1)/100)
        print("grown", labels, "sites", [g[:3] for g in compulsory_gaps(enlarged,catalogue)])
    return catalogue, candidates[0], fans


@cache
def area(f):
    return sum(det(a,b) for a,b in edges(f))/2


def lattice_meets(faces, u, v):
    d = det(u,v)
    assert d and abs(AA(d)) == AA(sum(map(area, faces)))
    boxes = tuple(box(f,u,v,d) for f in faces)
    checked = 0
    for i, f in enumerate(faces):
        for j, g in enumerate(faces):
            for m, n in meeting_boxes(boxes[i],boxes[j]):
                if (i, 0, 0) == (j, m, n):
                    continue
                checked += 1
                if intersection(f, shift(g,m*u+n*v)) == 1:
                    return False, checked
    return True, checked


def equal_pose_periods(faces, required=5):
    """Fold observed representatives using pairs of observed equal-pose differences."""
    def undirected(d):
        return d if tuple(d.list()) > tuple((-d).list()) else -d

    signatures = []
    for f in faces:
        c = sum(f)/len(f)
        signatures.append((c, frozenset(w-c for w in f)))
    ds = sorted({undirected(a-b) for (a,s),(b,t) in combinations(signatures,2)
                 if s == t and a != b}, key=lambda x: tuple(x.list()))
    pairs = combinations(ds,2)

    optional = [tuple(i for i in range(required,len(faces)) if len(faces[i]) == size)
                for size in (5,6)]
    areas = [area(next(f for f in faces if len(f) == size)) for size in (5,6)]
    base = sum(map(area,faces[:required]))
    target = defaultdict(list)
    for a,b in product(*(range(len(ids)+1) for ids in optional)):
        expected = base+a*areas[0]+b*areas[1]
        target[expected].append((a,b))
        target[-expected].append((a,b))

    bases = 0
    area_matches = 0
    for u,v in pairs:
        D = det(u,v)
        if not D:
            continue
        bases += 1
        for a,b in target.get(D,()):
            for pp,qq in product(combinations(optional[0],a),combinations(optional[1],b)):
                ids = tuple(range(required))+pp+qq
                area_matches += 1
                cell = tuple(faces[i] for i in ids)
                ok, checked = lattice_meets(cell,u,v)
                if ok:
                    return (len(ds),bases,area_matches), (ids,u,v,checked)
    return (len(ds),bases,area_matches), None


def follow(faces, catalogue, first, fans, budget=64, depth=12):
    seen = 0
    terminals = []
    stats = []
    deepest = (faces, ())
    witness = None

    @cache
    def sums(n):
        return n == 0 or any(a <= n and sums(n-a) for a in catalogue)

    def visit(f, path, chosen=None):
        nonlocal seen, deepest, witness
        if len(f) > len(deepest[0]):
            deepest = (f,path)
        gs = compulsory_gaps(f, catalogue)
        fatal = next((g for g in gs if not sums(g[2])), None)
        gap = chosen or fatal or (gs[0] if gs else None)
        if path:
            seen += 1
            fold, witness = equal_pose_periods(f)
            stats.append(fold)
        if witness:
            print("periodic witness", path, witness, flush=True)
            return {"status": "periodic"}
        if gap is None:
            terminals.append(("open", path, None))
            return {"status": "open", "site": None}
        site,h,width,w = gap
        node = {"status": "tested", "site": site, "heading": h, "width": width}
        if fatal is None and (len(path) >= depth or seen >= budget):
            terminals.append(("open", path, gap[:3]))
            node["status"] = "open"
            return node
        options = fans if chosen else ([] if fatal else grow_one(f,catalogue,(w,h,width)))
        node["children"] = []
        if not options:
            terminals.append(("dead", path, gap[:3]))
        else:
            print("node",len(path),len(f),gap[:3],"options",[l for _,l in options],
                  "fold",stats[-1] if stats else None,flush=True)
        for fan, labels in options:
            node["children"].append({"poses": labels, "next":
                visit(f+fan,path+((site,h,width,labels),))})
            if witness:
                break
        return node

    visit(faces,(),first)
    print("terminals", [(kind,len(path),gap) for kind,path,gap in terminals], flush=True)
    stats_sum = tuple(map(sum, zip(*stats)))
    print("folded total", seen, stats_sum, flush=True)
    print("deepest path", len(deepest[0]), deepest[1], flush=True)
    cert = Path(__file__).parents[1]/"certificates"/"row-three-fixed-heading-deformation-cell.json"
    data = json.loads(cert.read_text())
    ids, u, v, checked = witness
    assert sorted(ids) == data["representatives"] and checked == 60
    assert (u,v) == tuple(K([QQ(x) for x in row]) for row in data["periods"])
    assert seen == 25 and stats_sum == (49,46,205)


if __name__ == '__main__':
    local, projected, patch, *_ = audit()
    proto, faces = perturbation(local, projected, patch)
    catalogue, first, fans = growth(proto, faces)
    follow(faces, catalogue, first, fans)
