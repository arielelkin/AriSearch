# Audit of the locked mixed-angle Q5 sample

**Claim audited.** The 56 normalized compulsory Q5 stars of the
locked metric all fail under necessary local continuations. The
short pentagon edge independently excludes pentagon-only tilings.

**Completeness checks.** Normalizing the host by a plane isometry
retains both relative hands of each neighbor. The width-11
complement admits four ordered partitions and no straight sector.
The recursion leaves any gap with a straight-sector alternative
unresolved and expands a different gap whose fills are completely
determined by native corners. All branches terminate in impossible
angular gaps. Thus the exclusions cover arbitrary partial-edge
contacts and do not require a separate enumeration of sliding
placements.

**Independent check.** The [directed-flank and sector replay](mixed-angle-q5-flanks.py)
reconstructs the polygons and tests first endpoints through directed
lengths. It then uses exact cyclotomic signs and bit masks at
vertices. Its exclusion does not depend on the search's polygon
separating-edge test. It independently recovers the 46, 18, 6, 6,
and 4 angular exclusions and verifies the retained terminal gaps,
the closed disks in all 16 simultaneous fills, and both deepest
positive packings. It also reproduces the exact area rejection of
all 362 repeated-motion bases from the placed vertices.

**Verdict.** The sample exclusion survives all checks above. The
period calculation covers only the specified motion-derived bases
and bounded inventories. Changing the metric can change the
first-endpoint inequalities, including the decisive \(v-e<1/2\)
comparison in the four newly available center stars.
