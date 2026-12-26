# A quadratic binary obstruction to mixed returns

Use the dense progression of [Escape13](Escape13.md) for D=o(√h),
h=log log X. Write j=ν₂(e_q), k=2^j and c=ν₂(q²−1)−1 as there.
Alongside the long-path alternative, the following necessity now
holds outside relative reciprocal weight o(1) in that progression.

Either some odd prime r dividing q^k+1 pays an odd nonterminal
prime distinct from q, or **all** the following hold.

* k≥2^(q^(1−o(1))). In particular this lower bound applies to the
  dyadic part itself, regardless of the odd part of e_q.
* A prime r dividing q^k+1 pays q at multiplicity divisible by
  2^(q^(1−o(1))) and also pays a simple Mersenne prime.
* A different prime r₀ dividing q^k+1 is simple and pays only
  simple Mersenne primes. Each such r₀ has
  ν₂(r₀−1)−1≥j a Mersenne prime index. Among their terminal
  recipients at least one index is ≥2^(q^(1−o(1))).

This removes the smaller-return alternative of Escape13. A
sufficient condition for the first alternative
throughout the surviving set is

    log log log n ≤ (1−ε) √(log X)

for fixed ε>0. Logs are natural. These are written deductions
using the arithmetic inputs of Escape13.

## An elementary identity at a power of two

Suppose q is an odd prime, j>2c+6, and for **every** odd prime
r dividing q^k+1 we have

    r+1 = 2 q^{a_r} P_r,       a_r≥0,       P_r ≡ ±1 mod 2^(3j).

There is no such configuration. This assertion alone does not
require unitary perfection. The P_r are positive integers.

Put b_r=ν_r(q^k+1). The order of q modulo r is 2k, so r≡1 mod
2k. We have q^{a_r}≡±1 modulo 2^j. For positive a_r this
forces a_r even, since ν₂(q±1)≤c, and then the sign must be
positive modulo four. Thus P_r≡1 modulo 2^(3j) also when
a_r=0, and 2^(j−c) divides a_r by repeated squaring.
Write

    L=2^(j−c),   C=2^c,   x=q^L−1,   t_r=a_r/L,
    A=Σ b_r t_r,            S=Σ b_r t_r².

Here ν₂(x)=j. We have 0≤A<C, since r≥q^{a_r} and
∏ r^{b_r}=(q^k+1)/2<q^k. Modulo 2^(3j) it follows that

    (1+x)^C + 1 ≡ 2 ∏ (2(1+x)^{t_r}−1)^{b_r}.

The coefficient of x in the left side minus the right is
C−4A. The coefficient of x² is

    C(C−1)/2 − 2(2A²−A−S).

Indeed each individual factor has first two coefficients 2t_r
and t_r(t_r−1), repeated b_r times. Higher powers vanish
in this congruence. First reduce modulo 2^(2j), giving
2^j | C−4A. Since |C−4A|≤3C<2^j, one has A=C/4.
Substituting gives the quadratic coefficient C²/4+2S,
strictly positive and at most 3C²/8 since S≤A².
It is less than 2^j, contradicting the original congruence.
In particular arbitrary repeated valuations b_r incur no loss.

## Applying the identity to actual recipients

Suppose every r as above pays only terminals and possibly q.
We retain the conclusions of Escape13 including j>2c+6, which
follows for large h from j>2u+V and c≤u+floor(√H)+2. That
note excludes a sole return to q. Thus every r pays a terminal,
so its exponent f=e_r is odd because −1 is a nonsquare at any
Mersenne prime. Consequently r+1 divides r^f+1, giving

    r+1=2q^{a_r} ∏_(i in I_r)(2^i−1).

The indices are all distinct, including across r, by simplicity
of terminals. Each set I_r is nonempty because the sole-return
order argument in Escape13 applies also to r+1 itself, and
r+1 has binary valuation one. The elementary identity just
proved forces some index i<3j.

For a doubling band [W,2W) put J=floor(W exp(−√(log W))).
Except on further negligible relative reciprocal weight, every
index among the terminal recipients of **all** these r exceeds
J. For mixed r this is the private-index argument in Escape13.
For a terminal-only r, UnitExponent forces e_r=1, so it has a
unique supplier q. Thus across both kinds the same count of at
most J exceptional q per band applies. The comparison with the
progression weight is unchanged. Hence 3j>J=q^(1−o(1)), proving
the first size bound.

For each r the full output obeys

    (r^f+1)/2 ≡ ±q^a mod 2^J,       a=ν_q(r^f+1).

It is also 1 modulo 2^j. With m=min(j,J) we have m≥J/3 and
c=o(log q) uniformly. As in the elementary identity this forces
2^(m−c) | a, proving the claimed multiplicity whenever a>0.
There is some such r by the digit exclusion of Escape13.

## The terminal-only children cannot all be omitted

Set A=2^(m−c), so A≤k. For every mixed r we claim

    r^(q−1) ≡ 1 mod q^A.                                         (1)

If q divides r+1, the preceding divisibility argument applies to
r+1 itself, since all its Mersenne indices still exceed J. Thus
q^A divides r+1. If q does not divide r+1, take any prime ℓ
dividing f. We have f>1, and ℓ is odd. The odd part of r^ℓ+1
divides the odd part of r^f+1, so it must contain q. Indeed
otherwise it would be a product of distinct Mersenne primes,
impossible by [UnitExponent](UnitExponent.md) since r≡1 mod 4.
It follows that ord_q(r)=2ℓ, so ℓ divides q−1. This holds for
every prime divisor of f, whence q does not divide f.
Since r^f≡−1 modulo q^A by the return bound, the order modulo
q^A divides both 2f and q^(A−1)(q−1), hence divides q−1.
This proves (1).

Let R be the product of those r paying only terminals. Every
such r has e_r=1 by UnitExponent, so b_r=1 too. Raising

    q^k+1 = 2 R ∏_(mixed r) r^{b_r}

to the power q−1 and applying (1) gives

    (2R)^(q−1) ≡ 1 mod q^A,       log(2R) ≥ A log q/(q−1).

Thus R>1 for large q. The calculation in Escape13 gives
ν₂(r−1)−1=min I_r≥j for each factor of R. If N denotes the
largest terminal index among these factors, distinctness gives

    log₂ R ≤ Σ_(terminal-only r) (1+Σ_(i in I_r) i) ≤ N+N(N+1)/2.

Consequently N≥2^(q^(1−o(1))), as claimed. In particular these
large Mersenne indices are private even as q varies, since each
terminal and each such r are simple. This is a necessary condition.
It neither bounds the available indices nor excludes an onward
nonterminal vertex distinct from q.

## Finite controls

For c=2,…,6, C=2^c and j=2c+7 an exact integer check expanded
all partitions of every A from 0 to C−1 into positive parts at
most 12, treating each part as a t_r with repetitions allowed.
For each partition and x equal to 2^j and 3·2^j, the original
difference modulo 2^(3j) agreed with the two displayed coefficients
applied to x and x² and was nonzero. All 8,252,884 checks passed.
Zero parts would multiply the product by one. This tests the
polynomial calculation only.
