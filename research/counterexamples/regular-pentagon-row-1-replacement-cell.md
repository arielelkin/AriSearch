# Row-1 regular pentagon and hexagon admit a mixed translation cell

**Certified finite witness.** The row-1 metric admits a doubly periodic
tiling using two regular pentagons and two hexagons per cell. It contains
the locked side-3 replacement seed. The unrestricted convex-pair
problem remains unresolved.

Write (z=e^{pi i/10}) and identify the plane with the complex
numbers. In positive boundary order the unit regular pentagon is
[
 P=(0,1,1+z^4,z^2+z^6,z^6).
]
The six vertices of (Q), with indices beginning at zero, are
[
 left(0,1,rac{8-z^2+4z^4-2z^6}{5},
 rac{-2+9z^2+4z^4+3z^6}{5},
 rac{-2+4z^2+4z^4+3z^6}{5},
 rac{-2+4z^2-z^4+3z^6}{5}ight).
]
Its successive directions are (z^h) for (h=0,1,6,12,14,15).
Its interior angles in units of 18° are ((5,9,5,4,8,9)), and its
lengths are ((1,B,C,1,1,B)) with distinct positive (1,B,C).
The (B,C) coefficients in the closure equation are
(z+z^{15},z^6), which are linearly independent over the reals.
Thus these coordinates give the metric in row 1 of the
[second-corona certificate](../certificates/regular-pentagon-three-length-second-coronas.json).

The cell representatives and basis are
[
 igl(P, 1+z^{18}(Q-Q_3), z^6P, -z^2+z^8Qigr),
 qquad
 U=-2+2z^2-2z^4+3z^6,quad V=rac{-2-11z^2-z^4-7z^6}{5}.
]
The first three representatives are precisely the seed. The first
hexagon's side 3 runs from (1) to (0) against the root. The second
pentagon runs from (0) to (z^6) along its first side against the
root. The first hexagon's side 4 runs from (0) to (-z^2) against the
second pentagon, giving a third whole unit seam.

The independent replay reconstructs the native convex polygons from
the listed coordinates and checks the four representatives and both
observed same-orientation displacements. In lattice coordinates,
positive interior intersection is possible only if the two closed
coordinate boxes meet. For each of the 16 ordered representative pairs
it enumerates all integer shifts passing that bound, omitting only the
identical representative at shift zero. All 26 remaining shifts pass
exact separating-axis checks. The sum of the four native areas equals
the exact lattice covolume
[
 left|operatorname{Im}(overline U V)ight|
 = rac{-56z^7+37z^5-18z^3+74z}{10}.
]
The translated family is locally finite. On the quotient torus its
images have disjoint interiors and total area equal to the torus area.
Any uncovered point would belong to an open complement of positive
area, since the finite union on the torus is closed. This proves
coverage and separation in the plane.

The initial exact fan search reached an 11-tile patch in 10 visited
nodes, under limits of 80 nodes and 25 tiles. It permits either
handedness and permits straight contributors, sampling one midpoint
per feasible slide interval while preserving the open interval status.
This particular witness uses only anchored corners. The independent
replay checks 22 exposed boundary intervals, none meeting any seed
tile, and all 12 patch vertices on the seed have complete incident
sectors. This includes the four distinct seam endpoints. The four
representatives above are indices 0 through 3 in that patch. Ten of
the 11 patch tiles belong to the verified periodic family. Patch
index 5 has a different hexagon orientation and lies outside that
family. The verified periodic tiling therefore extends the locked
three-tile seed. The complete 11-tile witness certifies burial.

The essential period attack ranks observed same-oriented
displacements up to sign and considers unordered pairs of independent
directions. The first basis tested has the exact area of 2P+2Q.
After quotienting translated copies, the first seed-containing subset
of that inventory passes the exact cell test. Both the boundary audit
and the native cell audit are independent of the fan and folding
search implementations.

Replay with SageMath 10.9 and Python 3.12.16 in the repository
environment. The first two commands regenerate the certificate.

```sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/regular-pentagon-row-1-replacement.py --budget 80 --tile-cap 25 --slides
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/regular-pentagon-row-1-replacement-periods.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/regular-pentagon-row-1-replacement-check.py
```

[Exact patch and basis](../certificates/regular-pentagon-row-1-replacement.json)
· [Independent replay](../reviews/regular-pentagon-row-1-replacement-check.py)
