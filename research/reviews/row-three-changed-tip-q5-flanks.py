"""Directed-length obstruction for the locked changed-tip sample."""

from collections import Counter
from functools import cache
from itertools import product

from sage.all import AA, QQ, CyclotomicField
from sage.version import version

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**-2
a, u, v = 1+z**11+z**17, z**4+z**18, z**8
den = u*v.conjugate()-u.conjugate()*v
b = (a.conjugate()*v-a*v.conjugate())/den
g = (a*u.conjugate()-a.conjugate()*u)/den
t = QQ(1001)/1000
headings = {"P": (0,4,8,12,16), "Q": (0,4,8,11,17,18)}
metric = {"P": (1,t,g,1+(t-g)/phi,g+(t-1)/phi), "Q": (1,b,g,1,1,b)}
angles = {kind: tuple(10-(h-word[i-1]) % 20 for i,h in enumerate(word))
          for kind, word in headings.items()}
assert angles == {"P": (6,)*5, "Q": (8,6,6,7,4,9)}
lengths = {kind: tuple(map(AA, sides)) for kind,sides in metric.items()}
corners = {}
for kind, word in angles.items():
    for index, size in enumerate(word):
        corners.setdefault(size, []).extend((kind,index,step) for step in (1,-1))


@cache
def fans(size):
    if size == 0:
        return ((),)
    return tuple((head,)+tail for head in (*corners, 10) if head <= size
                 for tail in fans(size-head))


def flank(corner, outgoing):
    kind, index, step = corner
    if not outgoing:
        step = -step
    end = (index+step) % len(angles[kind])
    edge = index if step == 1 else end
    return lengths[kind][edge], (kind,end,step)


def angle(corner):
    kind, index, _ = corner
    return angles[kind][index]


def meet(left, right):
    a, left_end = left
    b, right_end = right
    if a < b:
        return 10-angle(left_end), flank(left_end,True), (b-a,right_end)
    if a > b:
        return 10-angle(right_end), (a-b,left_end), flank(right_end,True)
    return 20-angle(left_end)-angle(right_end), flank(left_end,True), flank(right_end,True)


def label(corner):
    kind, index, step = corner
    return f"{kind}{index}{'D' if step == 1 else 'R'}"


def main():
    for kind, word in headings.items():
        assert min(lengths[kind]) > 0
        assert sum(side*z**heading for side,heading in zip(metric[kind],word)) == 0
    assert den and b == b.conjugate() and g == g.conjugate()
    assert 0 < lengths["Q"][1] < 1 < lengths["Q"][2]
    print("SageMath", version, "b", b, "g", g)
    assert set(fans(11)) == {(4,7), (7,4)}
    assert not any(6*m+10*n == 20 for m in range(1,4) for n in range(3))
    host = ("Q",5,1)
    counts = Counter()
    for word in sorted(fans(11)):
        for complement in product(*(corners[size] for size in word)):
            star = (host, *complement)
            pairs = tuple((flank(a,False),flank(b,True))
                          for a,b in zip(star,star[1:]+star[:1]))
            joints = tuple(meet(*pair) for pair in pairs)
            comparisons = tuple((a[0]-b[0]).sign() for a,b in pairs)
            gaps = tuple(s[0] for s in joints)
            assert comparisons[-1] == 1 and gaps[-1] == 2 and not fans(gaps[-1])
            print(tuple(map(label,star)), comparisons, gaps)
            counts[not all(fans(size) for size in gaps)] += 1
    assert counts == {True: 8}
    print("eight first-endpoint exclusions")


if __name__ == "__main__":
    main()
