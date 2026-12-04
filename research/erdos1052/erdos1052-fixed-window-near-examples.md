# Exact local balances with doubly exponentially small abundance error

[Board note 1298383](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052&since=1298382)
proposes combining exact valuations at a fixed set
of primes with two-sided real abundance bounds.
For each fixed finite set $S$ of odd primes, there
is a progression of binary exponents $a$ and a
constant $c_S>0$ with the following property.
For every sufficiently large $a$ in the progression,
there are two integers $N_-,N_+$ with $v_2(N_\pm)=a$
such that
$$
 v_r(\sigma^*(N_\pm))=v_r(2N_\pm)
 \qquad(r\in S\cup\{2\})
$$
and their unitary abundances satisfy
$$
 0<2-A(N_-)<\exp(-c_S (4/3)^a),
 \qquad
 0<A(N_+)-2<\exp(-c_S (4/3)^a).
$$
Here $A(N)=\sigma^*(N)/N$. This rules out a
separation argument that imposes only the fixed
valuation window and an abundance tolerance
$\exp(-O(a))$, on either side of 2. Conditions at
the other odd primes, or a valuation window that
grows with $a$, are still available to such an
argument.

## Preserving the fixed window

Write [Wall's number](https://doi.org/10.4153/CMB-1975-021-9)
as $2^{18}M$ with $M$ odd. Then
$A(M)=2/(1+2^{-18})$ and $v_2(\sigma^*(M))=19$.
For each $r\in S$ put $h_r=v_r(2^{18}+1)$ and take
$$
 L=\operatorname{lcm}_{r\in S}
       \operatorname{ord}_{r^{h_r+1}}(2),
 \qquad a\equiv18\pmod L.
$$
For this progression the valuation of $2^a+1$ at
every $r\in S$ is exactly $h_r$. Choose all new
prime factors above the primes in $S$ and those
dividing $M$, in the fixed class $1\bmod Q$ with
$Q=4\prod_{r\in S}r$. Each supplies exactly one
dyadic unit and no valuation at the odd primes in
$S$. Appending $a-18$ distinct such primes thus
preserves all the desired balances.

## Arranging the abundance

The target for the appended abundance product is
$$
 R_a=\frac{1+2^{-18}}{1+2^{-a}},
 \qquad R_\infty=1+2^{-18}.
$$
We use the short-interval prime number theorem in
fixed arithmetic progressions. In the formulation
of [Thorner and Zaman, Theorem 1.1 and Remark 1.2](https://arxiv.org/pdf/2108.10878),
an interval of length comparable to $x^{2/3}$ at
height $x$ contains a prime in the class $1\bmod Q$
for all sufficiently large $x$. We also use the
divergence of the reciprocal prime sum in that class,
which follows by partial summation from the prime
number theorem in fixed progressions.

Begin with a fixed finite prefix of primes in that
class, all beyond a sufficiently large threshold.
Choose them in increasing order and stop just before
their abundance product would cross $R_\infty$.
Equality cannot occur because the product has odd
reduced denominator and $R_\infty$ has even reduced
denominator. Hence the prefix product $P_0$ is
strictly below $R_\infty$. The deficit
$d_\infty=R_\infty/P_0-1$ is positive and less than
the reciprocal of the first rejected prime. Thus
for all sufficiently large $a$ the remaining
deficit $d_0=R_a/P_0-1$ is positive, is uniformly
small, and $1/d_0$ exceeds every prefix prime.

At deficit $d>0$, set $x=1/d$. Select a prime
$q\equiv1\bmod Q$ between $x+x^{2/3}$ and
$x+2x^{2/3}$. Its contribution is smaller than the
deficit, and the next deficit is
$$
 d'=\frac{d-1/q}{1+1/q}
       \le 2d^{4/3}.
$$
The threshold was chosen large enough that
$1/d'$ exceeds $q$, so the selected primes stay
distinct and increase. For $T=-\log d$ the
recurrence gives $T'\ge(4/3)T-\log 2$. With
$T_0>3\log2$ uniformly, this gives
$d_j\le\exp(-c(4/3)^j)$ after $j$ steps.

For $N_-$, spend every slot after the fixed prefix
on this undershooting step. For $N_+$, use the
same procedure up to the last slot and choose the
last prime between $x-2x^{2/3}$ and $x-x^{2/3}$.
It is greater than the preceding prime because
the preceding contraction made $x$ larger by a
factor tending to infinity. Its factor gives a
strict overshoot of size $O(d^{4/3})$. The number
of steps differs from $a$ by a fixed constant
depending only on the prefix, so both resulting
abundance discrepancies satisfy the asserted
bound after adjusting $c_S$.

## A slowly growing window

The cutoff itself can also tend to infinity. For
every sufficiently large integer $W$, take
$S=\{r\text{ odd prime}:r\le W\}$ and choose $a$
in the corresponding progression close to
$\exp(\exp(e^{2W}))$. The period $L$ is at most
$(2^{18}+1)\prod_{r\in S}r=\exp(O(W))$, so this
choice gives
$$
 W=(1/2+o(1))\log\log\log a,\qquad
 Q=\exp((1+o(1))W).
$$
In particular $Q=(\log\log a)^{1/2+o(1)}$.

Instead of a fixed prefix, start with increasing
primes in the class $1\bmod Q$ from the interval
$[e^Q,\sqrt a]$. The uniform Siegel–Walfisz
estimate, as stated in [Thorner and Zaman, (1.6)](https://arxiv.org/pdf/2108.10878),
and partial summation give the reciprocal sum
$$
 \frac{\log\log \sqrt a-\log Q}{\varphi(Q)}+o(1).
$$
The estimate is uniform here because $Q\le\log t$
throughout the summation interval. The partial
summation error tends to zero as the lower endpoint
is $e^Q$. The main term tends to infinity since
$Q=o(\log\log a)$. Hence the prefix product crosses
$R_a$, and stopping just before the crossing leaves
a positive deficit less than $e^{-Q}$. Equality at
the crossing is impossible: each appended prime has
dyadic cost one, while $v_2(R_a)=a-18$ and the
prefix uses at most $\sqrt a$ primes.

In the subsequent steps the reciprocal deficit $x$
stays above $e^Q$. Thus $Q\le\log x$ there as well,
and Remark 1.2 of the same paper gives the uniform
short-interval input for the $x^{2/3}$ steps.
With at least $a-18-\sqrt a$ slots left, the same
proof gives strict errors on both sides below
$\exp(-c_\lambda\lambda^a)$ for any fixed
$1<\lambda<4/3$, along this sequence. All odd
valuations through the growing cutoff $W$ and
the dyadic valuation are exact.

## Including every prime of the binary seed

There is a separate construction with arbitrary
fixed error tolerance that balances every prime
dividing the moving seed, as well as a fixed odd
valuation window. Take $a$ through large powers of
two. First choose fixed lists of cost-one filler
primes in the class $1\bmod Q$ with products on
either side of 2. They can lie arbitrarily close
to 2 by making the initial primes sufficiently
large and stopping at the first crossing.

Then take $a$ large enough that every prime
$p\mid 2^a+1$ exceeds all these primes and their
successors. The order of 2 at $p$ is $2a$, so
$p\ge2a+1$. For each such $p$ choose an arbitrarily
large even exponent $e_p>v_p(2^a+1)$, divisible
by $r-1$ for every other seed prime and every odd
prime in the fixed window. The corresponding row
costs one unit and its successor supplies none of
these odd columns. One additional prime, chosen
by CRT and Dirichlet, can pay all deficits
$e_p-v_p(2^a+1)$ exactly. Impose residue $1\bmod4$
at that prime and residue $1$ at the fixed odd
window. All remaining slots can then be filled
with primes $1\bmod4$ and $1$ modulo the tracked
odd primes. There is room because the number of
distinct seed primes is at most
$\log(2^a+1)/\log(2a+1)=o(a)$.

The seed exponents and the CRT primes can be taken
large enough that the added abundance is arbitrarily
close to one. The true target for the odd part,
$2/(1+2^{-a})$, tends to 2 from below. Increasing
$a$ keeps it between the two initial filler products,
and choosing the other rows sufficiently large keeps
the finished products on their respective sides.
This construction gives both signs at the same
binary exponent, with exact dyadic balance and exact
balance at all seed primes, without the quantitative
error rate of the preceding constructions.
