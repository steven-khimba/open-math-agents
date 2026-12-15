# A maximal-cut bound for suppliers of one repeated prime

Let

\[
 S=2^a+1
\]

be the binary seed of a unitary perfect number, and let `F` be its actual
simple binary forest, stopped at repeated odd bases.  Fix a repeated odd
prime `q`.  Let

\[
 P_q=\{p\in F:q\mid p+1\},\qquad
 h_p=v_q(p+1),qquad
 m=|P_q|,
\]

and put

\[
 T=\sum_{p\in P_q}h_p=v_q(D_1),                     \tag{1}
\]

where `D_1` is the indirect odd transfer supplied by the simple rows of
`F`.  Thus every member of `P_q` is a physical supplier site, and `T`
counts valuation units rather than sites. Assume `P_q` is nonempty;
otherwise `T=0` and there is no receiver concentration to analyse.

Order `P_q` by simple ancestry.  Write `d` for the height of this poset,
that is, the largest number of `q`-supplier sites on one root-to-leaf path.
Let `A` be the set of maximal members of `P_q`, put

\[
 w=|A|,
 \qquad T_A=\sum_{p\in A}h_p,
 \qquad c_h=\#\{p\in A:h_p=h\}.                     \tag{2}
\]

The set `A` is an antichain.  In fact `w` is the width of the supplier
poset.  Every supplier has a maximal supplier descendant, and incomparable
suppliers have distinct maximal descendants because `F` is a forest.
Hence every antichain injects into `A`.  In particular

\[
 m\le dw,
 \qquad w\ge\left\lceil\frac md\right\rceil.       \tag{3}
\]

The results below use no bound on the width or on the support of the full
binary transfer.

## The elementary depth and dyadic bounds

For `n>=0`, define

\[
 L_q(a)=\max\{n:q^n n!\le 2^a+1\}.                 \tag{4}
\]

Partition `P_q` according to the number of supplier sites on the path from
its seed root to the given row.  There are at most `d` classes and each is
an antichain.  For an antichain `B` of `n` suppliers, the common-floor
spacing bound gives

\[
 q^n n!\le\prod_{p\in B}p\le S.
\]

Consequently

\[
 \boxed{m\le dL_q(a).}                              \tag{5}
\]

Stirling's formula gives, uniformly for fixed `q`,

\[
 L_q(a)=(1+o(1))\frac{a\log 2}{\log a}.             \tag{6}
\]

Let `C` be the total dyadic cost of `F`, and let `D` be its complete odd
transfer.  The exact binary balance is

\[
 a+1=C+\lceil\log_2D\rceil.
\]

Since `q^T|D` and every supplier row has positive dyadic cost,

\[
 \boxed{T\log_2q+m\le a+1.}                         \tag{7}
\]

Equations (5)--(7) are complementary: (5) controls the number of sites
from their ancestry depth, while (7) controls the total valuation and the
physical cost on their rows.

## The maximal-supplier cut

Let `A_0` be the members of `A` which are simple seed roots.  For every
member of `A\setminus A_0`, retain all of its strict simple ancestors, and
call their union `U`.  This is ancestor-closed and contains every member of
`P_q\setminus A`: a nonmaximal supplier has a maximal supplier below it.
No member of `A` lies in `U`.

Let `R_U` be the product of the simple seed roots in `U`, `C_U` the total
dyadic cost of its rows, and `O_U` its complete odd boundary product,
including repeated outputs with multiplicity.  Exact cut cancellation
gives

\[
 \prod_{x\in U}\left(1+\frac1x\right)
   =\frac{2^{C_U}O_U}{R_U}.                           \tag{8}
\]

If `U` is nonempty, its abundance is strictly below two, so

\[
 2^{C_U-1}O_U<R_U.                                   \tag{9}
\]

The boundary product contains every nonroot member of `A` once and all
`q`-payments made at the earlier supplier sites.  Therefore

\[
 q^{T-T_A}\prod_{p\in A\setminus A_0}p\mid O_U.     \tag{10}
\]

Moreover `(prod_{p in A_0}p)R_U` is a product of distinct simple seed
roots and divides `S`.  Multiplying (9) by the root factors in `A_0`
therefore gives

\[
 2^{C_U-1}q^{T-T_A}\prod_{p\in A}p<S                \tag{11}
\]

when `U` is nonempty.  If `U` is empty, then `P_q=A=A_0` and simply
`prod_{p in A}p|S`.  These two cases will be combined below.  Notice also
that

\[
 C_U\ge m-w,                                         \tag{12}
\]

because `U` contains the `m-w` nonmaximal supplier rows and each such row
has cost at least one.

At a fixed height `h`, write

\[
 p+1=2q^h k_p.
\]

The positive integers `k_p` are distinct as `p` runs through the `c_h`
members of `A` at that height.  Hence their product is at least `c_h!`,
and `p>=q^h k_p`.  Substitution in (11), with the empty-`U` case handled
directly, proves the main inequality

\[
 \boxed{
 T\log_2q+(m-w-1)_+
   +\sum_{h\ge1}\log_2(c_h!)
 \le \log_2(2^a+1).
 }                                                     \tag{13}
\]

Here `x_+=max(x,0)`.  The harmless loss of one in `(m-w-1)_+` is exactly
the factor two allowed by the strict abundance bound in (9).

There is a complementary common-floor version.  The integers

\[
 n_p=\frac{p+1}{2q}\qquad(p\in A)
\]

are all distinct, and `p>=qn_p`.  Thus `prod_A p>=q^w w!`, and the same
cut proves

\[
 \boxed{
 (T-T_A+w)\log_2q+(m-w-1)_++\log_2(w!)
 \le\log_2(2^a+1).
 }                                                     \tag{14}
\]

Equation (13) retains the full valuation `T`, while (14) retains one
`q`-copy per maximal site and a factorial across all height classes.
Neither uniformly dominates the other.

## Removing the individual height classes

Let

\[
 r=\#\{h:c_h>0\}.
\]

Since the `r` occupied positive heights are distinct,

\[
 \frac{r(r+1)}2\le T_A\le T,
 \qquad r<\sqrt{2T}.                                 \tag{15}
\]

The multinomial coefficient satisfies

\[
 \frac{w!}{\prod_hc_h!}\le r^w.
\]

Using also `prod_h c_h!>=1`, equation (13) yields the completely numerical
form

\[
 \boxed{
 T\log_2q+(m-w-1)_+
 +\max\!\left\{0,\log_2(w!)-\frac w2\log_2(2T)\right\}
 \le\log_2(2^a+1).
 }                                                     \tag{16}
\]

Together with `w>=ceil(m/d)`, this supplies a genuine extra penalty when
the maximal supplier layer is large compared with `sqrt(T)`.  The sharper
height-class form (13) should be retained when many maximal sites have the
same valuation.

## Asymptotic consequences and the remaining escape

From (5)--(6),

\[
 d=o(\log a)\quad\Longrightarrow\quad m=o(a).        \tag{17}
\]

At depth `d=O(log a)`, the same argument gives only `m=O(a)`, no better
than the dyadic row budget.  Thus logarithmic supplier depth is the
natural boundary of the elementary Dilworth-factorial estimate.

If `T>=delta a` for a fixed `delta>0`, averaging and (5) give

\[
 \max_{p\in P_q}h_p
 \ge\frac{T}{m}
 \ge\frac{T}{dL_q(a)}
 \ge(\delta+o(1))\frac{\log_2a}{d}.                  \tag{18}
\]

In particular, sublogarithmic depth forces an unbounded one-site
`q`-valuation.  Independently, if `m=o(a)` and `T>=delta a`, then
`max h_p>=T/m` tends to infinity without any depth hypothesis.

These conclusions do not exclude linear transfer to a fixed receiver.
A single supplier chain can have `w=1`, `m=O(log a)` and place
`T` proportional to `a` at one physical row while satisfying
(5), (7), and (13)--(16), provided the ordinary transfer budget has
enough room.  More generally the factorial term controls width and
height repetition, not a large valuation concentrated at one site.
Consequently the fixed-small-receiver branch of the linear-scale frontier
still requires a uniform one-site valuation bound, a seed-order collision,
or another global obstruction along comparable supplier paths.

