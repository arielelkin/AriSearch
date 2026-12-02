from itertools import combinations, product
from collections import Counter
import os

# Reuse exact geometry and compulsory-sector growth without running its sweep.
source = "research/searches/two-host-asymmetric-split.sage"
exec(preparse(open(source).read().split("# Directions and angle units")[0]))

def headings(angles):
    out = [0]
    for a in angles[1:]:
        out.append((out[-1]+12-a)%24)
    return tuple(out)

def arm(h, v, side):
    if side == v:
        return h[v], (v+1)%5
    assert side == (v-1)%5
    return (h[side]+12)%24, side

def endpoint(h, v, host_side, k, sign, q_forward):
    _, end = arm(h,v,host_side)
    flank = end if end != host_side else (end-1)%5
    direction,_ = arm(h,end,flank)
    return end, flank, (k+sign*direction)%24, q_forward

def cap_options(ap,h,end,flank,d,q_forward,is_start):
    for v,a in enumerate(ap):
        qa = 24-ap[end]-a
        if not 5 <= qa <= 10:
            continue
        for arm_side in ((v-1)%5,v):
            other = v if arm_side != v else (v-1)%5
            first,_ = arm(h,v,arm_side)
            second,_ = arm(h,v,other)
            target = (q_forward+(qa if is_start else 12-qa))%24
            if (target-d)%24 not in (a,24-a):
                continue
            sign = 1 if (second-first)%24 == (target-d)%24 else -1
            yield qa,flank,arm_side,other,v,(d-sign*first)%24,sign

def shape_system(hp,hq,ends,capword,host_arms,skip):
    classes = list(range(5))
    for a,b in ends+[(cap[1],cap[2]) for i,cap in enumerate(capword) if i not in skip]:
        left,right = classes[a],classes[b]
        classes = [left if c==right else c for c in classes]
    classes = tuple(classes)
    ps = sorted(set(classes))
    index = {x:i for i,x in enumerate(ps)}
    n = len(ps)
    rows = matrix(K,4,n+1)
    for i,c in enumerate(classes):
        j = index[c]
        rows[0,j] += U[hp[i]][0]
        rows[1,j] += U[hp[i]][1]
    hosts = [host_arms[:2],host_arms[2:]]
    a,b,c,d = [cap[3] for cap in capword]
    for i,parts in enumerate([hosts[0],[b],[c],hosts[1],[d],[],[a]]):
        for part in parts:
            j = index[classes[part]]
            rows[2,j] += U[hq[i]][0]
            rows[3,j] += U[hq[i]][1]
    rows[2,n],rows[3,n] = U[hq[5]]
    return rows,tuple(index[c] for c in classes)

def positive_lengths(rows, indices):
    basis = rows.right_kernel().basis()
    if not basis:
        return
    for coefs in product((1,-1,2,-2),repeat=len(basis)):
        vec = sum((c*b for c,b in zip(coefs,basis)),basis[0].parent().zero())
        if min(vec)>0:
            yield tuple(vec[i]/vec[indices[0]] for i in indices),vec[-1]/vec[indices[0]]

def poses_of_host(h, v, arm_side, k, sign, companion_v, companion_arm, kc, sc):
    direction,_ = arm(h,v,arm_side)
    forward = (k+sign*direction+(12 if (arm_side==v)==(sign==1) else 0))%24
    primary = (0,v,arm_side,k,sign)
    companion = (1,companion_v,companion_arm,kc,sc)
    return forward,(primary,companion) if forward==(k+sign*direction+12)%24 else (companion,primary)

def apart(left,right):
    for p,q in ((left,right),(right,left)):
        sign = 1 if cross(p[1]-p[0],p[2]-p[1])>0 else -1
        if any(all(sign*cross(b-a,z-a)<0 for z in q)
               for a,b in zip(p,p[1:]+p[:1])):
            return True
    return False

def overhang_ok(lp,ap,aq,cap,at):
    _,flank,arm_side,_,vertex,_,_ = cap
    if lp[flank]==lp[arm_side]:
        return False
    def far(side,v):
        return (side+1)%5 if v==side else side
    a = (ap[far(flank,at)] if lp[flank]<lp[arm_side]
         else ap[far(arm_side,vertex)])
    return 12-a in ap+aq

def reversal_carrier(patch):
    subsets,convex_clusters,assemblies = 0,0,0
    for m in range(1,len(patch)+1):
        for ids in combinations(range(len(patch)),m):
            subsets += 1
            cluster = tuple(patch[i] for i in ids)
            outline = hull(q for p in cluster for q in p)
            if area(outline)!=sum(map(area,cluster)):
                continue
            convex_clusters += 1
            for a,b in zip(outline,outline[1:]+outline[:1]):
                direction = b-a
                def mirror(p):
                    return a+2*((p-a)*direction)/(direction*direction)*direction-(p-a)
                for reverse in [lambda p: a+b-p,mirror]:
                    assemblies += 1
                    copy = tuple(map(reverse,outline))
                    result = parent((outline,copy))
                    if result is not None and result[0]==(0,1):
                        return (subsets,convex_clusters,assemblies),(ids,tuple(a),tuple(b),result[1])
    return (subsets,convex_clusters,assemblies),None

def describe(label,patch,model,context):
    placements = []
    for tile in patch:
        kind = 0 if len(tile)==5 else 1
        proto = model[kind][0]
        rot,sgn = next((k,sign) for sign,k in product([1,-1],range(24))
                       if posed(proto,0,tile[0],k,sign)==tile)
        placements.append((kind,tuple(tile[0]),rot,sgn))
    print(label,context,placements,flush=True)
    print("CARRIER",parent(patch),flush=True)
    if label in ("CAPPED","GROWN"):
        print("REVERSAL CARRIER",reversal_carrier(patch),flush=True)

def sweep():
    stats = Counter()
    best = 0
    cap_best = 0
    partial_best = 5
    cache = {}
    seen = set()
    budget = int(os.environ.get("FULL_FLANK_SYSTEMS","18000"))
    skip = tuple(int(i) for i in os.environ.get("FLANK_OVERHANG","-1").split(","))
    seam_overhang = os.environ.get("SEAM_OVERHANG")=="1"
    template_budget = int(os.environ.get("TEMPLATE_SYSTEMS","0"))
    crossed_right = os.environ.get("CROSSED_RIGHT_ARMS")=="1"
    for j in (3,1,4):
        for ap in product(range(5,11),repeat=5):
            if ap[0]!=6 or ap[2]!=5 or ap[j]!=7 or sum(ap)!=36:
                continue
            if os.environ.get("SEPARATED_SPLIT")=="1":
                if j!=4 or any(ap[i-1]+ap[i]==12 for i in range(5)):
                    continue
            hp = headings(ap)
            for s0,s1 in product((0,4),(2,1)):
                d0,_ = arm(hp,0,s0)
                d1,_ = arm(hp,2,s1)
                if (d0-d1)%12==0:
                    continue
                if os.environ.get("SAFE_FIRST_TIP")=="1":
                    first_tip = 4 if s0==0 else 1
                    if 24-2*ap[first_tip]<5:
                        continue
                    if j!=3 or s0!=0 or ap[first_tip]!=9:
                        continue
                first_other = 4 if s0==0 else 0
                cs0, sign0 = (first_other,1) if crossed_right else (s0,-1)
                right_ray,_ = arm(hp,0,cs0)
                rm = (d0+12-sign0*right_ray)%24
                seam = 1 if s1==2 else 2
                seam_ray,_ = arm(hp,2,seam)
                for cs in (j,(j-1)%5):
                    other = (j-1)%5 if cs==j else j
                    cr,_ = arm(hp,j,cs)
                    sr,companion_tip = arm(hp,j,other)
                    if os.environ.get("SEPARATED_SPLIT")=="1" and seam_overhang:
                        _,shared_tip = arm(hp,2,seam)
                        if min(ap[shared_tip],ap[companion_tip])>7:
                            continue
                    sign = 1 if (sr-cr)%24==(seam_ray-d1-12)%24 else -1
                    rn = (d1+12-sign*cr)%24
                    assert (rn+sign*sr)%24==seam_ray
                    f0, e0 = poses_of_host(hp,0,s0,0,1,0,cs0,rm,sign0)
                    f1, e1 = poses_of_host(hp,2,s1,0,1,j,cs,rn,sign)
                    ends = [] if seam_overhang else [(seam,other)]
                    domains = []
                    for f,ep in [(f0,e0),(f1,e1)]:
                        for z,(_,v,side,k,t) in enumerate(ep):
                            p_end,flank,direction,_ = endpoint(hp,v,side,k,t,f)
                            domains.append(tuple(cap_options(ap,hp,p_end,flank,direction,f,z==0)))
                    template_start = stats["systems"]
                    for caps in product(*domains):
                        if template_budget and stats["systems"]-template_start>=template_budget:
                            stats["template cutoffs"] += 1
                            break
                        q0,q1,q3,q4 = [x[0] for x in caps]
                        h1 = 12-q1
                        h6 = (q0-12)%24
                        for q2 in range(5,11):
                            h2 = (h1+12-q2)%24
                            h3 = (h2+12-q3)%24
                            h4 = (h3+12-q4)%24
                            for q5 in range(5,11):
                                h5 = (h4+12-q5)%24
                                q6 = 12-(h6-h5)%24
                                if not 5<=q6<=10:
                                    continue
                                aq = (q0,q1,q2,q3,q4,q5,q6)
                                if sum(aq)!=60:
                                    continue
                                hq = (0,h1,h2,h3,h4,h5,h6)
                                if hq != headings(aq):
                                    # A convex Q cannot have two parallel sides directed the same way.
                                    continue
                                rows,idx = shape_system(hp,hq,ends,caps,(s0,cs0,s1,cs),skip)
                                key_matrix = (tuple(rows.list()),idx)
                                if key_matrix not in cache:
                                    if stats["systems"] == budget:
                                        print("SYSTEM CAP",ap,(s0,s1,cs),j,dict(stats),flush=True)
                                        return
                                    cache[key_matrix] = tuple(positive_lengths(rows,idx))
                                    stats["systems"] += 1
                                for lp,q5len in cache[key_matrix]:
                                    def allowed_flank_overhang(i):
                                        _,native,side,_,_ = (e0+e1)[i]
                                        _,at = arm(hp,native,side)
                                        return overhang_ok(lp,ap,aq,caps[i],at)
                                    if any(not allowed_flank_overhang(i) for i in skip if i>=0):
                                        continue
                                    if seam_overhang:
                                        if lp[seam]==lp[other]:
                                            continue
                                        _,far = arm(hp,2,seam) if lp[seam]<lp[other] else arm(hp,j,other)
                                        if 12-ap[far] not in ap+aq:
                                            continue
                                    if crossed_right:
                                        if lp[first_other]==lp[s0]:
                                            continue
                                        short_seam = first_other if lp[first_other]<lp[s0] else s0
                                        _,right_tip = arm(hp,0,short_seam)
                                        if 12-ap[right_tip] not in ap+aq:
                                            continue
                                    stats["positive trials"] += 1
                                    first_length = lp[s0]+lp[cs0]
                                    ratio = first_length/(lp[s1]+lp[cs])
                                    if ratio in QQ:
                                        continue
                                    stats["irrational trials"] += 1
                                    p = poly(hp,lp)
                                    m = posed(p,0,ZERO,rm,sign0)
                                    n = posed(p,j,p[2],rn,sign)
                                    trio = (p,m,n)
                                    if not all(clean(x,y) for x,y in combinations(trio,2)):
                                        continue
                                    b0,b1,b3,b4 = [x[3] for x in caps]
                                    lq = (first_length,lp[b1],lp[b3],lp[s1]+lp[cs],lp[b4],q5len,lp[b0])
                                    q = poly(hq,lq)
                                    additions = []
                                    hosts = []
                                    for i,(f,ep,companion) in enumerate([(f0,e0,m),(f1,e1,n)]):
                                        site = 0 if i==0 else 3
                                        for z,(copy,v,side,k,t) in enumerate(ep):
                                            p_end,_,_,_ = endpoint(hp,v,side,k,t,f)
                                            point = (p if copy==0 else companion)[p_end]
                                            if z==0:
                                                host = posed(q,site,point,f-hq[site],1)
                                                hosts.append(host)
                                            else:
                                                assert point==host[site+1]
                                            cap = caps[2*i+z]
                                            additions.append(posed(p,cap[4],point,cap[5],cap[6]))
                                    seed = trio+tuple(hosts)
                                    if not all(clean(x,y) for x,y in combinations(seed,2)):
                                        continue
                                    if not apart(*hosts):
                                        continue
                                    stats["seeds"] += 1
                                    context = (ap,lp,aq,lq,(s0,s1,cs),j,rm,rn,sign,caps)
                                    model = [(p,ap,hp),(q,aq,hq)]
                                    seedkey = (ap,lp,aq,lq,tuple(key(x) for x in seed))
                                    if seedkey not in seen:
                                        seen.add(seedkey)
                                        stats["distinct seeds"] += 1
                                        if stats["distinct seeds"]==1:
                                            describe("FIRST SEED",seed,model,context)
                                        pending = sectors(seed)
                                        if pending is not None:
                                            stats["angular seeds"] += 1
                                            grown,nodes,leaves = grow(seed,model,18)
                                            stats["growth nodes"] += nodes
                                            stats["open leaves"] += leaves
                                            if len(grown)>best:
                                                best=len(grown)
                                                describe("GROWN",grown,model,context)
                                    compatible_caps = []
                                    for x in additions:
                                        if x in seed or all(clean(x,y) for y in seed):
                                            compatible_caps.append(x)
                                    stats["maximum individually compatible caps"] = max(
                                        stats["maximum individually compatible caps"],len(compatible_caps))
                                    if len(compatible_caps)+5>partial_best:
                                        for cap_count in range(len(compatible_caps),partial_best-5,-1):
                                            partial = next((seed+extra for extra in combinations(compatible_caps,cap_count)
                                                            if len({key(x) for x in seed+extra}) == len(seed+extra)
                                                            and all(clean(a,b) for a,b in combinations(extra,2))),None)
                                            if partial:
                                                partial_best=len(partial)
                                                describe("PARTIAL CAPS",partial,model,context)
                                                break
                                    patch = tuple({key(x):x for x in seed+tuple(additions)}.values())
                                    if not all(clean(x,y) for x,y in combinations(patch,2)):
                                        continue
                                    stats["capped patches"] += 1
                                    if cap_best < len(patch):
                                        cap_best = len(patch)
                                        describe("CAPPED",patch,model,context)
    print("COMPLETE",dict(stats),flush=True)

control = (tuple(map(V,[(0,0),(2,0),(0,1)])),)
assert reversal_carrier(control)[1] is not None
sweep()
