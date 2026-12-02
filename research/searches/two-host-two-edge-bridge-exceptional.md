# Exceptional collinearity in the 165° two-host bridge

The nonautomatic domain of the [two-edge bridge template](two-host-two-edge-bridge.sage)
is empty. Every angularly facing pose already has collinearity by
pentagon closure. The experiment leaves strict metric feasibility and
packing open for the automatic poses outside the prior certified prefix.

## Facing rays

Angles and headings are in units of 15°. The root P has angle word
`(6,8,5,10,7)` and native headings `(0,4,11,13,18)`. Its P companions
are M at root vertex 0, anchored at M0, and N at root vertex 2, anchored
at N4. Pose `(r,s)` multiplies native coordinates by `z^r` with
`z = exp(πi/12)`, first conjugating them if `s = -1`. Each host has
positive orientation as in the original template. Its prescribed native
host edge is Q0 on the first host and one of Q2, Q3, Q4, Q5 on the second.

There are nine labelled P-seed choices before testing the short-seam gap.
Seven have a 90° gap at site 1. In all seven, site 1 is N0. Both possible
short-arm choices were generated. For site 2, a 90° gap forces the first
host's corner angle to be 18 minus the angle of the pentagon at that
vertex, and its first host edge fixes the direction of that corner.
Thus neither ray at site 2 depends on the other six Q angles.

| Host arm indices | M pose | N pose | First-seam variants | Site 2 | Site 1 boundary rays | Site 2 boundary rays | Facing ray from site 1 |
|---|---|---|---:|---|---|---|---|
| (4,0,2,3) | (18,+1) | (22,+1) | 2 | M1 | 16,22 | 16,22 | — |
| (4,4,2,3) | (0,−1) | (22,+1) | 1 | M4 | 16,22 | 17,23 | — |
| (4,0,1,3) | (18,+1) | (5,−1) | 1 | M1 | 5,11 | 16,22 | — |
| (0,4,2,3) | (6,+1) | (22,+1) | 2 | P1 | 16,22 | 22,4 | 16 |
| (0,0,2,3) | (12,−1) | (22,+1) | 1 | P1 | 16,22 | 22,4 | 16 |

The two facing P placements have three first-seam variants in total.
All use the same sites and facing ray. The checker generates the
rotations from both native companion arms, constructs corner sectors in
the two orientations, and tests both directions of each 90° wedge.
The facing test requires the two rays to differ by 12.

## Both native joins

Let $p_i$ be the root vertices and $l_i$ its side lengths, indexed
from zero. With $A=N_0$ the short tip and $B=p_1$ the first host
endpoint, the native side from $p_4$ to $p_0$ gives

$$
A=p_2+z^{22}z^{18}l_4=p_2+z^{16}l_4,\qquad B=p_2-z^4l_1.
$$

It follows that

$$
B-A=z^{16}(l_1-l_4)=-\tfrac12(l_1-l_4)(1+i\sqrt3).
$$

The two coordinates are proportional to the facing ray. Its
perpendicular projection vanishes using only the two P-closure
equalities. The prescribed short-arm inequality is $l_4<l_1$.

If the first and second bridge side lengths are $a$ and $b$, the
candidate split points are $A+z^{16}a$ and $B+z^4b$. Their
difference in both coordinates is $z^{16}(a+b-l_1+l_4)$.
The meeting equation is $a+b=l_1-l_4$, where one of $a,b$ is
$l_4$ and the other is the native Q edge length. Reversing the bridge
order gives the same meeting equation. The shared interior ray from the
split has heading 21 for P first and 23 for Q first. In each order the
105° and 75° sectors fill the bridge-side half-plane at the split.
The checker reconstructs both native side vectors and the other ray at
each split tip, including reflected attachments. The empty nonautomatic
domain precedes metric solving, seven-tile pair comparisons, endpoint
burial and period proposals.

## Exact finite replay

The Q word has a neighbouring 75° and 90° pair and five remaining
angles in units 5 through 11 with sum 49 and maximum 11. The checker
exhausts the 2,835 distinct labelled words. In the three facing
variants the counts of word and second-host-side pairs satisfying all
four host-flank angular filters are 716, 716 and 747. Reconstructing the
native bridge arms gives 2,200 angular attachments in each order.
For P first the reflection signs (P,Q) are (−,−) in 1,131 poses and
(−,+) in 1,069. For Q first they are (+,−) in 1,069 and (+,+) in
1,131. These are angular counts, with multiplicity across first-seam
variants. The parent catalogue independently reproduced those counts
and both projection rows on 12 representatives, one per first-seam
variant, order and allowed reflection pair.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/two-host-two-edge-bridge-exceptional.py
```

The standalone audit computes in the 24th cyclotomic field. This
closes the exceptional slot across its full angular domain. The 266
prior 150° metric exclusions and the 70-system 165° prefix are
unchanged. Any future exceptional bridge in this mechanism needs a
changed incidence that can produce a facing displacement with a
nonzero perpendicular row modulo seed closure.
