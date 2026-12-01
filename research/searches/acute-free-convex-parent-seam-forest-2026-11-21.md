# A right-angle seam cannot initiate a recurring convex hierarchy

Date 2026-11-21. The specified design cycle ends at a finite-dissection
obstruction. The two-convex-tile problem remains unresolved.

## Parent scheme

Take two convex pentagons, each with exactly two right angles, adjacent
along a designated side. All remaining angles are obtuse. The design would
use a distinctive common side length to force mates and fuse each mated
pair into a convex parent. Parents would have to be similar to one of the
prototiles for the same matching rule to recur under inflation. The initial
check grants whole-side matching at the designated side. Granting this
stronger contact hypothesis lets us test the geometry of the parent before
attempting to prove recognition from arbitrary contacts.

For an exact local fixture, take the convex hulls of the listed vertices,
in counterclockwise order.

```text
P = [(0,0), (4,0), (4,2), (2,3), (0,2)]
Q = [(0,0), (4,0), (4,3), (1,4), (0,2)]
```

The squared side lengths in cyclic order are `(16,4,5,5,4)` and
`(16,9,10,5,4)`. Thus length 4 occurs once on each shape. The dot products
of the two rays from each vertex are respectively `(0,0,-2,-3,-2)` and
`(0,0,-3,-1,-4)`. Strict supporting half-plane inequalities at the
nonincident vertices certify strict convexity. Reflect Q across the
horizontal axis and fuse along the common segment from (0,0) to (4,0).
The two interiors lie in opposite half-planes and the union has genuine
vertices

```text
[(4,2), (2,3), (0,2), (0,-2), (1,-4), (4,-3)].
```

The seam endpoints each contain two right angles and become straight
boundary points. All six surviving corners are obtuse, so this actual
convex dimer cannot be similar to either input pentagon. More generally the
same convex dimer operation on two polygons of m and n sides gives
m+n−4 genuine vertices: the only corners removed are the two pairs at
the seam endpoints. When both inputs have at least five sides, the output
has more sides than either input.

The designated length guarantees uniqueness as a native length within each
prototile. Arbitrary partial contacts and same-species mates have yet to be
excluded by any matching rule. The obstruction below holds even if a
hypothetical rule supplies the desired matches.

## One repair and its obstruction

Replacing the dimer by a cluster with a cyclic internal seam is the repair
tested here. The six-piece pentagonal wheel is the first possible proper
convex pentagon dissection into pieces with at least five sides, by the
[existing small-dissection bound](../lemmas/pentagon-higher-partner-positive-conjugate-bound.md).
Its cycle is the boundary of the central pentagon. Thus it changes the
forest premise and can absorb genuine corners at interior junctions. The
repair keeps both original atom types and their right-angle mechanism.

**Claim.** Suppose a compact convex polygon K is exactly the union of
finitely many positive-area convex polygons with pairwise disjoint
interiors. Suppose there are at least two pieces and every piece has at
most two right angles, with all other genuine angles strictly obtuse.
Then every genuine angle of K is strictly obtuse. Reflections and partial
contacts are allowed, and the right angles need not be adjacent.

**Proof.** Subdivide the parent boundary at its genuine vertices and the
child vertices on it. On each open interval between consecutive subdivision
points there is a unique child along the inward side. Covering gives this
child and disjoint interiors give uniqueness. At any boundary point each
incident child has a positive local angle, either a genuine angle at least
90 degrees or a straight angle if the point lies in a side interior.
The sectors of the incident children partition the parent sector there.

If the cyclic boundary labels have no changes, then closedness gives the
whole boundary to one child. Convexity makes that child equal K, contrary
to the presence of another child with positive area. Thus the labels do
change, and a cyclic sequence with a change has at least two distinct
transition points. At each transition, the two interval labels contribute
sectors of at least 90 degrees in a parent sector of at most 180 degrees.
Equality is compulsory. The point is in a parent side interior and is a
right corner of each incident child.

Any child with positive-length contact on the parent boundary occurs in a
maximal cyclic run of its own label, with two distinct transition points as
endpoints. That child spends both of its possible right corners at those
points. Two runs of the same child would have distinct endpoint pairs:
at a transition only one of the two adjacent intervals has the given child
label. Thus every child with positive-length parent-boundary contact uses
its right corners at boundary transitions.

At a genuine parent vertex the parent sector is less than 180 degrees.
It therefore belongs to a unique child, and that child has the same genuine
angle and meets both incident parent sides along positive lengths. Since
its right corners are already used at transitions, this common angle is
strictly obtuse. This applies to every genuine parent vertex.

## Consequences and limits

The cyclic repair cannot produce a right-angled convex parent from these
atoms, regardless of the interior contacts or number of children. It follows
that neither a mixed parent nor one using only a single prototype can realize
the proposed recurring similarity rule. Giving a strictly obtuse convex
parent a new label also gives at most one level of fusion if all first-level
parents are proper convex fusions: the existing
[strictly obtuse fusion theorem](../lemmas/strictly-obtuse-convex-fusion-obstruction-2026-10-19.md)
precludes any further proper convex fusion of them. This consequence
requires that first-level copies are all replaced by proper clusters. It
does not treat a hierarchy with leftover original right-angled atoms.

The claim leaves nonconvex parents, cuts through atoms, and an angular
design with more than two right angles in some children outside its
hypotheses. It gives no plane-tiling existence or impossibility result and
no exclusion of periodic tilings or monohedral omission. The exact coordinate
fixture certifies only a finite convex dimer.

## General connection with the seam count

The existing [boundary defect identity and forest gate](../lemmas/six-child-topology-substitution-consequences.md)
also isolate the problem with a forest of seams when children are allowed
arbitrary angles. Let p be the parent side count, n_i the F child side
counts, and use the seam conventions of that reference. Let c be the number
of seam components, beta the cycle rank, J the number of parent corners
carrying seams, D the degree excess, and H the number of straight child
sectors at interior nodes. A nontrivial dissection has a nonempty seam
graph. With I internal nodes, B active boundary nodes on side interiors,
and E seam edges, disk Euler and the graph cycle rank give

```text
E = I + F − 1
beta = E − (I+B+J) + c = F − 1 − B − J + c.
```

Substituting into the cited defect identity gives

```text
p − 5 = sum_i(n_i − 5) + c − beta + J + 2D + H.
```

If the seams form a forest and every n_i is at least five, then
p is strictly larger than every n_i since c is at least one.
An arbitrarily deep hierarchy of proper convex fusions with bounded side
counts and at least five sides per child therefore cannot use only forests
of seams. This is a direct reformulation of the prior forest gate. The
boundary-right-angle argument above is independent of the seam count and
also applies when the graph has cycles.

The proof uses exact angle inequalities and no enumeration. The finite
fixture was checked with integer cross and dot products. The comparison
above is limited to prior work in this repository. No priority claim is
made.
