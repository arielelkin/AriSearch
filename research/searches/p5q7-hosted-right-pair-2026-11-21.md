# A forced interior T-junction for an exact pentagon–heptagon pair

This design changes the trivalent incidence used in the
[equiangular singleton gate](equiangular-singleton-same-species-gate-2026-11-21.md).
It supplies exact atoms and a finite nonoverlapping patch. Plane extension
and aperiodic forcing are separate obligations.

## Exact atom definitions

Angles and edge headings are in degrees. Native side i runs from vertex
i to its successor. Set `u_t=exp(iπt/180)` and use origin zero for
each native polygon.

| Species | Angles | Edge headings | Edge lengths |
| --- | --- | --- | --- |
| P | 90,110,110,115,115 | 0,70,140,205,270 | a,1,1,1,b |
| Q | 90,130,130,130,140,140,140 | −10,40,90,140,180,220,260 | s,1,1,1,2a,1,t |

Define `a=−Re(u70+u140+u205)` and
`b=Im(u70+u140+u205)`. The last two free lengths are the
unique real solution of

```text
s u(-10) + t u260 = 2a − (u40 + u90 + u140 + u220).
```

The [exact checker](p5q7-hosted-right-pair-2026-11-21.sage) verifies
`1<t<b<a<2a<s`, vector closure, and strict supporting inequalities
using the primitive 72nd root of unity and exact real algebraic
arithmetic. Approximate lengths are a≈1.33033, b≈1.15986,
s≈3.65992 and t≈1.02279.

## Allowed angle sectors and forced host

All angles are at least 90°. At a proper interior subdivision
of the side of one tile, the host uses a straight 180° sector
and the opposing sectors must be two right corners. At a vertex
with no flat sector the allowed cases are the following triples
or four right corners.

```text
P110 + P110 + Q140
P115 + P115 + Q130
right + Q130 + Q140, with right either P90 or Q90
```

This gives a different incidence ratio. For counts p,q in a
large square of side R, the first two triple types each have
count p+O(R), and the third has count 3q−p+O(R). The right
corners available per window are p+q+O(R), so the remaining
right-corner budget is `2(p−q)=2h+4c+O(R)`, with h hosted
right pairs and c four-right crosses. The O(R) error comes from
the bounded number of tiles per unit area within a strip of
bounded width near the window boundary.

In any tiling, every Q side 4 of length 2a must host a
T-junction. A neighboring side cannot overrun either endpoint:
a flat neighboring sector and a 140° Q corner leave 40°, which
cannot be filled. Hence the opposite segments end at the two Q
endpoints. A subdivision of the host uses two right corners.
Two successive subdivisions would force a tile between them to
have two right corners, whereas each species has exactly one.
A full match of the host could only use another Q side 4, by
length. Such a match requires a remaining 80° sector at its
endpoints, so exactly one interior split is compulsory.

Each of the two opposite segments runs all the way from the
host endpoint to the split and is a native side incident to
a right corner. The available lengths are a,b,s,t. The strict
inequalities above show the only pair that sums to 2a is a+a:
the value s is too long, and any pair including b or t other
than s is shorter than 2a. Both neighbors are therefore P
using their native side 0. Their right corners meet at the
midpoint and their other right arms share the whole b side.
This argument concerns the Q host direction only. A P side
can in principle have a nonreciprocal split and a right endpoint
on a longer opposing side.

Any tiling must use Q, since the two obtuse P angles have no
completion in the P-only palette. A Q-only tiling is excluded
by the forced host. Thus any tiling by these shapes necessarily
has the displayed mixed T-junctions.

## Six-tile patch with three completed exterior stars

The six placements below are specified by native reference
vertices, rotations and targets. Start with a P placed natively.
Its right corner is at 0, the far end of its a side is at a,
and the far end of its b side is at ib. Reflect it across the
vertical axis for the second P. Place Q vertex 4 at a with no
rotation, so Q extends below the two P copies along the a+a
host. The remaining placements complete the three endpoint stars.

| Cap | Native vertex | Rotation | Target |
| --- | --- | --- | --- |
| P | 2 | 180° | a |
| P | 2 | −30° | −a |
| Q | 2 | −65° | ib |

The two P caps each match the two unit outgoing rays at an outer
host endpoint, and the Q cap matches both unit rays at the far
end of the b seam. The checker compares both endpoints of each
complete ray and verifies exact separation of all 15 pairs of
tile interiors by supporting axes. Thus the forced host and all
three neighboring exterior stars coexist in one finite patch.
The next boundary check blocks plane extension.

## Every host fails at an exterior endpoint

At Q vertex 5 on the forced host, the incident host P uses native
vertex 1. The 140° and 110° angles leave a 110° corner, which must
be supplied by a cap P. On the two exposed rays the existing sides
are unit length, terminating respectively at the host P native
vertex 2 (110°) and Q native vertex 6 (140°). A cap side cannot
continue beyond either endpoint. The other two sectors there
would include a straight 180° angle and one of those obtuse
angles, leaving less than 90°. Both cap arms have length at least
one, and the only P110 with two unit sides is native vertex 2.

The two caps at native vertex 2 put their adjacent native P
vertices 1 (110°) and 3 (115°) on the two existing far endpoints
in one order or the reverse. If the 115° corner meets the host
P110, the remaining angle is 135°. If it meets Q140, the remaining
angle is 105°. Neither is native, and both are smaller than
180°, so neither can be filled by two corners or a flat host.
This obstructs every instance of the compulsory Q host in a
plane tiling, independently of the other caps or possible
nonreciprocal P-a contacts.

## One metric repair changes the next star

Keep the same P, Q angles and all fixed side lengths, except set Q
side 5 to a. Solve the same closure system for s and t with
`a u220` in place of `u220`. This gives s≈3.87225, t≈0.769739
and exact inequalities `0<t<1<b<a<2a<s`, so the forced Q host
argument is unchanged. Now the two exposed sides at Q5 have
lengths 1 and a. A unit cap side cannot end in the interior of
the longer edge at a P110 or P115 corner. A cap a side cannot
overrun the unit P side at P110. Thus cap native vertex 1 is
forced, with its a side along Q5 and its unit side along the
other P. The repaired patch uses this cap at target −a and
rotation 40°, and the unchanged placements in the table for
the remaining caps. The checker verifies the entire modified
six-tile patch, including the matched rays and nonoverlap.

The cap's far right corner now meets Q6, leaving 130°. This
resolves the earlier angular obstruction. The open ray on the
P side has length b and its far end is P115. Every Q130 has
only incident lengths 1 or s. A side of length s would run
beyond P115, which is impossible at a flat host. A side of
length 1 ends earlier than b and itself terminates at a Q130
or Q140 corner, which also cannot lie in a flat host. Hence
neither placement works. The repaired exact metric also
admits no plane tiling.

This repair exposes two distinct requirements for a subsequent
design: the hosted corner's first cap needs its metric arm
matched at an obtuse termination, and the next cap must have
a compatible arm at the next obtuse termination.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-hosted-right-pair-2026-11-21.sage
```
