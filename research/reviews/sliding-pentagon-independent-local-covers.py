"""Re-enumerate the sliding pair by exact winding and translated segment chains."""
import json
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
from sage.all import AA, QQ


def native():
    p=Path(__file__).resolve().parents[1]/'certificates/voronoi-sliding-macro-seam-2026-12-01.json'
    outlines=[[(QQ(x),QQ(y)) for x,y in poly] for poly in json.loads(p.read_text())['polygons']]
    angles=[]; lengths=[]; nxt=[]
    for species, poly in enumerate(outlines):
        for i,(x,y) in enumerate(poly):
            dx,dy=poly[(i+1)%5][0]-x,poly[(i+1)%5][1]-y
            ex,ey=poly[i-1][0]-x,poly[i-1][1]-y
            u,v=dx*ex+3*dy*ey,dx*ey-dy*ex
            assert v>0 and AA(3).sqrt()*v>u
            angles.append((u/v,QQ(1)))
            lengths.append(AA(dx*dx+3*dy*dy).sqrt())
            nxt.append(5*species+(i+1)%5)
    return angles,lengths,nxt


def catalog(angles):
    half=[]; full=[]
    for size in range(2,8):
        for star in combinations_with_replacement(sorted(set(angles)),size):
            a,b,wraps=1,0,0
            for u,v in star:
                x,y=a*u-3*b*v,a*v+b*u
                if b<0 and (y>0 or y==0 and x>0):
                    wraps+=1
                a,b=x,y
            if b==0 and a<0 and wraps==0:half.append(star)
            if b==0 and a>0 and wraps==1:full.append(star)
    return half,full


def fits(seq,L,T,over):
    cumulative=[0]
    for e,_,_ in seq:cumulative.append(cumulative[-1]+L[e])
    # s is the guest chain's left endpoint in root coordinates [0,T].
    # Each internal breakpoint is strictly inside the root.
    lows=[-c for c in cumulative[1:-1]]
    highs=[T-c for c in cumulative[1:-1]]
    exact=[]
    if over[0]:highs.append(0)
    else:exact.append(0)
    if over[1]:lows.append(T-cumulative[-1])
    else:exact.append(T-cumulative[-1])
    if exact:
        return all(s==exact[0] for s in exact) and all(lo<exact[0] for lo in lows) and all(hi>exact[0] for hi in highs)
    return max(lows)<min(highs)


def main():
    angles,L,nxt=native()
    half,full=catalog(angles)
    halfpairs={p for s in half for p in permutations(s,2)}
    pairs={p for s in half+full for p in permutations(s,2)}
    halfangles=set(x for s in half for x in s)
    third={p for s in full+half for p in permutations(s,3)}
    oriented=[(e,x,y) for e in range(10) for x,y in ((e,nxt[e]),(nxt[e],e))]
    internal=[o for o in oriented if angles[o[1]] in halfangles and angles[o[2]] in halfangles]
    assert set(e for e,_,_ in internal)=={0} and 2*L[0]>max(L)
    profiles={}
    for seqs in (product(oriented),product(oriented,oriented),product(oriented,internal,oriented)):
        for seq in seqs:
            if any((angles[a[2]],angles[b[1]]) not in halfpairs for a,b in zip(seq,seq[1:])):continue
            for e in range(10):
                for over in product((False,True),repeat=2):
                    corners=(e,nxt[e])
                    guest=(seq[0][1],seq[-1][2])
                    if any((angles[x] not in halfangles if o else (angles[x],angles[y]) not in pairs)
                           for x,y,o in zip(corners,guest,over)):continue
                    if not fits(seq,L,L[e],over):continue
                    contacts=[]
                    for k,(g,x,y) in enumerate(seq):
                        tips=[(e if k==0 else -1, -1 if k==0 and over[0] else x),
                              (nxt[e] if k==len(seq)-1 else -1, -1 if k==len(seq)-1 and over[1] else y)]
                        contacts.append((e,g,frozenset(tips)))
                    profiles[e,seq,over]=([None if o else angles[g] for o,g in zip(over,guest)],contacts)
    def joint(a,b,c):
        if a is None and c is None:return False
        if a is None:return (b,c) in halfpairs
        if c is None:return (a,b) in halfpairs
        return (a,b,c) in third
    counts=[]
    while True:
        counts.append(len(profiles))
        overlaps={t for _,ts in profiles.values() for t in ts}
        ports=[set(tuple(port) for (j,_,_),(port,_) in profiles.items() if j==e) for e in range(10)]
        delete=[]
        for key,(ends,ts) in profiles.items():
            e=key[0]
            reciprocal=all((g,f,frozenset((y,x) for x,y in tips)) in overlaps for f,g,tips in ts)
            if not reciprocal or not any(joint(r,angles[e],ends[0]) for _,r in ports[nxt.index(e)]) or not any(joint(ends[1],angles[nxt[e]],l) for l,_ in ports[nxt[e]]):
                delete.append(key)
        if not delete:break
        for key in delete:del profiles[key]
    forced={}
    for e in range(10):
        options=[(seq,over) for f,seq,over in profiles if f==e]
        if len(options)==1 and options[0][1]==(False,False) and len(options[0][0])==1:
            forced[e]=options[0][0][0]
    print('Half stars',len(half),'full stars',len(full),'profile counts',counts,'forced',forced)
    assert (len(half),len(full))==(2,5) and counts==[134,56,34,27]
    assert forced=={1:(8,9,8),2:(3,4,3),7:(4,0,4),8:(1,2,1)}


if __name__=='__main__':
    main()
