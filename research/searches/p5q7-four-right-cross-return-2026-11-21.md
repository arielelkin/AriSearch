# Two-axis four-right crosses with forced return contacts

This design excludes T-junctions and uses four right P corners to
create a center with two orthogonal contact axes. The successive
gates below test the native endpoint returns at the other ends
of those contacts. They culminate in an exact cross-index fixture
whose same-species chains would force a period in every tiling.

## Common no-T gate and two incidence failures

Use tiles whose only right corner is P's, whose native angles are
all at least 90°, and whose two right arms have common length a.
Assume no native trivalent star contains that right corner, and no
native side has length 2a. An interior flat host needs two right
corners. Two distinct splits on the same side would make the
intervening opposing tile use two right corners. At an obtuse
host endpoint an opposing side cannot overrun: its flat angle
and the obtuse corner leave less than 90°. A host with two such
ends therefore needs exact length 2a. A host incident with a
right corner has length a, and its obtuse endpoint alone requires
a whole receiving arm of length a, leaving no proper split.
Thus a T cannot occur. A positive-length overlap of two native
sides other than a full match would put one native endpoint in
the other side's interior. At that point a flat sector leaves
180° for the other tiles, and a genuine corner cannot occupy
it alone. The only possible subdivision is two right corners,
already excluded. Contacts are therefore edge-to-edge and
every P right corner is in a four-P cross. Only P possesses
right corners.

For square windows of side R, all counts below have an O(R)
boundary error from fixed tile diameters and positive inradii.
Writing v3 and v4 for the trivalent and four-right vertex counts,
the corner and angle sums are

```text
sum n_i = 3v3+4v4+O(R)
sum(n_i−2) = 2(v3+v4)+O(R).
```

Thus `sum(6−n_i)=2v4+O(R)` and `p=4v4+O(R)`.
The first exact metric used P angles (90,105,110,110,125)
and Q angles (150,130,110,110,110,110). The
[exact Sage check](p5q7-four-right-cross-return-2026-11-21.sage)
verifies positive closure, the no-2a condition and absence of a
right trivalent star. P5/Q6 gives p=2v4+O(R), contradicting
positive area density because p=O(R) and Q has no monohedral
corner star. The Q7 repair (150,130,110,127.5,127.5,127.5,127.5)
changes the required ratio to p=2q+O(R). But Q150 needs two
P105 corners and the four Q127.5 corners need two further
P105 corners per Q. Only p P105 corners are available, so the
Q7 angle repair fails before metric search.

## Link the port and its residual return before choosing lengths

A more targeted palette P=(90,107,110,120,113) and
Q=(146,118,134,122,140,118,122) has all the necessary native
angle stars. All P110 corners must belong to 110+110+140, consuming
all but O(R) Q140 corners. In particular mixed 107+113+140
arms of right crosses have count O(R). The unmixed crosses
each have two 107+107 arms and two 113+113 arms, consuming
all but O(R) Q146 and Q134 corners. Likewise all P120 corners
are consumed in 118+120+122 up to O(R).

Every 110+110+140 star requires a PP seam from the unique
P110 corners. With the displayed native order their opposite
ends are 107, 120, or one of each. Two 107 corners require
a new Q146 outside a cross arm, two 120 corners require a
P120-only star, and a mixed pair would need absent 133°. Each
permitted far star can receive at most three such seams.
The Ω(R²) required returns therefore cannot fit the
O(R) available residual stars. This is an obstruction to the
stated cyclic palette under the no-T hypotheses. A switching
design must budget the far ends of the residual PP seams as
well as the initial ports.

## A metric sign obstruction with two equal middle angles

Set P angles to `(90,A,B,B,C)` with `A+2B+C=450`.
Use Q angles `(U,E,W,F,G,G,F)` where
`U=360−2A, E=360−2B, W=360−2C, F+G=360−B`.
The exact closure test in this section assumes P side words
`(a,c,m,d,a)`, Q side words `(c,d,d,v,m,v,c)`,
each length positive, and all nonright angles strictly obtuse
and less than 180°. This topology allows the PP seam between
the two B corners to return to another E star at its far end.
At the Q v edges the intended opposite-species caps have
flanks (d,m) and (m,c).

Use native first heading 0 and put `θ = 135° + (A − C)/2`.
In the Q closure, the two v vectors are symmetric about the
middle side m. Resolving c, d and the resulting combined
middle vector in axes at (90°-A) and (180°-A) yields
`c/d = −sin(C) cot(θ)/sin(A)`.
In P's x+y component of closure, a cancels, the coefficient
of m is `−sin(θ) − cos(θ)`, and the other contribution,
divided by d, is

```text
sin(C) [ (−cot θ)(1−cot A) − (1−cot C) ].
```

If A<C then `θ < 135°`, `−cot(θ) < 1` and
(1-cot A<1-cot C), making both contributions negative.
For A>C both signs reverse. Either case requires m<0.
If A=C the two port angles coincide. This is a metric
obstruction to the specified native side aliases and Q order.

## Two split-middle-angle metrics

The repaired P angle word is `(90,110,116,113,111)`
and the side labels remain `(a,c,m,d,a)`. The Q side labels
are `(c,d,d,v,m,v,c)`. Set d=1. For either Q word below,
take the first heading 0, add the native exterior turns,
and solve the two joint vector closures for (a,c,m,v).
The Sage check uses the primitive 360th root of unity and
verifies distinct positive lengths and all strict support
inequalities.

| Q angle word | Approximate (a,c,m,v) | Allowed v pairing |
| --- | --- | --- |
| (140,131,138,123,124,121,123) | (1.16163,.992257,.816830,1.69578) | Same native index, ends reversed |
| (140,131,138,124,121,123,123) | (2.24811,.962421,2.36620,.220248) | Different native indices, ends preserved |

The literal swap (140,131,138,123,121,124,123) returns
negative a and m in exact closure. The second positive word
changes its outer angles so the cross-index seam uses
124+123+P113 on its (d,m) endpoint and
121+123+P116 on its (m,c) endpoint. The checker tries both
endpoint orders for every pairing of native v indices 3 and
5, testing both required angle and length flanks. In
particular, the first positive word's apparent cross-index
angle possibilities do not pass the metric flank test.

In the same-index family the retained map gives a connected
orientable flat torus on four P faces and two Q faces. It
has 17 matched seams and 11 vertex links, one four-right
and ten trivalent. The checker verifies length labels and
all 360° link sums, so the complete universal cover gives
a rank-two periodic tiling throughout this alias family.

In the cross-index fixture both species must occur. All
nontrivial permitted stars are

```text
110+110+140, 111+111+138, 113+116+131, 113+123+124, 116+121+123.
```

At a four-P cross, each arm pairs like native endpoints, because
the 110+111 mixed arm needs absent 139°. The 110 arms are
opposite and the 111 arms are opposite. In one cross placement, the
checker obtains two distinct Q cap poses in each of four
directions and verifies all 16 simultaneous eight-tile
patches. These are positive local geometries.

## Small translation quotient gate

The native v sides of the cross-index Q must pair opposite
orientation signs. Thus two Q copies in a six-face quotient
would have opposite signs. The required P–P m seam joins two
P copies of the same sign, because its two distinct angle
endpoints must be reversed. Each of its endpoint Q131
corners attaches to both those P copies by c and d with
opposite sign, so both Q signs would need to agree.

For eight P and four Q faces, the
[exact finite gate](p5q7-cross-index-12-face-gate-2026-11-21.py)
normalizes two four-P crosses and two Q faces of each sign.
It tries both assignments of the Q port roles to the native
P orientations by permuting Q faces independently at the
110 and 111 arms. The resulting Q131 corners prescribe the
P–P m pairings. It requires two endpoint demands per seam,
with separate faces and no reused P dart. It then tries all
remaining sign-compatible P–Q m and cross-index Q–Q v
seams. All 128 complete forced-role maps fail connectivity
or a 360° corner link. This excludes the stated 12-face
translation quotient under these forced native roles.
It would be insufficient on its own to establish nonperiodicity
or plane existence.

## Deterministic Q chains force a period if there is a tiling

Let g be the unique reflected relative placement of Q across
its native v side 3, sending the neighbor's side 5 to it
with like native endpoints. Full-side contact follows from
the no-T gate above. The exact lengths are distinct across
labels, and only Q has length v. The third tile at a v seam
endpoint is P because the angle census has no Q-only star.
The exact angle-and-flank test for both endpoint orders then
leaves only the stated side 3–side 5 rule. The tested endpoint
order preserves the native indices and reverses the sign of
the relative placement. Across side 5 that placement is
(g^{-1}). On following the unused v edge at each step from
a fixed pose, its Q-only component is therefore a chain
generated by powers of g. Since g reverses orientation, its
linear part is a reflection, and (g^2) is a translation.
If it were the identity, the same two Q copies
would share both nonparallel v edges. The intersection of
two interior-disjoint convex polygons cannot contain two
nonparallel segments, so this is impossible in a tiling.
The translation is nonzero.

Choose within each Q a broken line through an interior
point from the midpoint of its incoming v seam to the
midpoint of its outgoing v seam. These paths concatenate
to a proper embedded line in a bounded strip parallel to
(g^2). Different chains are disjoint, including their
seam midpoints. Two nonparallel such lines cannot be
disjoint. In coordinates along the first strip, truncate
the second between sufficiently high and low horizontal
lines. Take a rectangle wide enough to contain that
portion, with the first strip between its upper and lower
edges. The first chain supplies a left-to-right arc.
The second supplies a bottom-to-top arc, so they must
intersect by planar separation.

All chains are parallel, and the step length of (g^2)
is congruence invariant. Either sign of the chain translation
maps each chain onto itself, advancing or retreating two tiles.
One common translation therefore permutes all Q copies.
Every P side c must contact Q. A P–P matching of the c
sides with opposite native ends needs absent 134°, while
matching like native ends needs absent 128° at the two
116° corners. Both native Q c sides, indices 0 and 6,
end at Q140 on one end. The only Q140 star contains two
P110 corners. Its c neighbor must thus use the unique P
side c, from P110 to P116, in that endpoint alignment.
The exterior half-plane of the posed Q fixes which side
of the c segment contains P's interior. Two endpoint
images and this half-plane select one Euclidean placement,
whether the given Q was reflected or rotated. Hence the
common Q translation also permutes the P copies, giving a
period of the entire tiling.

This excludes aperiodicity for the cross-index fixture
conditional on any plane extension. A final finite extension
test imposes a common Q-chain axis and follows one shared Q
between its 110-port cross and its 111-port cross. The common
axis selects one cap pose at each arm. The exact checker
verifies the translated second cross shares two Q copies
with the first patch and that all 14 distinct tiles have
disjoint interiors. The tested center offset is parallel to
the Q-chain period and an exact rational multiple of it.
Plane existence remains unproved. A future directed-port design must
avoid a degree-two exclusive component with one fixed
continuation isometry. Finite same-species components,
or actual branching with nonidentical continuations whose
allowed sequences are coupled across components, are
material changes to this obstruction.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-four-right-cross-return-2026-11-21.sage
mise exec -- conda run --no-capture-output -n arisearch python research/searches/p5q7-cross-index-12-face-gate-2026-11-21.py
```
