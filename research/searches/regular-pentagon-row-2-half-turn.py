"""Exact vertex-difference lattice search for the six row-2 half-turn motifs."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
geom = runpy.run_path(str(HERE / 'regular-pentagon-three-length-crown-periods.py'))
g, K, z, AA = (geom[k] for k in ('g', 'K', 'z', 'AA'))
area, cross, disjoint, verify_cell = (
    geom[k] for k in ('area', 'cross', 'disjoint', 'verify_cell'))
CERT = HERE.parent / 'certificates' / 'regular-pentagon-row-2-half-turn.json'


def coeff(x):
    return [str(c) for c in x.list()]


def bases(motif, target):
    points = tuple(sorted({w for p in motif for w in p}, key=coeff))
    shifts = sorted({min(a-b, b-a, key=coeff) for a,b in combinations(points,2)}, key=coeff)
    record = {'vertices': len(points), 'unoriented_differences': len(shifts),
              'bases_tested': 0, 'area_matches': 0}
    embedded = {d: g['embedded'](d) for d in shifts}
    target_box = g['embedded'](target).real()
    for u,v in combinations(shifts,2):
        record['bases_tested'] += 1
        box = (embedded[u].conjugate()*embedded[v]).imag()
        if not (box.overlaps(target_box) or (-box).overlaps(target_box)):
            continue
        if cross(u,v) not in (target,-target):
            continue
        record['area_matches'] += 1
        if verify_cell(motif,u,v):
            record['basis'] = [coeff(u),coeff(v)]
            break
    return record


def search():
    crown = g['Crown'](2)
    P, native_Q = crown.native
    h = next(i for i in range(20) if z**i*(native_Q[4]-native_Q[3]) == -1)
    Q = tuple(1+z**h*(w-native_Q[3]) for w in native_Q)
    P1 = tuple(P[1]+P[2]-w for w in P)
    assert Q[3:5] == (P[1],P[0])
    assert P1[1:3] == (P[2],P[1])
    seed = (P,Q,P1)
    assert all(disjoint(a,b) for a,b in combinations(seed,2))
    target = 2*(area(P)+area(Q))
    report = {'row': 2, 'q_rotation': h, 'native_Q': list(map(coeff,native_Q)),
              'native_areas': [coeff(area(p)) for p in crown.native],
              'target_area': coeff(target), 'placements': []}
    for i in range(6):
        Q1 = tuple(Q[i]+Q[(i+1)%6]-w for w in Q)
        motif = seed+(Q1,)
        record = {'edge': i}
        hits = [j for j,p in enumerate(seed) if not disjoint(p,Q1)]
        if hits:
            record['overlaps'] = hits
        else:
            record.update(bases(motif,target))
            if 'basis' not in record:
                _, gaps, _ = g['incidence'](motif)
                record['empty_compulsory_fans'] = [
                    [coeff(v),h,w,list(label)] for v,h,w,label in gaps
                    if crown.forced(w) and next(crown.fans(list(motif),(v,h,w,label)),None) is None]
        report['placements'].append(record)
        print(record,flush=True)
        if 'basis' in record:
            break
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-certificate', action='store_true')
    if parser.parse_args().write_certificate:
        report = search()
        with CERT.open('x') as out:
            json.dump(report,out,indent=2)
            out.write('\n')
    else:
        assert search() == json.loads(CERT.read_text())
