# A regular pentagon and five surrounding hexagons

Fix a unit regular pentagon. Give the partner hexagon a unit base, two equal flanks of length b, and three remaining sides of length 1 or b. All angles are multiples of 18°, with values between 54° and 162° inclusive. In cyclic order from one endpoint of the base write the angles in units of 18° as (a,b′,c,d,e,f). The crown requires a+b′=14, so that one pentagon corner and two base endpoints sum to 360°. Copies rotate by 72° from one central side to the next. Equal flanks make adjacent radial seams meet at their tips.

The [enumeration](regular-pentagon-two-length-hexagon-coronas.py) visits 518 angle words up to base reversal and tests all eight assignments for the three free sides. It first rejects angle words missing potential stars or a permitted pair (c,f) at an outer seam tip. For each assignment the exact vector closure equation is U+bV=0 in the twentieth cyclotomic field. If both coefficients vanish, only b=1 and b=2 are sampled. Otherwise every positive solution is included. The 36 closed metric records in this domain give 32 passing cyclic side compatibility for both tiles. Two of those records also exclude the hexagon alone by cyclic side compatibility. A regular pentagon cannot tile alone because neither 180° nor 360° is a sum of its 108° corners.

The surviving angle words are (5,9,4,8,9,5) and (5,9,4,9,5,8). In both cases the five hexagons really do fit simultaneously around the pentagon. The [exact extension test](regular-pentagon-two-length-hexagon-extension.py) checks strict interior disjointness by supporting lines, includes reflected placements and exhausts the following forced move. At an exposed vertex, split the uncovered directions into connected sectors. Choose a sector in which no flat tile angle is possible. Enumerate each native corner that can occupy its first ray and leave a sum of available corner angles, and reject overlapping placements. A flat angle could occur only if the residual angle after subtracting 180° were itself a sum of corners. The sectors considered have angle strictly less than 360°.

Both six-tile seeds exhaust this tree with zero open leaves before reaching either cutoff (300 nodes or 33 tiles). This excludes these prescribed crowns from all plane tilings of their respective shapes. Other arrangements of the same shapes and unsampled metrics remain open. An [independent complete-fan search](../reviews/regular-pentagon-two-length-crown-full-fans.md) established that one prescribed base attachment already prevents extension in both cases. Further work on this construction should change the base attachment or outer seam geometry.

Replay from the repository root with each command inside the prescribed environment.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-two-length-hexagon-coronas.py
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-two-length-hexagon-extension.py 0 300
mise exec -- conda run --no-capture-output -n arisearch python research/searches/regular-pentagon-two-length-hexagon-extension.py 1 300
```
