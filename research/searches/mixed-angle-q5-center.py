"""Exact packing and endpoint growth at the mixed-angle Q5 center."""

from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

from sage.all import AA
from sage.version import version

native = run_path(str(Path(__file__).resolve().parents[1] /
                      "reviews/row-three-changed-angle-q2-star-check.py"))
K, z, QQ = (native[key] for key in ("K", "z", "QQ"))
det, sign = native["det"], native["sign"]
place, separate = native["place"], native["separate"]
disk = native["disk"]
O = K(0)
radius = QQ(1)/4000
e = QQ(1)/1000

def close(a, b, c):
    return -det(c,b)/det(a,b), -det(a,c)/det(a,b)

x,y = close(K(1),z**4,z**8+z**11+z**17/2+(1+e)*z**18)
u,v = close(z**12,z**15,K(1)/2+e*z**4+z**8/2)
directions = {"P": (0,4,8,12,15), "Q": (0,4,8,11,17,18)}
lengths = {"P": (K(1)/2,e,K(1)/2,u,v), "Q": (x,y,K(1),K(1),K(1)/2,1+e)}
for kind, word in lengths.items():
    native["NATIVE"][kind] = native["walk"](word, directions[kind])

angles = {kind: tuple(10-(h-word[i-1]) % 20 for i,h in enumerate(word))
          for kind, word in directions.items()}
assert angles == {"P": (5,6,6,6,7), "Q": (8,6,6,7,4,9)}
corner_labels = {}
for kind, word in angles.items():
    for index, size in enumerate(word):
        corner_labels.setdefault(size, []).extend(
            f"{kind}{index}{hand}" for hand in ("D","R"))

@cache
def fans(size):
    if size == 0:
        return ((),)
    return tuple((head,)+tail for head in sorted((*corner_labels,10)) if head <= size
                 for tail in fans(size-head))

@cache
def pose(label,start,point):
    kind, index, hand = label
    return place(kind,int(index),hand=="R",start%20,point)

@cache
def options(point,start,size):
    return tuple((label,(start+sum(fan[:i]))%20,point)
                 for fan in fans(size) if len(fan)==1
                 for i,width in enumerate(fan) for label in corner_labels.get(width, ()))

def polygon(spec):
    return pose(*spec)[0]

def pack(faces):
    return all(separate(f,g) for f,g in combinations(faces,2))

def gaps(faces,point):
    return native["repr_gaps"](native["vacancies"](faces,point))

def frontier(faces):
    return {point:gaps(faces,point) for point in sorted(set(sum(faces,())),key=str)}

def bad(front):
    return tuple((point,start,width) for point,joints in front.items()
                 for start,width in joints if not fans(width))

def near(left,right):
    assert left and right
    if left == right:
        return left
    return left if sign((right-left)/left) > 0 else right

def origin_stars():
    for fan in fans(11):
        assert len(fan)==2 and 10 not in fan
        for labels in product(*(corner_labels[width] for width in fan)):
            yield (("Q5D",0,O),(labels[0],9,O),(labels[1],9+fan[0],O))

seed = (("Q5D",0,O),("Q4D",9,O),("Q3R",13,O))

def key(specs):
    return frozenset(frozenset(polygon(spec)) for spec in specs)

def seed_check():
    faces = tuple(map(polygon,seed))
    assert pack(faces)
    disk(faces,O,radius)
    starts = (0,9,13)
    joints = tuple(near(pose(*seed[i])[1],pose(*seed[i-1])[2]) for i in range(3))
    print("seed rays", [(h,j,gaps(faces,j)) for h,j in zip(starts,joints)])
    print("ray endpoints", [(pose(*seed[i])[1],pose(*seed[i-1])[2]) for i in range(3)])
    site, start, width = next((p,h,w) for p in joints for h,w in gaps(faces,p) if w==6)
    pentagons = [p for p in options(site,start,width) if p[0].startswith("P2")]
    survivors = []
    for pent in pentagons:
        f, first, last, _ = pose(*pent)
        part = faces+(f,)
        if not pack(part):
            print("prescribed P2 overlap",pent)
            continue
        disk(part,site,radius)
        front = frontier(part)
        print("P2",pent,"ends",[(p,front[p]) for p in (first,last)],
              "bad",bad(front))
        tied = [(p,h,w) for p in joints[1:] for h,w in front[p] if w==7]
        if len(tied)!=2:
            continue
        stats = Counter()
        for extras in product(*(options(*t) for t in tied)):
            specs = seed+(pent,)+extras
            # A single physical tile may serve both endpoint labels.
            unique = {frozenset(polygon(s)): polygon(s) for s in specs}
            polys = tuple(unique.values())
            if not pack(polys):
                stats["overlap"]+=1
                print("tied fill",tuple(s[0] for s in extras),"overlap")
                continue
            for point in (O,*joints):
                disk(polys,point,radius)
            remaining = bad(frontier(polys))
            stats["four disks"]+=1
            if remaining:
                stats["impossible gap"]+=1
            else:
                survivors.append(specs)
            print("tied fill",tuple(s[0] for s in extras),"bad",remaining)
        print("tied fill census",dict(stats))
    assert len(survivors) == 16
    return survivors

def census():
    survivors = []
    counts = Counter()
    for specs in origin_stars():
        faces = tuple(map(polygon,specs))
        labels = tuple((label,h) for label,h,_ in specs)
        word = tuple(angles[label[0]][int(label[1])] for label,_ in labels[1:])
        if not pack(faces):
            counts[word,"overlap"]+=1
            continue
        disk(faces,O,radius)
        front = frontier(faces)
        blocked = bad(front)
        counts[word,"impossible" if blocked else "eligible"]+=1
        if not blocked:
            survivors.append(specs)
        first = tuple(near(pose(*specs[i])[1],pose(*specs[i-1])[2]) for i in range(3))
        print("star",labels,"first gaps",tuple(front[w] for w in first),
              "bad widths",tuple(w for _,_,w in blocked))
    print("stars",dict(counts))
    return survivors

@cache
def discrete_fills(point,start,width):
    cases = fans(width)
    if any(10 in fan for fan in cases):
        return None  # preserve this whole slide branch
    return tuple(tuple((label,(start+sum(fan[:i]))%20,point)
                       for i,label in enumerate(labels))
                 for fan in cases
                 for labels in product(*(corner_labels[w] for w in fan)))

def moves(specs,front):
    # The smallest finite fan is compulsory. Continuous alternatives at
    # other sites are kept implicitly as future freedom.
    candidates = []
    for point,joints in front.items():
        for h,w in joints:
            choices = discrete_fills(point,h,w)
            if choices is not None:
                candidates.append((len(choices),w,h,str(point),point,choices))
    if not candidates:
        return None
    _,width,start,_,point,choices = min(candidates)
    return (point,start,width), choices

def growth(roots, depth):
    stats = Counter()
    seen = set()
    eligible = []
    positive = []
    terminals = []
    for specs in roots:
        print("root",tuple((label,h) for label,h,_ in specs))
        stack = [(specs,())]
        while stack:
            specs,closed = stack.pop()
            level = len(closed)
            polys = tuple(map(polygon,specs))
            k = frozenset(map(frozenset,polys))
            if (level,k) in seen:
                continue
            seen.add((level,k))
            stats[level,"pack"]+=1
            for point in (O,*closed):
                disk(polys,point,radius)
            front = frontier(polys)
            blocked = bad(front)
            if blocked:
                stats[level,"impossible"]+=1
                terminals.append((specs,blocked[0]))
                print("terminal",tuple((a,b,str(c)) for a,b,c in specs),
                      "gap",blocked[0])
                continue
            positive.append((specs,closed))
            if level == depth:
                eligible.append(specs)
                continue
            move = moves(specs,front)
            if move is None:
                eligible.append(specs)
                stats[level,"slide frontier"]+=1
                continue
            site, choices = move
            print("move",tuple(s[0] for s in specs),site,"choices",len(choices))
            for additions in reversed(choices):
                extra = tuple(map(polygon,additions))
                if all(separate(f,g) for f,g in product(polys,extra)) and pack(extra):
                    stack.append((specs+additions,closed+(site[0],)))
                else:
                    stats[level+1,"overlap"]+=1
        print("growth to date",dict(stats),"frontiers",len(eligible),flush=True)
    return eligible, positive, terminals, stats

def motions(specs):
    # Pose maps w -> a C^hand(w) + b, where C is complex conjugation.
    normalized = []
    for label, h, p in specs:
        hand = label[-1]=="R"
        w = native["NATIVE"][label[0]][int(label[1])]
        a = z**pose(label,h,p)[3]
        b = p-a*(w.conjugate() if hand else w)
        normalized.append((label[0],hand,a,b))
    relative = {(False,K(1),O)}
    for (s,f,a,b),(t,g,c,d) in product(normalized,repeat=2):
        if s!=t:
            continue
        a1 = c/(a.conjugate() if f!=g else a)
        b1 = d-a1*(b.conjugate() if f!=g else b)
        relative.add((f!=g,a1,b1))
    by_linear = {}
    shifts = set()
    for hand,a,b in relative:
        by_linear.setdefault((hand,a),[]).append(b)
        if hand:
            shifts.add(b+a*b.conjugate())
    for group in by_linear.values():
        for b,c in combinations(group,2):
            shifts.add(b-c)
    shifts.discard(O)
    return tuple(sorted({min((v,-v),key=str) for v in shifts},key=str))

def periods(patches):
    area, meeting = native["area"], native["meeting_translates"]
    stats = Counter()
    areas = {kind:area(face) for kind,face in native["NATIVE"].items()}
    for specs in patches:
        faces = tuple(map(polygon,specs))
        shifts = motions(specs)
        total = Counter(s[0][0] for s in specs)
        inventories = {a*areas["P"]+b*areas["Q"]
                       for a,b in product(range(total["P"]+1),range(total["Q"]+1))
                       if a+b}
        for u,v in combinations(shifts,2):
            stats["bases"]+=1
            den = det(u,v)
            if den not in inventories and -den not in inventories:
                continue
            stats["area candidates"]+=1
            folded = {}
            for f in faces:
                w = f[0]
                move = AA(det(w,v)/den).floor()*u+AA(det(u,w)/den).floor()*v
                g = tuple(p-move for p in f)
                folded.setdefault(frozenset(g),g)
            reps = tuple(folded.values())
            vol = sum(map(area,reps))
            if den not in (vol,-vol):
                continue
            stats["folded area matches"]+=1
            for f,g in combinations(reps,2):
                if not separate(f,g):
                    break
            else:
                for i,j,w in meeting(reps,u,v):
                    stats["meeting translates"]+=1
                    if not separate(reps[i],tuple(p+w for p in reps[j])):
                        break
                else:
                    print("PERIOD",u,v,reps)
                    return u,v,reps
        print("period patch",tuple(s[0] for s in specs),len(shifts))
    print("period totals",dict(stats))
    return stats

if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path)
    args = parser.parse_args()
    print("SageMath",version,"x,y,u,v",x,y,u,v)
    positive = seed_check()
    roots = census()
    remaining, growth_patches, terminals, counts = growth(roots,4)
    assert not remaining
    assert [counts[i,"impossible"] for i in range(1,5)] == [18,6,6,4]
    deepest = [specs for specs,closed in growth_patches if len(closed)==3]
    assert len(deepest)==2
    period = periods(positive+deepest)
    assert isinstance(period,Counter)
    if args.certificate:
        def encode(point):
            return [str(c) for c in point.list()]
        def record(specs):
            return [[label,h,encode(point)] for label,h,point in specs]
        certificate = {
            "field": "z^8-z^6+z^4-z^2+1, z=exp(pi*i/10)",
            "coordinate_encoding": "coefficients in ascending powers of z",
            "disk_radius": "1/4000",
            "tied_fill_patch_labels": ["P4D","P4R","Q3D","Q3R"],
            "tied_fill_example": record(positive[0]),
            "growth_depth_three": [
                {"faces":record(specs),"disk_centers":[encode(p) for p in (O,*closed)]}
                for specs,closed in growth_patches if len(closed)==3
            ],
            "terminal_branches": [
                {"faces":record(specs),"gap":[encode(point),heading,width]}
                for specs,(point,heading,width) in terminals
            ],
            "period_screen": dict(period),
        }
        with args.certificate.open("x") as f:
            json.dump(certificate,f,indent=2)
            f.write("\n")
