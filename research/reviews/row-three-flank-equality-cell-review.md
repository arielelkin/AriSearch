# Replay audit of the row-three flank-equality cell

**Scope.** Verify a period for the sample \(t=1,\delta=1/1000,Q[3]=g\),
with unrestricted contacts and native reflected copies. The verifier
uses the retained coordinates and labels. It does not import the
growth, recursion, or cell-discovery code.

- Reconstruct both strictly convex native polygons from the heading
  walks and solve the conjugate closure equations for \(b,c\).
- Reconstruct poses from the indexed native headings, reversing the
  walk for reflected faces. Check the two compact period formulas
  against the certificate coefficients and the shoelace sum against
  the positive lattice determinant.
- Bound both shift indices using the global extent in lattice
  coordinates, then filter each ordered pair with closed boxes.
  Include self-shifts. On the 48 surviving comparisons use exact
  projection intervals on edge normals from both polygons.
- Check every marked cluster pose modulo the lattice. Check the seven
  closed disks independently by angular occupation and clearance
  to inactive supporting lines.

The first cross-site calculation regarded the \(G\) and \(Y\) fillers
as two tiles and flagged all combinations as collisions. Their exact
vertex sets coincide, and \(Y-G=(999/1000)z\) is the common pentagon's
short edge. Counting the polygon once repairs the comparison. The
torus has eight distinct geometric representatives. The translated
copy at \(U\) and the central hexagon are the same lattice orbit but
distinct plane copies. This distinction is checked by matching cluster
faces modulo periods and allowing every nonzero self-shift in the
packing test.

**Verdict.** Valid at the sample. Full area and compactness on the torus
certify coverage. Other metrics and the unrestricted convex-pair
problem remain open.

[Independent verifier](row-three-flank-equality-cell-check.py) ·
[Cell certificate](../certificates/row-three-flank-equality-cell.json) ·
[Construction and period proof](../counterexamples/row-three-flank-equality-cell.md)
