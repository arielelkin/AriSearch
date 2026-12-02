# Replay audit of the matched pentagon flank

**Claim audited.** The locked mixed-angle metric with \(e=1/4\)
and \(P[0]=P[4]=a\) admits the prescribed common packing locally.
Every full plane tiling by the sample is excluded.

The [audit script](mixed-angle-matched-pentagon-flank-check.py)
solves closure with the equation and its conjugate, independently
of the placement script. Its directed model retains only a corner,
hand and residual length on each side of a gap. It assigns no plane
coordinates to recursive descendants. The angle partitions include
straight sectors. A state with any straight-sector alternative
returns viable immediately, preserving unrestricted slides.
An exact tie uses both terminal angles and advances both labels.
A strict inequality advances only the shorter side. In either
case the state is weaker than a packing, since different endpoints
may choose incompatible fills. A rejection therefore remains
valid for geometric packings.

The four ordered center complements give exactly 56 labeled
stars, including reflections. The ordered first losing depth
counts are 44, 10 and 2. In the prescribed star the obstruction
through depth two occurs only at the companion point 1. Its ten
fillable labels and the losses of both surviving first hands
replay as the directed-length table in the
[scoped calculation](../searches/mixed-angle-matched-pentagon-flank.md).
The P-only counting proof uses the unique partition \(6+7+7\)
at a 6 and a boundary term linear in the square side. It applies
regardless of the presence of partial-edge contacts.

A separate half-plane bitset replayer rebuilds the exact polygons
from the metric. It checks disjoint interiors, all six named
covered disks in each of the 32 reported eight-face patches, the
two deepest six-face patches, and the retained terminal-gap
witnesses. At the repaired seam it checks zero vacancy at \(D\)
and width 7 from ray 12 at \(E\). In the strip screen the audit
folds using the minimum projected vertex rather than a fixed
native vertex. Both replays reject all 326 tested patch/translation
strip trials and all 1,544 patch/basis trials by area alone.

**Verdict.** The sample exclusion follows from the relaxed
directed-length test and the P-only count. The local geometry and
the bounded period screen corroborate the handoff. No result for
other values of \(e\) or another free-flank metric follows. This
was a separate implementation replay in the same research turn.
