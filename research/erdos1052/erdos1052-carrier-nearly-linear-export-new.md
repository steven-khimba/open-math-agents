# Rank-free export beyond a nearly linear carrier cutoff

This note gives a broad direct-export consequence of the small-prime
estimate in the
[large-order rank escape](erdos1052-large-order-rank-escape.md).  When the
binary transfer is exponentially close to its dyadic ceiling relative to
the simple cost, every repeated base below a nearly linear cutoff sends
almost all of its successor log weight directly above that cutoff.  No
rank argument, receiving-support bound, or transfer-multiplicity bound is
used.

Let `D>1` be the binary transfer to repeated odd bases, let

\[
 G=2^b-D>0,\qquad L=\log(D/G),                           \tag{1}
\]

and let `C` be the dyadic cost of the binary simple forest.  Consider a
sequence on which

\[
 L\longrightarrow\infty,
 \qquad C\log\log(C+3)=o(L).                            \tag{2}
\]

Fix once and for all a real number

\[
 0<\varepsilon<1.                                       \tag{3}
\]

All constants and all `o(1)` terms below may depend on this fixed
`epsilon`.  Put

\[
 E=\frac{L}{\log L},
 \qquad U=E^{1-\varepsilon},                            \tag{4}
\]

and let `S` be the set of all repeated odd base primes `q<=U`.

## The low set is nonempty

The proper residual abundance is

\[
 \frac{2^b}{D}=1+\frac GD.
\]

Every repeated full row `q^e` belongs to this residual configuration, so
the abundance of this single row is at most the abundance of the whole
configuration.  Hence

\[
 1+q^{-e}\le1+G/D,
 \qquad e\log q\ge L.                                  \tag{5}
\]

The [cost-refined low-receiver bound](erdos1052-linear-low-receiver-new.md)
supplies an indirectly fed repeated prime

\[
 q\le(\log(C+3))^K                                     \tag{6}
\]

for an absolute effective constant `K`, once (2) holds sufficiently far
along the sequence.  This prime lies below `U`.  Indeed, if `C` is bounded
then the right side of (6) is bounded while `U` tends to infinity.  If
`C` is unbounded, (2) implies `C=o(L)` and consequently
`(log(C+3))^K=o((L/log L)^(1-epsilon))`.  Thus

\[
 S\ne\varnothing                                       \tag{7}
\]

eventually.

## A uniform estimate for each donor

Fix `q in S`, write its full row as `q^e`, and write

\[
 e=2^s m,\qquad m\text{ odd}.
\]

Equation (5) and `q<=U` give

\[
 e\ge\frac{L}{\log U}\ge\frac{L}{\log L}=E.           \tag{8}
\]

Let `W_<=U(q)` be the total log weight, with valuation multiplicity, of
the odd prime factors `r<=U` of `q^e+1`.  The per-donor estimate (3) in
the large-order rank-escape note is uniform in `q,e,U` and gives an
absolute constant `K_0` such that

\[
 W_{\le U}(q)
 \le \log m+K_0U\tau(m)\log q.                         \tag{9}
\]

For the fixed `epsilon`, the elementary divisor bound supplies a constant
`K_epsilon` for which

\[
 \tau(m)\le K_\varepsilon m^{\varepsilon/2}
          \le K_\varepsilon e^{\varepsilon/2}.          \tag{10}
\]

Dividing (9) by `e log q`, and using (4) and (8), gives

\[
 \begin{split}
 \frac{W_{\le U}(q)}{e\log q}
 &\le \frac{\log e}{e\log3}
     +K_0K_\varepsilon\frac{U}{e^{1-\varepsilon/2}}\\
 &\le \frac{\log E}{E\log3}
     +K_0K_\varepsilon E^{-\varepsilon/2}
   =o_\varepsilon(1).                                  \tag{11}
 \end{split}
\]

Here `log x/x` is decreasing for the relevant large values of `E`, so the
last estimate is uniform over all `q in S` and all `e>=E`.

The total odd output of `q^e+1` has log weight at least

\[
 e\log q-\log(q+1).                                    \tag{12}
\]

For odd `e`, this follows from
`v_2(q^e+1)=v_2(q+1)`; for even `e`, the dyadic valuation is one.  In both
cases the dyadic factor is at most `q+1`.  Uniformly for `q>=3` and
`e>=E`,

\[
 \frac{\log(q+1)}{e\log q}=O(E^{-1}).                  \tag{13}
\]

Subtracting (9) from (12), and using (11)--(13), proves the pointwise
direct-export estimate, where `W_>U(q)` denotes the corresponding weight
at odd primes `r>U`,

\[
 \boxed{
 W_{>U}(q)\ge(1-o_\varepsilon(1))e\log q
 }                                                       \tag{14}
\]

uniformly for every `q in S`.  This is an estimate on the actual odd
prime factors of the direct successor `q^e+1`; it has no signed terms or
source cancellation.

## Rank-free total export

Because `S` contains every repeated base at most `U`, every recipient
counted by `W_>U(q)` lies outside `S`.  Summing the nonnegative weights in
(14), and applying (5) at every source, gives

\[
 \boxed{
 \sum_{q\in S}W_{>U}(q)
 \ge(1-o_\varepsilon(1))
      \sum_{q\in S}e_q\log q
 \ge(1-o_\varepsilon(1))L|S|.
 }                                                       \tag{15}
\]

Thus the `1/J` loss in the weighted-rank argument disappears at the
cutoff (4).  Different sources may pay the same prime above `U`; (15)
counts their separate valuation payments and makes no distinct-recipient
claim.

Let `R` be the distinct repeated recipients above `U` reached by these
payments and let `P` be the distinct simple recipients above `U`.  Exact
incoming valuation capacity gives the useful interpretation

\[
 \sum_{r\in R}e_r\log r+\sum_{p\in P}\log p
 \ge(1-o_\varepsilon(1))L|S|.                          \tag{16}
\]

A simple recipient has capacity one, while a repeated recipient may have
arbitrarily large exponent.  Consequently (16) forces a large total
capacity beyond `U`, but it does not force many recipient bases.  If the
number of distinct recipients in `R` and `P` together is at most `K_1`, then one
of their full log heights is at least
`(1-o(1))L|S|/K_1`; without such a cardinality restriction, one or a few
giant repeated rows can absorb all of (15).

The fixed-`epsilon` order of quantifiers is essential to this proof:
first choose `epsilon`, then let `L` tend to infinity.  The constant in
(10) is not uniform as `epsilon` tends to zero, so (15) does not by itself
justify a diagonal choice `epsilon=epsilon(L)`.  A quantitative maximal-
order bound for the divisor function can move `U` to `E^(1-o(1))`, but
that stronger uniform version is not asserted here.
