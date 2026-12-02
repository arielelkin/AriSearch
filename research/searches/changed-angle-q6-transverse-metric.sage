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



# Fixed native poses and one anchor per face. Every position below is
# a homogeneous linear form on the twelve labeled side lengths.
anchors=(None,(0,6),(0,6),(0,5),(1,3),(0,0),(1,0),(2,4),(4,2))
sample=vector(K,sum(L,()))
M=VectorSpace(K,len(sample))
Z=M.zero()

def evaluate(z,x):
    return vector(K,[c*x for c in z])

def minus(v,w):
    return tuple(x-y for x,y in zip(v,w))

coords=[]
headings=[]
for (kind,j,h,s),pp in (t for t in P):
    d=tuple((h+s*a)%24 for a in H[kind])
    headings.append(d)
    row=[(Z,Z)]
    offset=5*kind
    for i,a in enumerate(d[:-1]):
        row.append(tuple(row[-1][b]+U[a][b]*M.gen(offset+i) for b in (0,1)))
    i,n=anchors[len(coords)] or (None,None)
    target=coords[i][n] if i is not None else (Z,Z)
    coords.append(tuple(minus(v,minus(row[j],target)) for v in row))
    assert tuple(evaluate(v,sample) for v in coords[-1])==pp

def on_support(v,d):
    return v[1]*U[d][0]-v[0]*U[d][1]

def along(v,d):
    return v[0]*U[d][0]+v[1]*U[d][1]

contact=[]
for i,(sp,p) in enumerate(P):
    for j,(sq,q) in enumerate(P):
        if i==j:
            continue
        for a,b in enumerate(headings[i]):
            c,d=coords[i][a],coords[i][(a+1)%len(p)]
            for k,v in enumerate(coords[j]):
                form=on_support(minus(v,c),b)
                value=form*sample
                if value:
                    continue
                lo,hi=along(minus(v,c),b),along(minus(d,v),b)
                if min(lo*sample,hi*sample)>=0:
                    contact.append(con(form,0))
                    contact.extend(con(x,sign(x*sample)) for x in (lo,hi))

def compact(C):
    return conskey(x for x in C if any(x[1]))

p0,p1,p2,p3,p4,q0,q1,q2,q3,q4,q5,q6=M.basis()
comparisons=(("p1-p3",p1-p3),("p2-p3",p2-p3),("r-p1",q4-p4-p1),("r-p2",q4-p4-p2))
def incidences(R):
    S=set()
    for i,(_,p) in enumerate(R):
        for j,(_,q) in enumerate(R):
            if i==j:
                continue
            for a,(c,d) in enumerate(edges(p)):
                for k,v in enumerate(q):
                    if cross(d-c,v-c)==0 and (v-c)*(d-v)>=0:
                        S.add((i,a,j,k,sign((v-c)*(d-v))))
    return S

base=incidences(P)
C=compact(contact)
B=kernel(tuple(r for equal,r in C if equal))
results={}
for title,form in comparisons:
    row={}
    for s in (-1,0,1):
        X=solve(compact(C+(con(form,s),)))
        assert X is not None
        x=vector(K,sum(X,()))
        assert sign(form*x)==s
        r=tuple((sp,tuple(evaluate(v,x) for v in V)) for (sp,_),V in zip(P,coords))
        assert clean_add((),r) and incidences(r)==base and not flagged(forms(None,r))
        row[str(s)]=[list(map(encode,Y)) for Y in X]
    results[title]=row
    print(title,"all three signs with identical nine-face incidences",flush=True)
out=dict(constraints=len(C),dimension=B.nrows(),signs=results)
Path("research/certificates/changed-angle-q6-transverse-metric.json").write_text(
    json.dumps(out,indent=2,default=int)+"\n")
