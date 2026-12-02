"""Race exact finite patch growth against bounded periodicity searches in two rounds."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from .smith_angles import screen_angles
from .smith_generate import generate_candidates
from .smith_growth import _edges, _line, _distance_squared, grow_patches, verify_patch


def analyze(attempt):
    """Describe side contacts and complete one- and two-shell neighborhoods."""
    tiles = attempt["placements"]
    lines = defaultdict(list)
    for i, placement in enumerate(tiles):
        poly = tuple(tuple(map(Fraction, p)) for p in placement["polygon"])
        for a, b in _edges(poly):
            line, u, v = _line(a, b)
            lines[line].append((i, min(u, v), max(u, v)))
    contacts = [[] for _ in tiles]
    for edges in lines.values():
        for k, (i, a, b) in enumerate(edges):
            for j, c, d in edges[:k]:
                length = min(b, d) - max(a, c)
                if length > 0 and i != j:
                    fractions = (length/(b-a), length/(d-c))
                    contacts[i].append((j, *fractions))
                    contacts[j].append((i, *reversed(fractions)))
    species = [t["tile"] for t in tiles]
    def contact(i, j, f, g):
        return (species[i], species[j], f == 1, g == 1)
    profile = sorted({contact(i, j, f, g) for i, row in enumerate(contacts) for j, f, g in row})
    interior = set(range(len(tiles))) - {e["placement"] for e in attempt["exposed_segments"]}
    polygons = [tuple(tuple(map(Fraction, p)) for p in t["polygon"]) for t in tiles]
    segments = [tuple(tuple(map(Fraction, p)) for p in edge["edge"])
                for edge in attempt["exposed_segments"]]
    interior = {i for i in interior
                if all(_distance_squared(p, a, b, 1) != 0
                       for p in polygons[i] for a, b in segments)
                and all(_distance_squared(a, p, q, 1) != 0
                        for segment in segments for a in segment for p, q in _edges(polygons[i]))}
    shells = []
    groups = [{i} for i in range(len(tiles))]
    for _ in range(2):
        groups = [g | {j for i in g for j, _, _ in contacts[i]} for g in groups]
        signatures = defaultdict(list)
        for i in sorted(interior):
            signatures[cluster_key(i, groups[i], polygons, species)].append(i)
        shells.append(signatures)
        interior = {i for i in interior if all(j in interior for j, _, _ in contacts[i])}
    return profile, shells


def cluster_key(center, group, polygons, species):
    """Rigid-motion/reflection invariant, rooted at one tile (Cartesian frame)."""
    native = polygons[center]
    candidates = []
    for i, origin in enumerate(native):
        # Consider both traversals and orient the center polygon consistently.
        for step in (1, -1):
            end = native[(i+step) % len(native)]
            dx, dy = end[0]-origin[0], end[1]-origin[1]
            norm = dx*dx+dy*dy
            bodies = []
            for j in group:
                points = []
                for a, b in polygons[j]:
                    x, y = a-origin[0], b-origin[1]
                    points.append(((x*dx+y*dy)/norm, step*(y*dx-x*dy)/norm))
                bodies.append((j == center, species[j], sorted(points)))
            candidates.append((norm, sorted(bodies)))
    return sha256(repr(min(candidates)).encode()).hexdigest()[:20]


def summarize(growth):
    occurrences = [defaultdict(list), defaultdict(list)]
    profile = set()
    for attempt in growth["attempts"]:
        observed, shells = analyze(attempt)
        profile.update(observed)
        for counter, labels in zip(occurrences, shells):
            for signature, centers in labels.items():
                counter[signature].append([attempt["attempt"], centers, attempt["random_seed"]])
    best = growth["best"]
    return {"depth_squared": best["depth_squared"], "best_attempt": best["attempt"],
            "contact_profile": sorted(profile),
            "recurrent_signatures": [{k: hits for k, hits in c.items() if len({h[2] for h in hits}) >= 2} for c in occurrences]}


def trial(candidate, round_number):
    from .smith_period import hunt_periods
    budget = (10, 4, 8, 24) if round_number == 1 else (22, 6, 32, 96)
    tiles, attempts, index, domains = budget
    with ProcessPoolExecutor(max_workers=1) as pool:
        future = pool.submit(hunt_periods, candidate, max_index=index, max_hnf=domains)
        growth = grow_patches(candidate["polygons"], frame=candidate["frame"],
                              seed_patches=candidate["motifs"], attempts=attempts, max_tiles=tiles,
                              random_seed=2026+100*round_number, edge_budget=5)
        if round_number == 2:
            beam = grow_patches(candidate["polygons"], frame=candidate["frame"], seed_patches=candidate["motifs"],
                                attempts=attempts, max_tiles=tiles, random_seed=2026+100*round_number,
                                edge_budget=5, strategy="beam", node_budget=240, beam_width=6)
            for attempt in beam["attempts"]:
                attempt["attempt"] += attempts
            growth["attempts"].extend(beam["attempts"])
            growth["best"] = max(growth["attempts"], key=lambda a: (
                Fraction(a["depth_squared"]), a["seed_depth"], a["tile_count"]))
            growth["beam_budget_per_attempt"] = {"nodes": 240, "width": 6}
        period = future.result()
    for attempt in growth["attempts"]:
        seed = verify_patch(candidate["polygons"], attempt["placements"][:1], frame="cartesian")
        attempt["seed_alone_depth_squared"] = seed["depth_squared"]
    summary = summarize(growth)
    summary["common_start_depth_squared"] = str(max(Fraction(a["depth_squared"]) for a in growth["attempts"][:2]))
    growth.pop("best")
    return {"round": round_number, "attempts_per_strategy": attempts, "period_max_index": index,
            "period_max_hnf": domains, "growth": growth, "period": period, **summary}


def score(row):
    return (Fraction(row["depth_squared"]), *(len(s) for s in reversed(row["recurrent_signatures"])))


def promote(records, limit):
    pool = [c for c in records if len(c["angles"]["remaining_species"]) == 2
            and c["rounds"][0]["period"]["status"] != "PERIODIC_WITNESS"]
    pool.sort(key=lambda c: (Fraction(c["rounds"][0]["common_start_depth_squared"]), score(c["rounds"][0])), reverse=True)
    chosen, seen = [], set()
    for c in pool:
        key = tuple(c["rounds"][0]["contact_profile"])
        if key not in seen:
            chosen.append(c)
            seen.add(key)
            if len(chosen) == limit:
                return chosen
    return (chosen + [c for c in pool if c not in chosen])[:limit]


def write_gallery(records, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    fig, axes = plt.subplots((len(records)+1)//2, 2, figsize=(9, 2.8*((len(records)+1)//2)), squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for record, ax in zip(records, axes.flat):
        best = max(record["rounds"], key=score)
        patch = best["growth"]["attempts"][best["best_attempt"]]
        for t in patch["placements"]:
            coords = [[float(Fraction(v)) for v in p] for p in t["polygon"]]
            ax.add_patch(Polygon(coords, facecolor=("#83b8af", "#e7b379")[t["tile"]],
                                 edgecolor="#253e41", linewidth=.7))
        ax.scatter(*[float(Fraction(v)) for v in patch["seed_point"]], color="#912240", s=9)
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.set_title(f"{record['id']}  ·  depth {float(Fraction(best['depth_squared']))**.5:.3f}")
    fig.tight_layout()
    fig.savefig(out, dpi=120)
    plt.close(fig)


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    records = generate_candidates(seed=0)
    baseline = {r["id"] for r in records}
    screened = []
    for c in generate_candidates(seed=0, per_family=500, trials=30000):
        outcome = screen_angles(c["polygons"])
        both = len(outcome["remaining_species"]) == 2
        solo_excluded = [bool(r["excluded_species"]) for r in outcome["omissions"]]
        screened.append({"id": c["id"], "family": c["family"], "remaining": outcome["remaining_species"],
                         "status": outcome["status"], "solo_excluded": solo_excluded})
        if both and all(solo_excluded) and c["id"] not in baseline:
            records.append(c)
    (out/"angle-screen.json").write_text(json.dumps(screened, separators=(",", ":"))+"\n")
    for c in records:
        print("Initial", c["id"], flush=True)
        c["angles"] = screen_angles(c["polygons"])
        c["rounds"] = [trial(c, 1)]
    for c in promote(records, 2):
        print("Promoted", c["id"], flush=True)
        c["rounds"].append(trial(c, 2))
    (out/"candidates.json").write_text(json.dumps(records, separators=(",", ":"))+"\n")
    write_gallery(records, out/"patches.png")


def controls(out):
    from .smith_blind import calibrate, write_gallery as draw_controls
    from .smith_period import calibrate_eight_face
    out.mkdir(parents=True, exist_ok=False)
    rows = calibrate()
    (out/"blind.json").write_text(json.dumps(rows, separators=(",", ":"))+"\n")
    draw_controls(rows, out/"blind-patches.png")
    (out/"eight-face-controls.json").write_text(json.dumps(calibrate_eight_face(), separators=(",", ":"))+"\n")
    house = {"id": "house-control", "polygons": [
        ((-2,0), (2,0), (2,2), (0,3), (-2,2)), ((-1,0), (1,0), (1,1), (0,2), (-1,1))],
             "frame": "cartesian", "motifs": []}
    house["rounds"] = [trial(house, n) for n in (1, 2)]
    (out/"house-control.json").write_text(json.dumps(house, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--controls", action="store_true")
    args = parser.parse_args()
    (controls if args.controls else run)(args.output)
