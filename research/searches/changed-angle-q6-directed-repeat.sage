"""Exact width-11 seam and prescribed P3-dimer repeat at seed 4."""
import os
from pathlib import Path
os.environ["Q6_DOUBLE_GROWTH_IMPORT"] = "1"
exec(preparse(Path("research/searches/changed-angle-q6-double-charge-growth.sage").read_text()))

parent = Path("research/certificates/changed-angle-q6-adjacent-interiors.json")
saved = json.loads(parent.read_text())["patch"]
L = tuple(tuple(K(list(map(QQ,c))) for c in seq) for seq in saved["lengths"])
T = tuple(poly(h,l) for h,l in zip(H,L))
P = tuple((tuple(t["spec"]),tuple(map(read_point,t["vertices"]))) for t in saved["tiles"])

def move(tile,d):
    s,p = tile
    return s,tuple(z+d for z in p)

def half(tile,c):
    (k,i,h,s),p = tile
    return (k,i,(h+12)%24,s),tuple(c-z for z in p)

def collisions(A,B):
    return [(i,j) for i,(_,a) in enumerate(A) for j,(_,b) in enumerate(B)
            if set(map(tuple,a))!=set(map(tuple,b)) and not clean(a,b)]

def fans(R):
    return [(z,tuple(sorted(w)),g,double_options(w,g)) for z,w,g in forms(T,R)]

def at(R,z):
    return next((w,g,o) for x,w,g,o in fans(R) if x==z)

def fills(R,z):
    w,g,o = at(R,z)
    assert len(g)==1
    (a,n), = g
    for (word,) in o:
        assert 12 not in word
        for ss in candidate_specs(word,a):
            A=tuple(place(T,s,z) for s in ss)
            hits=collisions(R,A)
            if hits or not clean_add((),A):
                yield ss,A,hits or [("internal",)],None
            else:
                yield ss,A,[],fans(R+A)

def face(tile):
    s,p=tile
    return dict(spec=s,vertices=list(map(point,p)))

def fan_data(f):
    return [(point(z),w,g,o) for z,w,g,o in f]

def shifts(R,v):
    D=v*v
    values=[z*v for _,p in R for z in p]
    M=floor((max(values)-min(values))/D)
    ans=[]
    for n in range(1,M+1):
        S=tuple(move(t,n*v) for t in R)
        eq=[(i,j) for i,(_,p) in enumerate(R) for j,(_,q) in enumerate(S)
            if set(map(tuple,p))==set(map(tuple,q))]
        ans.append(dict(n=n,identical=eq,overlaps=collisions(R,S)))
    return M,ans

assert clean_add((),P) and all(f[-1] for f in fans(P))
c=P[1][1][0]+P[4][1][0]
assert [j for i in range(len(P)) for j in range(len(P))
        if half(P[i],c)[1]==P[j][1]]==[8,4,6,7,1,2,3,0]
mate=half(P[5],c)
z=P[6][1][1]
assert z==P[8][1][0]==mate[1][3]
assert at(P,z)==((6,7),((1,11),),(((11,),),))
v=P[7][1][0]-P[1][1][0]
assert move(P[1],v)[1]==P[7][1] and move(P[3],v)[1]==P[4][1]
data=dict(v=point(v),half_sum=point(c),half_mate=face(mate),anchor=point(z),trials=[])
print("v",point(v),"half mate",mate[0],flush=True)

surviving=[]
for ss,A,hits,F in fills(P,z):
    bad=[] if F is None else [f for f in F if not f[-1]]
    live=not hits and not bad
    data["trials"].append(dict(added=list(map(face,A)),overlaps=hits,
                               fans=fan_data(F) if live else None,
                               forbidden=fan_data(bad)))
    if live:
        surviving.append(P+A)
assert [R[-1][0] for R in surviving]==[(0,3,11,1),(0,3,2,-1)]
assert surviving[0][-1]==mate

D=(P[1],P[4])
for name,R in zip(("original","half","reflected","dimer"),(P,*surviving,D)):
    bound,rows=shifts(R,v)
    data[name]=dict(bound=bound,shifts=rows,
                    projections=[encode(x) for x in (min(z*v for _,p in R for z in p),
                                                      max(z*v for _,p in R for z in p))])
for n in (-1,1):
    dimer=tuple(move(t,n*v) for t in D)
    data["dimer_added_"+str(n)]=[collisions(R,dimer) for R in (P,*surviving)]

outer=[]
for R in surviving:
    for i in (3,7):
        a,b=R[i][1][3:5]
        for s in (1,-1):
            target,other=(b,a) if s==R[i][0][-1] else (a,b)
            X,=tuple(place(T,(0,3,h,s),target) for h in range(24)
                     if place(T,(0,3,h,s),target)[1][4]==other)
            assert clean(R[i][1],X[1])
            hits=collisions(R,(X,))
            assert hits==[(0 if i==3 else 8,0)]
            outer.append(dict(completion=R[-1][0],across=i,added=face(X),overlaps=hits))
data["outer_full_p3"]=outer

# The finite obstruction needs only three consecutive dimers. Enumerate
# UNSATURATED angle words, so the resulting forcing uses no inventories.
labels=tuple((n,k) for n in (-1,0,1) for k in (1,4))
small=tuple(move(P[k],n*v) for n,k in labels)
assert clean_add((),small)
forced=[]
data["forcing"]=[]
for n in (0,1):
    z=D[0][1][0]+n*v
    w,g,_=at(small,z)
    assert (w,g)==((6,7),((3,11),))
    trials=[]
    for word in compositions(11):
        for ss in candidate_specs(word,3):
            A=tuple(place(T,s,z) for s in ss)
            hits=collisions(small,A)
            internal=not clean_add((),A)
            if not hits and not internal:
                forced.extend(A)
            trials.append(dict(specs=ss,overlaps=[(labels[i],j) for i,j in hits],
                               internal=internal))
    assert len(trials)==40
    data["forcing"].append(dict(n=n,anchor=point(z),widths=w,gaps=g,trials=trials))
assert len(forced)==2 and all(t[0]==(1,4,13,1) for t in forced)
assert forced[0][1]==P[6][1] and move(forced[0],v)==forced[1]
assert not clean(forced[0][1],forced[1][1])
data["forced_conflict"]=list(map(face,forced))

def ckey(z):
    return tuple(z-floor(z*v/(v*v))*v)

def atomic(R):
    inc={}
    m=data["dimer"]["bound"]
    cloud={tuple(z+n*v) for _,p in R for z in p for n in range(-m,m+1)}
    for _,p in R:
        for a,b in edges(ccw(p)):
            e=b-a
            cuts=sorted((vector(K,z) for z in cloud if not cross(e,vector(K,z)-a)
                         and 0<=(vector(K,z)-a)*e<=e*e),key=lambda z:(z-a)*e)
            for x,y in zip(cuts,cuts[1:]):
                q=floor(((x+y)*v/2)/(v*v))*v
                edge=(tuple(x-q),tuple(y-q))
                inc.setdefault(tuple(sorted(edge)),[]).append(edge)
    assert all(len(e) in (1,2) and (len(e)==1 or e[0]==e[1][::-1]) for e in inc.values())
    exposed=[(vector(K,es[0][0]),vector(K,es[0][1])) for es in inc.values() if len(es)==1]
    return exposed,len(inc)-len(exposed)

border,internal=atomic(D)
assert all(sum(ckey(a)==ckey(z) for a,b in border)==
           sum(ckey(b)==ckey(z) for a,b in border)==1 for e in border for z in e)
cycles=[]
while border:
    start,end=border.pop(0)
    steps=[end-start]
    while ckey(end)!=ckey(start):
        edge=next(e for e in border if ckey(e[0])==ckey(end))
        border.remove(edge)
        a,end=edge
        steps.append(end-a)
    cycles.append(steps)
assert sorted(sum(s)*v/(v*v) for s in cycles)==[-1,1]
data["bare_quotient"]=dict(internal_intervals=internal,steps=[list(map(point,s)) for s in cycles],
                          windings=[int(sum(s)*v/(v*v)) for s in cycles])

# A complete bank match mapping v to +/-v has one of four linear parts.
# For an exterior match reverse transformed boundary traversal for det +1;
# preserve it for det -1. Test all cyclic alignments, including self-bank mates.
matches=[]
for along,across in product((-1,1),repeat=2):
    for i,j in product(range(len(cycles)),repeat=2):
        target=cycles[j]
        change=[across*x+(along-across)*(x*v)/(v*v)*v for x in cycles[i]]
        if along==across:
            change=[-x for x in reversed(change)]
        for shift in range(len(target)):
            if change==target[shift:]+target[:shift]:
                matches.append((along,across,i,j,shift))
assert not matches
data["bare_quotient"]["exterior_bank_matches"]=matches

dest=Path("research/certificates/changed-angle-q6-directed-repeat.json")
dest.write_text(json.dumps(data,indent=2,default=int)+"\n")
print("2 width-11 P fills, both outer P3 mates blocked, 40 ordinary trials per anchor")
print("three dimers force overlapping Q4 copies; bare quotient bank rays",
      [[int(ray(x)) for x in seq] for seq in cycles])
