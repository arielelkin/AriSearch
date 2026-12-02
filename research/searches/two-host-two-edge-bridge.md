# Two native sides between the two compulsory right caps

The bridge uses P4 from 90° to 105° and a Q side from 75° to 90°,
or the reverse order. Each bridge endpoint is fixed at its seed vertex.
At the internal split the two complementary corners share a ray. Equal
projected coordinates of the internal split impose the bridge length
before any test of flank overlap.

The exact replay fixes P=(6,8,5,10,7), with angles in units of 15°.
It takes the two-host templates in the inverse search with both short-arm
choices and both bridge orders. The two gap widths must be six, both gap
boundary rays must face along the same supporting line, and collinearity
must hold identically under the six seed equations. It keeps single
native corner flank targets in the angle range 75°–150°. A Q angle word
with a 75°–90° adjacent pair and ceiling 150° has remaining angles
135°,150°,150°,150°,150°. Both positions of the adjacent pair, all
cyclic locations of the 135° corner, and both signs of a fitting pose
are tried.

All 266 retained bridge systems have exact infeasibility certificates
over Q(sqrt(2)+sqrt(3)). Let E contain the six seed equations and the
bridge equality. Let G contain the coordinate rows for the twelve
strictly positive side lengths and the prescribed strict overhang
differences. Each certificate has weights w >= 0 summing to one, with
wG in the row space of E. A solution to E x = 0 and G x > 0 would
then have wG x equal to zero and strictly positive. HiGHS merely
proposes the support of w. Sage reconstructs it, tests the sign and
normalization, and checks exact row-space membership. This retires the
stated bridge domain at every metric, without a metric grid. Special
metrics in contacts whose collinearity is not implied by the seed
equations and other angle palettes lie outside this domain.

The separately retained seven-tile state has a different Q0 cap and
therefore provides no example in that bridge domain. Its coordinates
and normalized root radius 0.11853036 audit, but the far host endpoint
has a 90° gap. All four poses of the pentagon and heptagon right
corners overlap tile 1 of the five-tile seed. The two-tile period
attack tested 48 poses for each inventory, giving five P+P and seven
Q+Q endpoint-anchored balanced contacts and zero P+Q. No patch subset
among 127 passed directional balance. No verified cell was found in
these domains. Larger cells, other contacts and rank-one periods remain open.

```text
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-two-edge-bridge.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-bridge-continuation.sage
mise exec -- conda run --no-capture-output -n arisearch sage research/reviews/two-host-compulsory-sites-witness.sage research/certificates/two-host-angulargate-sites.json
mise exec -- conda run --no-capture-output -n arisearch sage research/searches/two-host-compulsory-period.sage research/certificates/two-host-angulargate-sites.json
```

SageMath 10.9, SciPy 1.18.1 and NumPy 2.5.2. The bridge run uses
a cap of 300 pose systems and at most 12 floating overlap nodes per
system that survives the exact dual check. The 150° run exhausted its
domain and had no systems requiring the floating overlap scout.
