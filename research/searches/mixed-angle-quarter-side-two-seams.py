"""Exact simultaneous packing and period attack at shared side 1/4."""

import json
from collections import Counter
from contextlib import redirect_stdout
from itertools import product
from os import devnull
from pathlib import Path
from runpy import run_path
import sys

from sage.version import version

here = Path(__file__).resolve()
old = run_path(str(here.with_name("mixed-angle-matched-pentagon-flank.py")))
g = old["base"]
z, K, QQ = g["z"], g["K"], g["QQ"]
pose, polygon, pack = g["pose"], g["polygon"], g["pack"]
gaps, frontier, bad = g["gaps"], g["frontier"], g["bad"]
options, disk, radius = g["options"], g["disk"], g["radius"]
record, encode = old["record"], old["encode"]

b = QQ(1)/4
a, e = g["close"](1+z**12+z**15, z**4, b*z**8)
x, y = g["close"](K(1), z**4, z**8+z**11+b*z**17+(1+e)*z**18)
lengths = {"P": (a,e,b,a,a), "Q": (x,y,1,1,b,1+e)}
for kind, lengths_for_kind in lengths.items():
    g["native"]["NATIVE"][kind] = g["native"]["walk"](lengths_for_kind, g["directions"][kind])

O, A, B, C = K(0), K(1), b*z**9, z**13
D = C-a
E = D+a*z**15
W = A+b*z**14
S = W+a*z**13
T = W+a*z**18
centers = (O,A,C,D,B,E)
seed = g["seed"] + (("P4D",10,C), ("P0D",10,D), ("P2D",14,A))

def developed(specs, disks):
    faces = tuple(map(polygon,specs))
    if not pack(faces):
        return None
    for point in disks:
        disk(faces,point,radius)
    exposed = frontier(faces)
    return faces, exposed, bad(exposed)

def describe(exposed):
    return [[encode(p), openings] for p, openings in exposed.items() if openings]

def witness(specs, disks, exposed):
    return {**record(specs,disks), "exposed":describe(exposed)}

def simultaneous():
    base_faces, base_front, base_bad = developed(seed,centers[:4])
    assert not base_bad
    assert tuple(base_front[p] for p in (B,E,W)) == (((3,7),),((12,7),),((13,5),))
    assert tuple(gaps(base_faces,p) for p in pose(*seed[4])[1:3]) == (((10,4),),((12,7),))
    stats = Counter()
    retained = {}
    trial = []
    for fb, fe in product(options(B,3,7), options(E,12,7)):
        parent = seed+(fb,fe)
        result = developed(parent,centers)
        if result is None:
            stats["eight overlap"] += 1
            continue
        _, exposure, failures = result
        stats["eight packed"] += 1
        if not failures:
            stats["eight eligible"] += 1
            trial.append(parent)
        for fw in options(W,13,5):
            spec_w = parent+(fw,)
            present = developed(spec_w,(*centers,W))
            if present is None:
                stats[f"{fw[0]} overlap"] += 1
                continue
            faces_w, front_w, bad_w = present
            stats[f"{fw[0]} packed"] += 1
            direct = fw[0] == "P0D"
            assert pose(*fw)[1:3] == (S,T)
            assert (front_w[S],front_w[T]) == (
                (((13,4),),((15,6),)) if direct else (((13,3),),((14,7),)))
            if not bad_w:
                stats[f"{fw[0]} eligible"] += 1
                trial.append(spec_w)
            retained.setdefault(fw[0], witness(spec_w,(*centers,W),front_w))
            assert direct or (S,13,3) in bad_w
            # Close T in both hands and inspect the two ends of the filler.
            for ft in options(T,*front_w[T][0]):
                spec_t = spec_w+(ft,)
                present_t = developed(spec_t,(*centers,W,T))
                if present_t is None:
                    stats[f"{fw[0]} T overlap"] += 1
                    continue
                faces_t, front_t, bad_t = present_t
                stats[f"{fw[0]} T packed"] += 1
                if not bad_t:
                    stats[f"{fw[0]} T eligible"] += 1
                    trial.append(spec_t)
                retained.setdefault(f"{fw[0]} T",witness(spec_t,(*centers,W,T),front_t))
                if direct:
                    # For the viable corner at S test its compulsory
                    # fills also after a concurrent closure at T.
                    assert front_t[S] == ((13,4),)
                    for fs in options(S,13,4):
                        combined = spec_t+(fs,)
                        cross = developed(combined,(*centers,W,T,S))
                        stats["eleven packed" if cross else "eleven overlap"] += 1
                        if cross:
                            assert cross[2]
            if not direct:
                continue
            for fs in options(S,13,4):
                child = spec_w+(fs,)
                final = developed(child,(*centers,W,S))
                if final is None:
                    stats[f"{fs[0]} overlap"] += 1
                    continue
                final_faces, final_front, final_bad = final
                stats[f"{fs[0]} packed"] += 1
                p = S+b*z**13 if fs[0]=="Q4D" else S+b*z**17
                terminal = (p,13 if fs[0]=="Q4D" else 16,1)
                assert terminal in final_bad
                ends = tuple(pose(*fs)[1:3])
                stats[f"{fs[0]} end widths {[(h,w) for q in ends for h,w in final_front[q]]}"] += 1
                example = witness(child,(*centers,W,S),final_front)
                example["terminal"] = [encode(p),terminal[1],terminal[2]]
                example["filler_ends"] = [encode(q) for q in ends]
                retained.setdefault(fs[0],example)
    print("simultaneous", dict(stats), flush=True)
    return dict(stats), retained, trial

def main():
    print("SageMath",version,"a,e,x,y",a,e,x,y,flush=True)
    counts, witnesses, trials = simultaneous()
    with open(devnull,"w") as quiet, redirect_stdout(quiet):
        roots = g["census"]()
        remaining, positive, terminals, census = g["growth"](roots,4)
    print("geometry roots",len(roots),"growth",dict(census),"unresolved",len(remaining),flush=True)
    deepest = max(len(specs) for specs,_ in positive)
    deepest_patches = [(specs,closed) for specs,closed in positive if len(specs)==deepest]
    trials += [s for s,_ in deepest_patches]
    print("period trial patches",Counter(map(len,trials)),flush=True)
    with open(devnull,"w") as quiet, redirect_stdout(quiet):
        rank_two = g["periods"](trials)
    rank_one = old["strip_screen"](trials)
    print("period rank two",rank_two,flush=True)
    report = {
        "field":"z^8-z^6+z^4-z^2+1, z=exp(pi*i/10)",
        "coordinates":"rational coefficients in ascending powers of z",
        "disk_radius":"1/4000",
        "lengths":{k:[encode(K(v)) for v in ls] for k,ls in lengths.items()},
        "seed":witness(seed,centers[:4],frontier(tuple(map(polygon,seed)))),
        "simultaneous_counts":counts,
        "simultaneous_witnesses":witnesses,
        "geometric_growth":{str(k):v for k,v in census.items()},
        "geometric_frontier":[record(s,()) for s in remaining],
        "deepest_geometry":[record(s,(O,*c)) for s,c in deepest_patches],
        "screened_patches":[record(s,())["faces"] for s in trials],
        "period_screen":{"rank_two":dict(rank_two),"rank_one":dict(rank_one)},
    }
    assert not remaining
    if len(sys.argv)>1:
        with Path(sys.argv[1]).open("x") as out:
            json.dump(report,out,indent=2)
            out.write("\n")

if __name__=="__main__":
    main()
