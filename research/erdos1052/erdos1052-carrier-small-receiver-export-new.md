# A near-ceiling carrier exports beyond a growing base cutoff

This note combines the cost-refined low-receiver theorem with the
large-order rank escape.  It requires no bound on receiving support, packet
multiplicity, or residual branching.  Its conclusion is an outward direct
transfer bound, not a contradiction: the exported weight may still be
absorbed by giant simple rows or by moving repeated receivers.

Let the binary simple forest have dyadic cost `C>=1`, and write

\[
 b=a+1-C,\qquad D=2^b-G>1,\qquad
 L=\log(D/G),                                           \tag{1}
\]

with natural logarithms.  Consider a family for which

\[
 L\longrightarrow\infty,
 \qquad C\log\log(C+3)=o(L).                            \tag{2}
\]

Fix real numbers

\[
 B>\lambda>1.                                           \tag{3}
\]

The included-small-bases form of the
[large-order rank escape](erdos1052-large-order-rank-escape.md#including-fixed-small-bases)
supplies a constant `C_0=C_0(B,lambda)>=1`: its conclusion applies to
every set of repeated bases `r` satisfying

\[
 3\le r\le U,\qquad e_r\ge C_0r^B.                     \tag{4}
\]

Choose once and for all

\[
 K\ge 2C_0
\]

(enlarging it by a constant depending only on `B,lambda` is harmless), and
put, for all sufficiently large `L`,

\[
 U=\left(\frac{L}{K\log L}\right)^{1/B},
 \qquad
 J=1+\left\lfloor
       \log_\lambda\!\left(\frac{\log U}{\log3}\right)
     \right\rfloor .                                    \tag{5}
\]

Let `S` be the set of all repeated odd base primes at most `U`.

## Every base in the cutoff satisfies the rank hypothesis

The full residual abundance is

\[
 \frac{2^b}{D}=1+\frac GD.
\]

Every individual residual row is one factor of this product, so every
repeated row `r^{e_r}` satisfies

\[
 1+r^{-e_r}\le1+G/D,
 \qquad e_r\log r\ge L.                                \tag{6}
\]

For `r<=U`, equations (5) and (6) give

\[
 e_r\ge\frac{L}{\log U},
 \qquad
 C_0r^B\le C_0U^B=\frac{C_0L}{K\log L}.
\]

Since `log U<log L/B` and `K>=2C_0`, the first lower bound is
larger than the second for all sufficiently large `L`.  Thus every member
of `S` satisfies (4).

It remains to show that `S` is nonempty.  The
[cost-refined low-receiver theorem](erdos1052-linear-low-receiver-new.md#a-polylogarithmic-cost-refinement)
gives an absolute effective exponent `A` and a repeated base `q` fed by the
binary simple forest such that

\[
 q\le(\log(C+3))^A.                                    \tag{7}
\]

Condition (2) implies `C<=L` eventually.  Hence

\[
 q^B\le(\log(L+3))^{AB}
       =o\!\left(\frac{L}{\log L}\right)=o(U^B).
\]

Therefore `q<U` eventually, so `q in S` and `S` is nonempty.  This is the
only point where the cost-refined receiver theorem is needed.

## Direct export beyond the cutoff

Apply the large-order rank escape to `S`.  If `O_S` is the logarithmic
weight of direct payments from successors `r^{e_r}+1`, `r in S`, to primes
outside `S` along edges whose recipient exceeds `r^lambda`, then

\[
 O_S\ge\frac1{2J}\sum_{r\in S}e_r\log r
     \ge\boxed{\frac{L|S|}{2J}}.                       \tag{8}
\]

Every payment counted in (8) actually goes to a base larger than `U`.
Indeed, an outside repeated recipient at most `U` would belong to `S` by
definition.  On the other hand, a simple recipient `s` of a residual
repeated successor is itself a residual physical row.  Applying the
single-row comparison used in (6) with exponent one gives

\[
 s\ge D/G=e^L>U.                                       \tag{9}
\]

Consequently (8) is a direct outward-transfer estimate across the growing
base cutoff `U`, not merely an escape from a selected subset.

Since `J=O_\lambda(1+\log\log L)`, it also has the asymptotic form

\[
 O_S\gg_{B,\lambda}
       \frac{L|S|}{1+\log\log L}.                      \tag{10}
\]

The theorem remains meaningful when `|S|=1`, which is all that (7) alone
guarantees.

In particular, the positive export gives the following explicit
dichotomy for every sufficiently late member of the family:

\[
 \boxed{\text{there is a residual simple prime }s\ge e^L
 \quad\text{or a repeated base }r>U.}                  \tag{10a}
\]

If every repeated base is at most `U`, the first alternative is forced;
if there are no residual simple rows, the second is forced. This is an
existence consequence of (8), rather than a bound on either kind of row.

## What remains open

Split the export in (8) between simple and repeated recipients.  At least
half of it has one of the following two forms:

1. direct output to simple rows, every one of which is at least `e^L` by
   (9); or
2. direct output to repeated bases larger than `U`.

Neither alternative contradicts the dyadic budget.  One giant simple
prime may absorb a large part of a successor, and one moving repeated base
may have enough exponent capacity to absorb a large repeated share.
Moreover a single cost-one prime row can locally carry an arbitrarily high
prescribed valuation at a repeated receiver, so direct log weight does not
by itself force many physical rows.

Thus (8) extends the previously stated exponential-near-ceiling export
mechanism to the broader regime (2), where `L` need not be comparable to
`a`.  It eliminates confinement to small repeated bases, but it does not
eliminate the giant-row or moving-receiver escapes.  Closing either escape
requires an additional capacity, ancestry, or successor-factorisation
bound; bounded receiving support is sufficient in some earlier results but
is not assumed here.
