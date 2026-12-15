# A reciprocal sink with both bases coprime to their own exponents

The capacity-valid reciprocal construction in
[`erdos1052-reciprocal-sink-capacity-new.md`](erdos1052-reciprocal-sink-capacity-new.md)
has an additional consequence relevant to the case left outside the recent
`p | e` primitive-layer theorems: both displayed repeated bases are coprime
to their own exponents. Thus the hypothesis `p` does not divide `e_p` does
not, by itself or together with the local capacity and cut identities, stop
an arbitrarily large reciprocal primitive transfer.

This is a negative local theorem, not a unitary perfect number or a complete
physical subsystem.

## The self-coprime construction

Fix an odd prime

\[
 p\equiv3\pmod4
\]

and an integer `K>=1`. The cited construction gives arbitrarily large primes
`r` in the simultaneous residue class

\[
 r\equiv p^K-1\pmod {p^{K+1}},
 \qquad r\equiv1\pmod4.                              \tag{1}
\]

Put

\[
 \operatorname{ord}_r(p)=2d,
 \qquad c=v_r(p^d+1),
 \qquad t=1+\lfloor\log_p c\rfloor,
 \qquad E=p^t.                                       \tag{2}
\]

After taking `r` sufficiently large, the established result proves

\[
 c<E,
 \qquad K+t<d,
 \qquad v_p(r^E+1)=K+t,                              \tag{3}
\]

and both rows have dyadic cost one. In particular the displayed arrows

\[
 p^d\longrightarrow r^c,
 \qquad r^E\longrightarrow p^{K+t}                  \tag{4}
\]

fit strictly inside the two receiving-column capacities.

The same construction automatically has

\[
 \boxed{\gcd(p,d)=1,\qquad\gcd(r,E)=1.}              \tag{5}
\]

Indeed, (1) gives `r-1=-2 mod p`. Since `p` is odd,
`p` does not divide `r-1`. But `2d=ord_r(p)` divides `r-1`, so `p` does
not divide `d`. The second assertion follows from `E=p^t` and `r!=p`.
Thus neither displayed repeated base divides its own physical exponent.

This also shows that the source exponent `d` is in precisely the phase not
covered by a theorem assuming `p | e_p`; nevertheless its successor has a
primitive recipient which returns an arbitrarily large valuation through a
second repeated row.

## Arbitrarily large weights and exact cut balance

Given any `A>0`, first choose `K` so that `(K+1) log p>A`, and then take
the Dirichlet prime `r` sufficiently large that `log r>A` and (3) holds.
Both directed logarithmic weights in (4) then exceed `A`, while (5) remains
true and the total displayed dyadic cost remains two.

Define the positive odd cofactors and deficits

\[
 F={p^d+1\over2r^c},\qquad
 G={r^E+1\over2p^{K+t}},
\]

\[
 I=p^{d-K-t}r^{E-c},\qquad O=FG.                    \tag{6}
\]

The two-row cancellation identity is

\[
 {4O\over I}
 =\left(1+{1\over p^d}\right)
  \left(1+{1\over r^E}\right),                     \tag{7}
\]

and hence

\[
 2O<I<4O.                                            \tag{8}
\]

So the self-coprime refinement retains every local property already proved
for the capacity-valid sink: primitive upward receipt, large reciprocal
return, positive deficits at both columns, exact row capacities, dyadic cost
two, and the strict physical abundance window.

## Exact finite witness

For the cited example

\[
 p=3,\quad K=1,\quad r=101,
\]

one has

\[
 \operatorname{ord}_{101}(3)=100,\quad d=50,\quad
 c=1,\quad t=1,\quad E=3,\quad v_3(101^3+1)=2.
\]

Here

\[
 \gcd(3,50)=\gcd(101,3)=1,                           \tag{9}
\]

and the two positive deficits are `48` at base 3 and `2` at base 101.
The exact cofactor factorisations in the parent note also show that the two
outside outputs are coprime in this witness.

[`erdos1052-self-coprime-reciprocal-sink-replay.py`](erdos1052-self-coprime-reciprocal-sink-replay.py)
checks the displayed order, valuations, coprimalities, capacities, cofactor
coprimality and exact cut identity using integer arithmetic.

## Consequence and limitation

The construction rules out a purely local extension of the `p | e_p`
non-return method to all repeated rows by replacing that hypothesis with
`p` not dividing `e_p`. Even in the self-coprime phase, primitive order,
quadratic reciprocity, exact capacities, dyadic cost and two-row abundance
allow arbitrarily large immediate recycling.

Any exclusion of this escape must use the unfilled input `I`, the complete
successor closure of `F G`, the binary seed, or another global condition.
Those data are deliberately absent. In particular, (1)--(9) do not assert
that the two-row fragment embeds in a unitary perfect number.
