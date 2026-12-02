# Slot 021 hostile review of the changed hexagon tip

**Verdict.** Valid scoped exclusion. The proposed change buries the two intended tips in one packing. Every tiling containing the new hexagon nevertheless fails a compulsory vertex test. The same proof excludes an open set of hexagon metrics and an entire opposite-side deformation for every equiangular convex pentagon.

## A length obstruction independent of the pentagon metric

Measure angles in units of 18 degrees. Let the pentagon have angles 6 throughout and let the hexagon have cyclic angles \((8,6,6,7,4,9)\), with \(s_i>0\) the length from vertex \(i\) to \(i+1\) modulo six. Suppose these are actual convex polygons. At a \(Q_5\) corner, 11 units remain. Using the corner sizes and a possible straight sector of 10, the only decomposition is \(4+7\), in either order. The other incident tiles therefore present corners \(Q_4,Q_3\). Local finiteness follows since tiles meeting a bounded disk fit in a bounded larger disk and have a positive minimum area.

Consider the host's side 5 from \(Q_5\) to \(Q_0\). Its neighbor cannot present \(Q_4\) at the common center. If the host side ends first, the 8 at its tip meets a straight sector, leaving 2. If the neighbor ends first, its tip has size 7 or 9, leaving 3 or 1. At equality the two tips leave 5 or 3. None of these sizes is a sum of the available sectors. This uses both hands and includes contacts in the interior of a side.

Thus side 5 faces the \(Q_3\) neighbor. The latter's flank must end no later than the host's side 5, since a shorter host leaves 2. The other flank at this \(Q_3\) corner faces the \(Q_4\) neighbor and must end no later than that neighbor's flank, since a shorter \(Q_4\) flank leaves 3 or 1. In particular there must be an ordering \((u,v)\) of \((s_2,s_3)\) with
\[
 u\le s_5,\qquad v\le\max(s_3,s_4).
\]
This necessary condition is deliberately permissive at ties. It excludes both \(s_5<\min(s_2,s_3)\) and \(s_2>\max(s_3,s_4,s_5)\). A pentagon-only tiling is also impossible since \(6m+10n=20\) has no nonnegative integer solution with \(m\ge1\).

In the allocated sample let \(z=e^{\pi i/10}\) and \(b=-z^7+z^6-z^4+z^3\), with \(0<b<1\). The native headings are \((0,4,8,11,17,18)\), and the side lengths are \((1,b,1+b,1,1,b)\). Both excluded inequalities hold. More broadly the *entire* family \((1,b,1+w,1,1,w)\) for \(w>0\) is excluded by the second one. Opposite headings 8 and 18 make this a closed walk for every such \(w\), since increasing both lengths by the same amount adds zero displacement. Positive lengths on these cyclic headings give a strictly convex polygon: relative to each directed edge the subsequent signed height increments are first nonnegative then nonpositive and return to zero, with strict positivity at all nonincident vertices. This retires the whole deformation, for any equiangular pentagon, without a parameter grid.

## The actual patches and replays

I reconstructed the native walks using the [placement and supporting-line checker](row-three-changed-angle-q2-star-check.py), independently of the slot 021 worker's assembly. At the normalized host \(Q_5D@0\) I placed both orders and both hands of its two companions. Across ray 0 the host side has length \(b\) and each possible neighbor has length 1 or \(1+b\). Each of the eight packings leaves exactly the wedge from ray 0 to ray 2 at the host's far endpoint. The eight labeled cases exhaust the compulsory center up to an isometry of the entire star.

For the prescribed mixed center \(Q_2D@8,Q_0R@14,P_2R@2\), put \(U=z^2, A=U+bz^{18}, E=(1001/1000)U\). Each hand of \(Q_4@18\) at \(U\) leaves four angular units starting at ray 14 at \(A\) and ray 2 at \(E\). All eight ordered hand choices at \(U,A,E\) give six distinct tiles with pairwise disjoint interiors and closed disks of radius \(1/4000\) centered at \(0,U,A,E\). But at \(B=bz^{14}\) the original two hexagons leave five units, which neither any corner nor a straight sector can fill. The worker's full frontier replay additionally finds short gaps of one and three units. The patch passes the old tip test and fails already at a different joint of the seed. No period search is needed after the compulsory exclusion.

I replayed the slot 020 interval review and sample flank census. The interval sweep returns three open leaves and two interior ties, with only the previously certified periodic parent at \(t=1\) surviving. The sample census splits 46 immediate losses and two after one fill. The primary slot 020 [prose record](../searches/row-three-exceptional-asymmetry.md) ends mid-sentence. Its [independent note](slot-020-fixed-exceptional-hexagon-hostile-2026-12-02.md) supplies the full prior proof. No mathematical repair is needed there.

Replay from the repository root with SageMath 10.9 and assertions enabled. Both current-slot scripts were also replayed directly. Their finite domains are the eight centered hexagon stars and the eight labeled mixed six-tile packings at the stated sample; the family exclusion above is analytic.

~~~sh
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/row-three-changed-tip-q5-flanks.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/searches/row-three-changed-tip-patch.py
mise exec -- conda run --no-capture-output -n arisearch python -B research/reviews/row-three-exceptional-asymmetry-flanks.py
~~~

## Branch disposition

| Branch | Uncertainty removed | Discriminator and disposition |
|---|---|---|
| Changed-tip sample and the above length families | The old gap is filled simultaneously with the overrun; the compulsory hexagon center still fails even when all pentagon metric constraints are removed. | Retire the proved domains by the two-flank inequality. |
| Changed-tip metrics outside the obstruction | The necessary neighboring corner and both length orders are now known. Equality on both flanks of the original mixed center still strands a five-unit gap at its far joint. | Hold for an assembly designed from the compulsory center. A simultaneous frontier may earn an extension and competing-period search; a forced gap kills that incidence. |
| Original fixed exceptional hexagon, original symmetric line, matched flank | The independently replayed fixed-hexagon classification retains only its periodic parent. Prior reviews classified the symmetric line and exhibited the matched-flank period on its stated interval. | Retire those certified domains. Elsewhere require a different viable far contact before spending time on periods. |
| Older six-seam word and two-host bridge | The older seam's strict orders fail and its matched chamber admits periods. The automatic 165-degree two-host bridge fails metric closure. | Hold until a different host contact closes with positive lengths and both far joints are simultaneously fillable. [Seam review](slot-014-row-three-shortened-seam-hostile-2026-12-01.md) · [Bridge review](slot-012-automatic-two-host-bridge-hostile-2026-12-01.md) |

**Pending allocation for the next reviewer.** Start at the compulsory hexagon center itself. For the same headings try \(s_2=s_3=1, s_4=1/2, s_5=1+e, e=1/1000\), and solve the two real closure equations for \(s_0,s_1\). Place \(Q_5D@0,Q_4D@9,Q_3R@13\). On rays 9 and 13 the matching endpoints leave seven units each. On ray 0 the \(Q_3\) neighbor ends first with a four-unit tip and leaves six. Try an equiangular pentagon with lengths \((1/2,e,1/2,h,h)\), \(h=1/2+(e-1/2)/\phi\), \(\phi=z^2+z^{-2}\), to meet both the residual \(e\) and the side of length \(1/2\) there. Test both 126-degree fills at the other two joints together and inspect all exposed endpoints. These are specifications for an untested assembly.

**Single 15-minute allocation, slot 021.** Primary Sol tested the changed-tip hexagon and independent compulsory-star falsification. A viable interior would trigger growth and a competing-period search. Exhaustion of the compulsory stars triggers verified closure. The opportunity cost was deferring free-metric old words and distinct two-host contacts. [Locked direction](convex-pair-overnight-allocations-2026-12-01.md#review-021)
