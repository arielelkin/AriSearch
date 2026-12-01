from collections import defaultdict
from sage.all import *
K=CyclotomicField(10);w=K.gen();phi=w+1/w;emb=K.hom([QQbar.zeta(10)])
def sign(x):return int(AA(emb(x)).sign())
def dot(a,b):return (a.conjugate()*b+a*b.conjugate())/2
def norm(a):return dot(a,a)
def cross(a,b):return (a.conjugate()*b-a*b.conjugate())/(w-w.conjugate())
# Exact Preshing Robinson source recurrence and nested seed from the retained source checker.
def sun():
 out=[]
 for i in range(10):
  B,C=w**i,w**(i+1)
  if i%2==0:B,C=C,B
  out.append((0,K(0),B,C))
 return out
def sub(ts):
 out=[]
 for c,A,B,C in ts:
  if c==0:
   P=A+(B-A)/phi;out.extend([(0,C,P,B),(1,P,C,A)])
  else:
   Q=B+(A-B)/phi;R=B+(C-B)/phi;out.extend([(1,R,C,A),(1,Q,R,B),(0,R,Q,A)])
 return out
levels={};ts=sun()
for n in range(6):
 if n in (1,5):levels[n]=[(c,A*phi**n,B*phi**n,C*phi**n) for c,A,B,C in ts]
 ts=sub(ts)
assert set(levels[1])<=set(levels[5])
by=defaultdict(list)
for t in levels[5]:by[frozenset(t[2:])].append(t)
rh=[];unmatched=[]
for key,items in by.items():
 if len(items)==1:
  unmatched.append(items[0]);continue
 assert len(items)==2
 t,u=items;assert t[0]==u[0] and t[2:]==u[2:]
 c,A,B,C=t;D=u[1]
 assert sign(cross(B-A,D-B))!=0
 assert sign(cross(C-B,A-B))*sign(cross(C-B,D-B))==-1
 cyc=[A,B,D,C]
 assert all(norm(cyc[(j+1)%4]-cyc[j])==1 for j in range(4))
 turns=[sign(cross(cyc[(j+1)%4]-cyc[j],cyc[(j+2)%4]-cyc[(j+1)%4])) for j in range(4)]
 assert all(t!=0 for t in turns) and len(set(turns))==1
 rh.append((c,cyc))
assert len(rh)==430
outer=[phi**5*w**j for j in range(10)]
def onseg(p,a,b):return cross(b-a,p-a)==0 and sign(dot(p-a,p-b))<=0
assert all(any(onseg(t[2],a,b) and onseg(t[3],a,b)
               for a,b in zip(outer,outer[1:]+outer[:1])) for t in unmatched)
# Edge keys, using exact real-then-imag order consistent with the float candidate census.
def pkey(z):return (AA(emb((z+z.conjugate())/2)),AA(emb((z-z.conjugate())/(w-w.conjugate()))))
def edgekey(a,b):return tuple(sorted((a,b),key=pkey))
edges=defaultdict(list)
for ri,(col,p) in enumerate(rh):
 for j in range(4):edges[edgekey(p[j],p[(j+1)%4])].append(ri)
keys=sorted(edges,key=lambda e:(pkey(e[0]),pkey(e[1])))
bound=[e for e,rs in edges.items() if len(rs)==1]
types=[]
for col,p in rh:
 ds=[norm(p[0]-p[2]),norm(p[1]-p[3])];long=max(ds,key=lambda x:AA(emb(x)))
 types.append('thick' if AA(emb(long))<3 else 'thin')
# one generic clipping implementation

def clip(sites,idx):
 c=sites[idx];P=[c+30*w**j for j in range(10)]
 for qi,q in enumerate(sites):
  if qi==idx:continue
  f=[2*dot(q-c,x-c)-norm(q-c) for x in P];out=[]
  for j,a in enumerate(P):
   b=P[(j+1)%len(P)];fa=f[j];fb=f[(j+1)%len(P)];ia=sign(fa)<=0;ib=sign(fb)<=0
   if ia:out.append(a)
   if ia!=ib:out.append(a+(fa/(fa-fb))*(b-a))
  P=out
 clean=[]
 for x in P:
  if not clean or x!=clean[-1]:clean.append(x)
 if clean[0]==clean[-1]:clean.pop()
 P=clean;changed=True
 while changed:
  changed=False;Q=[]
  for j,x in enumerate(P):
   a=x-P[j-1];b=P[(j+1)%len(P)]-x;turn=(a.conjugate()*b-a*b.conjugate())/(w-w.conjugate())
   if sign(turn)==0:changed=True
   else:Q.append(x)
  P=Q
 return c,P

def clr2(c):
 vals=[]
 for a,b in bound:
  d=b-a;t=dot(c-a,d)/norm(d)
  if sign(t)<=0:z=norm(c-a)
  elif sign(t-1)>=0:z=norm(c-b)
  else:z=norm(c-a)-dot(c-a,d)**2/norm(d)
  vals.append(z)
 return min(vals,key=lambda x:AA(emb(x)))

def radius_squared(center, polygon):
    return max((norm(vertex - center) for vertex in polygon), key=lambda r: AA(emb(r)))


def strict_left_turns(polygon):
    for j, vertex in enumerate(polygon):
        incoming = vertex - polygon[j - 1]
        outgoing = polygon[(j + 1) % len(polygon)] - vertex
        if sign(cross(incoming, outgoing)) <= 0:
            return False
    return True


# Rule A: exact midpoint at site index 40.
mid=[(a+b)/2 for a,b in keys]
ca,Pa=clip(mid,40);ra2=radius_squared(ca, Pa);da2=clr2(ca)
assert len(Pa)==4 and ra2==QQ(1)/4 and AA(emb(da2))>1
assert len(edges[keys[40]])==2
assert strict_left_turns(Pa)
assert all(sign(2*dot(q-ca,x-ca)-norm(q-ca))<=0 for q in mid for x in Pa)
# Rule B: 1/10 of midpoint-to-thick-center vector on mixed edges.
shift=[]
for edge in keys:
 m=sum(edge)/2;rs=edges[edge]
 if len(rs)==2 and types[rs[0]]!=types[rs[1]]:
  r=rs[0] if types[rs[0]]=='thick' else rs[1];ctr=sum(rh[r][1])/4;m+=(ctr-m)/10
 shift.append(m)
cb,Pb=clip(shift,43);rb2=radius_squared(cb, Pb);db2=clr2(cb)
assert len(Pb)==4
assert len(edges[keys[43]])==2
assert {types[r] for r in edges[keys[43]]}=={'thick','thin'}
assert AA(emb(db2)).sqrt()>2*AA(emb(rb2)).sqrt()+AA(QQ(1)/20)
assert strict_left_turns(Pb)
assert all(sign(2*dot(q-cb,x-cb)-norm(q-cb))<=0 for q in shift for x in Pb)
for tag,c,P,sites,idx in [('A',ca,Pa,mid,40),('B',cb,Pb,shift,43)]:
 print(tag,'idx/key',idx,keys[idx],'site',list(c.vector()),'poly',len(P),'r2',radius_squared(c, P),'clearance2',clr2(c))
 for j,a in enumerate(P):
  b=P[(j+1)%len(P)]; active=[k for k,q in enumerate(sites) if k!=idx and 2*dot(q-c,a-c)==norm(q-c) and 2*dot(q-c,b-c)==norm(q-c)]
  assert len(active)==1
  assert len(edges[keys[active[0]]])==2
  print(' side-support',keys[active[0]])
 print(' rel-vertices',[[str(z) for z in (x-c).vector()] for x in P])
print('source continuation: exact nested Robinson substitution levels 1 inside 5; 430 complete unit rhombs.')
