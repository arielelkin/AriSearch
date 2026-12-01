# Row-multiplier density gate and missing geometric selector

This note closes only an arithmetic and conditional-periodicity gate for the
candidate multipliers 2 and 1/3. It does not construct convex atoms or prove
that an admissible row stack exists. Geometric obstructions for straight
strips and the tested rail/profile models are recorded in
[row-profile-reflection-and-rail-obstructions-2026-11-21.md](row-profile-reflection-and-rail-obstructions-2026-11-21.md).

## Invertible density update

On the half-open interval \([1,6)\), define

\[
 f(x)=\begin{cases}2x&1\le x<3,\\x/3&3\le x<6.\end{cases}
\]

The images of the branches are \([2,6)\) and \([1,2)\), respectively, so
this is a bijection. Its inverse is \(f^{-1}(y)=3y\) for \(1\le y<2\),
and \(f^{-1}(y)=y/2\) for \(2\le y<6\). For each \(\alpha\in[1,6)\),
all integer iterates are therefore defined. No nonempty iterate returns to
\(\alpha\): a return would give \(2^k3^{-l}=1\) for nonnegative counts
\(k,l\), which by unique prime factorization forces \(k=l=0\).

This is an arithmetic variant, not the parameter choice of Kari's original
construction. Kari's primary paper introduces a finite carry mechanism for
Beatty sequences and aperiodic Wang tiles; see [A small aperiodic set of Wang
tiles](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf). The equations
below are supplied here directly and make no claim that the geometric
realization follows from that paper.

## Finite carries and bounded discrepancy

For any \(\alpha\in[1,6)\), let
\[
 b_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,
\]
so \(b_i\in\{1,2,3,4,5,6\}\); its prefix count differs from \(N\alpha\) by
less than one. For a multiplier \(q=n/m\), define
\[
 c_i=n\lfloor i\alpha\rfloor-m\lfloor iq\alpha\rfloor.
\]
Then exact subtraction gives
\[
 n b_i+c_i=m b'_i+c_{i+1},\qquad
 b'_i=\lfloor(i+1)q\alpha\rfloor-\lfloor iq\alpha\rfloor.
\]
On the doubling branch \(1\le\alpha<3\), for \(q=2\), \((n,m)=(2,1)\) and \(c_i\in\{-1,0\}\). On the division branch \(3\le\alpha<6\), for \(q=1/3\), \((n,m)=(1,3)\) and \(c_i\in\{0,1,2\}\). Thus the branch selected by \(f\) has finite carries and both row sequences have bounded prefix discrepancy.

## Conditional period obstruction and reflection caveat

Under a globally coherent choice of the displayed vertical orientation, a
translation (including a slanted one) taking row \(j\) to row \(j+r\) would preserve density
and imply that the product of the intervening multipliers is one. This is
impossible for nonzero \(r\), since it is \(2^k3^{-l}\) (or its reciprocal)
with at least one positive exponent. This does not rule out a tiling unless
its geometric rows and their orientation are intrinsically defined and the
same global update applies to them.

Independent row reversal defeats that inference: an update by 2 followed by
one by 1/2 returns to the starting density. A viable realization must force
orientation/chirality coherently across every adjacent row; merely encoding a
forward and reverse row rule is insufficient.

A horizontal translation period has a separate conditional obstruction. If
each row has an intrinsically discrete unweighted mark set of density
\(d_j\), a period of length \(L>0\) gives an integer count
\(N_j=Ld_j\). Since \(1\le d_j<6\), each \(N_j\) belongs to a finite set.
Under the exact row update, repetition of a count along the vertical orbit
would force a nonempty product of multipliers to equal one, again impossible.
This argument requires a common horizontal period, discrete marks counted
once per fundamental interval, and exact density update. It does not apply
automatically to weighted marks or noncommensurate cell widths.

## Construction gate

No reflection-resistant two-convex-shape selector has been produced in this
track. In particular, no intrinsic boundary mark with positive bounded
density, exact contact rule implementing both branches, or proof that partial
contacts preserve global orientation is available. The explored straight
strip and reversible/full-rail models have periodic escapes or incompatible
joins as detailed in the linked geometry report. Consequently this is a
conditional symbolic aperiodicity mechanism, not a live convex-pair candidate.
