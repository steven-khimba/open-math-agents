# Exterior width forced by the seed divisor layers

This note couples the number of odd divisor layers in the binary exponent
to the number of physical odd bases outside the binary seed.  The bound is
unconditional and uses one common transfer budget for repeated seed roots
and charged terminal descendants.  It does not assume bounded width,
bounded depth, or fixed transfer.

The joint Mersenne/transfer count is the binary-seed specialisation of the
exact identity in
`erdos1052-pratt-replenishment.md#all-primitive-layers-with-a-shared-mersenne-budget`.
The explicit exterior-width form below is recorded for use with the
effective seed-order recursion; no priority over that identity is claimed.

Let

\[
 n=2^a\prod_{p\in\mathcal P}p^{e_p}
\]

be unitary perfect.  Write

\[
 a\ge1,\qquad
 a=2^u m,\qquad m\text{ odd},\qquad k=\tau(m),          \tag{1}
\]

where the standard parity argument excludes an odd unitary perfect
number, so the binary exponent is positive.

Let `D` be the total odd transfer from the binary group to repeated
odd bases.  Thus, in the notation of
`erdos1052-fixed-transfer-dichotomy.md`,

\[
 m_0\prod_{p\in F_{2^a}}m_p=D,                         \tag{2}
\]

where `m_0` is the repeated-base-supported part of `2^a+1` and `m_p`
is the repeated-base-supported odd output of the simple binary-forest row
`p`.  Put

\[
 t_{\rm ext}=\#\{p\in\mathcal P:p\nmid2^a+1\}.         \tag{3}
\]

Write also

\[
 t_{\rm ext}^{(1)}
 =\#\{p\in\mathcal P:p\nmid2^a+1,\ e_p=1\}.
\]

Thus `t_ext^(1)` counts only exterior simple bases, and
`t_ext^(1)<=t_ext`.

## One primitive seed representative per divisor layer

For every divisor `d|m`, Bang--Zsigmondy supplies a prime `z_d` of
base-two order

\[
 \operatorname{ord}_{z_d}(2)=2^{u+1}d                 \tag{4}
\]

which divides `2^{2^u d}+1` and hence `2^a+1`.  The only exception is
the order-six case `u=0,d=3`.  Put

\[
 \epsilon_Z=\mathbf1_{u=0,\ 3\mid m}.                 \tag{5}
\]

The orders in (4) are distinct, so the seed contains at least

\[
 k-\epsilon_Z                                           \tag{6}
\]

distinct primitive representatives.

For every available representative put

\[
 w_d=v_{z_d}(2^a+1),\qquad
 E=\sum_{\substack{d\mid m\\(u,d)\ne(0,3)}}(w_d-1).
\]

Odd lifting gives

\[
 w_d=v_{z_d}(2^{2^u d}+1)+v_{z_d}(m/d).
\]

In particular `E` is a nonnegative integer determined by the chosen
primitive representatives.  A representative with `w_d>1` is necessarily
a repeated base, since the binary seed alone supplies it more than once.

Partition these representatives into repeated seed bases and simple seed
roots.  Let `R_0` be the number of repeated representatives.  Since every
simple representative has `w_d=1`, the repeated representatives consume
exactly `R_0+E` valuation copies in `m_0`:

\[
 R_0+E\le\Omega(m_0).                                  \tag{7}
\]

There are therefore at least `k-epsilon_Z-R_0` simple primitive seed
roots.

## Distinct roots force distinct terminals

The simple descendant trees of distinct simple seed roots are disjoint.
Indeed a simple row has exponent one and hence a unique supplier; in
particular one seed root cannot reappear below another root.  Choose one
terminal simple descendant in each of the above trees.  The chosen
terminals are distinct.

Call a chosen terminal charged when its full odd output `m_p` is greater
than one.  If `C_0` is their number, (2) gives the **joint** bound

\[
 R_0+E+C_0
 \le \Omega(m_0)+\sum_{\substack{p\text{ chosen terminal}\\m_p>1}}
                    \Omega(m_p)
 \le\Omega(D).                                         \tag{8}
\]

It is important here that repeated seed representatives and charged
terminals are not charged to two separate copies of `Omega(D)`; they are
disjoint physical factors in the same exact product (2).

At least

\[
 k-\epsilon_Z-R_0-C_0
 \ge k-\epsilon_Z-\Omega(D)+E                         \tag{9}
\]

chosen terminals are consequently uncharged.  Such a terminal `q`
satisfies `q+1=2^c`, so it is a Mersenne prime.  If `q>3`, primality
forces `c` to be an odd prime and
`ord_q(2)=c`, which is odd.  It therefore cannot divide `2^a+1`, since
every odd prime divisor of that number has even base-two order.  The only
Mersenne terminal which can also be a seed prime is `q=3`, and this occurs
only when `a` is odd, equivalently `u=0`.

Let `I_3` be one when the representative `z_1=3` is simple, and zero
otherwise.  Then `I_3<=1_(u=0,3 does not divide m)`: if `3|m`, odd lifting
gives

\[
 v_3(2^a+1)=1+v_3(m)\ge2,
\]

so `3` is repeated.  All uncharged chosen terminals other than this
possible simple row `3` are exterior simple bases.  Thus (8)--(9) give the
valuation-sensitive bound

\[
 \boxed{
 t_{\rm ext}^{(1)}
 \ge k-\epsilon_Z-\Omega(D)+E-I_3.
 }                                                       \tag{10}
\]

The order-six exception and the possible seed terminal `3` do not cost two
units.  Indeed, if `u=0` and `3|m`, the term from `d=1` contributes at least
`v_3(m)` to `E` and `I_3=0`, cancelling `epsilon_Z=1` and giving
`t_ext^(1)>=k-Omega(D)+v_3(m)-1`.  In all cases,

\[
 \boxed{
 t_{\rm ext}^{(1)}
 \ge k-\Omega(D)-\mathbf1_{u=0,\ 3\nmid m}.
 }
\]

In particular, uniformly in every unitary perfect number,

\[
 \boxed{\tau(m)\le t_{\rm ext}^{(1)}+\Omega(D)+1
                    \le t_{\rm ext}+\Omega(D)+1.}     \tag{11}
\]

These are counts of physical exterior simple bases, not valuation copies.
More precisely, at least the right side of (9), minus the possible seed
base three, are distinct exterior Mersenne terminal rows.  If `r_ext` is
the number of exterior repeated bases, these rows are disjoint from them,
so (10) also gives

\[
 t_{\rm ext}\ge
 k-\epsilon_Z-\Omega(D)+E-I_3+r_{\rm ext}.
\]

This last refinement does not improve the uniform two-parameter bound:
`r_ext` can be zero, since the transfer may be supported entirely on
repeated seed bases.

## Eliminating the unknown layer count from the effective recursion

The audited seed-order-group bound in
`erdos1052-seed-order-group-effective-bound.md` bounds `a` effectively in
terms of `k=tau(m)` and `t_ext`.  Equation (11) removes `k` from that
bound.  The recursion still uses the total exterior count `t_ext`, not only
`t_ext^(1)`: a lower bound for the simple count does not cap the number of
exterior repeated rows.  For integers `T,J>=0`, put

\[
 K=T+J+1,
 \qquad
 \Delta(N)=\frac1{2(8\max(1,N))^{2^N}},                \tag{12}
\]

and define integers

\[
 \begin{split}
 M_0&=T,\\
 G_j&=\left(\frac{16K}{\Delta(M_j)}\right)^2,\\
 M_{j+1}&=M_j+\lceil G_j\rceil+1
       \qquad(0\le j<K).
 \end{split}                                           \tag{13}
\]

Finally put

\[
 F(T,J)=\left\lceil\log_2\frac4{\Delta(M_K)}\right\rceil.
                                                               \tag{14}
\]

Then every unitary perfect number satisfies the completely explicit
bound

\[
 \boxed{a\le F(t_{\rm ext},\Omega(D)).}                \tag{15}
\]

Indeed (11) gives `k<=K`.  Let `L_j` be the original recursion with
parameters `k,t_ext`.  Inductively `L_j<=M_j` for every `j<=k`:
`Delta` is decreasing, so `L_j<=M_j` and `k<=K` imply that the original
stage increment is at most the majorant increment in (13).  Hence
`L_k<=M_k<=M_K`, and the audited bound
`a<=ceil(log_2(4/Delta(L_k)))` gives (15).

The same comparison shows that `F(T,J)` is nondecreasing separately in
`T` and `J`: increasing either parameter increases `K`, never decreases
the initial state or any common-stage increment, and appends additional
positive stages when `K` grows.  Thus (15) is uniform over all
`t_ext<=T` and `Omega(D)<=J`.

## Consequences and limits

At fixed transfer `D`, (10) shows that unbounded divisor-layer count
forces exterior width to grow at least linearly:

\[
 t_{\rm ext}^{(1)}\ge\tau(m)-O_D(1).                   \tag{16}
\]

Thus a fixed-transfer family with `tau(m)->infinity` has an unbounded
number of **physical exterior simple** Mersenne terminal rows.  This does
not by itself select a side of the limiting-forest escape dichotomy: moving
terminal rows may tend to infinity and disappear from every diagonal
limit.  Additional stabilisation would be needed for that conclusion.

More generally, (15) gives an effective bound without retaining `k` as
a parameter.  For fixed `D` and any exterior-width cap `T`, monotonicity
of `F` gives

\[
 a\le F(T,\Omega(D))\qquad(t_{\rm ext}\le T).          \tag{17}
\]

Consequently, along every fixed-transfer sequence with `a->infinity`,

\[
 \boxed{t_{\rm ext}\longrightarrow\infty.}             \tag{18}
\]

This is convergence along the whole sequence, not merely unboundedness:
otherwise some fixed `T` would occur on an unbounded subsequence and
contradict (17).

There is also a dyadic-cost restriction.  Let `C_bin` be the dyadic cost
of the binary simple forest and put `J=Omega(D)`.  The uncharged terminals
in (9) lie in that forest, have distinct Mersenne exponents `c`, and each
`c` is the dyadic cost of its physical row.  If

\[
 U=\max\{0,k-\epsilon_Z-\Omega(D)+E\},
\]

then, writing `ell_j` for the `j`-th prime,

\[
 C_{\rm bin}\ge\sum_{j=1}^{U}\ell_j.                  \tag{19}
\]

The exact residual balance is
`a+1=C_bin+ceil(log_2 D)`.  Since an odd integer with `J` prime factors
counted with multiplicity is at least `3^J`, (19) gives the joint bound

\[
 \boxed{
 a+1\ge\sum_{j=1}^{U}\ell_j
          +\left\lceil J\log_2 3\right\rceil.
 }                                                       \tag{20}
\]

Consequently the elementary bound `ell_j >> j log(j+1)` gives

\[
 k\le\Omega(D)+1
      +O\!\left(\sqrt{\frac{a+1}{\log(2+a)}}\right).    \tag{21}
\]

Also `sum_(j<=U) ell_j>=2U>=(log_2 3)U`.  Treating separately
`U=0` and `U>0` in (20), and using `epsilon_Z-E<=1`, yields the
uniform coarse consequence

\[
 k\le\frac{a+1}{\log_2 3}+1.                           \tag{22}
\]

Equations (10)--(22) are global restrictions.  Equation (15) bounds `a`
when both exterior width and `Omega(D)` are bounded.  The remaining
inequalities are compatible with an unbounded collection of exterior
Mersenne terminals whose distinct dyadic costs fit below `a+1`, and they
become weak when `Omega(D)` is comparable with or larger than `tau(m)`.
The bound also does not control families in which `tau(m)` stays small
while one odd index prime grows; those require the separate effective
order-group or prime-index arguments.

## Why valuation counting alone cannot close the bound

For every positive integer `J`, set `a=3^(J-1)`. The lifting-the-exponent
formula gives

\[
 v_3(2^a+1)=1+v_3(a)=J,\qquad \tau(a)=J.
\]

Thus the binary seed alone can supply arbitrarily many valuation copies
of a single prime. If a hypothetical full solution made 3 a repeated
base, these copies would enter its direct transfer. This is only exact
seed arithmetic: no claim is made that the fragment extends to a unitary
perfect number or that its exterior width is zero in a full solution.
An argument bounding distinct receiving bases must therefore also control
their multiplicities or use additional successor equations.

Conversely, the existing explicit bound `a<=A(k,t)` from the seed-order
recursion and (20) imply
`Omega(D)<=floor((A(k,t)+1)/log_2 3)`. This bounds transfer multiplicity
when both `k` and `t` are bounded, but does not close the general case:
the available inequalities also allow `k` and `Omega(D)` to grow together.
