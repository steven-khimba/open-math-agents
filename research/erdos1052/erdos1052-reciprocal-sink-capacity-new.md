# A reciprocal primitive sink can satisfy both displayed capacities

The reciprocal construction in
[`erdos1052-reciprocal-primitive-sink-new.md`](erdos1052-reciprocal-primitive-sink-new.md)
leaves open whether the primitive valuation at the moving recipient exceeds
the proposed exponent there.  This note removes that local caveat.  The
recipient exponent is allowed to depend on the primitive valuation, but it
remains smaller than a constant multiple of `r/log r`.  Both displayed
columns then have positive deficits, both rows have dyadic cost one, and the
two rows satisfy their exact physical-cut identity.

This is still not a unitary-perfect fragment.  In particular, none of the
external input or output columns of the two-row cut is closed below.

## The capacity-valid construction

Fix an odd prime

\[
 p\equiv3\pmod4
\]

and an integer `K>=1`.  There are arbitrarily large primes `r` for which
positive integers `d,c,t,E` have all of the following properties:

\[
 \operatorname{ord}_r(p)=2d,\qquad
 c=v_r(p^d+1),\qquad
 E=p^t,
\tag{1}
\]

\[
 c<E,\qquad K+t<d,                                   \tag{2}
\]

and

\[
 v_p(r^E+1)=K+t.                                     \tag{3}
\]

Moreover `d` is even,

\[
 v_2(p^d+1)=v_2(r^E+1)=1,                            \tag{4}
\]

and

\[
 E=O_p\!\left(\frac r{\log r}\right).               \tag{5}
\]

Consequently the two rows `p^d` and `r^E` make the reciprocal payments

\[
 p^d\longrightarrow r^c,
 \qquad
 r^E\longrightarrow p^{K+t},                         \tag{6}
\]

without oversupplying either displayed column.  The still-unfunded
valuations at these columns are the positive integers

\[
 d-K-t,qquad E-c.                                    \tag{7}
\]

Given any real `A>0`, `K` and then `r` may be chosen so that both directed
logarithmic weights in (6) exceed `A`.

## Dirichlet and reciprocity

Use the simultaneous congruences

\[
 r\equiv p^K-1\pmod {p^{K+1}},
 \qquad
 r\equiv1\pmod4.                                    \tag{8}
\]

Their Chinese-remainder class is reduced modulo `4p^(K+1)`: it is odd and
is `-1` modulo `p`.  Dirichlet's theorem therefore supplies arbitrarily
large prime values of `r` in this class.  In particular

\[
 v_p(r+1)=K.                                          \tag{9}
\]

Quadratic reciprocity gives

\[
 \left(\frac pr\right)
 =\left(\frac rp\right)
 =\left(\frac{-1}p\right)=-1,                        \tag{10}
\]

where the reciprocity sign is positive because `r=1 mod 4`.  Write
`r-1=2^s m` with `m` odd.  Euler's criterion shows that the order of `p`
modulo `r` divides `r-1` but not `(r-1)/2`.  Hence its two-adic valuation
is exactly `s`.  Since `s>=2`, writing the order as `2d` makes `d` even,
and

\[
 p^d\equiv-1\pmod r.                                  \tag{11}
\]

Thus `c=v_r(p^d+1)` is a positive integer.

Set

\[
 t=1+\lfloor\log_p c\rfloor,
 \qquad E=p^t.                                        \tag{12}
\]

Then

\[
 c<E\le pc.                                           \tag{13}
\]

The exponent `E` is odd.  Odd-prime lifting using (9) now proves

\[
 v_p(r^E+1)=v_p(r+1)+v_p(E)=K+t,                      \tag{14}
\]

which is (3).

## The return never exhausts the original column

It remains to justify uniformly that `d>K+t` after taking the Dirichlet
prime sufficiently large.  Put

\[
 L=\log_p r,
 \qquad \ell=\log_p(r-1).
\]

Since `r^c` divides `p^d+1` and `p^d+1<p^(d+1)`, while (11) gives
`r-1<=p^d`,

\[
 cL<d+1,
 \qquad d\ge\ell.                                    \tag{15}
\]

Equations (12) and (15) imply

\[
 t<1+\log_p(d+1)-\log_pL.                            \tag{16}
\]

For fixed `L`, define

\[
 f_L(x)=x-1-\log_p(x+1)+\log_pL.
\]

This function is increasing for `x>=1`, because

\[
 f_L'(x)=1-\frac1{(x+1)\log p}>0.
\]

It follows from (15)--(16) that

\[
 d-t>f_L(d)\ge f_L(\ell).                             \tag{17}
\]

As `r` tends to infinity through the Dirichlet progression,

\[
 \ell=L+\log_p(1-r^{-1})=L+o(1),
\]

and therefore

\[
 f_L(\ell)
 =\ell-1-\log_p(\ell+1)+\log_pL
 =L-1+o(1)\longrightarrow\infty.                     \tag{18}
\]

Choose `r` beyond the point at which the last expression exceeds `K`.
Then (17) gives `d-t>K`, proving the second inequality in (2).  Since
all quantities are integral, the deficit `d-K-t` is at least one.

The same estimates bound the moving exponent.  The order divides `r-1`,
so `d<=(r-1)/2`.  Equations (13) and (15) give

\[
 E\le pc<\frac{p(d+1)}L
 \le\frac{p(r+1)}{2\log_p r}
 =O_p\!\left(\frac r{\log r}\right),                 \tag{19}
\]

which proves (5).  In particular, for every fixed `B>1` and `C_0>0`,

\[
 E<C_0r^B                                             \tag{20}
\]

once `r` is sufficiently large.  Thus the receiving row remains a
moving low-exponent sink in the sense used by the rank-free cascade.

Finally, `d` is even, so `p^d=1 mod 8`; this proves the first equality
in (4).  Since `r=1 mod 4` and `E` is odd, `r^E+1=2 mod 4`, proving the
second equality.

## The exact two-row cut

Define the positive odd integers

\[
 F=\frac{p^d+1}{2r^c},
 \qquad
 G=\frac{r^E+1}{2p^{K+t}},                            \tag{21}
\]

and let

\[
 I=p^{d-K-t}r^{E-c},
 \qquad O=FG.                                         \tag{22}
\]

Here `I` is exactly the missing input at the two displayed columns and
`O` is exactly the other odd output of the two rows.  Direct cancellation
gives

\[
 \boxed{
 \frac{4O}{I}
 =\left(1+\frac1{p^d}\right)
  \left(1+\frac1{r^E}\right).
 }                                                     \tag{23}
\]

The right side is the product of the two physical-row abundances.  It is
strictly greater than one.  Here `d>=2`, `E>=p>=3`, and `r` can be taken
at least five, so it is also less than

\[
 \frac{10}{9}\frac{126}{125}<2.
\]

Consequently

\[
 \boxed{2O<I<4O.}                                     \tag{24}
\]

Thus the local construction satisfies not only the two displayed column
capacities, but also the exact cost-two cut relation and its strict
abundance window.

## A concrete coprime-output example

Take

\[
 p=3,qquad K=1,qquad r=101.
\]

Then `r=2 mod 9`, `r=1 mod 4`, and exact calculation gives

\[
 \operatorname{ord}_{101}(3)=100,qquad
 d=50,qquad c=v_{101}(3^{50}+1)=1.
\]

Thus `t=1`, `E=3`, and

\[
 v_3(101^3+1)=2.
\]

The two column deficits are

\[
 50-2=48,qquad 3-1=2.                                \tag{25}
\]

The outside cofactors in (21) are

\[
 \begin{aligned}
 F&=5^3\cdot1181\cdot394201\cdot61070817601,\\
 G&=7\cdot13\cdot17\cdot37.
 \end{aligned}                                        \tag{26}
\]

In particular `gcd(F,G)=1`, so this example has no outside recipient
collision between the two displayed rows.  It still does not close the
outside columns.

## What this rules out, and what it does not

The construction shows that the following local information cannot by
itself exclude an immediate reciprocal sink:

* a primitive upward payment;
* a large return valuation;
* exact receiving capacities at both displayed bases;
* positive external deficits at both bases;
* cost one at both rows; and
* the exact two-row cut and abundance inequalities.

It does **not** construct a unitary perfect number or a complete physical
subsystem.  The input `I` in (22) has not been supplied.  Every prime
factor in `F` and `G` still needs a row with enough receiving capacity,
and common factors within either cofactor may themselves be repeated.
The example's coprimality only prevents a collision between `F` and `G`;
it does not close either successor forest.  No binary seed, full dyadic
ledger, or global abundance identity has been provided.

Accordingly a successful exclusion must use the ancestry and closure of
the external input and output in (22), or another genuinely global
constraint.  Exact local capacity and cut budgets alone still permit the
reciprocal moving-sink obstruction.
