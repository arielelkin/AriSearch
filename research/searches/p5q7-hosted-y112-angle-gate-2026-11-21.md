# The y=112 hosted metric fails the first outward angle

This gate retests the [three-pentagon cap construction](p5q7-hosted-three-pentagon-cap-gate-2026-11-21.md)
at the single nonbaseline parameter y=112. Keep the unit side
aliases and side 4 of Q as the length-2a host.

| Species | Native angles in degrees | Edge headings in degrees | Side lengths |
| --- | --- | --- | --- |
| P | 90,102,112,112,124 | 0,78,146,214,270 | a,1,1,1,b |
| Q | 90,120,120,139,146,146,139 | −15,45,105,146,180,214,255 | s,1,1,1,2a,1,t |

Write (u_k=exp(iπk/180)). The two P right arms a and b
are respectively the negative real part and the imaginary
part of (u_{78}+u_{146}+u_{214}). Define s and t by

```text
s u(-15) + t u255 = 2a − (u45 + u105 + u146 + u214).
```

The [exact checker](p5q7-hosted-y112-angle-gate-2026-11-21.sage)
uses one cyclotomic field to verify vector closure, positive
support signs and (0<t<b<1<a<2a<s).

P alone cannot cover its native 102° corner. Three P corners
including it sum at most 350°, and four or more at least 372°.
A flat host sector at that point leaves less than 90° after
the 102° corner. Thus Q occurs. A full match for Q side 4
must use the same native side by length, but the two 146°
angles leave an unfillable 68°. The two endpoints are obtuse
and forbid any overrun. Each interior split needs two right
corners, and at most one interior split fits because each
species has only one right corner. Of the available right
arms a,b,s,t, only a+a spans 2a. Thus the entire host seed
is compulsory. This also excludes Q-only tiling.

Each outer host endpoint has 146° and 102° and needs a
112° corner of P. The end of the perpendicular P–P seam
has two 124° corners and also needs 112°. The existing unit
rays all terminate at obtuse corners. Neither native P112
corner can use a shorter or longer arm because its two arms
are unit length. The four nominal choices at each site are
native vertex 2 or 3, with either assignment to the two rays.

Follow either Q-side ray from the host endpoint to its far
end. That Q angle is 139°. A cap at P vertex 2 or 3 presents
its adjacent 102°, 112° or 124° corner. The remaining
sector must therefore be one of 119°, 109° or 97°. All are
below 180° and absent from the palette. A flat side or two
right sectors cannot complete them. This rules out every
nominal cap state, including all reflected variants, without
needing the baseline's geometric clearance exclusions. The
checker tests the angle gate over all four local choices
whose triple product has 64 nominal states. It makes no
claim that all 64 initial patches fit.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/p5q7-hosted-y112-angle-gate-2026-11-21.sage
```
