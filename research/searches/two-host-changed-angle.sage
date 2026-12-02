"""Changed heptagon angles in the seven-tile two-host incidence."""
from pathlib import Path
import os
os.environ["COMPULSORY_IMPORT"] = "1"
source = Path("research/searches/two-host-compulsory-sites.sage")
exec(preparse(source.read_text()))

old = json.loads(Path("research/certificates/two-host-angulargate-sites.json").read_text())
def decode(coeffs):
    return K([QQ(c) for c in coeffs])

def from_point(coordinates):
    return V(list(map(decode,coordinates)))

old_patch = tuple(tuple(map(from_point,tile)) for tile in old["patch"])
old_sites = tuple(map(from_point,old["sites"]))
old_lengths = np.array(list(map(decode,old["lengths"])),dtype=object)
ap,old_q = map(tuple,old["angles"])
aq = (6,7,11,5,11,11,9)

def polygon(coeffs,metric):
    return tuple(V(list(row @ metric)) for row in coeffs)

def incidence():
    matches = []
    for template in templates():
        if (template[0]!=ap or template[-1]!=3 or template[2]!=(4,0,1,3)
                or template[3]!=(18,1,7,-1) or template[7]!=(4,0) or template[10]!=(2,0)):
            continue
        for case in cases(template):
            if case[0]!=old_q:
                continue
            geom = make_geometry(template,case,True)
            seed,sites,place,eqs,strict,_ = geom
            if any(eqs @ old_lengths) or any(row @ old_lengths<=0 for row in strict):
                continue
            if tuple(polygon(p,old_lengths) for p,_,_ in seed)!=old_patch[:5]:
                continue
            if polygon(sites,old_lengths)!=old_sites:
                continue
            poses = catalogue(ap,old_q,template[1],case[1])
            chosen = tuple((i,spec) for i in (1,2) for spec in poses[case[-1][i]]
                           if polygon(place(spec,sites[i])[0],old_lengths)==old_patch[4+i])
            if tuple(i for i,_ in chosen)==(1,2):
                matches.append((template,case,chosen))
            break
    assert len(matches)==1, len(matches)
    return matches[0]

template,old_case,old_chosen = incidence()
print("INCIDENCE",template,old_case,old_chosen,flush=True)
case = next(c for c in cases(template) if c[0]==aq)
corners = catalogue(ap,aq,template[1],case[1])
chosen = tuple((i,spec) for i,old_spec in old_chosen for spec in corners[case[-1][i]]
               if (spec[:2],spec[3])==(old_spec[:2],old_spec[3]))
assert tuple(i for i,_ in chosen)==(1,2)
print("CHANGED",case,chosen,"FAR",corners[case[-1][5]],"SITE3",corners[case[-1][3]],flush=True)

def examine(patch,sites):
    reachable = {0}
    for _ in range(6):
        reachable |= {n+a for n in reachable for a in set(ap+aq+(12,)) if n+a<=24}
    fans = {tuple(z):gaps(patch,z) for tile in patch for z in tile}
    dead = [(tuple((i,t.index(V(z))) for i,t in enumerate(patch) if V(z) in t),a,w)
            for z,fan in fans.items() for a,w in fan if w not in reachable]
    return [fans[tuple(z)] for z in sites],dead

def dump(placements, lengths, patch, sites):
    def coeff(x):
        return [str(c) for c in K(x).list()]
    def point(z):
        return list(map(coeff,z))
    fans,dead = examine(patch,sites)
    return dict(angles=[list(map(int,ap)),list(map(int,aq))],
                placements=[(int(i),list(map(int,s))) for i,s in placements],
                lengths=list(map(coeff,lengths)),patch=[[point(z) for z in t] for t in patch],
                sites=list(map(point,sites)),closed=[i for i,f in enumerate(fans) if not f],
                fans=[[(int(a),int(w)) for a,w in f] for f in fans],
                dead=[([(int(i),int(j)) for i,j in ids],int(a),int(w)) for ids,a,w in dead])

def scout():
    geom = make_geometry(template,case)
    os.environ["COMPULSORY_ANGULAR"] = "1"
    output = Path("research/certificates/two-host-changed-angle.json")
    records = []
    for far in corners[case[-1][5]]:
        eight = chosen+((5,far),)
        for placements in (eight,*(eight+((3,s),) for s in corners[case[-1][3]])):
            metric,branch,nodes = next(solve(geom,placements,160))
            if metric is None:
                print("SCOUT NO SAMPLE",placements,nodes,flush=True)
                continue
            record = recover(template,case,placements,metric,branch)
            if record is None:
                print("SCOUT RECOVERY FAILED",placements,nodes,branch,flush=True)
                continue
            lengths,patch,sites,_ = record
            found = dump(placements,lengths,patch,sites)
            records.append(found)
            output.write_text(json.dumps(records,indent=2)+"\n")
            print("PACKING",placements,nodes,found["fans"],found["dead"],flush=True)

if os.environ.get("CHANGED_SCOUT")=="1":
    scout()

def directed_conditions(ge, placements):
    tiles,_ = search_geometry(ge,placements)
    eqs = matrix(K,ge[3].tolist())
    projections = eqs.right_kernel().basis_matrix().transpose()
    rays = {}
    eye = np.eye(12,dtype=int)
    for i,(p,h,sign) in enumerate(tiles):
        angles = ap if len(p)==5 else aq
        off = 0 if len(p)==5 else 5
        for j,d in enumerate(h):
            nxt = (j+1)%len(p)
            a = tuple(x for row in p[j] for x in vector(K,row)*projections)
            b = tuple(x for row in p[nxt] for x in vector(K,row)*projections)
            rays.setdefault((a,d),[]).append((i,j,sign,eye[off+j],angles[nxt]))
            rays.setdefault((b,(d+12)%24),[]).append((i,nxt,-sign,eye[off+j],angles[j]))
    weak = []
    strict = []
    blocked = []
    allowed = {0,4,5,6,7,8,9,10,11,12}
    for sides in rays.values():
        for (i,j,sign,l,a),(k,m,other,r,b) in combinations(sides,2):
            label = (i,j,k,m)
            if sign==other:
                blocked.append((label,"same side"))
                continue
            if 24-a-b not in allowed and 24-a-b<12:
                if 12-a in (1,2,3) and 12-b in (1,2,3):
                    blocked.append((label,("both overhang orders and equality",a,b)))
                    continue
                rows = strict
            else:
                rows = weak
            if 12-a in (1,2,3):
                rows.append(l-r)
            if 12-b in (1,2,3):
                rows.append(r-l)
    return weak,strict,blocked

def adjusted_solve(ge, placements, limit):
    _,bounds = search_geometry(ge,placements)
    weak,strict,blocked = directed_conditions(ge,placements)
    if blocked:
        return None,(),0,blocked
    strict = list(ge[4])+strict
    equalities = list(ge[3])+[np.ones(12)]
    eqs = np.column_stack((np.array(equalities,dtype=float),np.zeros(len(equalities))))
    rhs = [0]*len(ge[3])+[1]
    margins = np.array(list(np.eye(12))+strict,dtype=float)
    a0 = np.column_stack((-margins,np.ones(len(margins))))
    all_bounds = [np.array(rows,dtype=float) for rows in bounds]
    stack = [()]
    nodes = 0
    while stack and nodes<limit:
        branch = stack.pop()
        rows = list(weak)+[all_bounds[i][j] for i,j in branch]
        a1 = np.column_stack((-np.array(rows,dtype=float),np.zeros(len(rows)))) if rows else np.zeros((0,13))
        a = np.vstack((a0,a1))
        result = linprog([0]*12+[-1],A_ub=a,b_ub=np.zeros(len(a)),
                         A_eq=eqs,b_eq=rhs,bounds=(None,None),method="highs")
        nodes+=1
        if not result.success or result.x[-1]<1e-8:
            continue
        metric = result.x[:12]
        values = [rows @ metric for rows in all_bounds]
        failures = [(float(max(row)),i) for i,row in enumerate(values) if max(row)<-1e-9]
        if not failures:
            return metric,branch,nodes,[]
        _,i = min(failures)
        if i not in {k for k,j in branch}:
            stack.extend(branch+((i,int(j)),) for j in np.argsort(values[i]))
    return None,(),nodes,[("unexplored LP nodes",len(stack))]

def directed_scout():
    ge = make_geometry(template,case,True)
    output = Path("research/certificates/two-host-changed-angle.json")
    records = json.loads(output.read_text()) if output.exists() and os.environ.get("CHANGED_SCOUT")=="1" else []
    for far in corners[case[-1][5]]:
        eight = chosen+((5,far),)
        for placements in (eight,*(eight+((3,s),) for s in corners[case[-1][3]])):
            metric,branch,nodes,blocked = adjusted_solve(ge,placements,160)
            print("DIRECTED",placements,nodes,blocked,flush=True)
            if metric is None:
                continue
            record = recover(template,case,placements,metric,branch)
            if record is None:
                print("DIRECTED RECOVERY FAILED",flush=True)
                continue
            lengths,patch,sites,_ = record
            found = dump(placements,lengths,patch,sites)
            records.append(found)
            output.write_text(json.dumps(records,indent=2)+"\n")
            print("DIRECTED PACKING",found["fans"],found["dead"],flush=True)

if os.environ.get("CHANGED_DIRECTED")=="1":
    directed_scout()
