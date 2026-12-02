"""Inverse patch search: solve the short seam and Q0 cap before other flanks."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
import json
import os
import numpy as np
from scipy.optimize import linprog

source = "research/searches/two-host-full-flank-inverse.sage"
exec(preparse(open(source).read().split("control = (tuple")[0]))
source = "research/searches/two-host-separated-tip-closure.sage"
exec(preparse("def gaps"+open(source).read().split("def gaps",1)[1].split("metrics.append")[0]))

# Index 0 is the central P, 1 its right companion, 2 its asymmetric
# companion, 3 and 4 the hosts. Angles/rotations are in units of 15 degrees.
def wedge(head, vertex, rot, sign):
    sides = ((rot+sign*head[vertex])%24,(rot+sign*(head[vertex-1]+12))%24)
    return sides if sign==1 else sides[::-1]

def gap(*wedges):
    filled = set()
    for a,b in wedges:
        mask = {(a+i)%24 for i in range((b-a)%24)}
        if filled & mask:
            return None
        filled |= mask
    starts = [a for a in range(24) if a not in filled and (a-1)%24 in filled]
    if len(starts)!=1:
        return None
    a, = starts
    return (a,next(i for i in range(1,24) if (a+i)%24 in filled))

def catalogue(ap,aq,hp,hq):
    poses = {}
    for kind, angles, head in [(0,ap,hp),(1,aq,hq)]:
        for i,k,sign in product(range(len(angles)),range(24),(1,-1)):
            a,b = wedge(head,i,k,sign)
            assert (b-a)%24 == angles[i]
            poses.setdefault((a,angles[i]),[]).append((kind,i,k,sign))
    return poses

def templates():
    # Prioritize the changed far corner, then the remaining separated-split
    # pentagons over angles 60..165 degrees, with no adjacent supplement.
    words = [(6,a,b,18-a,12-b) for a,b in product((7,8,9,10,11),range(4,9))
             if 4<=18-a<=11]
    words.sort(key=lambda word: (word not in ((6,7,4,11,8),(6,11,4,7,8)),word))
    for ap in words:
        if any(ap[i-1]+ap[i]==12 for i in range(5)):
            continue
        hp = headings(ap)
        for s0,s1,cs,crossed in product((4,0),(2,1),(3,4),(True,False)):
            seam = 3-s1
            companion_seam = 7-cs
            seamray,ptip = arm(hp,2,seam)
            d0,_ = arm(hp,0,s0)
            d1,_ = arm(hp,2,s1)
            if (d0-d1)%12==0:
                continue
            right_seam = 4-s0
            cs0, rs = (right_seam,1) if crossed else (s0,-1)
            rm = (d0+12-rs*arm(hp,0,cs0)[0])%24
            cr,_ = arm(hp,4,cs)
            sr,ntip = arm(hp,4,companion_seam)
            sign = 1 if (sr-cr)%24==(seamray-d1-12)%24 else -1
            rn = (d1+12-sign*cr)%24
            assert (rn+sign*sr)%24==seamray
            f0,e0 = poses_of_host(hp,0,s0,0,1,0,cs0,rm,rs)
            f1,e1 = poses_of_host(hp,2,s1,0,1,4,cs,rn,sign)
            ends = tuple(((0 if cop==0 else comp),arm(hp,v,side)[1],k,t)
                         for ep,comp in [(e0,1),(e1,2)] for cop,v,side,k,t in ep)
            end_ids = [(i,j) for i,j,_,_ in ends]
            if len(set(end_ids))<4:
                continue
            _,primary_right_tip = arm(hp,0,right_seam)
            _,companion_right_tip = arm(hp,0,s0 if crossed else right_seam)
            for right_short in ((1,0) if crossed else (-1,)):
                if right_short<0:
                    right = (0,primary_right_tip)
                    wg = (wedge(hp,primary_right_tip,0,1),
                          wedge(hp,companion_right_tip,rm,rs))
                    right_length = None
                    right_gap = gap(*wg)
                    if (1,companion_right_tip) in end_ids:
                        continue
                else:
                    right = ((0,primary_right_tip),(1,companion_right_tip))[right_short]
                    wg = (wedge(hp,right[1],0,1) if right_short==0
                          else wedge(hp,right[1],rm,rs))
                    native = (right_seam,s0)[right_short]
                    right_length = (native,4-native)
                    d,_ = arm(hp,0,right_seam)
                    right_gap = (gap(wg,(d,(d+12)%24))
                                 or gap(wg,((d+12)%24,d)))
                if right in end_ids or right_gap is None or not 4<=right_gap[1]<=11:
                    continue
                for short,short_wedge,seams in (
                    ((0,ptip),wedge(hp,ptip,0,1),(seam,companion_seam)),
                    ((2,ntip),wedge(hp,ntip,rn,sign),(companion_seam,seam))
                ):
                    if seams[0]==seams[1] or short in end_ids+[right]:
                        continue
                    if right_short<0 and short==(1,companion_right_tip):
                        continue
                    short_gap = (gap(short_wedge,(seamray,(seamray+12)%24))
                                 or gap(short_wedge,((seamray+12)%24,seamray)))
                    if short_gap is None or short_gap[1]<4:
                        continue
                    for hostside in (3,2,4,5):
                        yield (ap,hp,(s0,cs0,s1,cs),(rm,rs,rn,sign),(f0,f1),ends,
                               seams,right_length,right,right_gap,short,short_gap,hostside)


def cases(template):
    ap,hp,arms,rotations,forwards,ends,seams,right_length,right,right_gap,short,short_gap,hostside = template
    p_angles = [ap[j] for _,j,_,_ in ends]
    possibilities = [tuple(q for q in range(4,12) if 4<=24-p-q<=11)
                     for p in p_angles]
    for q0,q1,q3,q4 in product(*possibilities):
        site_angles = [24-p-q for p,q in zip(p_angles,(q0,q1,q3,q4))]
        missing = set(site_angles+[right_gap[1],short_gap[1]])-set(ap)
        rest = missing-{q0,q1,q3,q4}
        if len(rest)>3:
            continue
        for q2,q5 in product(range(4,12),repeat=2):
            q6 = 60-q0-q1-q2-q3-q4-q5
            if not 4<=q6<12 or not rest <= {q2,q5,q6}:
                continue
            aq = (q0,q1,q2,q3,q4,q5,q6)
            # A possible corner star containing each species angle is necessary.
            palette = set(ap+aq)
            sums = {0,12,24}
            for repeat in range(6):
                sums |= {a+b for a in palette for b in sums if a+b<=24}
            if any(24-a not in sums for a in palette):
                continue
            hq = headings(aq)
            qrots = (forwards[0],(forwards[1]-hq[hostside])%24)
            fans = [gap(wedge(hp,j,k,t),wedge(hq,v,qrots[i//2],1))
                    for i,((_,j,k,t),v) in enumerate(zip(ends,(0,1,hostside,hostside+1)))]
            if None in fans:
                continue
            presets = (right_gap,short_gap,*fans)
            yield aq,hq,qrots,presets

def make_geometry(template,case,exact=False):
    ap,hp,arms,rots,_,ends,seams,right_length,right,_,short,_,hostside = template
    aq,hq,qrots,_ = case
    u = np.array([list(v) for v in U],dtype=object if exact else float)
    identity = np.eye(12,dtype=int)
    prototypes = []
    equations = []
    for h,offset in [(hp,0),(hq,5)]:
        directed = np.stack([u[d][:,None]*identity[offset+i] for i,d in enumerate(h)])
        total = np.sum(directed,axis=0)
        equations.extend(total)
        prototypes.append(np.concatenate([np.zeros((1,2,12),dtype=u.dtype),
                                           np.cumsum(directed,axis=0)[:-1]]))
    s0,cs0,s1,cs = arms
    equations.extend((identity[5]-identity[s0]-identity[cs0],
                      identity[5+hostside]-identity[s1]-identity[cs]))
    strict = [identity[seams[1]]-identity[seams[0]]]
    if right_length:
        a,b = right_length
        strict.append(identity[b]-identity[a])
    def place(spec, at):
        kind,v,k,sign = spec
        poly = prototypes[kind]
        rotation = np.array([[u[k,0],-sign*u[k,1]],[u[k,1],sign*u[k,0]]])
        tile = rotation @ (poly-poly[v]) + at
        head = (hp,hq)[kind]
        return tile, tuple((k+sign*d)%24 for d in head),sign

    rm,rs,rn,sign = rots
    origin = np.zeros((2,12),dtype=u.dtype)
    p = place((0,0,0,1),origin)
    m = place((0,0,rm,rs),origin)
    n = place((0,4,rn,sign),p[0][2])
    seed = [p,m,n]
    for i, native in enumerate((0,hostside)):
        tile,at,_,_ = ends[2*i]
        seed.append(place((1,native,qrots[i],1),seed[tile][0][at]))
    sites = (seed[right[0]][0][right[1]],seed[short[0]][0][short[1]],
             *(seed[tile][0][v] for tile,v,_,_ in ends))
    return seed,sites,place,np.array(equations),strict,u

def separation(left,right,u):
    # For each possible supporting edge, use the opposite tile's support
    # vertex. Its identity depends only on direction, because lengths > 0.
    inequalities = []
    for (p,h,sign),(q,j,sgn) in ((left,right),(right,left)):
        for i,d in enumerate(h):
            a = (d+sign*6)%24
            slopes = [(b-a)%24 for b in j]
            support = next(k for k in range(len(j))
                           if (slopes[k-1]<=6 or slopes[k-1]>=18)
                           and 6<=slopes[k]<=18)
            inequalities.append(u[a] @ (p[i]-q[support]))
    return np.array(inequalities)

def search_geometry(geometry,chosen,exact=False):
    seed,sites,place,eqs,strict,u = geometry
    tiles = seed+[place(spec,sites[i]) for i,spec in chosen]
    pairs = list(combinations(range(len(tiles)),2))
    bounds = [separation(tiles[a],tiles[b],u) for a,b in pairs]
    return tiles,bounds

def solve(geometry,chosen,max_nodes):
    _,_,_,eqs,strict,u = geometry
    tiles,bounds = search_geometry(geometry,chosen)
    pair_count = len(bounds)
    eqs = np.concatenate((eqs,np.ones((1,12))))
    rhs = [0]*6+[1]
    eps = 5e-7
    stack = [()]
    nodes = 0
    bounds = [b for b in bounds]
    while stack and nodes<max_nodes:
        branch = stack.pop()
        positive = strict+[bounds[i][j] for i,j in branch]
        if os.environ.get("COMPULSORY_ANGULAR")=="1":
            conditioning = np.concatenate((np.eye(12),np.array(strict)))
            nb = len(conditioning)
            condition_rows = np.column_stack((-conditioning,np.ones(nb)))
            branch_rows = np.column_stack((-np.array(positive),np.zeros(len(positive))))
            result = linprog([0]*12+[-1],A_ub=np.vstack((condition_rows,branch_rows)),
                             b_ub=[0]*nb+[-eps]*len(strict)+[0]*len(branch),
                             A_eq=np.column_stack((eqs,np.zeros(len(rhs)))),
                             b_eq=rhs,bounds=(eps,None),method="highs")
        else:
            result = linprog(np.zeros(12),A_ub=-np.array(positive),
                             b_ub=[-eps]*len(strict)+[0]*len(branch),
                             A_eq=eqs,b_eq=rhs,bounds=(eps,None),method="highs")
        nodes += 1
        if not result.success:
            continue
        metric = result.x[:12]
        values = [rows @ metric for rows in bounds]
        bad = [(float(max(row)),i) for i,row in enumerate(values)
               if max(row)<-1e-8]
        if not bad:
            yield metric,branch,nodes
            return
        _,i = min(bad)
        if i in {k for k,j in branch}:
            continue
        ranked = np.argsort(values[i])
        stack.extend(branch+((i,int(j)),) for j in ranked
                     if np.max(np.abs(bounds[i][j]))>1e-11)
    yield None,(),nodes

def recover(template,case,chosen,metric,branch):
    geom = make_geometry(template,case,True)
    _,_,_,eqs,strict,_ = geom
    tiles,bounds = search_geometry(geom,chosen,True)
    # Reverse the rounded scout's active constraints, then solve over K.
    # Try generic normalization and exact active rows at two precisions.
    equations = list(eqs)+[np.ones(12,dtype=int)]
    rhs = [0]*6+[1]
    for i,j in branch:
        if abs(np.array(bounds[i][j],dtype=float) @ metric)<1e-9:
            equations.append(bounds[i][j])
            rhs.append(0)
    for tolerance in (1e-10,1e-8):
        rows = [list(row) for row in equations]
        values = list(rhs)
        for candidates in bounds:
            for row in candidates:
                if abs(np.array(row,dtype=float) @ metric)<tolerance:
                    rows.append(list(row))
                    values.append(0)
        mat = matrix(K,rows)
        free = sorted(set(range(12))-set(mat.pivots()))
        for i in free:
            rows.append([int(i==j) for j in range(12)])
            values.append(QQ(Fraction(float(metric[i])).limit_denominator(10^8)))
        try:
            lengths = matrix(K,rows).solve_right(vector(K,values))
        except ValueError:
            continue
        if min(lengths)<=0 or any(sum(a*b for a,b in zip(row,lengths))<=0 for row in strict):
            continue
        patch = tuple(tuple(V(list(tile[i] @ np.array(list(lengths),dtype=object)))
                            for i in range(len(tile))) for tile,_,_ in tiles)
        if all(clean(a,b) for a,b in combinations(patch,2)) and apart(patch[3],patch[4]):
            sites = tuple(V(list(site @ np.array(list(lengths),dtype=object))) for site in geom[1])
            closed = tuple(i for i,z in enumerate(sites) if not gaps(patch,z))
            if all(i in closed for i,_ in chosen):
                return lengths,patch,sites,closed
    return None

def angle_obstruction(patch, angles):
    sums = {0,12,24}
    for _ in range(6):
        sums |= {a+b for a in angles for b in sums if a+b<=24}
    for z in {tuple(p) for tile in patch for p in tile}:
        for start,width in gaps(patch,V(z)):
            if width not in sums:
                return True
    return False


def emit(template,case,chosen,record):
    lengths,patch,sites,closed = record
    ap,hp,*_ = template
    aq,hq,_,_ = case
    p,q = poly(hp,lengths[:5]),poly(hq,lengths[5:])
    model = [(p,ap,hp),(q,aq,hq)]
    print("EXACT",ap,aq,"lengths",list(lengths),"targets closed",closed,
          "pending",[(i,gaps(patch,z)) for i,z in enumerate(sites) if i not in closed],flush=True)
    describe("COMPULSORY PATCH",patch,model,(template,chosen))
    def coeff(x):
        return [str(v) for v in K(x).list()]
    def point(z):
        return list(map(coeff,z))
    payload = dict(angles=[list(map(int,ap)),list(map(int,aq))],
                   lengths=[coeff(l) for l in lengths],
                   patch=[[point(z) for z in tile] for tile in patch],
                   sites=list(map(point,sites)),closed=list(map(int,closed)))
    path = os.environ.get("COMPULSORY_CERTIFICATE")
    if path:
        with open(path,"w") as out:
            json.dump(payload,out,indent=2)
            out.write("\n")

def sweep():
    counts = Counter()
    best = 0
    chosen_budget = int(os.environ.get("COMPULSORY_POSES","8000"))
    lp_budget = int(os.environ.get("COMPULSORY_LP","12"))
    active = [(t,iter(cases(t))) for t in templates()
              if (os.environ.get("COMPULSORY_SHORT","both")=="both" or
                  t[10][0]==int(os.environ["COMPULSORY_SHORT"]))]
    if os.environ.get("COMPULSORY_HOST"):
        active = [(t,c) for t,c in active if t[-1]==int(os.environ["COMPULSORY_HOST"])]
    print("TEMPLATES",len(active),flush=True)
    for batch in range(1,100000):
        for template, domain in active[:]:
            case = next(domain,None)
            if case is None:
                active.remove((template,domain))
                continue
            counts["angle cases"] += 1
            geom = make_geometry(template,case)
            ap,hp,*_ = template
            aq,hq,_,fans = case
            corners = catalogue(ap,aq,hp,hq)
            # Sites 1 and 2 are the short asymmetric seam and Q0 endpoint.
            order = (1,2,0,3,4,5)
            def visit(chosen):
                nonlocal best
                if counts["pose systems"]>=chosen_budget:
                    return False
                counts["pose systems"] += 1
                trial,branch,nodes = next(solve(geom,chosen,lp_budget))
                counts["LP nodes"] += nodes
                if trial is None:
                    return False
                counts["scout feasible at "+str(len(chosen))] += 1
                if len(chosen)>best:
                    exact = recover(template,case,chosen,trial,branch)
                    if exact is not None and os.environ.get("COMPULSORY_ANGULAR")=="1":
                        if angle_obstruction(exact[1],set(ap+aq)):
                            counts["exact angular obstructions"] += 1
                            return False
                    if exact is not None:
                        best = len(chosen)
                        emit(template,case,chosen,exact)
                        if len(exact[-1])==6:
                            return True
                if len(chosen)==6:
                    return False
                site = order[len(chosen)]
                return any(visit(chosen+((site,spec),)) for spec in corners[fans[site]])
            for a,b in product(corners[fans[1]],corners[fans[2]]):
                if visit(((1,a),(2,b))):
                    print("SIX SITES",dict(counts),flush=True)
                    return
            if counts["pose systems"]>=chosen_budget:
                print("POSE CAP",dict(counts),flush=True)
                return
        if batch%10==0 or not active:
            print("FRONTIER",batch,len(active),dict(counts),flush=True)
        if not active:
            return

if os.environ.get("COMPULSORY_IMPORT")!="1":
    sweep()
