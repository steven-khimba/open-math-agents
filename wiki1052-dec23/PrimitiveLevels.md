# Distinct recipients at large divisor levels

Use the [explicit rational abc estimate, statement 4](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/#abcQ)
of Alpöge, Anonymous and Claude, with the constants in
[Height](Height.md). This is a written conditional deduction.
The displayed estimate was checked against the source. Its
proof has not been independently rebuilt here.

Let G be any nonempty set of odd rows of a unitary perfect n.
All logs are binary. Put

    e_p=ν_p(n),    E=max_{p∈G} e_p log p,    L=log E,
    m=|G|,        H=log(product entering G from outside).

Suppose E grows, m≤CL, H≤E^(1−δ) for fixed C and 0<δ<1.
Use any pair (p,d) with p in G satisfying

    d|e_p,   e_p/d odd,   d≥L,   A=d log p≥E^(1−δ/2).

For each such pair there is a prime q in G satisfying the
following conditions, for all sufficiently large E:

    ord_q(p)=2d,       ν_q(p^e_p+1)=1,
    log q ≥ A/(m (log log L)²).                               (1)

In fact the set of all such q has log sum at least
(1−o(1)) A φ(u)/u with u the odd part of d.

For distinct pairs (p,d),(p',d') the sets in (1) are
disjoint if p=p' or if

    gcd(d,d') > 8m²(log log L)⁴.                              (2)

Thus any collection satisfying this condition pairwise
has at most m levels. This counts **each level separately**
and does not require the same common divisor for every
pair. Compare [DivisorPacking](DivisorPacking.md), where
the bound for a common divisor counts levels with a
totient weight. The new ingredient is a uniform
lower bound for the radical at each exact order.

## Controlling the number of distinct factors

For any t|d with d/t odd let A_t=t log p. Whenever
A_t≥E^(1−3δ/4) and t≥√L, explicit abc gives

    log rad(p^t+1) ≥ A_t − O_δ(A_t/log L).

Indeed take the integer parameter j=floor(log L/24)
in statement 4. The additive error after taking logs
is at most 2^(2^90 √L), negligible compared with
A_t. The loss from the base p is A_t/t.

Write w=ω(u), counting distinct odd prime factors.
We first show w=O_δ(log L). Let k=ceil(2 log L).
If w≥4k/δ, choose the k smallest odd prime factors.
Their product is at most d^(k/w)≤d^(δ/4) by averaging
their logs. For every subset product s of these primes
take t=d/s. Then t≥√L and A_t≥E^(1−3δ/4), since
d≤E. For each t the sum of log q/A_t over q in G
dividing p^t+1 is at least 1/2 for large E. The
binary factor costs one bit in radical, and all odd
factors outside G together cost at most H+1 because
p^t+1 divides p^e_p+1.

For a fixed q appearing in the sum, put f=ord_q(p)/2.
Then t/f is an odd integer. Across all such t its
normalised contribution is at most

    (log q)/(f log p) ∏_{l chosen}(1+1/l) ≤ 2(k+1).

Indeed the t/f have fixed parts outside the chosen
primes and at most two successive possible valuations
at each chosen prime. Also q divides p^f+1, and
the ordered chosen primes satisfy l_i≥i+1. Consequently
2^k/2≤2m(k+1), impossible for large L. This proves
the bound on w.

## Exact orders

For each odd q dividing p^d+1 the half-order f divides
d with odd quotient. If f<d then q divides p^(d/l)+1
for some prime l|u. Using the full union of those
smaller shifts would overcount their overlap. Instead
note that the coefficient of each distinct q in

    ∑_{s|u} μ(s) log rad(p^(d/s)+1)

is exactly one for f=d and zero otherwise, by the
divisor sum for μ. The binary prime cancels for u>1,
and costs one bit otherwise.

For s≤√d with A/s≥E^(1−3δ/4) use the explicit
estimate above. For all other s use the trivial
bound log rad(p^(d/s)+1)≤A/s+1. Such s exceed
min(√d,E^(δ/4)). The resulting error after inversion
is o(A φ(u)/u), as follows.

The prime number theorem and [Mertens' product estimate](https://math.colgate.edu/~integers/graham17/graham17.pdf#page=1)
give

    ∏_{l|u}(1+1/l) ≪ log(2+w),
    φ(u)/u ≫ 1/log(2+w).

The worst case for both estimates uses the first w
odd primes. Since w=O_δ(log L), the error on the
retained terms is O_δ(A log log L/log L). For the
other terms use

    ∑_{s|u, μ(s)≠0, s>Y} 1/s
       ≤ Y^(−1/2) ∏_{l|u}(1+1/√l)
       ≤ Y^(−1/2) exp(O(√w)).

Here Y=min(√d,E^(δ/4))≥√L for large E. The extra
unit errors cost at most 2^w, polynomial in L.
Thus the exact-order radical has log
(1+o(1)) A φ(u)/u.

Removing primes outside G costs at most H+1.
Repeated factors at this level cost O_δ(A/log L)
by the radical defect of p^d+1. Extra copies on
lifting from d to e_p can only occur at primes
dividing e_p/d, costing at most L in prime logs.
Primes below the cutoff in (1) cost at most
A/(log log L)². All these losses are negligible
relative to A φ(u)/u. This proves the claimed
log sum and existence.

## Disjointness by a product collision

For different origins sharing q, write g=gcd(d,d').
Both p^(d/g) and p'^(d'/g) are roots of X^(2g)=1
modulo q. With N=floor(√(2g)), the (N+1)² products
of these two numbers with exponents from 0 to N
take at most 2g residues. Two coincide modulo q,
yet differ as integers by unique factorisation.
Their nonzero difference yields

    log q ≤ √(2/g)(A+A').

By (1), A+A'≤2m(log log L)² log q, contradicting
(2). For the same origin different levels cannot
share a prime by exact order.

## A consequence for high jumps

For rows whose binary part of e_p exceeds the
threshold in (2), all their qualifying levels
are disjoint across the family. For instance if
this binary part is ≥E^ε for fixed ε>0 and
b_p=e_p log p≥E^(1−δ/4), then every odd divisor
s|e_p with s≤E^(δ/4) gives one such level d=e_p/s.
Consequently the sum of these truncated divisor
counts across all those rows is at most m. If
the odd parts are at most E^(δ/4), this is the
full odd divisor count, even for growing prime
bases and different binary parts.

The conclusion still permits a single large
exponent that is a power of two or an odd prime.

## Arithmetic controls

Exact rational products for p=3,5,7,11,13,17,19 and
1≤d≤27 verified all 189 odd-radical inversions by
direct comparison with the primes of order 2d.
The common-prime bound was checked on 194 pairs from
different bases using the integer comparison
q^g≤(p^d p'^d')^floor(√(2g)). These checks cover
the finite identities only.
