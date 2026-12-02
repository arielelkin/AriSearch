"""Independent row-10 verification by AA endpoint incidence and clipping."""
from pathlib import Path
src=Path("research/reviews/changed-angle-q6-transverse-tips-check.sage").read_text()
src=src.split("cert=load(")[0].replace(
    "load(\"adjacent-interiors\")[\"patch\"]", "load(\"double-charge\")[\"packings\"][10]")
exec(preparse(src))
from collections import defaultdict, Counter

cert=load("row10-collar")
lengths=tuple(tuple(map(decode, ls)) for ls in saved["lengths"])
assert all(lengths[k][j]==lengths[m][i]
           for group in cert["classes"] for k,j in group for m,i in group)
assert len({lengths[group[0][0]][group[0][1]] for group in cert["classes"]})==6
assert {(k,j) for group in cert["classes"] for k,j in group}=={
    (k,j) for k,t in enumerate(T) for j in range(len(t))}
assert all(lengths[0][i]!=lengths[0][j] for i,j in [(1,3),(1,4),(2,4),(1,2)])
assert {tuple(sorted(w)) for w in words(24) if 12 in w and good(w)}=={
    (12,12),(4,8,12),(4,4,4,12)}
assert all(4 in w for w in words(24) if 9 in w and good(w))
assert {w for w in words(5)}=={(5,)}
assert all(len({tuple(w[(j+s*i)%len(w)] for i in range(len(w)))
                for j in range(len(w)) for s in (-1,1)})==2*len(w) for w in W)

def oriented(t,i):
    a,b=t[(i+1)%len(t)],t[i-1]
    return (a,b) if turn(t)==1 else (b,a)

def identity(t):
    return frozenset(map(tuple,t))

def wedge_label(spec):
    return spec[0],spec[1],spec[3]

# Generate by ordered width compositions, then use equality of the
# actual endpoint vectors on each separating ray.
domains={}
for k,t in enumerate(T):
    for j in range(len(t)):
        for hand in (1,-1):
            z=t[j]
            first=pose((k,j,0,hand),z)
            leading,trailing=oriented(first,j)
            angle=ray(trailing-z)
            domains[k,j,hand]={}
            for w in words(24-W[k][j]):
                if 12 in w or not good((W[k][j],)+w):
                    continue
                for specs,patch in cases(z,w,angle).items():
                    ends=[(leading,trailing)]+[oriented(p,s[1]) for p,s in zip(patch,specs)]
                    if not all(b==c for (a,b),(c,d1) in zip(ends,ends[1:]+ends[:1])):
                        continue
                    F=(first,)+patch
                    assert len({identity(p) for p in F})==len(F)
                    assert not any(hit(p,q) for p,q in combinations(F,2))
                    assert not star(F,z)[0]
                    labels=((k,j,hand),)+tuple(map(wedge_label,specs))
                    assert labels not in domains[k,j,hand]
                    domains[k,j,hand][labels]=F
assert sum(map(len,domains.values()))==46
local=[domains[0,j,1] for j in range(5)]
labels=[list(map(tuple,s)) for group in cert["stars"] for s in group]
assert [len(x) for x in local]==[2,2,4,1,1]
assert {tuple(s) for s in labels}=={s for D in local for s in D}

def merge(F):
    return tuple({identity(t):t for group in F for t in group}.values())

matches=[]
for combo in product(*(D.items() for D in local)):
    ids,F=zip(*combo)
    if any(identity(a[-1])!=identity(b[1]) for a,b in zip(F,F[1:]+F[:1])):
        continue
    matches.append(ids)
    collar=merge(F)
    assert len(collar)==6 and not any(hit(p,q) for p,q in combinations(collar,2))
    for j,z in enumerate(T[0]):
        g,w=star(collar,z)
        assert not g and good(w)
        clear=min(dist2(z,a,b) for t in collar if z in t
                  for a,b in edges(t) if z not in (a,b))
        assert clear>0
        edge=edges(T[0])[j]
        assert sum(edge in (ab,ab[::-1]) for t in collar[1:] for ab in edges(t))==1
    for z in {tuple(v) for t in collar for v in t}:
        g,w=star(collar,vector(AA,z))
        assert 12 not in w
        assert any(all(12 not in word for word in suffix) for suffix in compositions(g,w))
assert len(matches)==1
rec,=cert["collars"]
assert {identity(t) for t in collar}=={identity(readface(f)) for f in rec["faces"]}
assert tuple(tuple(map(tuple,cert["stars"][j][i])) for j,i in enumerate(rec["stars"]))==matches[0]
core=merge(tuple(local[j][matches[0][j]] for j in (3,4)))
assert len(core)==4 and {identity(t) for t in core}=={
    identity(readface(f)) for f in cert["cores"][0]["faces"]}

# Endpoint consistency by direct angle traversal around each star. A
# native vertex pair transports to the next corner of the following
# sector and previous corner of the preceding sector, reversing order.
def pairs(labels):
    return tuple(zip(labels,labels[1:]+labels[:1]))

def transport(c,step):
    k,j,s=c
    return (k,(j+s*step)%len(T[k]),s)

S={s for D in domains.values() for s in D}
sizes=[len(S)]
while True:
    active={p for s in S for p in pairs(s)}
    filtered={s for s in S if all((transport(b,1),transport(a,-1)) in active
                                  for a,b in pairs(s))}
    if filtered==S:
        break
    S=filtered
    sizes.append(len(S))
assert sizes==cert["endpoint_rounds"]==[46,24]
assert Counter(s[0] for s in S)=={c:1 for c in domains}

cell=cert["orientation_cell"]
Z=tuple(readface(f) for f in cell["faces"])
states=tuple(tuple(t) for t in cell["states"])
assert Counter(k for k,h,s in states)=={0:4,1:4} and len(set(states))==8
for z,(k,h,s),f in zip(Z,states,cell["faces"]):
    assert z==pose((k,0,h,s),z[0])
    assert tuple(f["spec"])[::3]==(k,s)
    assert all(det(b-a,x-a)>0 for a,b in edges(ccw(z)) for x in z if x not in (a,b))


U,V=map(point,cell["basis"])
D=det(U,V)
r=AA(3).sqrt()
t,v=AA(2).sqrt(),AA(6).sqrt()
p0,p1,p2,p3,p4=1,(11*t-5*v)/4,(3*t-v)/4,(7-3*r)/2,r-3/2
assert lengths==((p0,p1,p2,p3,p4),(p0,3*v/2-2*t,p4,p2,p4,p1,p4))
assert U==vector(AA,(1,r))
assert V==vector(AA,((-15+3*r)/4,(-3+5*r)/4))
origins4=((0,0),(4,0),(-3+5*r,-5+5*r),(-9+7*r,-5+5*r),
          (-17+7*r,-5+r),(-5+5*r,-5-r),(9-r,3-5*r),(7-r,3-3*r))
assert all(4*p[0]==vector(AA,b) for p,b in zip(Z,origins4))
assert D==5*r-3==sum(map(area2,Z))/2

def xy(w):
    return det(w,V)/D,det(U,w)/D

for p in collar:
    mates=[]
    for i,q in enumerate(Z):
        shift=p[0]-q[0]
        if all(x in ZZ for x in xy(shift)) and p==tuple(v+shift for v in q):
            mates.append(i)
    assert len(mates)==1

# Check all lattice images with overlapping open coordinate boxes.
boxes=[[(min(a),max(a)) for a in zip(*(xy(w) for w in p))] for p in Z]
checks=0
for i,p in enumerate(Z):
    (a,b),(c,d1)=boxes[i]
    for j in range(i,len(Z)):
        (e,f),(g,h)=boxes[j]
        for m in range(floor(a-f)+1,ceil(b-e)):
            for n in range(floor(c-h)+1,ceil(d1-g)):
                if (i,m,n)!=(j,0,0):
                    q=tuple(w+m*U+n*V for w in Z[j])
                    assert area2(clip(p,q))==0
                    checks+=1
# Exact fullness in the lifted plane follows from the area equality
# and closedness of the finite projected union on the torus.
print("Independent torus packing: %d image clips and determinant area." % checks,flush=True)

# Recover gluing independently from geometry modulo the verified lattice.
# Use positively oriented boundaries even for reflected native faces.
pairing={}
for i,p in enumerate(Z):
    for j,(a,b) in enumerate(edges(p)):
        candidates=[]
        for k,q in enumerate(Z):
            for l,(v,w) in enumerate(edges(q)):
                if turn(p)==turn(q):
                    v,w=w,v
                if b-a==w-v and all(x in ZZ for x in xy(a-v)):
                    candidates.append((k,l))
        mate,=candidates
        assert mate!=(i,j)
        pairing[i,j]=mate
assert all(pairing[mate]==label for label,mate in pairing.items())
assert len(pairing)==48
assert {(states[i],j,states[k],l) for (i,j),(k,l) in pairing.items()}=={
    (tuple(t),i,tuple(u1),j) for t,i,u1,j in cell["gluing"]}

links=defaultdict(set)
essential=set()
for (i,j),(k,l) in pairing.items():
    label,state=(states[i][0],j),(states[k][0],l)
    if label!=state:
        essential.add(tuple(sorted((label,state))))
    lnext=(l+1)%len(Z[k])
    a,b=(l,lnext) if turn(Z[i])!=turn(Z[k]) else (lnext,l)
    links[i,j].add((k,a))
    links[i,(j+1)%len(Z[i])].add((k,b))
unseen=set(links)
linksizes=Counter()
while unseen:
    first=min(unseen)
    circle={first}|links[first]
    assert len(circle)==3 and all(links[x]==circle-{x} for x in circle)
    assert sum(W[states[i][0]][j] for i,j in circle)==24
    unseen-=circle
    linksizes[len(circle)]+=1
assert linksizes=={3:16}
assert checks==32
assert essential=={((0,0),(1,0)),((0,1),(1,5)),((0,2),(1,3)),
                   ((0,4),(1,2)),((1,4),(1,6))}
def family(row):
    L=tuple(tuple(map(decode, ls)) for ls in row["lengths"])
    return all(L[k][j]==L[m][i] for (k,j),(m,i) in essential)
assert [i for i,row in enumerate(load("double-charge")["packings"]) if family(row)]==[8,10,13,15,16]
print("Recovered 24 edge mates and 16 full vertex links; distinct-label pairs:",
      sorted(essential),flush=True)

# Test the finite six-face motion attack independently in AA.
motions=defaultdict(set)
shifts=set()
def act(x,h,s):
    a,b=u[h]
    return vector(AA,(a*x[0]-s*b*x[1],b*x[0]+s*a*x[1]))
for p,q in product(collar,repeat=2):
    if len(p)!=len(q):
        continue
    s=turn(p)*turn(q)
    h=(ray(q[1]-q[0])-s*ray(p[1]-p[0]))%24
    b=q[0]-act(p[0],h,s)
    motions[h,s].add(tuple(b))
    if s==-1:
        shifts.add(tuple(b+act(b,h,s)))
for offsets in motions.values():
    for a,b in combinations(offsets,2):
        shifts.add(tuple(vector(AA,a)-vector(AA,b)))
shifts.discard((0,0))
R=[vector(AA,z) for z in {min(z,tuple(-vector(AA,z))) for z in shifts}]
assert len(R)==3
areas=tuple(area2(t)/2 for t in T)
assert all(abs(det(a,b)) not in {i*areas[0]+j*areas[1] for i in range(3)
                               for j in range(5) if i+j} for a,b in combinations(R,2))
for a in R:
    folded={}
    for t in collar:
        p=ccw(t)
        reduced=tuple(v-floor(p[0]*a/(a*a))*a for v in p)
        folded[identity(reduced)]=reduced
    heights=[det(a,v) for t in folded.values() for v in t]
    assert max(heights)-min(heights)!=sum(map(area2,folded.values()))/2
print("Independent replay: four-face core, 16 star products, one packed collar, "
      "three failed bases and three failed bands.",flush=True)
