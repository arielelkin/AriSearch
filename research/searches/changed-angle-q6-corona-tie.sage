"""Tune the surviving collar to the necessary equality at its next joint."""
from pathlib import Path
import os
os.environ["Q6_FREE_IMPORT"]="1"
exec(preparse(Path("research/searches/changed-angle-q6-corona-free.sage").read_text()))
row=json.loads(Path("research/certificates/changed-angle-q6-free-collar.json").read_text())[-1]
star=tuple(row["star"])
specs=next(s for key,s in stars() if key==star)
rels=tuple(row["relations"])
fills=tuple(tuple(None if a is None else tuple(a) for a in b) for b in row["fillers"])
base=tuple((e,tuple(r)) for e,r in row["constraints"])
tie=con(lr((1,3))-lr((0,3))-lr((0,1)),0)
C=Counter()
for cs in (conskey(base+(tie,)),):
    L=solve(cs)
    print("TIED LENGTHS",None if L is None else [[encode(x) for x in l] for l in L],flush=True)
    if L is None:
        continue
    T=tuple(poly(h,l) for h,l in zip(H,L))
    p,n=actual(T,L,specs,rels,fills)
    print("TIED PACK",clean_add((),p),flush=True)
    if not clean_add((),p):
        continue
    f,bad=audit(T,p)
    records=[record("tied",L,star,p,"tied collar")]
    print("TIED GAPS",[(list(map(int,w)),g) for z,w,g in bad],flush=True)
    z=p[1][1][4]
    w,g=next((w,g) for x,w,g in f if x==z)
    print("TIED JOINT",w,g,flush=True)
    if not bad and w==(8,12) and g==((2,4),):
        for add in fits(T,p,z,2,((4,),)):
            q=p+add
            f,bad=audit(T,q)
            label="tied grew" if not bad else "tied growth fatal"
            print(label,add[0][0],[(w,g) for z,w,g in bad],flush=True)
            records.append(record("tied",L,star,q,label))
    Path("research/certificates/changed-angle-q6-tied-collar.json").write_text(json.dumps(records,indent=2)+"\n")
