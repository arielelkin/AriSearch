# A directed-port P5/Q8 word still has a three-face periodic carrier

Date: 2026-11-21. Status: exact strict-convex realization and periodic torus
certificate. This closes one changed cyclic side-role family; it is not a
classification of P5/Q8 angle words.

## Angle and endpoint word

Use

```text
P angles: (100,110,110,110,110)
Q angles: (140,140,130,130,140,140,130,130)
```

All angles are strictly obtuse, so a plane tiling is edge-to-edge. The only
possible vertex sums are

```text
S = P110 + P110 + Q140
T = P100 + Q130 + Q130.
```

Corner counts give `p=2q`. The exact endpoint side-role cycles are

```text
S0: P110(s,c), P110(c,r), Q140(r,s)
S1: P110(t,a), P110(a,s), Q140(s,t)
T0: Q130(t,y), Q130(y,r), P100(r,t).
```

These endpoint roles suggest P-side and Q-side transitions, but their
2P+Q quotient already supplies a periodic escape.

## Distinct side aliases and exact realization

Set the side roles to

```text
P: (t,a,s,c,r)
Q: (s,t,y,r,s,t,y,r)
```

with `t=1`, `r=3`, `s=2`, and `y=4`. The exact closure equations give

```text
a = -z^11/3 - 2z^9/3 - z^7/3 + 2z^5/3 + 4z^3/3 + 2z/3
c =  5z^11/3 - 2z^9/3 - 7z^7/3 + 2z^5/3 + 4z^3/3 + 2z/3
z = exp(i*pi/18).
```

Numerically `a≈2.2397641` and `c≈0.8716835`; exact algebraic checks prove
all six lengths are positive and distinct. The P edge headings are
`(0,70,140,210,280)°`; Q headings are
`(0,40,90,140,180,220,270,320)°`. Exact vector closure and strict support
inequalities pass for both polygons. This deliberately breaks both old
aliases `P0=P4` and `P1=P3` (`t≠r`, `a≠c`).

## Three-face torus

Take faces `P0,P1,Q2`, all with their positive cyclic orientation. Pair darts
by side role as follows; every listed seam reverses the two face boundary
orientations.

| Role | Seam pairs |
| --- | --- |
| `t` | `P0.s0—Q2.s1`, `P1.s0—Q2.s5` |
| `r` | `P0.s4—Q2.s7`, `P1.s4—Q2.s3` |
| `s` | `P0.s2—Q2.s4`, `P1.s2—Q2.s0` |
| `a` | `P0.s1—P1.s1` |
| `c` | `P0.s3—P1.s3` |
| `y` | `Q2.s2—Q2.s6` |

All nine seams join equal exact lengths. The quotient has six vertex links:
four S-links `(110,110,140)` and two T-links `(100,130,130)`, each summing
exactly to 360 degrees. Its face graph is connected and its Euler
characteristic is `6−9+3=0`. The oriented flat quotient is a torus; its
universal cover gives a periodic plane tiling by this exact pair.

Thus splitting the old repeated side roles does not remove the periodic
carrier. The local endpoint word and its directed-port interpretation are
stopped. A new route needs a cross-port constraint that rules out this
three-face map and gives a global count or rank obstruction; no such
constraint emerged here.

## Replay

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q8-blocked-port-word-periodic-carrier-2026-11-21.sage
```
