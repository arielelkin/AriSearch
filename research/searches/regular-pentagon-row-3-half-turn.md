# Row-3 regular-pentagon half-turn motifs

Can the alternative three-tile incidence at the third metric extend to a
four-tile translation cell built by pairing its hexagon across one edge?
The seed packs, three pairings overlap, and each determinant-matching
basis in the other three motifs produces a lattice overlap. All three
legal motifs have a five-tile extension through the same compulsory wedge.

## Native geometry and positive patches

Let $z=\exp(2\pi i/20)$. Use
$P=(0,1,1+z^4,z^2+z^6,z^6)$ and, for
$a=(12+z^2+6z^4-3z^6)/5$, use
$Q=(0,1,a,a+z^2,a+z^2+z^4,(-3+6z^2+z^4+7z^6)/5)$.
The directed headings of $Q$ are $0,1,2,4,10,15$ in units
of $18^\circ$. Their lengths have classes $0,1,0,0,2,1$
with class 0 unit. The nonparallel closure vectors $z+z^{15}$
and $z^{10}$ give unique lengths for classes 1 and 2, identifying
this metric with row 3 of the source certificate.

Use $q=1+z^6(Q-Q_3)$, $p'=P_1+P_2-P$, and
$q'_i=q_i+q_{i+1}-q$, with indices on $q$ cyclic. The seed in
index order is $(P,q,p')$. Its three pairs have exact separating
edges. In the first tested motif, $i=1$, the common strict interior
point of $q'_1$ and $p'$ is $(17-5z^2+8z^4-4z^6)/8$.
The inherited basis $u=P_3-q_1,\ v=P_4-(q'_1)_5$ has determinant
$59z/5-21z^3/10+59z^5/10-97z^7/10$. The required covolume is
$T=2(\operatorname{area}(P)+\operatorname{area}(Q))
=69z/5-13z^3/5+69z^5/10-56z^7/5$. The determinant differs
from both $T$ and $-T$.

| Paired Q edge | Seed tiles hit | Vertex-difference basis pairs | Determinant matches, all with overlap | Legal fans at $q_2$ |
| --- | --- | ---: | ---: | ---: |
| 1 | $p'$ | — | — | — |
| 0 | none | 2,278 | 12 | 2 |
| 2 | $P,p'$ | — | — | — |
| 3 | $P$ | — | — | — |
| 4 | none | 2,145 | 9 | 4 |
| 5 | none | 2,145 | 6 | 4 |

The common wedge at $q_2=2-z^2+z^4-z^6$ spans rays 17 to 2
counterclockwise and has width $90^\circ$. A straight contributor
would require $180^\circ$, and two corners would require at least
$144^\circ$. Therefore the fan is a single corner of $Q$, with
native corner 0 or 5 before reflection. Aligning the initial
wedge ray determines the orientation in each case. The four
distinct placements include both handednesses. In all three legal
motifs, $q_2+z^2(Q-Q_5)$ fills the wedge and has a separating
edge with each of the four existing tiles. This gives one explicit
positive five-tile patch per surviving motif.

## Finite search and independent replay

For each legal motif, take all nonzero differences of its distinct
vertices, identifying a difference with its negative. Test every
unordered pair of distinct representatives, for 6,568 pairs total.
Every exact determinant match reduces to a finite packing check.
For tile boxes in Cramer coordinates $(u,v)$, bound all integer shifts
whose translated closed boxes can meet. This includes self-translates
and excludes only a tile compared with itself at shift zero. Each
packing check stops at its first strict interior collision. Area
equality is necessary for this four-tile inventory to tile. Each of the
27 matches has a retained colliding tile pair and translation. The
independent replay reconstructs $P,Q$ from the above formulas,
re-enumerates the domain without the original period-search routines,
and uses exact clipping to verify a common strict interior point for
each reported collision. Certified interval signs have an exact
algebraic fallback. The wedge replay checks all four poses at the
chosen wedge and verifies separating edges for each accepted pose.

Replay in SageMath 10.9 with Python 3.12.16 and assertions enabled.
The enumeration is deterministic with no random seed. The allocation
stopped at the six-motif limit before its time cap.

```sh
mise exec -- conda run --no-capture-output -n arisearch python research/reviews/regular-pentagon-row-3-half-turn-check.py
```

[Exact certificate](../certificates/regular-pentagon-row-3-half-turn.json)
· [Source metric](../certificates/regular-pentagon-three-length-second-coronas.json)
· [Independent replay](../reviews/regular-pentagon-row-3-half-turn-check.py)

The verified overlap excludes each of the three overlapping motifs
from every extension. The lattice miss applies to bases consisting of
two differences of vertices of each retained four-tile motif. This
leaves other bases, larger cells, other seed contacts and unrestricted
row-3 plane tilability open. Each candidate failed before directed
boundary coverage or a seed collar could be tested.
