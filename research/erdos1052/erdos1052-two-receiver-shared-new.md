# Spacing and abundance of shared two-receiver sites

Let `q` and `r` be distinct odd receiving primes in one actual
prime-power successor forest. Fix positive integers `h,k`, and list in
increasing order the distinct physical rows

\[
 x_1<\cdots<x_s
\]

such that `q^h r^k` divides `x_i+1`. The rows can be roots, internal
simple rows or leaves, and their ancestry paths may overlap. Put

\[
 M=q^h r^k.
\]

Then

\[
 x_i\ge 2Mi-1,\qquad
 x_j-x_i\ge2M(j-i),                                      \tag{1}
\]

and hence

\[
 s\le\left\lfloor\frac{x_s+1}{2M}\right\rfloor,
 \qquad
 \prod_{i=1}^s(x_i+1)\ge(2M)^s s!.                       \tag{2}
\]

The total abundance of these shared sites satisfies

\[
 \log\prod_{i=1}^s\left(1+\frac1{x_i}\right)
 \le \frac{H_s}{2M-1}
 \le \frac{1+\log s}{2M-1},                              \tag{3}
\]

where `H_s` is the `s`-th harmonic number. In particular, since a
unitary perfect number with binary exponent `a` has at most `a+1` odd
physical rows, all sites jointly paying at least `q^h` and `r^k` have
log abundance at most

\[
 \frac{1+\log(a+1)}{2q^h r^k-1}.                          \tag{4}
\]

## Proof

Every `x_i` is odd, while `M` is odd. The divisibility by `M` and the
parity of `x_i+1` therefore give

\[
 x_i+1=2M u_i
\]

for a positive integer `u_i`. Distinct rows give distinct `u_i`, so
their increasing ordering has `u_i\ge i`. This proves (1), and (2)
follows by multiplication. Finally

\[
 \log(1+1/x_i)
 \le 1/x_i
 \le 1/((2M-1)i).
\]

Summing and using `H_s\le1+\log s` proves (3). The standard valuation
balance gives the `a+1` row bound and hence (4).

There is also an exact pairwise form useful when the thresholds depend
on the chosen pair of sites:

\[
 q^{\min(v_q(x_i+1),v_q(x_j+1))}
 r^{\min(v_r(x_i+1),v_r(x_j+1))}
 \mid \frac{x_j-x_i}{2}.                                  \tag{5}
\]

Indeed both successors are divisible by twice the product on the left.

## Varying valuation thresholds

The fixed-threshold estimate can be summed without assuming that all
shared sites have the same valuations. Fix an integer `M₀` with
`M₀ ≥ 1`, and let
`S_*` be the sites with

\[
 q^{v_q(x+1)}r^{v_r(x+1)}\ge M_0,
 \qquad v_q(x+1),v_r(x+1)\ge1.
\]

Put `H=\lfloor\log_q M_0\rfloor` and let `H_{a+1}` be the harmonic
number. Partition `S_*` by the exact pair
`(h,k)=(v_q(x+1),v_r(x+1))`. Applying (3) to each occupied class and
using that every class has at most `a+1` rows gives

\[
 \log\prod_{x\in S_*}(1+1/x)
 \le \frac{15}{29}H_{a+1}
 \sum_{\substack{h,k\ge1\\q^h r^k\ge M_0}}\frac1{q^h r^k}. \tag{6}
\]

Here `q^h r^k≥3·5=15`, so
`1/(2q^h r^k-1)≤15/(29q^h r^k)`.

For `1\le h\le H`, sum first over all admissible `k`. The geometric
tail is at most

\[
 \frac{r}{r-1}\frac{q^h}{M_0},
\]

and the outside factor `q^{-h}` leaves at most
`r/((r-1)M₀)` for each `h`. For `h>H`, discard the product constraint
and sum both geometric tails. Since `q^{-H}<q/M₀`, this part is at most

\[
 \frac{q}{(q-1)(r-1)M_0}.
\]

Consequently

\[
 \boxed{\quad
 \log\prod_{x\in S_*}(1+1/x)
 \le \frac{15H_{a+1}}{29M_0}
 \left(\frac{(H+1)r}{r-1}
       +\frac{q}{(q-1)(r-1)}\right).\quad}                 \tag{7}
\]

The harmless `H+1` also covers `H=0`. Swapping `q,r` and taking the
smaller bound is allowed. Independently of this summation, the always
valid row-count estimate is

\[
 \log\prod_{x\in S_*}(1+1/x)\le\frac{a+1}{2M_0-1},          \tag{8}
\]

because every row in `S_*` is at least `2M₀-1`.

## Adding the dyadic cost and the component budget

The preceding estimates can be sharpened for rows of large dyadic
cost.  Let `C` be the total dyadic cost of a collection of physical
rows, so the collection has at most `C` rows.  Fix `c₀ ≥ 1`.  For the
same two receivers `q,r`, let `S(c₀,M₀)` contain the rows `x` for which

\[
 c_x:=v_2(x+1)\ge c_0,
 \qquad q^{v_q(x+1)}r^{v_r(x+1)}\ge M_0,
\]

with both odd valuations positive.  Partition by the exact triple
`(c,h,k)`.  In one class put `N=2^c q^h r^k` and write the ordered rows
as `x_i+1=Nu_i`.  The distinct positive integers `u_i` satisfy
`u_i ≥ i`.  Also `N ≥ 2·3·5=30`, since the receivers are distinct odd
primes.  Therefore

\[
 \log(1+1/x_i)
 \le \frac1{Nu_i-1}
 \le \frac{30}{29Nu_i}.
\]

Every exact class contains at most `C` rows.  Summing first over `c`
and then using the geometric sum evaluated in the proof of (7) gives

\[
 \boxed{\quad
 \log\prod_{x\in S(c_0,M_0)}(1+1/x)
 \le \frac{30}{29}\,2^{1-c_0}\frac{H_C}{M_0}
 \left(\frac{(H+1)r}{r-1}
       +\frac{q}{(q-1)(r-1)}\right),\quad}                 \tag{9}
\]

where `H=⌊log_q M₀⌋`.  As before, one may swap `q,r` and take the
smaller result.  Thus arbitrarily many high-cost, high-product shared
sites have exponentially small total abundance in `c₀`.  One may also
take the minimum of (9) and (7); the latter is stronger at `c₀=1`,
while (9) gains exponentially as `c₀` grows.  Here `H_C` denotes the
`C`-th harmonic number.

Now take one strongly connected component of repeated origins.  Let
`I,O` be its exterior incoming and outgoing odd products, `C` its total
dyadic cost, and `A_C` the abundance of all its physical rows.  The
component identity gives

\[
 A_C=\frac{2^C O}{I}\ge1+\frac1I,
 \qquad C=\lceil\log_2(I/O)\rceil.                         \tag{10}
\]

Consequently, after deleting the rows in `S(c₀,M₀)`, the rows left in
the component have log abundance at least

\[
 \log(1+1/I)-
 \frac{30}{29}\,2^{1-c_0}\frac{H_C}{M_0}
 \left(\frac{(H+1)r}{r-1}
       +\frac{q}{(q-1)(r-1)}\right).                       \tag{11}
\]

If the right side is positive, at least one component row either has
dyadic cost below `c₀`, fails to pay both receivers, or has joint
`q,r` product below `M₀`.  This is the promised component-budget
consequence of the fixed-pair estimate.

## Using the full component abundance

The component cut gives more than the existence of one exceptional
row when the exceptional rows carry only a controlled fraction of the
abundance.  Write

\[
 \Delta=2^C O-I>0,
 \qquad
 g_C=\log A_C=\log(1+\Delta/I).                            \tag{11a}
\]

First fix common valuation thresholds `h,k`, put `M=q^h r^k`, and let
`R` be the component rows which do not satisfy both thresholds.  Put
`b_R=\sum_{x\in R}\log(1+1/x)`.  Applying (3) to the other component
rows, whose number is at most `C`, gives the allocation inequality

\[
 g_C\le b_R+\frac{H_C}{2M-1}.                             \tag{11b}
\]

If the exceptional rows carry at most a fraction `1-θ` of the full
component log abundance, where `0<θ≤1`, then

\[
 2M-1\le\frac{H_C}{\theta g_C}
 \le\frac{1+\log C}{\theta g_C},
 \qquad
 \boxed{\ C\ge\exp(\theta g_C(2M-1)-1).\ }               \tag{11c}
\]

This is a collective cost bound: it uses the abundance of all shared
sites, not merely the smallest row.  The exact integer gap in (11a)
also gives

\[
 C\ge
 \exp\!\left(\frac{\theta\Delta(2M-1)}{I+\Delta}-1\right),\tag{11d}
\]

because `log(1+Δ/I) ≥ Δ/(I+Δ)`.  In particular, if
`A_C≥1+η` for fixed `η>0`, then a fixed abundance fraction carried at
common `q^h,r^k` sites costs at least
`exp(θ log(1+η)(2q^h r^k-1)-1)` dyadic units.

There is an analogous statement when only the actual joint product is
bounded below and the two valuations may trade off.  Let `R_*` be the
component rows outside `S_*`, and let `b_*` be their log abundance.
With

\[
 B_{q,r}(M_0)=
 \frac{(H+1)r}{r-1}+\frac{q}{(q-1)(r-1)},
 \qquad H=\lfloor\log_q M_0\rfloor,
\]

the sharpened (7) gives

\[
 g_C\le b_*+\frac{15H_C B_{q,r}(M_0)}{29M_0}.             \tag{11e}
\]

Thus `b_*≤(1-θ)g_C` implies

\[
 \boxed{\quad
 C\ge\exp\!\left(
       \frac{29\theta g_C M_0}{15B_{q,r}(M_0)}-1\right).
 \quad}                                                   \tag{11f}
\]

Since `B_{q,r}(M₀)=O_{q,r}(1+log M₀)`, an
abundance-heavy component supported mainly on varying-threshold shared
sites needs cost exponential in `M₀/log M₀`.  Conversely, since every
component cost is at most `a+1`, the same hypotheses force

\[
 \frac{M_0}{B_{q,r}(M_0)}
 \le\frac{15(1+\log(a+1))}{29\theta g_C}.                 \tag{11g}
\]

For `g_C` and `θ` bounded below, this is
`M₀=O_{q,r}(log(a+1) log log(a+3))`; with fixed common thresholds,
(11c) gives the stronger `q^h r^k=O(log(a+1))`.
Consequently there is no unbounded family satisfying the same
abundance-fraction hypotheses in which the fixed common product grows
faster than `log a`, or the varying-threshold cutoff grows faster than
`log a log log a`, for one fixed receiver pair.

The hypotheses about `b_R` or `b_*` are essential.  A single small
exceptional row can carry a fixed fraction of `g_C`, while arbitrarily
many very large shared rows contribute almost no abundance.  Also, an
abundance lower bound such as `g_C≥g₀>0` is not automatic for each
component: the exact cut permits `Δ=1` and exponentially large `I`.
The elementary smallest-row estimates below prove that an exception
exists in many ranges, but do not establish the required abundance
fraction.  That fraction is the remaining structural target.

### An exact prime-power component ledger where the fraction vanishes

In fact, conservation and the component cut alone cannot supply such
a fraction, even for one fixed receiver pair and actual prime-power
rows.  For `t≥0` put

\[
 m_t=122t+1,
 \qquad e_t=45m_t,
 \qquad w_t=3^{e_t},
 \qquad T_t=\frac{w_t+1}{4\cdot61}.
\]

The exponent `e_t` is odd.  Moreover

\[
 3^3\equiv-1\pmod7,qquad
 3^9\equiv-1\pmod {19},qquad
 3^5+1=4\cdot61.
\]

The quotients `e_t/3=15m_t`, `e_t/9=5m_t`, and `e_t/5=9m_t`
are odd.  Since `m_t≡1 (mod 61)`, odd-prime lifting gives

\[
 7\cdot19\mid T_t,qquad v_{61}(w_t+1)=1,qquad
 v_2(w_t+1)=2.                                            \tag{11h}
\]

Take a repeated origin row `w_t=3^{e_t}` and its simple child row
`61`.  Declare the odd factors in `T_t`, and the factor `31` from
`61+1=2·31`, to be repeated outputs of this local ledger.  Cancelling
the simple child gives the exact compressed-group identity

\[
 w_t\left(1+\frac1{w_t}\right)
     \left(1+\frac1{61}\right)
 =2^3D_t,
 \qquad D_t=31T_t.                                       \tag{11i}
\]

Thus this is a singleton-component cut with exterior input `I_t=w_t`,
exterior output `O_t=D_t`, dyadic cost `C=3`, and actual physical rows
`3^{e_t},61`.  Its abundance and integer gap are

\[
 A_t=\left(1+3^{-e_t}\right)\frac{62}{61}
     =\frac{2^3D_t}{w_t},
 \qquad
 2^3D_t-w_t=4T_t+1.                                     \tag{11j}
\]

The origin row co-supplies the fixed receivers `q=7,r=19`, while the
row `61` does not.  Consequently the fraction of this component's log
abundance carried by the shared sites is exactly

\[
 \theta_t=
 \frac{\log(1+3^{-e_t})}
      {\log(1+3^{-e_t})+\log(62/61)}\longrightarrow0.     \tag{11k}
\]

Already at `t=0`, `e_0=45` and this fraction is about
`2.082·10^{-20}`.  All displayed physical rows are genuine prime
powers and every displayed successor identity is exact.  This is not
a unitary perfect number: it leaves the repeated valuation balance of
the factors of `D_t`, their downstream components, and the exterior
supply of `3^{e_t}` unresolved.  It proves the narrower but decisive
point that no positive uniform `θ` in (11c) can follow from component
conservation, the cut identity, fixed receivers, and prime-power row
arithmetic alone.  A successful closure must use the downstream
balance of `T_t` or another global embedding restriction.

There is a simpler bound that is uniform even when each row chooses a
different pair of receivers.  For a real `M ≥ 1`, let `E_M` be the
component rows for which *some* two distinct repeated receiving primes
`q,r` satisfy

\[
 q^{v_q(x+1)}r^{v_r(x+1)}\ge M.
\]

For each such row choose one witnessing pair.  The preceding one-row
calculation gives

\[
 \log(1+1/x)\le\frac{30}{29\,2^{c_x}M}.
\]

Since `2^{-c} ≤ c/2` for every positive integer `c`, summing over the
component yields

\[
 \boxed{\quad
 \log\prod_{x\in E_M}(1+1/x)\le\frac{15C}{29M}.
 \quad}                                                    \tag{12}
\]

If one retains only rows in `E_M` with `c_x≥c₀`, there are at most
`C/c₀` of them, and each contributes at most
`30/(29·2^{c₀}M)`.  Thus the pair-independent high-cost tail satisfies

\[
 \boxed{\quad
 \log\prod_{\substack{x\in E_M\\c_x\ge c_0}}(1+1/x)
 \le\frac{30C}{29c_0 2^{c_0}M}.
 \quad}                                                    \tag{12a}
\]

For `c₀=1` this is (12); for `c₀≥2` it is strictly sharper.  Unlike
(9), it permits the witnessing receiver pair to vary from row to row.
It is a direct cost-and-size estimate rather than a new spacing
phenomenon, and on its own it still allows the complementary low-cost
rows to carry all required abundance.

It follows from (10) that the complementary rows have log abundance
at least

\[
 \log(1+1/I)-\frac{15C}{29M}.                              \tag{13}
\]

The same estimate extends to any prescribed minimum receiver
multiplicity.  For `k≥2`, let

\[
 P_k=3\cdot5\cdot7\cdots p_k
\]

be the product of the `k` smallest odd primes, and let `E_M^{(k)}` be
the component rows for which some `k` distinct repeated receivers have
joint full prime-power product at least `M`.  If `Q` is one witnessing
product and `N=x+1`, then

\[
 N\ge2^{c_x}Q,\qquad N\ge2P_k,
\]

and hence

\[
 \log(1+1/x)
 \le\frac1{N-1}
 \le\frac{2P_k}{2P_k-1}\frac1{2^{c_x}M}.
\]

Summing `2^{-c_x}≤c_x/2` gives

\[
 \boxed{\quad
 \log\prod_{x\in E_M^{(k)}}(1+1/x)
 \le\frac{P_k}{2P_k-1}\frac{C}{M},
 \quad}                                                    \tag{13a}
\]

so its complementary rows carry log abundance at least

\[
 \log(1+1/I)-\frac{P_k}{2P_k-1}\frac{C}{M}.              \tag{13b}
\]

For `k=2`, `P₂=15`, and (13a) is exactly (12).  The coefficient tends
to `1/2` as `k` grows.  Thus higher receiver multiplicity improves the
aggregate complement bound, but only by a bounded constant factor; it
does not by itself contradict unbounded component cost.

In particular, if

\[
 M>\frac{15}{29}C(I+1),
\]

then the component contains a row outside `E_M`, because
`log(1+1/I) ≥ 1/(I+1)`.  This conclusion allows arbitrary shared-site
intersections and arbitrary choices of the two receivers from row to
row.

The bare existence conclusion again has an elementary comparison.
Since the component has at most `C` rows, its smallest physical row
`x_min,C` satisfies

\[
 x_{\min,C}<\frac{C}{\log(1+1/I)}.
\]

Every two-receiver product in its successor is at most
`(x_min,C+1)/2`.  Thus an escape row already exists whenever

\[
 M\ge \frac{C}{2\log(1+1/I)}+\frac12.                    \tag{13c}
\]

Using only `log(1+1/I) ≥ 1/(I+1)`, this elementary threshold is at
most `C(I+1)/2+1/2`.  Consequently, when `C(I+1)>29`, it is smaller
than the sufficient threshold `(15/29)C(I+1)` above.  The useful extra
content of (12)--(13) is therefore the quantitative abundance retained
by *all* complementary rows, rather than row existence by itself; for
small component parameters it can also give the lower existence
threshold.

## Global abundance mass outside large co-supply

For a unitary perfect number of binary exponent `a`, the total dyadic
cost of all odd physical rows is exactly `a+1`, and their abundance is

\[
 A_{\rm odd}=\frac{2}{1+2^{-a}}.
\]

Apply (12) to all odd rows, with `C=a+1`.  Although the rows can belong
to different components and use different witnessing pairs, the same
one-row proof gives

\[
 \log\prod_{x\in E_M}(1+1/x)
 \le\frac{15(a+1)}{29M}.                                  \tag{14}
\]

Taking `M=2(a+1)`, the complementary rows carry log abundance at least

\[
 \delta_a:=
 \log\!\left(\frac{2}{1+2^{-a}}\right)-\frac{15}{58}
 \ge \log(4/3)-\frac{15}{58}>0.029.                       \tag{15}
\]

Thus the conclusion here is not merely that one exceptional row
exists: a uniformly positive amount of the total odd abundance is
carried by rows at which every pair of distinct repeated receivers has
joint product below `2(a+1)`.

For comparison, existence of one such row follows more strongly from
an elementary smallest-row argument, without (12).  There are at most
`a+1` odd rows.  Put

\[
 L_a=\log\!\left(\frac{2}{1+2^{-a}}\right).
\]

The smallest odd physical row `x_min` satisfies

\[
 \log(1+1/x_{\min})\ge\frac{L_a}{a+1},
 \qquad
 x_{\min}<\frac{a+1}{L_a}
 \le\frac{a+1}{\log(4/3)}.                                \tag{16}
\]

Every product of two distinct repeated-prime powers in its successor
divides the odd part of `x_min+1`.  It is therefore at most
`(x_min+1)/2<2(a+1)`, so `x_min` already lies outside
`E_{2(a+1)}`.  Numerically,

\[
 x_{\min}<3.477(a+1),
 \qquad
 x_{\min}<\left(\frac1{\log2}+o(1)\right)(a+1)
           =(1.443+o(1))(a+1).                            \tag{17}
\]

Equations (14)--(15) should therefore not be advertised as a new
escape-row existence theorem or a better linear row bound.  Their
additional content is the uniform positive **aggregate abundance** of
the whole low-product or non-co-supplying complement, which the single
smallest-row comparison does not provide.

## Consequence for the two-receiver programme

The common-site intersection in the union count cannot be charged once
per receiving prime. It can instead be charged to height or abundance:
a large common product `q^h r^k` makes the sites sparse and gives them
negligible aggregate abundance. Thus a two-receiver proof can split at
a threshold `M_0`:

1. Shared sites whose actual joint product is at least `M_0` satisfy
   the varying-threshold bounds (7) and (8). For one fixed pair
   `h,k`, (4) retains the sharper
   `(1+log(a+1))/(2q^h r^k-1)` bound.
2. At sites below that threshold, at least one of the two receiving
   valuations is small. Those payments must be handled by the existing
   one-column packet estimates or a bounded-product residue argument.

This is a genuine uniform estimate for the shared sites, but it does
not yet bound the binary exponent.  Equations (11)--(17) now show
precisely where the displaced abundance goes: a positive amount must
be supplied by low-cost, unary-receiver, or low-joint-product rows.
The existence and linear size of one such row are already consequences
of the elementary smallest-row argument (16), so they provide no new
leverage.  What is still missing is a theorem that makes these rows
consume an unbounded additional cost, or bounds their permitted
ancestry and total abundance below `δ_a`.  A fixed number of small
escape rows can carry the required abundance while other, very large
shared rows absorb almost all `a+1` dyadic units.  Neither (9) nor (14)
rules out that configuration.  Also the component threshold in (13)
depends on `I`, which can be as large as the binary transfer and hence
exponential in `a`.  These are genuine remaining gaps, not losses in
the summation.

## Exact local check

The terminal cost-three component with physical rows `9,49,125` has

\[
125+1=2\cdot3^2\cdot7.
\]

For `q=3,r=7,h=2,k=1`, it has `M=63`, `s=1`, and (1) is sharp:
`125=2M-1`. Its shared-site abundance is `126/125`, below
`exp(1/125)` as required by the sharpened (3). This example shows both
that co-supply occurs
in an exact local component and that the spacing bound has the correct
constant.
