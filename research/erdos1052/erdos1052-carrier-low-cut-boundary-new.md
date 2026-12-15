# Exact boundary forced by the low abundance carrier

This note tests whether the universal finite-prime product gap and the
vanishing-abundance carrier theorem contradict exact successor closure.
They do not by themselves.  Exact closure instead forces a large incoming
root product at the low cutoff.  That product may be supplied directly by
the binary seed or concentrated in a few edges from high rows, so the
dyadic budget still permits it without a width bound.

Use the notation of `erdos1052-growing-transfer-vanishing-carrier-new.md`:

\[
 L=\log(D/G),\qquad C\log(C+2)=o(L),\qquad
 x=L/C,\qquad P=C^2\exp\!\left(\frac{x}{\log(x+e)}\right). \tag{1}
\]

Let `F_{<=P}` be the simple rows in the binary forest whose prime bases are
at most `P`.  Put

\[
 A_{\le P}=\prod_{p\in F_{\le P}}\left(1+\frac1p\right),
 \qquad C_{\le P}=\sum_{p\in F_{\le P}}v_2(p+1).         \tag{2}
\]

A simple child of a row `p<=P` is strictly smaller than `p`, so it also
belongs to `F_{<=P}`.  Thus this low set is closed under simple children,
although it need not contain the suppliers of all its roots.

## The exact low-cut identity

Let `R_P` be the set of rows in `F_{<=P}` whose unique incoming supplier is
not another row in `F_{<=P}`.  Such a row is either a simple seed root or
is supplied by a simple parent larger than `P`.  Write

\[
 I_P=\prod_{r\in R_P}r,                                  \tag{3}
\]

and let `D_P` be the repeated-prime output, with multiplicity, of all rows
in `F_{<=P}`.  Multiplying their complete successor identities cancels
every internally supplied simple child exactly once and gives

\[
 \boxed{
 A_{\le P}=\frac{2^{C_{\le P}}D_P}{I_P}.
 }                                                       \tag{4}
\]

This identity is unaffected when several low rows pay the same repeated
base: their valuations remain separate factors of `D_P`.  It also does
not require `R_P` to consist only of seed roots.

For all sufficiently large members of the carrier sequence,
`1<A_{<=P}<2`.  Hence

\[
 2I_P-2^{C_{\le P}}D_P\ge1,
 \qquad
 \boxed{2-A_{\le P}\ge\frac1{I_P}.}                     \tag{5}
\]

The fraction in (4) need not be reduced; integrality of its positive
numerator difference is enough for (5).

## Quantitative boundary growth

The high rows have total log abundance at most `C/P`.  As in the
prime-product-gap carrier note,

\[
 2-A_{\le P}
 \le4e^{-L}+\frac{2C}{P}
 =4e^{-L}+\frac{2}{C}\exp\!\left(-\frac{x}{\log(x+e)}\right). \tag{6}
\]

Condition (1) implies `x -> infinity` and `log C=o(x)`, so the first term
is eventually at most the second term divided by two.  Combining (5) and
(6) therefore gives the explicit asymptotic lower bound

\[
 \boxed{
 I_P\ge\frac{C}{3}\exp\!\left(\frac{x}{\log(x+e)}\right)
 =\frac{P}{3C}.
 }                                                       \tag{7}
\]

The constant three is inessential; the point is that exact successor
closure forces an incoming squarefree root product at least the chosen
carrier cutoff divided by `3C`.

Split

\[
 I_P=I_{\rm seed}I_{\rm cross},                          \tag{8}
\]

where `I_seed` is the product of roots supplied directly by the binary row
and `I_cross` is the product of roots supplied by simple rows above `P`.
Then

\[
 \boxed{
 \max(I_{\rm seed},I_{\rm cross})
 \ge\sqrt{I_P}
 \ge\sqrt{\frac{P}{3C}}.
 }                                                       \tag{9}
\]

The roots in `R_P` form an antichain in the simple forest.  Indeed, once a
path enters `F_{<=P}`, all of its simple descendants remain below the
cutoff, so no second member of `R_P` can lie below the first.

## One cost-one row can carry the whole named cross boundary

There is a concrete arithmetic reason that the cross product in (9) does
not by itself consume width or dyadic cost.  Let `R` be any finite set of
distinct odd primes intended as simple children, let `T` be a disjoint
finite set of repeated receiving primes, and prescribe positive valuations
`j_q` for `q in T`.  The simultaneous congruences

\[
\begin{array}{rll}
 p&\equiv1&\pmod4,\\
 p&\equiv r-1&\pmod {r^2}\quad(r\in R),\\
 p&\equiv q^{j_q}-1&\pmod {q^{j_q+1}}\quad(q\in T)
\end{array}                                               \tag{10}
\]

define a reduced residue class modulo the product of the displayed
pairwise coprime moduli.  The Chinese remainder theorem and Dirichlet's
theorem therefore give infinitely many prime choices for `p`.  Every such
choice has

\[
 v_2(p+1)=1,qquad v_r(p+1)=1\ (r\in R),qquad
 v_q(p+1)=j_q\ (q\in T).                                \tag{11}
\]

Additional protected odd bases can be avoided by adjoining the congruence
`p=1 mod s` at each of them.  Thus one actual cost-one prime row can supply
exactly one copy of every named cross-boundary simple root while also
carrying arbitrary prescribed repeated valuations.  The number and product
of those named targets do not increase its dyadic cost.

This is a local row obstruction, not an embedding theorem.  The extra odd
factors of `p+1` still require classification and balance, and the prime
row `p` itself still needs its unique incoming supply in the binary forest.
It nevertheless shows that exact successor arithmetic at the cross-cut row
cannot convert (7) into a width or cost contradiction; an ancestry or
closure theorem is essential.

## Why this is not yet a contradiction

Every member of `R_P` costs at least one dyadic unit, but

\[
 |R_P|\le |F_{\le P}|\le C.                              \tag{12}
\]

The lower bound (7) therefore need not force excessive width: one boundary
root may itself be of order `P/C`.  Nor does (9) force the cross-cut branch.
The simple portion of `2^a+1` can provide a large `I_seed` while respecting
the same dyadic budget.  If the cross-cut branch occurs, a high parent can
simultaneously have a large repeated output and a large low-child product;
its unrestricted size leaves enough room in `p+1` for both.

Thus the exact cut identity converts the near-two abundance into a large
boundary product, but does not make that product expensive enough in row
count or dyadic cost.  A contradiction in the broad carrier regime needs
one further input, for example:

1. an order bound limiting the simple seed portion of `I_P`;
2. a uniform antichain theorem for growing transfer, rather than fixed
   transfer; or
3. a bound preventing high carrier rows from also supporting the required
   cross-cut child product.

This obstruction is consistent with the infinite exact-balance model in
`erdos1052-height-gap-model.md`: exact successor closure and real abundance
two can coexist when total dyadic cost is infinite.  The finite budget in
(12) is therefore the essential remaining resource, and (7) shows exactly
why its present unit-per-root accounting is too weak.
