from itertools import combinations, product
from collections import Counter

R = QQ['t']
t = R.gen()
K = NumberField(t^4-10*t^2+1,'g',embedding=AA(2).sqrt()+AA(3).sqrt())
g = K.gen()
r, s = (g+1/g)/2, (g-1/g)/2
V = VectorSpace(K,2)
ZERO = V.zero()
U = [V((1,0))]
c,d = s*(r+1)/4,s*(r-1)/4
for i in range(23):
    x,y = U[-1]
    U.append(V((c*x-d*y,d*x+c*y)))

def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]

def rotate(p, k):
    x, y = U[k%24]
    return V((x*p[0]-y*p[1], y*p[0]+x*p[1]))

def poly(h, lengths):
    points = [ZERO]
    for k, length in zip(h, lengths):
        points.append(points[-1]+length*U[k])
    assert points.pop() == ZERO
    return tuple(points)

def posed(polygon, index, at, k, sign):
    return tuple(at+rotate(V((x,y*sign)), k)
                 for x,y in (q-polygon[index] for q in polygon))

def clean(left, right):
    for p, q in [(left,right), (right,left)]:
        sign = (1 if cross(p[1]-p[0],p[2]-p[1]) > 0 else -1)
        if any(all(sign*cross(b-a,z-a) <= 0 for z in q)
               for a,b in zip(p,p[1:]+p[:1])):
            return True
    return False

def key(p):
    return tuple(sorted(map(tuple,p)))

def ray(d):
    return next(i for i,u in enumerate(U) if cross(d,u)==0 and d*u>0)

def sectors(patch):
    coverage = {}
    geometry = []
    for p in patch:
        sign = 1 if cross(p[1]-p[0],p[2]-p[1]) > 0 else -1
        native = p if sign == 1 else p[::-1]
        headings = [ray(b-a) for a,b in zip(native,native[1:]+native[:1])]
        geometry.append((native, headings))
        for i,z in enumerate(native):
            a,b = headings[i],(headings[i-1]+12)%24
            mask, count = coverage.get(tuple(z),(set(),0))
            wedge = {(a+j)%24 for j in range((b-a)%24)}
            assert mask.isdisjoint(wedge)
            coverage[tuple(z)] = (mask|wedge,count+1)
    pending = []
    for point,(mask,count) in coverage.items():
        z = V(point)
        for p, h in geometry:
            if z in p:
                continue
            for i,(a,b) in enumerate(zip(p,p[1:]+p[:1])):
                if cross(b-a,z-a)==0 and (z-a)*(b-z)>0:
                    wedge = {(h[i]+j)%24 for j in range(12)}
                    assert mask.isdisjoint(wedge)
                    mask |= wedge
                    count += 1
        starts = [i for i in range(24) if i not in mask and (i-1)%24 in mask]
        for a in starts:
            length = next(j for j in range(1,25) if (a+j)%24 in mask)
            if length < 5:
                return None
            if count >= 2 and 5 <= length < 10:
                pending.append((z,a,length))
    return pending

def corner_catalogue(model):
    catalogue = {}
    for polygon, ang, headings in model:
        for i,angle in enumerate(ang):
            for sign,k in product([1,-1],range(24)):
                next_ray = (k+sign*headings[i])%24
                prev_ray = (k+sign*(headings[i-1]+12))%24
                start = next_ray if sign==1 else prev_ray
                assert ((prev_ray if sign==1 else next_ray)-start)%24 == angle
                q = posed(polygon,i,ZERO,k,sign)
                catalogue.setdefault((start,angle),{})[key(q)] = q
    return catalogue

def grow(seed, model, node_limit=35):
    catalogue = corner_catalogue(model)
    best = seed
    budget = node_limit
    open_leaves = 0
    def visit(patch):
        nonlocal best,budget,open_leaves
        budget -= 1
        pending = sectors(patch)
        if pending is None:
            return
        if len(patch)>len(best):
            best=patch
        if not pending or len(patch)>=22:
            open_leaves += 1
            return
        chosen = None
        for z,start,angle in pending:
            domain = []
            for proto in catalogue.get((start,angle),{}).values():
                q = tuple(z+w for w in proto)
                if all(clean(p,q) for p in patch):
                    domain.append(q)
            if not domain:
                return
            if chosen is None or len(domain)<len(chosen):
                chosen = domain
        for q in chosen:
            if budget<=0:
                open_leaves += 1
                return
            visit(patch+(q,))
    visit(seed)
    return best,node_limit-budget,open_leaves

def area(p):
    return abs(sum(cross(a,b) for a,b in zip(p,p[1:]+p[:1])))/2

def hull(points):
    points = sorted(set(map(tuple,points)))
    def side(order):
        out = []
        for point in map(V,order):
            while len(out)>=2 and cross(out[-1]-out[-2],point-out[-1])<=0:
                out.pop()
            out.append(point)
        return out[:-1]
    return tuple(side(points)+side(points[::-1]))

def parent(patch):
    for n in range(1,len(patch)+1):
        for ids in combinations(range(len(patch)),n):
            cluster = tuple(patch[i] for i in ids)
            outline = hull(q for p in cluster for q in p)
            m = len(outline)
            if m not in (4,6):
                continue
            center = outline[0]+outline[m//2]
            if any(outline[i]+outline[i+m//2]!=center for i in range(m//2)):
                continue
            if area(outline)==sum(map(area,cluster)):
                return ids,outline
    return None


# Directions and angle units are 15 degrees.
hp, ap = (0,3,10,15,18),(6,9,5,7,9)
stats = Counter()
best = ()
for stretch in [K(1)]:
    p = poly(hp,(r/2,stretch,1,stretch,1/2))
    m = posed(p,0,ZERO,12,-1)
    n = posed(p,3,p[2],0,1)
    trio = (p,m,n)
    assert all(clean(a,b) for a,b in combinations(trio,2))
    hosts = [(p[1],m[1]),(p[3],n[2])]
    for interior in product((7,8,9,10),repeat=5):
        aq = (6,8)+interior
        if sum(aq)!=60:
            continue
        hq = (0,)
        for ang in aq[1:]:
            hq += (hq[-1]+12-ang,)
        for j in (3,4):
            for l0,l1,l2 in product((K(1)/2,K(1),stretch,r/2),repeat=3):
                free = [i for i in range(7) if i not in (0,j)]
                lengths = {0:r,j:K(2)} | dict(zip(free,(l0,l1,l2)))
                a,b = free[-2:]
                residual = -sum((length*U[hq[i]] for i,length in lengths.items()),ZERO)
                u,v = U[hq[a]],U[hq[b]]
                lengths[a],lengths[b] = cross(residual,v)/cross(u,v),cross(u,residual)/cross(u,v)
                stats['metric trials'] += 1
                if min(lengths.values())<=0:
                    continue
                stats['positive metrics'] += 1
                q = poly(hq,[lengths[i] for i in range(7)])
                for signs in ((1,1),(1,-1)):
                    placed = []
                    for i,(start,end),sign in zip((0,j),hosts,signs):
                        if sign==-1:
                            start,end=end,start
                        k = (ray(end-start)-sign*hq[i])%24
                        placed.append(posed(q,i,start,k,sign))
                    patch = trio+tuple(placed)
                    if not all(clean(a,b) for a,b in combinations(patch,2)):
                        continue
                    stats['five-tile patches'] += 1
                    if not best:
                        best = patch
                        print('first witness',stretch,aq,j,lengths,signs, [tuple(map(tuple,x)) for x in patch],flush=True)
                        print('witness carrier',parent(patch),flush=True)
                    if sectors(patch) is None:
                        continue
                    stats['angular survivors'] += 1
                    model = [(p,ap,hp),(q,aq,hq)]
                    larger,nodes,leaves = grow(patch,model,18)
                    stats['nodes'] += nodes
                    stats['open leaves'] += leaves
                    if len(larger)>len(best):
                        best=larger
                        print('grown',stretch,aq,j,lengths,signs,[tuple(map(tuple,x)) for x in best],flush=True)
                        print('grown carrier',parent(best),flush=True)
        if best:
            break
    print(stretch,dict(stats),flush=True)
