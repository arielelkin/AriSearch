# One corona forces each of the two Voronoi control tori

## Claim

Take the three-site pentagon–octagon control or the four-site two-hexagon
control in the [Smith calibration](../discovery/smith-refinement-2026-12-01.md).
Index each polygon's native corners in the order given in the
[standalone checker](voronoi-control-corona-ranks-2026-12-01.py), with side
j running from corner j to j + 1 cyclically. The corona of a
representative consists of that face and its full-side neighbors, retaining
all full seams and complete stars among those faces. Every reference star
is trivalent.

Suppose two genuine convex polygons with the corresponding numbers of
corners admit an isometric realization of one such corona, with the same
two species, native side and corner indices, complete stars and full seams.
Then the new shapes admit a rank-two periodic tiling. They can change all
angles and side lengths. One corona about any representative suffices.
Native indexing can be chosen independently for each species consistently
across occurrences. The observed realization may be reflected.

## Computation and proof

The three-site quotient uses representatives (Q,P,-P) and square
period 338. The four-site quotient uses (A,B,-A,-B) and square period
1,256,640. The checker contains their integer coordinates. The original
flat tori are the verified [three-site](../discovery/smith_refinement_controls.py)
and [four-site](../discovery/smith_transfer_control.py) calibration witnesses.

Give each native side slot a variable for its length change. Each seam
gives the difference of its two slots as a homogeneous linear equation,
since the old lengths agreed. Likewise give each corner slot a variable
for its angle change. Each species' polygon angle sum is unchanged, and
so is the sum at each complete star. This gives homogeneous rows with
coefficients equal to the respective corner multiplicities. Write down
these rows first for the observed corona and then for the fundamental torus.
The exact rational row-space calculation in the checker gives the ranks
below. It tests containment of each torus row space in its corona row space
by stacking the two matrices. Length and angle variables are independent
in this calculation. No assumption of independently realizable length
and angle variations enters the argument.

| Control and root | Faces in corona | Corona length rank | Torus length rank | Corona angle rank | Torus angle rank |
| --- | ---: | ---: | ---: | ---: | ---: |
| Three-site, Q | 9 | 7 | 7 | 7 | 7 |
| Three-site, either P | 6 | 7 | 7 | 7 | 7 |
| Four-site, any face | 7 | 4 | 4 | 5 | 5 |

The checker develops the 25 adjacent lattice translates with both shift
coefficients between −2 and 2 inclusive. Every original root side has
exactly one reversed full-edge mate. This recovers the complete quotient
seam list because all quotient representatives occur as roots. For the
angle rows it reduces original indexed vertices modulo the period. Each
corona star must contain every occurrence in its quotient vertex class.
The reference tilings supply its total angle of one turn.

It follows that the new polygons have equal lengths on every seam of the
old torus and flat angles at every quotient vertex. Glue the new native
polygons by the same edge pairings and endpoint identifications. The
combinatorial quotient remains a closed orientable torus. All quotient
vertices have disk links and total angle 2π, so the polygon metric
makes this a complete flat torus. Its universal cover develops
isometrically onto the plane. Its orientation-preserving deck
transformations act freely and cocompactly by Euclidean isometries.
Any nonidentity orientation-preserving Euclidean isometry that acts freely
is a translation. The two generators therefore give a rank-two period
lattice. This construction needs only one admitted periodic tiling.

## Fixed-angle spoke diagnostic

When the native directions are fixed, give each native side its own scale
factor relative to the reference vector. Four scalar equations express
vector closure of the two polygons. Full seams equate the indicated scale
factors. For the three-site control the full torus rank is 9 on 13 variables.
The octagon's spokes already attain rank 9, the pentagons' spokes have
rank 7, and all three complete coronas attain rank 9. For the four-site
control each representative's spokes already attain the torus rank 8 on
12 variables. The checker includes these supplementary ranks. A spoke
retains a root-to-neighbor seam and does not impose neighbor-to-neighbor
seams.

## Scope and replay

This excludes deformations preserving the specified complete indexed corona
of either control. Deformations with partial seams, different corner
incidences or a proper subset of the original corona constraints require a
new analysis. The statement concerns the existence of a periodic tiling of
the new shapes. It makes no claim that the observed finite patch occurs in
every tiling, or that all the new shapes' tilings are periodic.

Status at extraction: internally verified. Independent hostile review pending.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/searches/voronoi-control-corona-ranks-2026-12-01.py
```
