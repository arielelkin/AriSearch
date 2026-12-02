"""Verify the symbolic radius-two obstruction for all resonant angle profiles."""
import importlib.util
import json
from itertools import combinations, permutations, product
from pathlib import Path

import z3

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('resonant', HERE/'resonant-hexagon-corona-2026-12-01.py')
resonant = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resonant)


def check_torus(angles, hnf, equal_pairs):
    # Use different identifiers for unconstrained components, so a valid quotient
    # will survive any assignment of actual lengths respecting these equalities.
    labels = list(range(12))
    for i, j in equal_pairs:
        old, new = labels[i], labels[j]
        labels = [new if x == old else x for x in labels]
    honeycomb = resonant.Honeycomb(*angles, labels[:6], labels[6:])
    assert honeycomb.solve(hnf=hnf) is not None


def alternating_closure(labels):
    def all_equal(a,b,c):
        return z3.And(a==b, b==c)
    def repeated(triple):
        return z3.Or([a==b for a,b in combinations(triple,2)])
    even, odd = labels[::2], labels[1::2]
    return z3.And(all_equal(*even) == all_equal(*odd),
                  z3.Implies(z3.And(repeated(even),repeated(odd)), all_equal(*even)))


def excludes_corona(row):
    angles = row['angles']
    solver = z3.Solver()
    solver.set(timeout=90000)
    lengths = z3.Ints(' '.join(f'l{i}' for i in range(12)))
    # Labels occur only in equalities. Any equivalence relation has integer names.
    if all(all(w[i] == -w[(i+1)%6] for i in range(6)) for w in angles):
        for labels in (lengths[:6],lengths[6:]):
            solver.add(alternating_closure(labels))
    for witness in row['torus_seams']:
        pairs = witness['equal_pairs']
        check_torus(angles, witness['hnf'], pairs)
        solver.add(z3.Or([lengths[i]!=lengths[j] for i,j in pairs]))

    # Convert B offsets to the same endpoint-sign convention as A.
    words = (angles[0],[-i//2 for i in angles[1]])
    ports = [[resonant.ports(w,range(6*t,6*t+6),s) for s in range(12)]
             for t,w in enumerate(words)]
    coords = [(x,y) for x,y in product(range(-2,3), repeat=2) if abs(x+y)<=2]
    states = {p:[z3.Bool(f's{p}_{i}') for i in range(12)] for p in coords}
    for options in states.values():
        solver.add(z3.PbEq([(v,1) for v in options],1))
    solver.add(states[0,0][0])
    def species(p):
        return int((p[0]-p[1])%3 == 0)
    for p in coords:
        for k,(dx,dy) in enumerate(resonant.STEP[:3]):
            q = p[0]+dx,p[1]+dy
            if q not in states:
                continue
            for i,j in product(range(12), repeat=2):
                left,x,y = ports[species(p)][i][k]
                right,v,u = ports[species(q)][j][k+3]
                pair = z3.Or(z3.Not(states[p][i]),z3.Not(states[q][j]))
                solver.add(pair if (x,y)!=(u,v) else z3.Or(pair,lengths[left]==lengths[right]))
    status = solver.check()
    assert status == z3.unsat, (angles, status, solver.reason_unknown())
    return len(row['torus_seams'])


def main():
    rows = json.loads((HERE.parent/'certificates/resonant-hexagon-all-metrics-2026-12-01.json').read_text())
    words = sorted({min(x[i:]+x[:i] for x in (w,w[::-1]) for i in range(6))
                    for w in permutations([-1,-1,-1,1,1,1])})
    expected = [(a,tuple(2*i for i in b)) for a,b in product(words, repeat=2)]
    assert [tuple(map(tuple,row['angles'])) for row in rows] == expected
    for row in rows:
        print(row['angles'], 'verified torus seam sets', excludes_corona(row), flush=True)


if __name__ == '__main__':
    main()
