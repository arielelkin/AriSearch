"""Exhaust the saturated whole-edge collars of the direct row-10 pentagon."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"] = "1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

directory = Path("research/certificates")
dest = directory / "changed-angle-q6-row10-collar.json"
row = json.loads((directory / "changed-angle-q6-double-charge.json").read_text())["packings"][10]
L = tuple(tuple(K(list(map(QQ, c))) for c in seq) for seq in row["lengths"])
T = tuple(poly(h, l) for h, l in zip(H, L))
classes = tuple(tuple((k, j) for k, ls in enumerate(L) for j, b in enumerate(ls) if b == a)
                for a in dict.fromkeys(sum(L, ())))
assert classes == (((0,0),(1,0)), ((0,1),(1,5)), ((0,2),(1,3)), ((0,3),),
                   ((0,4),(1,2),(1,4),(1,6)), ((1,1),))
out = dict(row=10, classes=classes)

corners = tuple((k,j,s) for k,w in enumerate(W) for j in range(len(w)) for s in (1,-1))
def far(c, d):
    k,j,s = c
    return k,(j+d*s)%len(W[k]),s

def size(c):
    k,j,s = c
    return W[k][j]

def flank(c, d):
    k,j,s = c
    return L[k][j if d*s==1 else (j-1)%len(W[k])]

def sat(word):
    return sum(map(charge, word)) == 0 and word.count(6) == word.count(7)

def words(seq, left):
    if left == 0:
        if flank(seq[-1], -1) == flank(seq[0], 1) and sat(tuple(map(size,seq))):
            yield seq
        return
    for c in corners:
        if size(c)<=left and flank(seq[-1],-1)==flank(c,1):
            yield from words(seq+(c,),left-size(c))

def bonds(seq):
    return tuple(zip(seq,seq[1:]+seq[:1]))

stars = tuple(s for c in corners for s in words((c,),24-size(c)))
live = stars
rounds = [len(live)]
while True:
    adjacent = {b for seq in live for b in bonds(seq)}
    good = tuple(s for s in live if all((far(d,1),far(c,-1)) in adjacent for c,d in bonds(s)))
    if good == live:
        break
    live = good
    rounds.append(len(live))

def at_corner(seq):
    _,j,_ = seq[0]
    a = H[0][j]
    result = []
    for k,i,s in seq:
        spec = spec_at(k,i,s,a)
        result.append(place(T,spec,T[0][j]))
        a += W[k][i]
    assert result[0][1] == T[0]
    return tuple(result)

def face(t):
    return dict(spec=t[0],vertices=list(map(point,t[1])))

def ident(t):
    return t[0][0],tuple(map(tuple,t[1]))

def merge(*groups):
    return tuple({ident(t):t for group in groups for t in group}.values())

def clashes(R):
    return [(i,j) for i,j in combinations(range(len(R)),2) if not clean(R[i][1],R[j][1])]

def side_hits(R):
    hits = []
    for a,b in edges(T[0]):
        hits.append([(i,j) for i,(_,p) in enumerate(R) if p!=T[0] for j,(c,d) in enumerate(edges(p))
                     if (a,b) in ((c,d),(d,c))])
    return hits

def invalid(R):
    reason=[]
    for z,w,gaps in forms(T,R):
        if 12 in w or not any(all(12 not in word for word in opts) for opts in double_options(w,gaps)):
            reason.append([point(z),w,gaps])
    return reason

domains = [[s for s in stars if s[0]==(0,j,1)] for j in range(5)]
pruned = [{s for s in live if s[0]==(0,j,1)} for j in range(5)]
out.update(endpoint_rounds=rounds, stars=domains, endpoint_domains=[len(x) for x in pruned])
print("stars",list(map(len,domains)),"endpruned",list(map(len,pruned)),"rounds",rounds,flush=True)
choices = [list(map(at_corner,domain)) for domain in domains]
out["star_packings"] = [[not clashes(r) for r in ps] for ps in choices]
assert all(all(x) for x in out["star_packings"])

def same_next(left,right):
    return ident(left[-1])==ident(right[1])

# A complete star on either end of P3 fixes its P3 mate and one Q3 cap.
# Their cyclic compatibility is the forced two-cap core.
cores=[]
for i,left in enumerate(choices[3]):
    for j,right in enumerate(choices[4]):
        if not same_next(left,right):
            continue
        R=merge(left,right)
        assert len(R)==4 and all(sum(s[0]==k for s,p in R)==2 for k in (0,1))
        cores.append((i,j))
        print("CORE",i,j,[s for s,p in R],clashes(R),flush=True)
out["cores"]=[dict(stars=c,faces=list(map(face,merge(choices[3][c[0]], choices[4][c[1]]))),
                   overlaps=clashes(merge(choices[3][c[0]], choices[4][c[1]]))) for c in cores]
out["products"]=dict(total=prod(map(len,domains)), adjacent=0, packing=0, eligible=0)
out["collars"]=[]
packings=[]
for a,b,c in product(*(range(len(d)) for d in domains[:3])):
    for d,e in cores:
        ids=(a,b,c,d,e)
        patches=tuple(dom[i] for i,dom in zip(ids,choices))
        if not all(same_next(l,r) for l,r in zip(patches,patches[1:]+patches[:1])):
            continue
        out["products"]["adjacent"]+=1
        R=merge(*patches)
        overlaps=clashes(R)
        rec=dict(stars=ids,faces=list(map(face,R)),overlaps=overlaps)
        out["collars"].append(rec)
        if overlaps:
            continue
        out["products"]["packing"]+=1
        hits=side_hits(R)
        assert all(len(h)==1 for h in hits)
        f={tuple(z):g for z,_,g in forms(T,R)}
        for z in T[0]:
            assert not f[tuple(z)]
            disk_ok(z,R)
        rec.update(support=hits, failures=invalid(R))
        if not rec["failures"]:
            out["products"]["eligible"]+=1
        packings.append((R,rec))
print("COLLARS",out["products"],flush=True)

def save():
    dest.write_text(json.dumps(out,indent=2,default=int)+"\n")
save()

# Fold each sibling by any two distinct repeated native motions.
areas=tuple(map(area,T))
def attack(R):
    native=tuple(p for _,p in R)
    tiles=tuple(map(ccw,native))
    shifts=translations(native)
    counts=tuple(sum(s[0]==k for s,_ in R) for k in (0,1))
    inventory={a*areas[0]+b*areas[1] for a,b in product(*(range(n+1) for n in counts)) if a+b}
    stats=Counter(shifts=len(shifts))
    periods=[]
    for u,v in combinations(shifts,2):
        stats["bases"]+=1
        det=cross(u,v)
        if abs(det) not in inventory:
            continue
        stats["inventory_area"]+=1
        folded={}
        for p in tiles:
            d=floor(cross(p[0],v)/det)*u+floor(cross(u,p[0])/det)*v
            tile=tuple(x-d for x in p)
            folded.setdefault(key(tile),tile)
        cell=tuple(folded.values())
        if verify_cell(cell,u,v):
            periods.append(dict(tiles=[list(map(point,t)) for t in cell],basis=[point(u),point(v)]))
    for u in shifts:
        stats["bands"]+=1
        hit=strip(tiles,u,stats)
        if hit:
            cell,(u,v)=hit
            assert verify_cell(cell,u,v)
            periods.append(dict(tiles=[list(map(point,t)) for t in cell],basis=[point(u),point(v)]))
    return dict(stats=dict(stats),periods=periods)

for R,rec in packings:
    rec["attack"]=attack(R)
    print("PERIOD",rec["stars"],rec["attack"]["stats"],len(rec["attack"]["periods"]),flush=True)
    save()

# Endpoint pruning can force every corner, including those away from P.
# Develop one face per reachable orientation and record return translations.
by_corner={c:tuple(s for s in live if s[0]==c) for c in corners}
out["fixed_point_domains"]=[[c,len(d)] for c,d in by_corner.items()]
print("ALL CORNER DOMAINS",out["fixed_point_domains"],flush=True)
save()

def by_orientation(t):
    k,_,h,s=t[0]
    return k,h,s

def neighbors(t):
    (k,_,h,s),p=t
    for j in range(len(p)):
        seq, = by_corner[k,j,s]
        a=start((k,j,h,s))
        fan=[]
        for m,i,r in seq:
            fan.append(place(T,spec_at(m,i,r,a),p[j]))
            a += W[m][i]
        assert fan[0][1]==p
        # The first ray points along native side j for a direct face.
        q=fan[-1] if s==1 else fan[1]
        a,b=p[j],p[(j+1)%len(p)]
        hits=[i for i,(c,d) in enumerate(edges(q[1])) if (a,b) in ((c,d),(d,c))]
        i,=hits
        yield j,i,q

if all(len(d)==1 for d in by_corner.values()):
    states=[(0,0,1)]
    reps={(0,0,1):place(T,(0,0,0,1),T[0][0])}
    shifts=[]
    gluing=[]
    for state in states:
        for j,i,q in neighbors(reps[state]):
            other=by_orientation(q)
            if other not in reps:
                reps[other]=q
                states.append(other)
            shift=q[1][0]-reps[other][1][0]
            assert q[1]==tuple(x+shift for x in reps[other][1])
            shifts.append(shift)
            gluing.append((state,j,other,i))
    assert all((u,i,t,j) in gluing for t,j,u,i in gluing)
    cell=tuple(ccw(reps[s][1]) for s in states)
    cell_area=sum(map(area, cell))
    options=[(u,v) for u,v in combinations(shifts,2) if abs(cross(u,v))==cell_area]
    for u,v in options:
        d=cross(u,v)
        if not all(cross(w,v)/d in ZZ and cross(u,w)/d in ZZ for w in shifts):
            continue
        if verify_cell(cell,u,v):
            out["orientation_cell"]=dict(states=states, faces=list(map(face,reps.values())),
                                         basis=[point(u),point(v)],gluing=gluing)
            break
    out["orientation_development"]=dict(states=states,gluing=gluing,
                                       face_origins=[point(reps[s][1][0]) for s in states],
                                       return_shifts=list(map(point,shifts)),area_candidates=len(options))
    print("DEVELOPED",len(states),"faces",len(options),"area candidates",
          "period", "orientation_cell" in out,flush=True)
    save()
