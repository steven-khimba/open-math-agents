# Abundance core separation at every superlinear cutoff

Let

\[
 N=2^a\prod_{i=1}^K x_i,
 \qquad x_i=p_i^{e_i},
\]

be unitary perfect, where the `x_i` are the odd physical prime-power
rows. Fix a real number `gamma>0`, independently of `a`, and put

\[
 X=a^{1+\gamma},\qquad
 m=m_\gamma(a)=\#\{i:x_i\le X\}.
\]

Along every sequence of unitary perfect numbers on which `a` tends to
infinity,

\[
 \boxed{
 m\ge(1-o_\gamma(1))\log_2\log a.
 }                                                        \tag{1}
\]

Here and below unlabelled logarithms are natural.  The estimate is a
lower bound only.  It neither gives a matching upper bound nor bounds
`a`.

## The large rows have vanishing abundance

The exact two-adic balance is

\[
 \sum_{i=1}^K v_2(x_i+1)=a+1.
\]

Consequently `K<=a+1`.  Let

\[
 A_{\rm low}=\prod_{x_i\le X}\left(1+\frac1{x_i}\right),
 \qquad
 R_{\rm high}=\prod_{x_i>X}\left(1+\frac1{x_i}\right).
\]

Then

\[
 \log R_{\rm high}
 \le \sum_{x_i>X}\frac1{x_i}
 \le\frac{a+1}{a^{1+\gamma}}
 =O(a^{-\gamma}).                                      \tag{2}
\]

The full odd abundance is

\[
 A_{\rm low}R_{\rm high}
 =\frac{2^{a+1}}{2^a+1}.
\]

Writing `eta=(a+1)/a^(1+gamma)`, equation (2) gives

\[
\begin{aligned}
 2-A_{\rm low}
 &\le 2-\frac{2^{a+1}}{2^a+1}e^{-\eta}\\
 &\le \frac2{2^a+1}+2(1-e^{-\eta})\\
 &\le \frac2{2^a+1}+\frac{2(a+1)}{a^{1+\gamma}}
 =O_\gamma(a^{-\gamma}).                              \tag{3}
\end{aligned}
\]

In particular `A_low` tends to two.  It is therefore nonempty for all
sufficiently large members of the sequence.

## The core must contain many rows

The [finite-product gap](erdos1052-prime-product-gap-carrier-new.md#the-abstract-product-gap)
states that a product of `m>=1` integer factors

\[
 A=\prod_{j=1}^m(1+y_j^{-1})<2
\]

satisfies

\[
 2-A\ge\frac1{2(8m)^{2^m}}.                            \tag{4}
\]

Apply (4) to `A_low` and combine it with (3).  For all sufficiently
large `a`, with the threshold allowed to depend on the fixed `gamma`,

\[
 2^m\log(8m)\ge\gamma\log a-O_\gamma(1).               \tag{5}
\]

If `m>=log_2 log a`, equation (1) is immediate.  Otherwise
`log(8m)=O(log log log a)`, and taking logarithms in (5) gives

\[
 m\ge \log_2\log a
      -\log_2\log\log\log a-O_\gamma(1),               \tag{6}
\]

where (6) is read only for sufficiently large `a` so that all iterated
logarithms are positive.  In particular (1) follows.  The coarser form
(1) avoids attaching significance to the deliberately weak constants
in (4).

## Separation from almost-quadratic recipients

Fix `0<theta<1` and specialise the preceding result to

\[
 \gamma=1-\theta,
 \qquad X=a^{2-\theta}.                                \tag{7}
\]

Suppose in addition that the hypotheses of the
[almost-quadratic recipient theorem](erdos1052-funded-quadratic-recipient-new.md)
hold for a fixed repeated receiver `q`: its exponent satisfies
`e_q>=kappa a`, the funded primitive export supplies a fixed amount
`ca` of logarithmic mass, and the repeated primitive-recipient share is
`o(a)`.  That theorem then gives, for this fixed `theta` and all
sufficiently large members of the sequence, simple primitive recipients
`r>X` carrying at least `ca/3` units of base-two logarithmic mass.

At the same cutoff, (1)--(3) give

\[
 \#\{i:x_i\le a^{2-\theta}\}
 \ge(1-o_\theta(1))\log_2\log a                       \tag{8}
\]

and

\[
 \sum_{x_i>a^{2-\theta}}
   \log\left(1+\frac1{x_i}\right)
 \le\frac{a+1}{a^{2-\theta}}
 =O(a^{\theta-1})=o(1).                                \tag{9}
\]

Thus the simple primitive recipients supplied by `q` are disjoint from
the low abundance core in (8).  The two populations have different
roles:

* at least `(1-o(1))log_2 log a` rows at or below
  `a^(2-theta)` have a combined abundance product tending to two;
* rows above that cutoff have vanishing total abundance, while the
  specified simple primitive recipients among them carry linear
  logarithmic factor mass.

This separation is a necessary condition, not a contradiction.  The
large mass can still be carried by one or a few giant simple recipients.
If the repeated primitive-recipient share is not `o(a)`, the alternative
of linear repeated absorption in the almost-quadratic theorem also
remains open.  No bound on the number, topology or receiving support of
the high rows follows from the abundance argument alone.
