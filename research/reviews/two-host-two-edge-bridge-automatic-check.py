"""Solver-free cyclotomic replay of the automatic 165° metric certificates."""
from collections import Counter
from itertools import product
import json
from pathlib import Path

from sage.all import AA, QQ, CyclotomicField, matrix, vector

Z = CyclotomicField(24)
z = Z.gen()
vectors = tuple((w + w.conjugate(), (w-w.conjugate())/z**6) for w in (z**d for d in range(24)))
alpha = vectors[3][0] + vectors[2][0]
real_alpha = AA(2).sqrt() + AA(3).sqrt()
E = tuple(matrix.identity(Z,12).rows())
P_HEADS = (0,4,11,13,18)


def decode(poly, a):
    return sum(QQ(c)*a**i for i,c in enumerate(poly))


def headings(aq):
    return tuple((12*i-sum(aq[1:i+1])) % 24 for i in range(7))


def domain():
    aq_words = set()
    for j in range(7):
        for ordering in ((5,6),(6,5)):
            for slack in product(range(7),repeat=5):
                if sum(slack) != 6 or min(slack) != 0:
                    continue
                a = [None]*7
                a[j],a[(j+1)%7] = ordering
                for i,t in zip((i for i in range(7) if a[i] is None),slack):
                    a[i] = 11-t
                if a[0] == 10:
                    aq_words.add(tuple(a))
    for aq in sorted(aq_words):
        for h in (2,3,4,5):
            # In boundary units, P1, M's far endpoint, P3 and N3
            # contribute (8, 7 or 8, 10, 10), respectively.
            if not (5 <= 14-aq[h] <= 11 and 5 <= 14-aq[h+1] <= 11):
                continue
            for arm,right in ((0,0),(4,0),(4,1)):
                if not 5 <= 24-(8 if arm==0 else 7)-aq[1] <= 11:
                    continue
                for j in range(7):
                    if {aq[j],aq[(j+1)%7]} == {5,6}:
                        yield aq,h,j,arm,right


def system(key):
    aq,h,j,arm,right = key
    rows = []
    for offset,hs in ((0,P_HEADS),(5,headings(aq))):
        for k in range(2):
            rows.append(sum((vectors[d][k]*E[i+offset] for i,d in enumerate(hs)), 0))
    rows += [E[5]-E[0]-E[arm], E[5+h]-E[2]-E[3], E[5+j]-E[1]+2*E[4]]
    strict = [*E, E[1]-E[4]]
    if arm == 4:
        strict.append((E[0]-E[4])*(1 if right == 0 else -1))
    return rows, strict


def normalized(raw):
    aq,h,j,arm,right = raw
    return tuple(aq),h,j,arm,right


def main():
    data = json.loads(Path("research/certificates/two-host-two-edge-bridge-automatic.json").read_text())
    seen = set()
    assert alpha**4-10*alpha**2+1 == 0
    for raw, support in data["metric_duals"]:
        key = normalized(raw)
        assert key not in seen
        seen.add(key)
        eq,strict = system(key)
        w = [decode(poly,alpha) for _,poly in support]
        assert all(decode(poly,real_alpha) >= 0 for _,poly in support) and sum(w) == 1
        row = sum((v*strict[i] for v,(i,_) in zip(w,support)),vector(Z,12))
        # One elimination in the independently constructed complex field.
        assert row in matrix(Z,eq).row_space()
    for raw, vals in data["positive"]:
        key = normalized(raw)
        assert key not in seen
        seen.add(key)
        eq,strict = system(key)
        v = vector(Z,[decode(poly,alpha) for poly in vals])
        assert all(row*v == 0 for row in eq)
        for row in strict:
            # The rational order rows pair directly with the retained real lengths.
            assert sum(AA(QQ(c))*decode(poly,real_alpha) for c,poly in zip(row,vals)) > 0
    expected = set(domain())
    assert len(expected) == 2200
    assert seen == expected
    print("verified duals", len(data["metric_duals"]), "positive", len(data["positive"]),
          "uncertified", len(expected-seen), "by variant",dict(Counter((s[-2],s[-1]) for s in seen)),
          flush=True)


if __name__ == "__main__":
    main()
