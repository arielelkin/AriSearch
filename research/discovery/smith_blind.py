"""Label-blind kite-mesh growth and period control. No substitutions or cluster labels."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from . import kite_grid as grid
from .screen import hnf_domains, periodic_placements, solve_exact_cover

CENTER = (0, 0, 0, 0)
RADII = (2, 4, 6, 8, 10, 12)
PERIOD_TILE_CAP = 12


def controls():
    source = Path(__file__).resolve().parents[1] / "certificates/hat-eight-kite-convex-cluster-gate.json"
    kites = json.loads(source.read_text())["kites"]
    lookup = {frozenset(grid.cell_polygon(cell)): cell for cell in grid.finite_cells(-5, 5, -5, 5)}
    hat = set()
    for kite in kites:
        points = []
        for (x, x_radical), (y_rational, y) in kite:
            assert Fraction(x_radical) == Fraction(y_rational) == 0
            x, y = Fraction(x), Fraction(y)
            points.append((3*(x+y), 3*y-x))
        hat.add(lookup[frozenset(points)])
    assert len(hat) == 8
    # Use every inequivalent one-kite deletion and a fixed hash sample of additions.
    masks = {grid.canonical_cells(hat): "Hat", grid.canonical_cells([CENTER]): "kite",
             grid.canonical_cells([(0, 0, 0, k) for k in range(3)]): "triangle"}
    for cell in sorted(hat):
        reduced = hat - {cell}
        reached = {min(reduced)}
        while (expanded := reached | {n for c in reached for n in grid.neighbors(c) if n in reduced}) != reached:
            reached = expanded
        if reached == reduced:
            masks[grid.canonical_cells(reduced)] = "one-kite deletion"
    added = {grid.canonical_cells(hat | {n}) for c in hat for n in grid.neighbors(c) if n not in hat}
    for mask in sorted(added, key=mask_id)[:3]:
        masks[mask] = "one-kite addition"
    return masks


def mask_id(mask):
    return sha256(json.dumps(sorted(mask)).encode()).hexdigest()[:12]


def intersecting_poses(mask, targets):
    poses = set()
    for oriented in grid.grid_orientations(mask):
        for i, j, face, corner in oriented:
            for a, b, f, k in targets:
                if (f, k) == (face, corner):
                    poses.add(tuple(sorted(grid.translate_cell(c, a-i, b-j) for c in oriented)))
    return [{"cells": p, "tile": "blind"} for p in sorted(poses)]


def norm(v):
    return v[0]**2 + 3*v[1]**2


def sub(a, b):
    return (a[0]-b[0], a[1]-b[1])


def clearance(cells, mask):
    outline = Counter(e for c in cells for e in grid.edges(grid.cell_polygon(c)))
    seed = tuple(Fraction(sum(p[i] for p in grid.cell_polygon(CENTER)), 4) for i in (0, 1))
    distances = []
    for (a, b), count in outline.items():
        if count == 1:
            u, v = sub(seed, a), sub(b, a)
            t = max(0, min(1, (u[0]*v[0]+3*u[1]*v[1])/norm(v)))
            distances.append(norm(sub(u, (t*v[0], t*v[1]))))
    vertices = {p for c in mask for p in grid.cell_polygon(c)}
    return min(distances) / max(norm(sub(p, q)) for p in vertices for q in vertices)


def evaluate(mask, radii=RADII):
    tile = {"id": "blind", "cells": sorted(mask)}
    periods, witness = [], None
    for hnf in hnf_domains(len(mask)*PERIOD_TILE_CAP//6):
        a, _, c = hnf
        targets = grid.finite_cells(0, a, 0, c)
        if len(targets) % len(mask):
            continue
        poses = periodic_placements([tile], hnf)
        result = solve_exact_cover(poses, targets, seconds=3, deterministic_time=.15)
        periods.append([hnf, result["status"]])
        if result["selected"]:
            chosen = [poses[i] for i in result["selected"]]
            assert Counter(c for p in chosen for c in p["wrapped_cells"]) == Counter(iter(targets))
            witness = {"hnf": hnf, "placements": [p["cells"] for p in chosen]}
            break
    targets = {CENTER}
    levels, best, depth = [], [], Fraction(0)
    for radius in range(1, max(radii)+1):
        targets |= {n for c in targets for n in grid.neighbors(c)}
        if radius not in radii:
            continue
        poses = intersecting_poses(mask, targets)
        result = solve_exact_cover(poses, targets, seconds=10, deterministic_time=.4)
        levels.append([radius, result["status"]])
        if result["status"] == "INFEASIBLE":
            break
        if result["selected"]:
            chosen = [poses[i]["cells"] for i in result["selected"]]
            cells = Counter(c for p in chosen for c in p)
            assert all(n == 1 for n in cells.values()) and targets <= cells.keys()
            d = clearance(cells, mask)
            if d > depth:
                depth, best = d, chosen
    return {"id": mask_id(mask), "mask": sorted(mask), "period_checks": periods,
            "period_witness": witness, "levels": levels, "depth_squared": str(depth), "patch": best}


def calibrate(radii=RADII):
    masks = controls()
    scored = [evaluate(mask, radii) for mask in sorted(masks, key=mask_id)]
    scored.sort(key=lambda r: (r["period_witness"] is None, Fraction(r["depth_squared"])), reverse=True)
    labels = {mask_id(mask): name for mask, name in masks.items()}
    for row in scored:
        row["revealed"] = labels[row["id"]]
    return scored


def write_gallery(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.collections import LineCollection
    from math import sqrt
    hat = next(r for r in rows if r["revealed"] == "Hat")
    lookalikes = [r for r in rows if r["revealed"] == "one-kite addition" and r["period_witness"]]
    shown = [hat] + sorted(lookalikes, key=lambda r: Fraction(r["depth_squared"]), reverse=True)[:2]
    fig, axes = plt.subplots(1, len(shown), figsize=(4*len(shown), 4.5), squeeze=False)
    for ax, row in zip(axes.flat, shown):
        polygons, fills, segments = [], [], []
        for i, placement in enumerate(row["patch"]):
            color = ("#ecd2a2", "#99c9bd", "#afc8da", "#d0bada")[i % 4]
            edge_counts = Counter()
            for cell in placement:
                poly = grid.cell_polygon(tuple(cell))
                edge_counts.update(grid.edges(poly))
                polygons.append([(x, sqrt(3)*y) for x, y in poly])
                fills.append(color)
            segments.extend([[(x, sqrt(3)*y) for x, y in e] for e, n in edge_counts.items() if n == 1])
        ax.add_collection(PolyCollection(polygons, facecolors=fills, edgecolors="face", linewidths=.2))
        ax.add_collection(LineCollection(segments, colors="#243b40", linewidths=.7))
        seed = [sum(p[i] for p in grid.cell_polygon(CENTER))/4 for i in (0, 1)]
        ax.plot(seed[0], sqrt(3)*seed[1], "o", color="#a4192f", markersize=4)
        ax.autoscale_view()
        ax.set_aspect("equal")
        ax.axis("off")
        name = "Hat" if row is hat else "One-kite addition"
        period = row["period_witness"]
        verdict = f"{len(period['placements'])}-tile period found" if period else "No period found within cap"
        depth = sqrt(float(Fraction(row["depth_squared"])))
        ax.set_title(f"{name} · depth {depth:.2f}\n{verdict}", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gallery", type=Path)
    args = parser.parse_args()
    rows = calibrate()
    if args.gallery:
        write_gallery(rows, args.gallery)
    print(json.dumps(rows, separators=(",", ":")))
