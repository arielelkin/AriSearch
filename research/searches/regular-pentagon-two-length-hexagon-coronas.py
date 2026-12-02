"""Enumerate convex two-length hexagons in a fivefold pentagon corona."""
from sage.all import AA, CyclotomicField
from functools import lru_cache
from itertools import product, permutations
from collections import Counter
import runpy
from pathlib import Path
C=runpy.run_path(str(Path(__file__).with_name("cyclic-side-cover-2026-12-01.py")))
K=CyclotomicField(20); z=K.gen()
@lru_cache(None)
def stars(types,total):
    if not total: return [()]
    return [(v,)+r for i,v in enumerate(types) if v<=total for r in stars(types[i:],total-v)]
@lru_cache(None)
def relations(types):
    half=stars(types,10); full=stars(types,20)
    together={t for s in full+half for t in permutations(s,2)}
    splits={t for s in half for t in permutations(s,2)}
    flat={x for s in half for x in s}
    compat={t for s in full+half for t in permutations(s,3)}
    for a,b in splits: compat.update(((None,a,b),(b,a,None)))
    return together,splits,flat,compat
def words():
    for a in range(5,8):
        b=14-a
        for c,d,e in product(range(3,10),repeat=3):
            f=26-c-d-e
            if not 3<=f<=9:continue
            w=(a,b,c,d,e,f)
            if a==b and (c,d,e,f)>(f,e,d,c):continue
            yield w
def main():
    counts=Counter()
    for w in words():
        counts["angle words"]+=1
        types=tuple(sorted(set(w+(6,))))
        full=stars(types,20); half=stars(types,10)
        if not set(w)<=set(x for s in half+full for x in s):continue
        if not any(w[2] in s and w[-1] in s and (w[2]!=w[-1] or s.count(w[2])>1) for s in (full+half)):continue
        counts["seam angle words"]+=1
        h=[0]
        for x in w[1:]:h.append((h[-1]+10-x)%20)
        R=relations(types)
        for mask in product((0,1),repeat=3):
            codes=(0,1,*mask,1)
            u=sum(z**k for k,t in zip(h,codes) if not t)
            v=sum(z**k for k,t in zip(h,codes) if t)
            bs=[K(1),K(2)] if u==v==0 else [] if v==0 else [-u/v]
            for b in bs:
                if b!=b.conjugate() or AA(b)<=0:continue
                if b==1 and any(mask):continue
                counts["closed hexagons"]+=1
                S=[[(AA(1),6,6)]*5,[(AA(b) if t else AA(1),a,c) for t,a,c in zip(codes,w,w[1:]+w[:1])]]
                if not all(r["closing_endpoint_pairs"] for r in C["examine_sides"](S,*R)):continue
                counts["both cyclic"]+=1
                single_types=tuple(sorted(set(w)))
                one=C["examine_sides"]([S[1]],*relations(single_types))[0]
                if one["closing_endpoint_pairs"]:continue
                print("survivor",w,codes,b,flush=True)
                counts["hex alone killed"]+=1
    print(counts,flush=True)
if __name__=="__main__":main()
