"""Independent replay using algebraic reals and exact oriented segment tests."""
import json
from itertools import combinations, product
from pathlib import Path

d = AA(2).sqrt()+AA(3).sqrt()
root = QQbar.zeta(24)
u = [vector(AA,[(root^i).real(),(root^i).imag()]) for i in range(24)]
def decode(cs):
    return sum(QQ(c)*d^i for i,c in enumerate(cs))

def point(z):
    return vector(AA,list(map(decode,z)))

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def edges(t):
    return list(zip(t,t[1:]+t[:1]))

def turn(t):
    return 1 if det(t[1]-t[0],t[2]-t[1])>0 else -1

def ccw(t):
    return t if turn(t)==1 else t[::-1]

def ray(v):
    return next(i for i,w in enumerate(u) if det(v,w)==0 and v*w>0)

def separation(a,b,strict=False):
    for p,q in ((ccw(a),b),(ccw(b),a)):
        for v,w in edges(p):
            mx = max(det(w-v,z-v) for z in q)
            if mx<0 or (mx==0 and not strict):
                return True
    return False

def on(a,b,z):
    return det(b-a,z-a)==0 and (z-a)*(b-z)>=0

def star(patch,z):
    occupied=set()
    widths=[]
    for tile in patch:
        t=ccw(tile)
        for i,(a,b) in enumerate(edges(t)):
            if z==a:
                k=ray(b-a)
                width=(ray(t[i-1]-a)-k)%24
                break
            if z!=b and on(a,b,z):
                k,width=ray(b-a),12
                break
        else:
            continue
        adds={(k+j)%24 for j in range(width)}
        assert occupied.isdisjoint(adds)
        occupied.update(adds)
        widths.append(width)
    gaps=tuple((a,next(w for w in range(1,24) if (a+w)%24 in occupied))
               for a in range(24) if a not in occupied and (a-1)%24 in occupied)
    return gaps,tuple(sorted(widths))

def dist2(c,a,b):
    t=min(AA(1),max(AA(0),((c-a)*(b-a))/((b-a)*(b-a))))
    w=c-a-t*(b-a)
    return w*w

records=json.loads(Path("research/certificates/two-host-changed-angle.json").read_text())
for index,row in enumerate(records):
    patch=tuple(tuple(map(point,t)) for t in row["patch"])
    sites=tuple(map(point,row["sites"]))
    lengths=list(map(decode,row["lengths"]))
    assert all(x>0 for x in lengths)
    assert all(separation(a,b) for a,b in combinations(patch,2))
    assert separation(patch[3],patch[4],strict=True)
    for t in patch:
        tp=ccw(t)
        assert all(det(b-a,z-a)>0 for i,(a,b) in enumerate(edges(tp))
                   for j,z in enumerate(tp) if j not in (i,(i+1)%len(t)))
        basis=patch[0] if len(t)==5 else patch[3]
        assert all((t[i]-t[j])*(t[i]-t[j])==(basis[i]-basis[j])*(basis[i]-basis[j])
                   for i,j in combinations(range(len(t)),2))
    for j,k,h in [(0,0,0),(3,5,6)]:
        t=patch[j]
        assert ray(t[1]-t[0])==h
        assert [(b-a)*(b-a) for a,b in edges(t)]==[x*x for x in lengths[k:k+len(t)]]
    assert sites==(patch[1][4],patch[2][0],patch[3][0],patch[3][1],patch[4][3],patch[4][4])
    assert sites[2:4]==(patch[1][1],patch[0][4])
    assert sites[4:6]==(patch[2][3],patch[0][1])
    assert patch[1][0]==patch[0][0] and patch[2][4]==patch[0][2]
    specs=[(0,0,0,1),(0,0,18,1),(0,4,7,-1),(1,0,6,1),(1,3,4,1)]
    specs.extend(pose for _,pose in row["placements"])
    for t,(kind,anchor,k,s) in zip(patch,specs):
        h=[(0,5,13,14,18),(0,5,6,13,14,15,18)][kind]
        assert turn(t)==s and [ray(b-a) for a,b in edges(t)]==[(k+s*x)%24 for x in h]
    for tile_i,(site,(_,corner,_,_)) in enumerate(row["placements"],5):
        assert patch[tile_i][corner]==sites[site]
    site_stars=[star(patch,z) for z in sites]
    assert [[list(g) for g in gaps] for gaps,_ in site_stars]==row["fans"]
    assert [i for i,(gaps,_) in enumerate(site_stars) if not gaps]==row["closed"]
    vertices=[vector(AA,w) for w in {tuple(z) for t in patch for z in t}]
    border={}
    dead=[]
    for z in vertices:
        for a,w in star(patch,z)[0]:
            if w<=3:
                ids=[[i,t.index(z)] for i,t in enumerate(patch) if z in t]
                dead.append((ids,a,w))
    assert sorted(dead)==sorted((ids,a,w) for ids,a,w in row["dead"])
    for tile in patch:
        for a,b in edges(tile):
            cuts=sorted((z for z in vertices if on(a,b,z)), key=lambda z:(z-a)*(b-a))
            for x,y in zip(cuts,cuts[1:]):
                key=tuple(sorted((tuple(x),tuple(y))))
                border[key]=border.get(key,0)+1
    assert set(border.values())<={1,2}
    for i in row["closed"]:
        ds=min(dist2(sites[i],vector(AA,x),vector(AA,y)) for (x,y),m in border.items() if m==1)
        assert ds>QQ(1)/10^12
    print("verified",index,"site stars",site_stars,"radius > 1e-6 at each closed site",
          "forbidden",dead,flush=True)

# Replay the universal site-3 obstruction through ordered compositions,
# independently of the inverse metric solver and its support pruning.
words=((6,7,4,11,8),(6,7,11,5,11,11,9))
def sums(target,alphabet):
    if target==0:
        yield ()
    for a in alphabet:
        if a<=target:
            for tail in sums(target-a,alphabet):
                yield (a,)+tail

palette={a for word in words for a in word}|{12}
decompositions=set(sums(9,palette))
assert decompositions=={(9,),(4,5),(5,4)}
assert {tuple(sorted(w)) for w in sums(13,palette)}=={(4,9),(5,8),(6,7),(4,4,5)}
boundary_tips=(words[0][3],words[1][2])
for comp in decompositions:
    options=[]
    for a in comp:
        options.append([(word[(i-1)%len(word)],word[(i+1)%len(word)])
                        for word in words for i,b in enumerate(word) if a==b])
    for native in product(*options):
        for flips in product((False,True),repeat=len(comp)):
            flank=[x[::-1] if flip else x for x,flip in zip(native,flips)]
            paired=list(zip([boundary_tips[0]]+[x[1] for x in flank],
                            [x[0] for x in flank]+[boundary_tips[1]]))
            assert (11,11) in paired
print("all site-3 compositions and hands have an 11/11 flank",flush=True)
