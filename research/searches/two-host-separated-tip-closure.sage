source = "research/searches/two-host-full-flank-inverse.sage"
exec(preparse(open(source).read().split("control = (tuple")[0]))

ap = (6,8,5,10,7)
metrics = [
    ((1,1,-25/4*g^3-5/4*g^2+245/4*g+61/4,11/2*g^3+2*g^2-109/2*g-19,3*g^3+g^2-30*g-8),
     (10,10,10,8,9,8,5),-3/2*g^3-1/2*g^2+29/2*g+19/2,1),
    ((1,1,-19/12*g^3+1/6*g^2+179/12*g+7/6,5/6*g^3+7/12*g^2-49/6*g-59/12,5/12*g^3+1/3*g^2-55/12*g-7/6),
     (10,10,9,7,9,10,5),5/6*g^3+1/3*g^2-43/6*g-14/3,3),
]

def gaps(patch, z):
    occupied = set()
    for tile in patch:
        if cross(tile[1]-tile[0],tile[2]-tile[1]) < 0:
            tile = tile[::-1]
        if z in tile:
            i = tile.index(z)
            start = ray(tile[(i+1)%len(tile)]-z)
            end = ray(tile[i-1]-z)
            angles = (end-start)%24
        else:
            edge = next(((a,b) for a,b in zip(tile,tile[1:]+tile[:1])
                         if cross(b-a,z-a)==0 and (z-a)*(b-z)>0),None)
            if edge is None:
                continue
            start = ray(edge[1]-edge[0])
            angles = 12
        wedge = {(start+i)%24 for i in range(angles)}
        assert occupied.isdisjoint(wedge)
        occupied.update(wedge)
    assert occupied
    return tuple((start,next(i for i in range(1,24) if (start+i)%24 in occupied))
                 for start in range(24)
                 if start not in occupied and (start-1)%24 in occupied)

def fixed_site(patch,z,catalogue):
    if not gaps(patch,z):
        return [patch]
    start,angle = gaps(patch,z)[0]
    assert angle < 12
    completions = []
    for length in range(5,angle+1):
        for proto in catalogue.get((start,length),{}).values():
            q = tuple(z+w for w in proto)
            if all(clean(p,q) for p in patch):
                completions.extend(fixed_site(patch+(q,),z,catalogue))
    return completions

metrics.append(((1,-5/4*g^3-1/4*g^2+51/4*g+7/4,3/4*g^3+1/4*g^2-29/4*g-11/4,1,-1/2*g^3-1/2*g^2+5*g+5),
                (10,9,8,8,9,10,6),7/4*g^3+1/4*g^2-67/4*g-13/4,3))

for number,(lp,aq,l5,l2idx) in enumerate(metrics,1):
    crossed = number==3
    hp,hq = headings(ap),headings(aq)
    p = poly(hp,lp)
    m = posed(p,0,ZERO,6,1) if crossed else posed(p,0,ZERO,12,-1)
    n = posed(p,4,p[2],22,1)
    lq = (2,lp[4],lp[l2idx],lp[2]+lp[3],1,l5,1)
    if crossed:
        lq = (1+lp[4],lp[1],1,lp[2]+lp[3],lp[1],l5,1)
    q = poly(hq,lq)
    host0 = posed(q,0,p[1],12,1)
    host1 = posed(q,3,p[3],(headings(ap)[2]+12-hq[3])%24,1)
    hosts = host0,host1
    seed = (p,m,n)+hosts
    assert min(lp)>0 and min(lq)>0 and lq[0]/lq[3] not in QQ
    assert host0[1]==m[4 if crossed else 1] and host1[4]==n[3] and apart(*hosts)
    assert all(clean(a,b) for a,b in combinations(seed,2))
    if not crossed:
        assert p[4]==m[4]
    right_tip = m[1] if crossed and lp[4]>1 else p[4]
    assert cross(p[1]-p[2],n[0]-p[2])==0 and (p[1]-p[2])*(n[0]-p[2])>0
    targets = (host0[0],host0[1],host1[3],host1[4],right_tip,p[1] if lp[1]<lp[4] else n[0])
    model = [(p,ap,hp),(q,aq,hq)]
    catalogue = corner_catalogue(model)
    options = tuple(fixed_site(seed,z,catalogue) for z in targets)
    print("METRIC",number,"GAPS",[gaps(seed,z) for z in targets],"INDIVIDUAL",list(map(len,options)),flush=True)
    best = seed
    improved = None
    counts = Counter()
    for size in range(len(targets),0,-1):
        for ids in combinations(range(len(targets)),size):
            for choices in product(*(options[i] for i in ids)):
                joined = {key(tile):tile for patch in choices for tile in patch}
                patch = tuple(joined.values())
                if all(clean(a,b) for a,b in combinations(patch,2)):
                    closed = tuple(i for i,z in enumerate(targets) if not gaps(patch,z))
                    counts[closed] += 1
                    if improved is None or (len(closed),len(patch)) > improved:
                        improved = (len(closed),len(patch))
                        best = patch
        if improved is not None:
            break
    print("MAXIMAL CLOSURE PATTERNS",sorted(counts.items()),flush=True)
    if len(best)>len(seed):
        describe("TARGET COMPLETION",best,model,number)
        print("REVERSAL CARRIER",reversal_carrier(best),flush=True)
