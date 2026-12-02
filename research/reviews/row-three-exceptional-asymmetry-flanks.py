"""Independent length-and-angle census, allowing all straight-sector slides."""

from collections import Counter
from functools import cache
from itertools import product

from sage.all import AA, QQ, CyclotomicField

K = CyclotomicField(20)
z = K.gen()
phi = z**2 + z**-2
u, v = z**4+z**15, z**13


def c_at(g):
    a = 1+g*z**5+z**7
    return (a*u.conjugate()-a.conjugate()*u)/(u*v.conjugate()-u.conjugate()*v)


g = (1-c_at(0))/(c_at(1)-c_at(0))
b = -(1+g*z**5+z**7+v)/u
t = QQ(1001)/1000
d = (g-t)/phi
headings = {"P": (0,4,8,12,16), "Q": (0,4,5,7,13,15)}
lengths = {"P": (1,t,g,1-d,g+(t-1)/phi), "Q": (1,b,g,1,1,b)}
angles = {}
for kind, rays in headings.items():
    assert sum(length*z**h for length, h in zip(lengths[kind], rays)) == 0
    lengths[kind] = tuple(AA(x) for x in lengths[kind])
    assert min(lengths[kind]) > 0
    angles[kind] = tuple(10-(h-rays[i-1]) % 20 for i,h in enumerate(rays))
assert angles == {"P": (6,)*5, "Q": (5,6,9,8,4,8)}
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
    return lengths[kind][index if step == 1 else end], (kind,end,step)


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


def possible_after_fill(gap, left, right):
    for word in fans(gap):
        if 10 in word:
            return True  # Retain this branch for every possible slide.
        for fill in product(*(corners[size] for size in word)):
            exits = (left, *(flank(c,False) for c in fill))
            entries = (*(flank(c,True) for c in fill), right)
            if all(fans(meet(a,b)[0]) for a,b in zip(exits,entries)):
                return True
    return False


def main():
    assert c_at(g) == 1 and 0 < lengths["Q"][1] < 1
    assert set(fans(11)) == {(5,6), (6,5)}
    assert not any(6*m+10*n == 20 for m in range(1,4) for n in range(3))
    host = ("Q",2,1)
    outcomes, late = Counter(), []
    for order, corner, hand in product((False,True), corners[6], (1,-1)):
        q0 = ("Q",0,hand)
        star = (host,corner,q0) if order else (host,q0,corner)
        joints = tuple(meet(flank(a,False),flank(b,True))
                       for a,b in zip(star,star[1:]+star[:1]))
        gaps = tuple(j[0] for j in joints)
        if not all(map(fans,gaps)):
            outcomes["immediate"] += 1
            continue
        viable = tuple(possible_after_fill(*j) for j in joints)
        late.append((star,gaps,viable))
        outcomes["surviving" if all(viable) else "one required fill"] += 1
    assert outcomes == {"immediate": 46, "one required fill": 2}
    assert [row[0] for row in late] == [(host,("Q",0,-1),("P",2,-1)),
                                       (host,("Q",0,-1),("P",3,1))]
    assert all(gaps == (6,4,6) and viable == (True,False,True)
               for _,gaps,viable in late)
    # Both hands of Q4 have length one against the shorter reflected Q0 flank.
    for corner in corners[4]:
        assert flank(corner,True)[0] == 1
        assert meet(flank(("Q",1,-1),False),flank(corner,True))[0] == 1
    print(dict(outcomes), late)


if __name__ == "__main__":
    main()
