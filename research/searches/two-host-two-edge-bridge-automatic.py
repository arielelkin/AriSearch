"""Finite exact metric experiment for the automatic 165° bridge."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import json
import runpy

import numpy as np
from scipy.optimize import linprog
from sage.all import AA, QQ, NumberField, PolynomialRing, matrix, vector

parent = runpy.run_path(str(Path(__file__).with_name("two-host-two-edge-bridge-exceptional.py")))
P, HP, heads, corner, gap, bridge_arms, seeds, words = (
    parent[name] for name in ("P_ANGLES", "P_HEADS", "heads", "corner", "gap",
                              "bridge_arms", "seeds", "words"))
x = PolynomialRing(QQ, "x").gen()
F = NumberField(x**4 - 10*x**2 + 1, "a", embedding=AA(2).sqrt() + AA(3).sqrt())
a = F.gen()
r2, r3 = (a - 1/a)/2, (a + 1/a)/2
cs, sn = (r2*r3+r2)/4, (r2*r3-r2)/4
U = [(F(1), F(0))]
for _ in range(23):
    c, s = U[-1]
    U.append((c*cs-s*sn, s*cs+c*sn))
assert U[6] == (0, 1) and U[16] == (-F(1)/2, -r3/2)
B = tuple(matrix.identity(F, 12).rows())
P_EQ = tuple(sum((U[d][k]*B[i] for i,d in enumerate(HP)), 0) for k in (0,1))
STRICT = (*B, B[1]-B[4])
OUT = Path("research/certificates/two-host-two-edge-bridge-automatic.json")


def catalogue():
    groups = defaultdict(list)
    for seed, aq, h in product(seeds(), words(), (2,3,4,5)):
        poses, arms, f0, f1, ends, right, start, seams, ga = seed
        if ga[1] != 6:
            continue
        t,v = ends[0]
        if aq[0] != 18-P[v]:
            continue
        hq = heads(aq)
        qposes = ((f0,1), ((f1-hq[h])%24,1))
        flanks = tuple(gap(corner(P, HP, poses[t], v),
                          corner(aq, hq, qposes[k//2], qv))
                       for k, ((t,v),qv) in enumerate(zip(ends,(0,1,h,h+1))))
        if any(g is None or not 5 <= g[1] <= 11 for g in flanks):
            continue
        gb = flanks[0]
        for d in (ga[0], (ga[0]+6)%24):
            if (d+12)%24 not in (gb[0],(gb[0]+6)%24):
                continue
            assert (arms[0],arms[2:],start,ends[0],seams,d) == (
                0,(2,3),(2,0),(0,1),(4,1),16)
            for pf in (True,False):
                dp,dq = (16,4) if pf else (4,16)
                for pa,qa in product(bridge_arms(P,HP,dp,pf,7),
                                     bridge_arms(aq,hq,dq,not pf,5)):
                    assert pa[2] == 4
                    groups[aq,h,qa[2],arms[1],right[0]].append((seed, qposes, pf, pa, qa))
    assert sum(map(len,groups.values())) == 4400
    return groups


def rows(key):
    aq,h,j,arm,right = key
    qeq = tuple(sum((U[d][k]*B[i+5] for i,d in enumerate(heads(aq))), 0)
                for k in (0,1))
    # These are separate rows even if two prescriptions have the same Q index.
    eq = P_EQ + qeq + (B[5]-B[0]-B[arm], B[5+h]-B[2]-B[3],
                       B[5+j]-B[1]+2*B[4])
    strict = STRICT
    if arm == 4:
        strict += ((B[0]-B[4]) if right == 0 else (B[4]-B[0]),)
    return eq, strict


def float_matrix(m):
    return np.array([[float(e) for e in row] for row in m], dtype=float)


def positive(eq, strict):
    """Return a checked primal or a normalized, checked infeasibility dual."""
    kernel = matrix(F, eq).right_kernel().basis_matrix()
    cone = matrix(F, strict) * kernel.transpose()
    bound = vector(F, [1]*len(strict))
    if kernel.nrows():
        c = float_matrix(cone)
        b = np.array(list(bound), dtype=float)
        trial = linprog(np.zeros(kernel.nrows()), A_ub=-c, b_ub=-b,
                        bounds=(None,None), method="highs")
        if trial.success:
            tight = [i for i,err in enumerate(trial.ineqlin.residual) if err < 1e-7]
            # Recover exact active constraints, setting free coordinates near
            # the scout. Their exact residuals decide acceptance.
            active = cone.matrix_from_rows(tight)
            pivots = active.pivots()
            free = [i for i in range(kernel.nrows()) if i not in pivots]
            sol = vector(F, [0]*kernel.nrows())
            for i in free:
                sol[i] = QQ(round(trial.x[i]*10**7))/10**7
            rhs = vector(F, [bound[i] for i in tight])-active*sol
            if tight:
                try:
                    for i,value in zip(pivots, active.matrix_from_columns(pivots).solve_right(rhs)):
                        sol[i] = value
                except ValueError:
                    pass
            if all(e >= b for e,b in zip(cone*sol,bound)):
                return "point", sol*kernel
            return "unresolved", None
    tests = cone.transpose().stack(matrix(F, [bound]))
    target = vector(F,[0]*kernel.nrows()+[1])
    dual = linprog(np.zeros(len(bound)), A_eq=float_matrix(tests),
                   b_eq=np.array(list(target),dtype=float), bounds=(0,None), method="highs")
    if dual.success:
        support = [i for i,w in enumerate(dual.x) if w > 1e-8]
        try:
            weights = tests.matrix_from_columns(support).solve_right(target)
        except ValueError:
            return "unresolved", None
        if min(weights) >= 0 and tests.matrix_from_columns(support)*weights == target:
            combo = weights*matrix(F, strict).matrix_from_rows(support)
            assert combo in matrix(F,eq).row_space()
            return "dual", tuple(zip(support,weights))
    return "unresolved", None


def encode(val):
    return [str(c) for c in F(val).list()]


def metric_sweep(groups):
    counts = Counter()
    witnesses = []
    feasible = []
    for key in sorted(groups):
        eq, strict = rows(key)
        status, result = positive(eq, strict)
        counts[status] += 1
        if status == "dual":
            witnesses.append((key, [(i,encode(v)) for i,v in result]))
        elif status == "point":
            feasible.append((key, result))
            if len(feasible) == 1:
                print("first positive", key, [float(v) for v in result], flush=True)
        else:
            print("unresolved metric", key, flush=True)
    print("metric systems", len(groups), dict(counts), "labelled", sum(map(len,groups.values())), flush=True)
    return witnesses, feasible


if __name__ == "__main__":
    groups = catalogue()
    print("group count",len(groups),"multiplicities",dict(Counter(map(len,groups.values()))),flush=True)
    duals, feasible = metric_sweep(groups)
    OUT.write_text(json.dumps({"metric_duals": duals,
                               "positive": [(key,list(map(encode,v))) for key,v in feasible]},
                              separators=(",",":"))+"\n")
