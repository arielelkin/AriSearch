# Reflection and convex rail constraints on row constructions

This finite design cycle tests a row construction in which horizontal
boundary marks would implement two changes of density. The obstructions
below apply before a multiplier rule can be realized under unrestricted
isometries.

## Straight strips

Suppose a finite set of shapes tiles an entire infinite strip bounded by
two parallel straight lines at distance h>0. All copies in this strip are
whole and contained in it. Stack the given strip at heights 2kh and stack
its reflection across the line y=h at heights 2kh, for every integer k.
These strips cover the plane, with disjoint interiors and period
(0,2h). The argument needs no period in the original strip and no
convexity. It applies even if the intended row rule would prohibit the
reflected stacking when considered as a symbolic system.

## Jagged strips with reversible boundaries

Let an infinite row be exactly tiled by whole atoms between two
continuous bounded graphs `B(x)<T(x)`, with
`T(x)−B(x)≥η>0`. Suppose each graph has an isometry exchanging its
upper and lower regions. For a bounded graph covering the whole
horizontal axis, such a symmetry has the form
`g(x,y)=(εx+c,−y+d)`, with `ε∈{−1,1}`. The bounded vertical range
forces every graph symmetry to preserve the horizontal direction,
and exchange of the two regions reverses the vertical direction.
The allowed cases include halfturns and glide reflections.

Call the symmetries of B and T respectively `g_b,g_t`. The row and
its image under `g_t) fit along T and make a doubled strip between B
and `g_t B`. The isometry `G=g_t g_b^(-1)` preserves vertical
direction and takes B to `g_t B`. Consequently each successive image
under G fits above the preceding one. Write its action on graph heights
as `(G B)(x)=B(ε'x+c')+d'`. Since `G B≥B+η`, iterating this
inequality gives `G^k B≥B+kη`. Boundedness of B then implies
`d'≥η`. All the doubled strips cover the plane by iteration in both
directions, and `G²` is a translation with nonzero vertical component.
Thus a whole-atom row design in this class must prevent both of its
boundary graphs from admitting these side-reversing symmetries
simultaneously.

## Single-tooth full-rail atoms

Use a convex pentagon with two vertical side rails of equal height h,
with their lower endpoints at the same level. Its horizontal span is
w>0. One horizontal-facing boundary has one strict triangular tooth,
and the other is flat. For example the upward pose has coordinates

```text
(0,0), (w,0), (w,h), (a,h+d), (0,h),   0<a<w, d>0.
```

Allow two such atoms with distinct widths, apex positions and tooth
depths. In the proposed row model, each row consists of full-rail
copies placed in horizontal order, with coinciding whole lateral rail
sides, common lower and upper rail levels, and either up or down
orientation. Horizontal reflection is also allowed. Each atom
contributes its whole upper and lower profiles to the two row
boundaries. The neighboring rows match those profiles as sets.

The top graph of a row has positive teeth and flat intervals only at
its minimum level. The bottom graph has negative teeth and flat
intervals only at its maximum level. A matched nonconstant graph can
therefore have no positive-length horizontal interval. Every tile
below such a join must point up and every tile above must point down.
The opposite boundaries of those two rows are flat. They form a
whole-tile straight strip, with the periodic escape proved above.
If a row has two flat interfaces, that row alone gives the straight
strip. Hence any complete stack of this type supplies a periodic
tiling by its atoms. This conclusion holds for arbitrary left–right
pairing and for partial contacts between adjacent rows.

## Two nonflat profiles with one turn each

The next candidate has one strict tooth on each horizontal-facing
profile, and is a convex hexagon. Let w be its width, h the common
height of its rails, and let its upper and lower tooth tips be
`(a,h+d_+)` and `(c,−d_−)`, with `0<a,c<w` and positive
depths. The rail-bottom level is zero. This single shape already tiles
periodically.

Repeat copies horizontally with period w to form the first row. Its
upper graph has successive horizontal arms `(a,w−a)` per tooth.
Next use a whole row of half-turned copies, with rail joins at the
apices of the first row. The half-turned bottom profile has horizontal
arms `(w−a,a)` and the same depth, so it is exactly the given upper
graph. The next unrotated row starts at horizontal offset `a+w−c`.
The two-row construction repeats with periods

```text
(w, 0), (a−c, 2h+d_++d_−).
```

The construction works when the two original equal-length rails are
vertically offset as well. A shear of the form `(x,y)↦(x,y−s x)`
aligns the rail endpoints while preserving convexity and the number
of genuine turns. Its inverse conjugates translations to translations
and halfturns to halfturns. Thus the constructed monohedral tiling
pulls back to a tiling of the original shape by permitted motions.

## Additional turns on the two profiles

One attempted change gives each atom one or more intrinsic turns on
each of its two horizontal-facing profiles. The raised or lowered
profile is allowed to have two turns and no side-reversing symmetry.
Assume again that a row lists whole atoms in horizontal order, with
each atom's upper and lower trace an x-monotone piecewise-linear graph
spanning its own interval. Consecutive atoms in one row meet at the
interval endpoints, and neighboring rows share their traces as sets.
Side contacts across the matched trace may be partial. The two rows
need only satisfy this ordering, so the following obstruction does
not use a shared rail level.

Convexity makes an intrinsic turn inside a lower row atom's upper
trace strictly concave. In the matching upper row it must coincide
with a join of two atoms, because an upper row atom's intrinsic
lower turn is strictly convex. If one lower atom has two such
consecutive intrinsic turns, the common trace is straight between
them. Both endpoints are joins of the upper row. There is at least
one whole upper atom interval between them. That upper atom then
has a straight lower trace, contrary to the model. Interchanging
the rows and reversing the vertical direction gives the corresponding
statement for the lower trace.

Thus a shared interface between two rows of these atoms permits
exactly one intrinsic turn per participating atom on each exposed side.
With equal-length whole rails this is the periodic hexagon just
treated. An atom with more intrinsic turns on either side cannot
occur in an all-nonflat stack. More turns alone therefore cannot
create two boundary-multiplier modes.

The same argument gives a count constraint even if the rails are
unequal in length. Between consecutive upper-profile turns of a
lower row is exactly one lower-row join. Both turns are joins of
the upper row. Any whole upper tile between those joins has an
intrinsic lower turn, and that turn can only occur at the unique
lower-row join. Thus the upper-row joins there are consecutive and
the two rows' joins interlace along the horizontal axis. Counts of
whole tiles in a horizontal interval therefore differ across a seam
by at most a constant from the two ends. If all allowed poses of
each species have one common horizontal width, and these two
species widths `w_1,w_2` differ, let N be the total
number of whole tiles in the interval and n₁ the count of species 1.
The horizontal span of these tiles is
`w_2 N + (w_1−w_2)n₁`, within a bounded end error of the interval
length. Equal interval length and bounded change in N then give
bounded change in n₁. In this model a positive species density cannot
be multiplied across a seam. This argument does not constrain
counts of pose-sensitive marks that distinguish different
orientations of the same species.

## Remaining geometric premise

The verified obstructions cover straight whole-tile strips and the
specified full-rail constructions. A change to unequal rails, a
mixture of flat and multi-turn profiles, or a row state recorded
across tiles that cross the interface needs an explicit new contact
geometry. The existing witnesses provide no such pair of atoms and
no local implementation of either multiplier. The finite gate ends
with periodic escapes or incompatible joins in the stated models.
