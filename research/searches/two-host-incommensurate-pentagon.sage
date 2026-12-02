from itertools import combinations, product
from collections import Counter

K = QuadraticField(3, 'r', embedding=AA(3).sqrt())
r = K.gen()
V = VectorSpace(K, 2)
ZERO = V.zero()
U = [V(t)/2 for t in [(2,0),(r,1),(1,r),(0,2),(-1,r),(-r,1),
                          (-2,0),(-r,-1),(-1,-r),(0,-2),(1,-r),(r,-1)]]

def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]

def rotate(p, k):
    x, y = U[k%12]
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

def filled(patch, i, j, at, model):
    # The specified tiles bound a single open sector of angle < 180.
    # Return every corner placement that closes it and passes separation.
    rays = []
    for p in (patch[i], patch[j]):
        t = p.index(at)
        for q in (p[t-1], p[(t+1)%len(p)]):
            d = q-at
            rays.append(next(k for k,u in enumerate(U) if cross(d,u)==0 and d*u>0))
    assert len(set(rays)) == 3
    a,b = [k for k in rays if rays.count(k)==1]
    result = {}
    for polygon, ang, headings in model:
        for i,angle in enumerate(ang):
            if angle != min((a-b)%12,(b-a)%12):
                continue
            for sign,k in product([1,-1],range(12)):
                if {(k+sign*headings[i])%12,
                    (k+sign*(headings[i-1]+6))%12} != {a,b}:
                    continue
                q = posed(polygon,i,at,k,sign)
                if all(clean(p,q) for p in patch):
                    result[key(q)] = q
    return tuple(result.values())

def fit(patch, sites, model):
    domains = [filled(patch,i,j,at,model) for i,j,at in sites]
    if not all(domains):
        return tuple(map(len,domains)), None
    for additions in product(*domains):
        unique = tuple({key(p):p for p in additions}.values())
        if all(clean(p,q) for p,q in combinations(unique,2)):
            return tuple(map(len,domains)), patch+unique
    return tuple(map(len,domains)), None

# Angle units are 30 degrees.  At the two right corners of P, the host
# sees the outgoing arms of lengths a and 1.  The 120 cap at the first
# perpendicular seam tip has arms 1 and 1.
HP = (0,2,5,7,9)
AP = (3,4,3,4,4)

def mirror(p, i):
    return posed(p,i,p[i],2*(HP[i]+3),-1)

def flank_domain(a, b, lp, side, far_angle):
    # a is the exposed P ray, b the exposed Q ray.  Across the P ray,
    # permit unequal lengths only when the shorter arm ends at a right.
    length = lp[side]
    options = set()
    for i in range(5):
        if AP[i] != min((a-b)%12,(b-a)%12):
            continue
        for sign,k in product([1,-1],range(12)):
            next_ray = (k+sign*HP[i])%12
            prev_ray = (k+sign*(HP[i-1]+6))%12
            if {next_ray,prev_ray} != {a,b}:
                continue
            arm = i if next_ray == a else (i-1)%5
            other = (i-1)%5 if next_ray == a else i
            far = (i+1)%5 if next_ray == a else (i-1)%5
            if lp[arm] == length or (lp[arm] < length and AP[far] == 3) or (
                    lp[arm] > length and far_angle == 3):
                options.add(lp[other])
    return tuple(sorted(options))

def host_options(native, idx, sign, hq, lp, p, m, entered=False):
    heading = (HP[native-1]+6)%12 if entered else HP[native]
    q_direction = (heading + (0 if (sign == 1) == entered else 6))%12
    k = (q_direction-sign*hq[idx])%12
    start, end = ((m,p) if (sign == 1) == entered else (p,m))
    opts = {}
    next_p_side = (native-2)%5 if entered else native+1
    p_end = (native-1)%5 if entered else native+1
    p_far = next_p_side if entered else (next_p_side+1)%5
    for target, qside, qray in [(start,(idx-1)%7,hq[idx-1]+6),
                                 (end,idx+1,hq[idx+1])]:
        a = (HP[next_p_side]+(6 if entered else 0))%12
        if target is m:
            a = (2*(heading+3)-a)%12
        b = (k+sign*qray)%12
        opts[qside] = flank_domain(a,b,lp,next_p_side,AP[p_far])
    return k, start[p_end], opts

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
            a,b = headings[i],(headings[i-1]+6)%12
            mask, count = coverage.get(tuple(z),(set(),0))
            wedge = {(a+j)%12 for j in range((b-a)%12)}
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
                    wedge = {(h[i]+j)%12 for j in range(6)}
                    assert mask.isdisjoint(wedge)
                    mask |= wedge
                    count += 1
        starts = [i for i in range(12) if i not in mask and (i-1)%12 in mask]
        for a in starts:
            length = next(j for j in range(1,13) if (a+j)%12 in mask)
            if length in (1,2):
                return None
            if count >= 2 and length in (3,4,5):
                pending.append((z,a,length))
    return pending

def corner_catalogue(model):
    catalogue = {}
    for polygon, ang, headings in model:
        for i,angle in enumerate(ang):
            for sign,k in product([1,-1],range(12)):
                next_ray = (k+sign*headings[i])%12
                prev_ray = (k+sign*(headings[i-1]+6))%12
                start = next_ray if sign==1 else prev_ray
                assert ((prev_ray if sign==1 else next_ray)-start)%12 == angle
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

def describe(patch, model):
    for tile in patch:
        for i,(p,_,_) in enumerate(model):
            if len(tile)!=len(p):
                continue
            match = next((k,sign) for sign,k in product([1,-1],range(12))
                         if posed(p,0,tile[0],k,sign)==tile)
            print(i,tuple(tile[0]),match)
    print("centrally symmetric convex parent",parent(patch),flush=True)

def generate(entered=False, collect_metric=None):
    stages = Counter()
    best = None
    grown_best = 0
    grown_record = None
    seen = set()
    for x in [K(1)/2,K(3)/4,K(1),K(5)/4]:
        a,b = r-x/2,r*x/2
        lp = (a,x,K(1),K(1),b)
        p = poly(HP,lp)
        m0,m1 = (posed(p,0,ZERO,0,-1) if entered else mirror(p,0)),mirror(p,2)
        assert all(clean(v,w) for v,w in combinations((p,m0,m1),2))
        for high in combinations(range(7),2):
            aq = tuple(5 if i in high else 4 for i in range(7))
            hq = (0,)
            for v in aq[1:]:
                hq += (hq[-1]+6-v,)
            for s0,s1 in product([1,-1],repeat=2):
                k0,t0,d0 = host_options(0,0,s0,hq,lp,p,m0,entered)
                k1,t1,d1 = host_options(2,3,s1,hq,lp,p,m1)
                ds = d0 | d1
                for vals in product(*ds.values()):
                    stages["flank words"] += 1
                    length = {0:2*(b if entered else a),3:K(2)} | dict(zip(ds,vals))
                    residual = -sum((v*U[hq[i]] for i,v in length.items()), ZERO)
                    u = U[hq[5]]
                    if cross(residual,u) != 0 or residual*u <= 0:
                        continue
                    length[5] = residual*u
                    lq = tuple(length[i] for i in range(7))
                    stages["closures"] += 1
                    q = poly(hq,lq)
                    f0,f1 = posed(q,0,t0,k0,s0),posed(q,3,t1,k1,s1)
                    patch = (p,m0,m1,f0,f1)
                    if not all(clean(v,w) for v,w in combinations(patch,2)):
                        continue
                    stages["five tiles"] += 1
                    if collect_metric is not None:
                        collect_metric(x, aq, lp, lq)
                        continue
                    sites = ([(0,3,p[4]),(1,3,m0[4]),(0,4,p[3]),(2,4,m1[3])]
                             if entered else [(0,3,p[1]),(1,3,m0[1]),(0,4,p[3]),(2,4,m1[3]),
                             (0,1,p[4]),(0,2,p[1])])
                    # P1 is already incident to three tiles. It is not
                    # one of the selected two-tile gaps.
                    sites = [(i,j,z) for i,j,z in sites if z != p[1]]
                    model = [(p,AP,HP),(q,aq,hq)]
                    pk = tuple(sorted(key(w) for w in patch))
                    if pk not in seen:
                        seen.add(pk)
                        stages["growth roots"] += 1
                        grown, nodes, open_leaves = grow(patch,model)
                        stages["open leaves"] += open_leaves
                        stages["growth nodes"] += nodes
                        stages["budget reached"] += int(nodes==35)
                        if len(grown)>grown_best:
                            grown_best=len(grown)
                            grown_record = (x,high,s0,s1,lq,grown,model)
                    domains, larger = fit(patch,sites,model)
                    stages["nonempty domains"] += int(all(domains))
                    if larger:
                        stages["complete prescribed sites"] += 1
                    score = (len(larger or ()),sum(bool(d) for d in domains))
                    if best is None or score > best[0]:
                        best = (score, x,high,s0,s1,lq,domains,larger or patch,model)

    if collect_metric is not None:
        return stages
    print("first right uses incoming arm:",entered,dict(stages),flush=True)
    if best is None:
        return
    print("best prescribed sites",best[:-2],flush=True)
    describe(*best[-2:])
    if grown_record:
        print("best checked angular growth",*grown_record[:-2],flush=True)
        describe(*grown_record[-2:])

# Positive control: two triangles fill a rectangle, which has a periodic
# row assembly regardless of the ordering of the two representatives.
assert parent((tuple(map(V,[(0,0),(2,0),(2,1)])),
               tuple(map(V,[(0,0),(2,1),(0,1)]))))[0] == (0,1)
if __name__ == "__main__":
    generate()
    generate(entered=True)
