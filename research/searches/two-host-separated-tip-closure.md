# Simultaneous endpoints and seam tips for the separated split

Use the five-tile two-host seed from the [inverse metric sweep](two-host-full-flank-inverse.md).
Ask whether the four host endpoints and the two short seam tips can be
covered simultaneously. Sites 0–3 are the endpoints of Q sides 0 and 3
in native side order. Site 4 is the first seam tip and site 5 is the
short asymmetric seam tip. A second construction trades the reflected
right companion for a rotated companion using the other native right
arm. Its first host length is P side 0 plus P side 4, and the two
first seam tips are distinct.

## Fixed metric search

The [exact Sage script](two-host-separated-tip-closure.sage) reconstructs
two reflected seeds and the first rotated seed, with all coordinates
over Q(sqrt(2),sqrt(3)). Every target gap in these seeds is strictly
below 180°. Each added tile at a site must contribute a native corner.
The first such corner in each gap has a fixed angle start ray and vertex
position. Walk around the gap, testing both isometry signs and every
native P and Q angle that fits. Convex support lines test interior
separation. Join the full site solutions by shared tile identity and
test every joined pair for interior separation. The domain allows
arbitrary contacts away from the six sites. Choices counted by the
script are labeled combinations and can give the same geometric patch.

| Metric | Individual completions in site order | Largest simultaneous site sets | Witness tiles |
| --- | --- | --- | --- |
| First reflected | 0, 2, 0, 4, 0, 0 | {1,3} | 7 |
| Second reflected | 0, 2, 3, 4, 3, 0 | {1,2,3,4} | 8 |
| First rotated | 0, 6, 1, 2, 1, 0 | {1,2,3} or {1,3,4} | 8 |

The second reflected metric uses three added pentagons to close four
sites. Its eight-tile witness was reconstructed independently
with QQbar roots of unity and AA polyhedral intersections. The two
unfilled sites each have a 90° gap, with start rays 330° and 240°.
Both already have empty geometric completion domains in their
five-tile seed. Each of these three fixed seeds therefore fails to
extend to the plane.

The three largest witnesses were tested for convex covered centrally
symmetric quadrilateral and hexagon carriers. The direct attack tested
127, 255 and 255 nonempty subsets, respectively. Joining each convex
covered subset to its half-turn or reflection across each whole hull
side tested 78, 88 and 88 assemblies. These searches found no carrier.
The inverse sweep runs a positive triangle control. This scope leaves
other assemblies and all unrelated tilings open.

## Metric sweeps and replay

SageMath 10.9, deterministic finite enumeration and assertions enabled.
The reflected 6,000-system prefix ended at the distinct-system cap,
with 225 distinct seeds passing the coarse angular screen. Each of its
compulsory-sector trees failed at the root.

The rotated pass ended at 4,500 distinct systems with nine template
cutoffs at 450. It gave 77 distinct angular survivors. Their bounded
compulsory growth took 124 nodes total, with zero open leaves, and
reached seven tiles. The prescribed-cap test attained eight tiles.
The seven-tile growth witness had no carrier in 127 subsets or 78
reversal assemblies. As the trees exhausted compulsory choices, each
enumerated seed is ruled out as a subpatch in a plane tiling. The
metric and incidence domains remain restricted.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-separated-tip-closure.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-separated-tip-witness.sage
mise exec -- conda run --no-capture-output -n arisearch env SEPARATED_SPLIT=1 SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=6000 sage research/searches/two-host-full-flank-inverse.sage
mise exec -- conda run --no-capture-output -n arisearch env CROSSED_RIGHT_ARMS=1 SEPARATED_SPLIT=1 SEAM_OVERHANG=1 FLANK_OVERHANG=0,2 FULL_FLANK_SYSTEMS=4500 TEMPLATE_SYSTEMS=450 sage research/searches/two-host-full-flank-inverse.sage
```
