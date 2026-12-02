"""Inverse search for the P4 + Q(75,90) replacement bridge."""
import os
os.environ["COMPULSORY_IMPORT"]="1"
os.environ["COMPULSORY_ANGULAR"]="1"
source = open("research/searches/two-host-compulsory-sites.sage").read()
source = source.replace("rhs = [0]*6+[1]", "rhs = [0]*len(geometry[3])+[1]",1)
source = source.replace("rhs = [0]*6+[1]", "rhs = [0]*len(eqs)+[1]",1)
exec(preparse(source))

def with_bridge(template,case,chosen,direction,exact=False):
    geom = base_geometry(template,case,exact)
    seed,sites,place,eqs,strict,u = geom
    tiles = [place(spec,sites[i]) for i,spec in chosen]
    midpoints = []
    for (i,spec),tile,d in zip(chosen,tiles,(direction,(direction+12)%24)):
        kind,v,k,sign = spec
        polygon,head,_ = tile
        if head[v]==d:
            other = (v+1)%len(head)
        elif (head[v-1]+12)%24==d:
            other = (v-1)%len(head)
        else:
            return None
        if (template[0] if kind==0 else case[0])[other] != (7 if kind==0 else 5):
            return None
        midpoints.append(polygon[other])
    row = u[direction] @ (midpoints[0]-midpoints[1])
    return seed,sites,place,np.vstack((eqs,row)),strict,u

def positive_metric_obstruction(geometry):
    # Seek a nonzero nonnegative linear combination of the mandatory
    # positivity rows in the span of the mandatory equalities.
    _,_,_,eqs,strict,_ = geometry
    eq = matrix(K,eqs.tolist()).row_space().basis_matrix()
    positive = matrix(K,12,12,lambda i,j: int(i==j)).stack(matrix(K,strict))
    kernel = eq.right_kernel().basis_matrix()
    dual = kernel * positive.transpose()
    normalized = dual.stack(matrix(K,1,positive.nrows(),[1]*positive.nrows()))
    b = vector(K,[0]*kernel.nrows()+[1])
    scout = linprog(np.zeros(positive.nrows()),A_eq=np.array(normalized,dtype=float),
                    b_eq=np.array(b,dtype=float),bounds=(0,None),method="highs")
    if not scout.success:
        return None
    ids = [i for i,x in enumerate(scout.x) if x>1e-8]
    try:
        weights = normalized.matrix_from_columns(ids).solve_right(b)
    except ValueError:
        return None
    assert sum(weights)==1
    if min(weights)<0:
        return None
    row = weights * positive.matrix_from_rows(ids)
    assert row in eq.row_space()
    return tuple(zip(ids,map(str,weights)))

base_geometry = make_geometry
ceiling = int(os.environ.get("BRIDGE_ANGLE_CEILING","10"))
words = set()
rest_words = [w for w in product(range(5,ceiling+1),repeat=5)
              if sum(w)==49 and max(w)==ceiling]
for i in range(7):
    for k in ((i-1)%7,(i+1)%7):
        for rest in rest_words:
            entries = iter(rest)
            words.add(tuple(5 if j==i else 6 if j==k else next(entries)
                            for j in range(7)))

counts = Counter()
budget = int(os.environ.get("BRIDGE_POSES","300"))
nodes_budget = int(os.environ.get("BRIDGE_LP","12"))
os.environ["COMPULSORY_CERTIFICATE"]="research/certificates/two-host-two-edge-bridge.json"

def run():
    for template in templates():
        ap,hp,_,_,forwards,ends,_,_,_,right_fan,_,short_fan,hostside = template
        if ap!=(6,8,5,10,7) or short_fan[1]!=6:
            continue
        for aq in sorted(words):
            hq = headings(aq)
            qrots = (forwards[0],(forwards[1]-hq[hostside])%24)
            fans = [gap(wedge(hp,j,k,t),wedge(hq,v,qrots[i//2],1))
                    for i,((_,j,k,t),v) in enumerate(zip(ends,(0,1,hostside,hostside+1)))]
            if None in fans or fans[0][1]!=6 or any(not 5<=w<=ceiling for a,w in fans):
                continue
            all_fans = (right_fan,short_fan,*fans)
            case = aq,hq,qrots,all_fans
            geom = base_geometry(template,case,True)
            _,sites,_,eqs,_,u = geom
            direction_matrix = matrix(K,eqs.tolist())
            displacement = sites[2]-sites[1]
            for d in (short_fan[0],(short_fan[0]+6)%24):
                if (d+12)%24 not in (fans[0][0],(fans[0][0]+6)%24):
                    continue
                perp = vector(K,u[(d+6)%24] @ displacement)
                if perp not in direction_matrix.row_space():
                    continue
                corners = catalogue(ap,aq,hp,hq)
                for a,b in product(corners[short_fan],corners[fans[0]]):
                    if a[0]==b[0]:
                        continue
                    chosen = ((1,a),(2,b))
                    geometric = with_bridge(template,case,chosen,d)
                    if geometric is None:
                        continue
                    if counts["bridge systems"]>=budget:
                        return "pose cap"
                    counts["bridge systems"]+=1
                    exact_geom = with_bridge(template,case,chosen,d,True)
                    witness = positive_metric_obstruction(exact_geom)
                    if witness is not None:
                        counts["exact positive-metric exclusions"]+=1
                        if counts["exact positive-metric exclusions"]==1:
                            print("FIRST DUAL CERTIFICATE",witness,flush=True)
                        continue
                    metric,branch,nodes = next(solve(geometric,chosen,nodes_budget))
                    counts["LP nodes"]+=nodes
                    if metric is None:
                        continue
                    counts["scout feasible"]+=1
                    globals()["make_geometry"] = lambda t,c,exact=False: with_bridge(t,c,chosen,d,exact)
                    record = recover(template,case,chosen,metric,branch)
                    globals()["make_geometry"] = base_geometry
                    if record is None:
                        continue
                    counts["exact bridges"]+=1
                    if angle_obstruction(record[1],set(ap+aq)):
                        counts["angular obstructions"]+=1
                        continue
                    print("BRIDGE POSE",template,case,chosen,"ray",d,flush=True)
                    emit(template,case,chosen,record)
                    return "exact angular survivor"
    return "enumeration complete"

print("BRIDGE RESULT",run(),dict(counts),flush=True)
