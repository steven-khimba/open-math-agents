# A single weighted bound for all exponents of a seed

**Proposed theorem.** Take a→∞ and use binary logs. Let Z be a
positive divisor of V(2^a+1) with log V=o(a), log Z/a→z, and e
any positive integer, allowed to vary. For a fixed number of
distinct odd primes q_i dividing Z^e+1 put

    q_i+1=b_i 2^t_i,   b_i odd,   h_i=φ(ord_{q_i}(Z)).

If log b_i=o(a), then for every fixed C>0

    Σ min(t_i,Ca)/h_i ≤ (z(1−z)+o(1))a.                       (1)

For a unitary perfect n take a=ν₂(n) and Z=p for any prime p
dividing 2^a+1, with e=ν_p(n). The theorem requires no bound
on other inputs to p or on n. It applies with the numerator
replaced by the actual binary payment ν₂(q_i^ν_{q_i}(n)+1),
since this is at most t_i and at most a+1.

The truncation can be dropped for bounded orders by size.
The estimate also holds for a varying list with total truncated
numerator O(a) if for each fixed order bound the contributions
from orders below it can be approximated to within εa by a fixed
number of terms for each ε>0. Indeed φ(k) tends to infinity.
This is not a uniform estimate for diffuse lists.

## Reduction to two different cyclotomic factors

Pass to convergent subsequences, dropping terms of unbounded order
by truncation. Retain positive rates τ_i=lim t_i/a, fixing all
remaining orders. Since q_i≡7 modulo 8 eventually, the order is
2d_i for an odd d_i (it is even since −1 is a power). Thus q_i
divides G_i(Z)=Φ_(2d_i)(Z), a polynomial of degree h_i. All G_i
are monic reciprocal with constant term one and no positive root.
This includes W+1. Write d without a subscript for the least
common denominator of the rates once rationality has been proved.

Under strict failure of (1) use the untruncated positive rates
in [PolynomialSeedStrip](PolynomialSeedStrip.md). With strip
width D and B=z²+Στ_i/h_i use first order just above Dz/B and
child orders just above D/(h_i B). Cost is D²/(2B)+O(D).
All subsequent single-fibre jet comparisons are unchanged.
In particular P is monic of degree m in W. All its roots at a
child fibre are roots of that child's G_i with local orders equal
to multiplicities. The finite constant sets may be united, so
irrational rates are excluded. If any fibre is fixed then all
are fixed and the same fixed-curve argument applies, with that
child's G_i at the last step. In the moving case the rational
values P₀(λ_i) at positive child arguments are all of modulus one
by the norm argument, hence have the same sign and coincide.

By the equal-values and reflection argument there must be exactly
two children if failure occurs. A single child or two using the
same polynomial were already treated. Both rates are 1/d, the
two arguments λ₁,λ₂ are distinct positive elements of K, and

    P(λ_i,W)=G_i(W)^(m/h_i),             h_i | m,
    P(T,0)=F(T)^j,                      y=2j/m=dz,

where F is a quadratic with two distinct conjugate nonreal
roots, normalised by F(λ_i)=1. Indeed the constant terms at
the two rational arguments are one. The roots belong to
1+uT^d and have positive real part by reflection, so d≥3.
In particular strict failure reads

    1/h₁+1/h₂ > y(1−y/d).                                    (2)

## The first coefficient on which they differ

Let r be the first positive index where the two specialised
polynomials differ, starting at the constant term. By reciprocity
it is also the first such index from the top. The coefficient
of W^(m−r) has degree at most ry by the triangle bound.
For the coefficient P_r of W^r, F^(r−j)P_r is a polynomial by
the orders at the two roots of F. Its degree is at most
(m−r)y+2(r−j)=r(2−y). The two values still differ as F(λ_i)=1.
Consequently

    1/r ≤ y ≤ 2−1/r.                                         (3)

For d≥3 the minimum of y(1−y/d) on this interval is its value
at 1/r, by concavity and comparison of endpoints. Thus

    r/h₁+r/h₂ > 1−1/(rd).                                    (4)

Write d_i=R_i n_i with n_i the odd squarefree radical of d_i.
Then h_i=R_i φ(n_i) and G_i(W)=Φ_(2n_i)(W^R_i). The first
nonconstant coefficient is ±1 at R_i, by the primitive root
sum, and in the power it is ±m/h_i.

If one d_i=1, the other has h_i≥2, hence r=1 and y=1.
But the first prime divides Z+1 and has rate 1/d=z, impossible
by the single-child bound z(1−z). Hence n_i≥3.

If the two leading corrections differ in position or signed
coefficient, r=min R_i. If both n_i=3, distinctness forces the
larger R_i to be at least three times the smaller, giving
r/h₁+r/h₂≤2/3. Otherwise at least one φ(n_i) is at least four
and the sum is at most 3/4. By (4) only r=1,d=3 is possible.
For r=1, (4) forces the two even degrees to be 2 and 4, since
two different odd d_i cannot both give degree two.

If the leading corrections agree, then R₁=R₂=R, the totients
are the same, say H, and μ(n₁)=μ(n₂). Let p be the smallest
prime in the symmetric difference of their prime sets. The
identity

    Φ_(2n)(x)=∏_{v|n}(1+x^v)^μ(n/v)

shows r=Rp, as the exponents agree below p and differ there.
After removing the common primes the two disjoint sets must both
be nonempty with equal products of prime-minus-one factors.
They cannot both be singletons. Therefore H≥(p−1)(p+1), giving
r/h₁+r/h₂=2p/H≤3/4, contrary to (4) since r≥3.

## Five points on a conic

We are left with d=3, y=1, h₁=2, h₂=4 in suitable order,
and m a multiple of four. By the triangle the plane curve P
has total degree m. Choose a nonzero conic over the algebraic
closure through both roots of F at W=0, both roots of G₁ at
T=λ₁ and any one root of G₂ at T=λ₂. These are five homogeneous
linear conditions on six coefficients. Even a reducible conic
has no component in common with the geometrically irreducible
curve of degree m≥4. By Bézout and the local multiplicities,

    2m ≥ 2j + 2(m/2) + m/4 = 9m/4,

a contradiction. This proves the claimed weighted inequality
subject to the earlier strip and curve arguments.

This is a research draft. It does not bound the unweighted total
when the orders grow or exclude an arbitrarily large number of
small returns.

## Consequences without a bound on the number of primes

First, for odd bounded e all the d_i divide e, so h_i≤φ(e).
Thus in [PolynomialSeedStrip](PolynomialSeedStrip.md) the unweighted
coefficient e for a seed can be replaced by φ(e). For example when
e=3 a fixed number of the indicated children together return at most
a/2+o(a). More precisely write S₁ and S₃ for the sums of their
binary payments with orders 2 and 6 respectively. Then

    S₁ + S₃/2 ≤ (1/4+o(1))a.

The same optimisation can use Z=p^f for any fixed f dividing e
with f≤ν_p(2^a+1), in which case e/f replaces e and f log p/a
replaces log p/a. Even e gives no large returns here.

There is also a moment estimate for the entire graph, with no bound
on e, log n or the number of assigned children. For each odd prime q
of n put t_q=ν₂(q^ν_q(n)+1) and B_q=oddpart(q+1). For a seed p
with q dividing p^ν_p(n)+1 put h_pq=φ(ord_q(p)). Define

    w_q = max_p 1/h_pq

over these suppliers, with zero for an empty set. For any function
η(a)→0 with η(a)≥0,

    Σ_{log B_q ≤ η(a) a} (w_q t_q)² ≤ (4/27+o(1)) a².          (5)

Indeed retain first t_q≥δa. Since Σ t_q=a+1 there are at most
2/δ of them. Assign each to a maximising seed. Extract limits x_p
of log p/a for these finitely many distinct suppliers, identifying
their labels along the sequence. Then Σ x_p≤1 by the product F.
The sum of the squares in one group is at most the square of its
sum, bounded after normalisation by x_p²(1−x_p)² using (1).
Now max_{0≤x≤1} x(1−x)²=4/27. The discarded terms cost at most
δa(a+1), giving (5) on sending δ to zero.

For every ε>0 there is consequently a constant C_ε such that
for all sufficiently large a one has the unrestricted inequality

    Σ_q w_q² (t_q−C_ε log B_q)₊² ≤ (4/27+ε) a².

Otherwise take constants tending to infinity and a sequence of
violations with a→∞. The surviving terms have log B_q=o(a)
uniformly, contradicting (5). This consequence is ineffective.
A small second moment permits the full first moment a+1.

[Exact controls](check_mixed_seed_orders.py) and [output](mixed_seed_orders.log)
test the first coefficient, exceptional pair, parity and conic arithmetic.
