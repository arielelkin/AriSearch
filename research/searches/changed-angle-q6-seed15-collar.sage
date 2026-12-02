"""Exact seed-15 tied-endpoint collar at the saved metric."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"] = "1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

directory = Path("research/certificates")
saved = json.loads((directory / "changed-angle-q6-double-charge-growth.json").read_text())[15]["children"][0]["patch"]
L = tuple(tuple(K(list(map(QQ, c))) for c in seq) for seq in saved["lengths"])
T = tuple(poly(h,l) for h,l in zip(H,L))
parent = tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in saved["tiles"])
dest = directory / "changed-angle-q6-seed15-collar.json"

def face(t):
    return dict(spec=t[0], vertices=list(map(point,t[1])))

def roster(R,z):
    return [(i,p.index(z) if z in p else ["edge",j])
            for i,(_,p) in enumerate(R) for j,(a,b) in enumerate(edges(p))
            if z==a or (cross(b-a,z-a)==0 and (z-a)*(b-z)>0)]

def fan(R,z,w,g):
    words = tuple(product(*(compositions(n) for a,n in g)))
    return dict(point=point(z), roster=roster(R,z), widths=sorted(w), gaps=g,
                ordinary=words, charged=double_options(w,g))

def obstructions(R):
    return [fan(R,z,w,g) for z,w,g in forms(T,R)
            if any(not compositions(n) for a,n in g)]

def overlaps(R,add):
    S = R+add
    return [(i,j) for i,j in combinations(range(len(S)),2)
            if j>=len(R) and not clean(S[i][1],S[j][1])]

def fan_at(R,z):
    return next(fan(R,x,w,g) for x,w,g in forms(T,R) if x==z)

def options(T,z,f):
    choices = []
    for word_tuple in f["ordinary"]:
        if any(12 in w for w in word_tuple):
            yield word_tuple, None
            continue
        pools = [tuple(candidate_specs(w,a)) for (a,n),w in zip(f["gaps"],word_tuple)]
        for groups in product(*pools):
            yield word_tuple,tuple(place(T,s,z) for s in sum(groups,()))

p,q = L
z = parent[0][1][4]
assert z == parent[3][1][6] and p[2]==q[3] and p[1]==q[5]
assert clean_add((),parent) and not obstructions(parent)
joint = fan_at(parent,z)
assert joint["widths"]==[9,11] and joint["gaps"]==((1,4),)
out = dict(seed=15,child=0,joint=joint,trials=[],survivors=[])
def save():
    dest.write_text(json.dumps(out,indent=2,default=int)+"\n")

survivors = []
for _,add in options(T,z,joint):
    A, = add
    S = parent+add
    conflicts = overlaps(parent,add)
    data = dict(inserted=face(A),overlaps=conflicts)
    out["trials"].append(data)
    if conflicts:
        continue
    direct = A[0][3]==1
    if direct:
        endpoints=(A[1][3],A[1][1])
        assert endpoints==(parent[0][1][3],parent[0][1][5]) or endpoints==(parent[0][1][3],parent[3][1][5])
    else:
        tips=(A[1][3],parent[3][1][5])
        assert tips[0]-z==p[2]*U[5] and tips[1]-z==q[5]*U[5]
        endpoints=(min(tips,key=lambda x:(x-z)*(x-z)),)
    data["endpoints"] = [fan_at(S,x) for x in endpoints]
    data["ordinary_failures"] = obstructions(S)
    print("HAND",A[0],"endpoints",[(f["roster"],f["widths"],f["gaps"],f["ordinary"],f["charged"]) for f in data["endpoints"]],
          "ordinary failures",[(f["roster"],f["gaps"]) for f in data["ordinary_failures"]],flush=True)

    # Recompute the second endpoint after each first fill. This includes
    # tiles that affect both endpoints, even through a side interior.
    states=[(S,())]
    for x in endpoints:
        remaining=[]
        data.setdefault("choices",[]).append([])
        for R,history in states:
            f=fan_at(R,x)
            for word,B in options(T,x,f):
                record=dict(prior=history,fan=f,word=word,charged=word in f["charged"])
                data["choices"][-1].append(record)
                if B is None:
                    record["unresolved_slide"]=True
                    continue
                specs=tuple(s for s,_ in B)
                record["specs"]=specs
                record["overlaps"]=overlaps(R,B)
                if record["overlaps"]:
                    continue
                C=R+B
                record["ordinary_failures"]=obstructions(C)
                if record["ordinary_failures"]:
                    continue
                remaining.append((C,history+(specs,)))
        states=remaining
    for R,history in states:
        survivors.append(R)
        out["survivors"].append(dict(tiles=list(map(face,R)),history=history))
    save()
    print("JOINT choices",list(map(len,data.get("choices",[]))),"survivors",len(states),flush=True)

# Opposing edge coverage at every subdivision point of each target side.
src = Path("research/searches/changed-angle-q6-adjacent-interiors.sage").read_text()
exec(preparse(src[src.index("def contacts("):src.index("def site_label(")]))

def cover(R,i):
    F = {tuple(z):g for z,_,g in forms(T,R)}
    cloud = {tuple(z):z for _,polygon in R for z in polygon}
    result = []
    for j,(a,b) in enumerate(edges(R[i][1])):
        v = b-a
        sites = sorted(((z-a)*v/(v*v),z) for z in cloud.values()
                       if cross(v,z-a)==0 and (z-a)*(b-z)>=0)
        cuts=contacts(R,i,j)
        intervals=[]
        for (lo,x),(hi,y) in zip(sites,sites[1:]):
            against=[(k,l) for l0,l1,k,l in cuts if l0<=lo<hi<=l1]
            assert len(against)<=1
            if against:
                k,l=against[0]
                c,d=edges(R[k][1])[l]
                assert ((d-c)*v)*R[k][0][3]*R[i][0][3]<0
            intervals.append(dict(end=[encode(lo),encode(hi)],opposing=against,
                                  starts=roster(R,x),ends=roster(R,y),
                                  full=[not F[tuple(x)],not F[tuple(y)]]))
        result.append(intervals)
    return result

def complete(sides):
    return all(I["opposing"] and all(I["full"]) for row in sides for I in row)

out["interior_test"] = []
for k,R in enumerate(survivors):
    result = []
    for i in [7,0,3]+[j for j in range(len(R)) if j not in (7,0,3)]:
        c=cover(R,i)
        result.append(dict(tile=i,complete=complete(c),sides=c))
        print("SUPPORT",k,i,"interior",complete(c),"exposed",
              [(j,I["starts"],I["ends"],I["full"]) for j,row in enumerate(c)
               for I in row if not I["opposing"]],flush=True)
    out["interior_test"].append(result)
save()

def aligned_seed4(R):
    return [(i,j) for i,(s,p) in enumerate(R) if s[0]==0
            for j,(t,q) in enumerate(R) if t[0]==1
            if p[0]==q[5] and s[3]!=t[3] and (s[2]+18*s[3]-t[2]-14*t[3])%24==0]

out["parent_seed4_aligned_contacts"] = [aligned_seed4(R) for R in [parent]+survivors]
assert not aligned_seed4(parent)
save()

# Directed ordinary search at subdivision endpoints of an exposed target
# interval. Slide alternatives are retained as open branches.
def targets(R,i):
    F = {tuple(z): (z,w,g) for z,w,g in forms(T,R)}
    for j,(a,b) in enumerate(edges(R[i][1])):
        v = b-a
        sites = sorted(((z-a)*v/(v*v),z) for z,w,g in F.values()
                       if cross(v,z-a)==0 and (z-a)*(b-z)>=0)
        cuts=contacts(R,i,j)
        for (lo,x),(hi,y) in zip(sites,sites[1:]):
            if not any(l0<=lo<hi<=l1 for l0,l1,k,l in cuts):
                yield j,x
                yield j,y

def frontage(R,i):
    return sum(len(row)-sum(bool(I["opposing"]) for I in row) for row in cover(R,i))

budget = 160
grown = []
def search_collar(R,i,depth,trace):
    global budget
    if complete(cover(R,i)):
        trace["interior"]=i
        trace["seed4_aligned_contacts"]=aligned_seed4(R)
        trace["tiles"]=list(map(face,R))
        grown.append(R)
        return not trace["seed4_aligned_contacts"]
    candidates=[]
    for j,z in targets(R,i):
        f=fan_at(R,z)
        if f["gaps"] and not any(z==p for p,_,_ in candidates):
            candidates.append((z,f,tuple(options(T,z,f))))
    if not candidates or depth==0 or budget==0:
        trace["unresolved"] = [f for z,f,_ in candidates]
        return False
    # Prefer the fewest ordinary anchored placements, with slide-only
    # endpoints last. All words at the selected point are still recorded.
    z,f,states=min(candidates,key=lambda r: (all(a is None for _,a in r[2]),len(r[2])))
    trace["site"]=f
    trace["trials"]=[]
    for word,add in states:
        rec=dict(word=word,charged=word in f["charged"])
        trace["trials"].append(rec)
        if add is None:
            rec["unresolved_slide"]=True
            continue
        if not budget:
            rec["unresolved_budget"]=True
            rec["tiles"]=list(map(face,add))
            return False
        budget-=1
        rec["tiles"]=list(map(face,add))
        rec["overlaps"]=overlaps(R,add)
        if rec["overlaps"]:
            continue
        S=R+add
        rec["ordinary_failures"]=obstructions(S)
        if rec["ordinary_failures"]:
            continue
        rec["charge_failures"]=flagged(forms(T,S))
        rec["search"]={}
        if search_collar(S,i,depth-1,rec["search"]):
            return True
    return False

out["collar_search"]=[]
for k,R in enumerate(survivors):
    if aligned_seed4(R):
        out["collar_search"].append(dict(parent=k,seed4_aligned_contacts=aligned_seed4(R)))
        continue
    for i in (7,0,3):
        trace=dict(parent=k,target=i)
        out["collar_search"].append(trace)
        passed=search_collar(R,i,4,trace)
        print("COLLAR",k,i,passed,"budget remaining",budget,
              "first fan",[(trace["site"][a]) for a in ("roster","gaps","ordinary")] if "site" in trace else None,flush=True)
        if passed:
            trace["coverage"]=cover(grown[-1],i)
            for z,w,g in forms(T,grown[-1]):
                if not g:
                    disk_ok(z,grown[-1])
        save()
        if passed or budget==0:
            break
    if passed or budget==0:
        break

areas=tuple(map(area,T))
def attack(R):
    native=tuple(p for _,p in R)
    tiles=tuple(map(ccw,native))
    shifts=translations(native)
    counts=tuple(sum(s[0]==k for s,_ in R) for k in (0,1))
    inventory={a*areas[0]+b*areas[1] for a,b in product(*(range(n+1) for n in counts)) if a+b}
    stats=Counter(shifts=len(shifts))
    for u,v in combinations(shifts,2):
        stats["bases"]+=1
        det=cross(u,v)
        if abs(det) not in inventory:
            continue
        stats["area_compatible_bases"]+=1
        folded={}
        for p in tiles:
            d=floor(cross(p[0],v)/det)*u+floor(cross(u,p[0])/det)*v
            tile=tuple(x-d for x in p)
            folded.setdefault(key(tile),tile)
        cell=tuple(folded.values())
        if verify_cell(cell,u,v):
            return stats,(cell,(u,v))
    for u in shifts:
        stats["bands"]+=1
        hit=strip(tiles,u,stats)
        if hit:
            return stats,hit
    return stats,None

out["period_attack"]=[]
for k,R in enumerate(survivors+grown):
    stats,hit=attack(R)
    trial=dict(patch=k,faces=len(R),stats=dict(stats))
    if hit:
        tiles,(u,v)=hit
        assert verify_cell(tiles,u,v)
        trial["period"]=dict(tiles=[list(map(point,t)) for t in tiles],basis=[point(u),point(v)])
    out["period_attack"].append(trial)
    save()
    print("PERIOD",trial,flush=True)
