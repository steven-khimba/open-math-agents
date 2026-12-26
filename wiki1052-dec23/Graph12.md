# A large binary factor forces a larger supplier

All logarithms are binary. Let n be unitary perfect with a=ν₂(n)
even, and write

    x=2^(a/2),     x²+1=dQ,     Q prime,     y=Q−x.

An odd row with even exponent and full power r² is called balanced
if one supplier sends r² or two distinct suppliers each send r.
This includes every exponent-two row. A supplier sends the exact
part of its successor supported at the target prime, and the binary
row counts as a supplier.

**Unconditional exclusion.** Suppose Q is repeated and a tends to
infinity with

    d=o((log a)³ log log a).

Then eventually at least one of the following holds.

1. An odd row of odd exponent has full power at least 2y−1.
2. An unbalanced even row has full power at least y².

In particular, if all odd rows are simple or balanced, a repeated
Q forces a simple prime at least 2Q−2x−1=(2−o(1))Q. This rules
out, for instance, a repeated largest prime Q in this regime
with arbitrary balanced even powers, including arbitrary splitting
into two single copies at square rows. The number of simple rows
is unrestricted. For d=1 the conclusion holds for every x≥4.

## Following the larger supplier

Assume neither alternative holds. We work with Q>2x and y>d,
which hold eventually and for d=1 at x≥4. The row at Q must be
even and balanced, since higher odd exponents violate the first
alternative and even exponents have root at least Q. The binary
payment is exactly Q, so this row is Q² with a second supplier.

Every even root r≥y is balanced. An odd-exponent supplier there
would send at least r, impossible since the odd part of its successor
is strictly less than y. A binary supplier must send at least r,
so its target is necessarily Q as every other prime-power payment
from x²+1 divides d.

Consequently any root r≥y other than Q has a strictly larger odd
root s as parent. For a full supply this follows from 2r²≤s²+1.
For two half supplies s²,t², the odd prime power r divides
(s−t)(s+t), hence divides one of the factors since their gcd
divides 2 for coprime s,t. Thus s+t≥2r by parity and s≠t.
Take the larger. This is the [square-row argument](Graph11.md)
extended to higher even powers.

By finiteness the largest such root is Q. The other supplier to Q
therefore has root z<Q with z²≡x²≡−1 modulo Q. Since 0<x<Q
and z is odd while x is even, necessarily z=Q−x=y. Following
strictly larger parents from y must end at Q. Write

    y=r₀<r₁<⋯<r_L=Q,     h_i=r_i−r_{i−1},
    h_i²+1=k_i r_{i−1},     k_i positive integral,     Σ h_i=x.      (1)

The divisibility follows from r_{i−1} dividing r_i²+1. In
particular each h_i≥√(y−1). For d=1 we have y−1=x²−x,
so h_i>x−1 and (1) would require a single step h₁=x.
But y cannot divide x²+1=Q, proving the finite assertion.

## Separation for growing cofactors

Put A=Σ√k_i. Each step satisfies

    √(k_i Q)−h_i = (k_i(Q−r_{i−1})+1)/(√(k_i Q)+h_i).

The right side exceeds k_i/3 for sufficiently large a, since
Q−r_{i−1}≥h_i and √(k_i Q)/h_i≤√(Q/(y−1))<2.
It is at most √k_i (x+1)/√Q. Also

    A ≤ Σ(h_i+1)/√y ≤ 2x/√y ≤ 3√d.

Since √(dQ)−x=1/(√(dQ)+x), we obtain eventually

    0 < A−√d ≤ 6d/√Q.                                             (2)

Let b count distinct k_i. Then (2/3)b^(3/2)≤Σ_{j=1}^b√j≤A,
so b≤3d^(1/3). The nonzero algebraic integer A−√d belongs
to a field of degree at most 2^(b+1) by adjoining these square
roots and √d. Every conjugate has absolute value at most 4√d.
Taking its nonzero integral norm in that field gives

    (4√d)^(−2^(b+1)) ≤ 6d/√Q.

Thus log log Q ≤ 3d^(1/3)+O(log log(4d)).
This already excludes d=o((log a)³). To gain the extra logarithm,
replace b in the field-degree bound by the rank t of the k_i
modulo rational squares. Choose t independent entries. Their
prime-exponent parity matrix over the field of two elements has
a nonsingular t-by-t minor. By the determinant expansion each
chosen entry can be assigned a distinct prime dividing it. Thus
for t≥1,

    3√d ≥ A ≥ Σ_{j=1}^t √p_j ≫ t^(3/2) √log(2t),

where p_j is the j-th prime. The estimate p_j ≫ j log(2j)
uses only the elementary bound π(u) ≪ u/log u. Indeed the
product of the primes in (m,2m] divides the central binomial
coefficient, at most 4^m. Summing logarithms over dyadic
intervals gives Σ_{p≤u} log p ≪ u, and counting primes above
and below √u separately gives the bound.

Every remaining √k_i is a rational multiple of a product of the
chosen radicals. The same norm argument therefore gives

    log log Q ≤ t+O(log log(4d)),      t³ log(2t) ≪ d

for t≥1, with the first bound valid also for t=0. As
log Q=a−log d+o(1), the claimed cofactor hypothesis forces
t≥(1−o(1))log a, contradicting the second bound.

The proof still permits a large odd-exponent supplier, unequal
or more numerous payments at a large even power, and a binary
output without a sufficiently large prime factor. It does not
establish finiteness.


## Finite control

For even a from 4 through 42 there are eight prime divisors Q of
2^a+1 satisfying Q>2x and Q−x>d. For each, the relaxed path
test starting at y=Q−x checked every positive integer k at most
floor(((Q−y)²+1)/y), testing k y−1 for an even square. None
had even a first step. This check is independent of the asymptotic
norm argument.
