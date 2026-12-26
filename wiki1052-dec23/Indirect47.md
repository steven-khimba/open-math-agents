# A cumulative bound for indirect returns and source lists

Let n be unitary perfect, a=ν₂(n), e_b=ν_b(n). Use natural logs.
Each simple odd prime p (meaning e_p=1) has a unique path

    b → r → … → p,

where b is binary or repeated and all vertices from r to p are
simple odd primes. An arrow means divisibility of the full power
plus one. Indeed every simple prime has one supplier by the product
identity and going backwards through simple primes strictly increases
the primes. Allow r=p. Let ωₒ count distinct odd prime factors.

Fix T≥3, M≥1, H,J≥2. In each band [X,2X) starting at X=T·2^j,
give every prime q a list of possible sources b dividing n, with

    Σ_{listed b} log b ≤ H,        ωₒ(e_b) ≤ J for each listed b.

The lists may depend on the solution. Count simple p in the band
if r/p≤M and b is listed at some q dividing p+1, allowing q=2.
We also allow b=q without charging its log to H, still requiring
ωₒ(e_b)≤J. Uniformly,

    Σ_{counted p≥T} 1/p ≪ log(2MHJ log T) · F(M) / log T,
    F(M) = (1+log M)/log(2+log M).                                (1)

The [primitive-divisor count](DirectOrderCost.md#from-the-exponent-to-the-binary-row)
gives ωₒ(e_b)≤C log(a+3) for every b, so J can always be taken
this large. In that case log(2MHJ log T) in (1) can be replaced
by O(log(2MH)+log log(a+3)). For T≤(a+3)² this is immediate,
and otherwise there are at most a+1 simple primes, costing
O(1/log T) in total. This recovers [Returns46](Returns46.md)
when M=1.

Consequently, if returns to b=q above T have reciprocal mass
at least δ>0, then on at least δ/2 mass,

    max(r/p, ωₒ(e_b)) > exp(c_δ √(log T · log log T))               (2)

for sufficiently large T. Indeed take H=2, use empty lists, and
set M=J equal to the displayed threshold in (1), with c_δ small.
In particular if the jump is always at most the threshold then
log(a+3) ≫ exp(c_δ √(log T · log log T)).
The same exceptional bound works with H equal to the threshold
and any prescribed lists subject to the budget. This improves the
scale of [IndirectOrderCost](IndirectOrderCost.md) at fixed positive
mass. Taking instead M=H=J=exp(√log T) gives a vanishing exception
O(1/log log T).

There is also a pointwise version. Except on reciprocal weight
O(1/log log log T), each returning p≥T satisfies

    max(r/p, ωₒ(e_b)) > exp(√(log p) / log log log p).              (2a)

For this version the list budget H can also be the same function
of X in the band beginning at X. The argument allows arbitrary lengths of simple
runs but does not bound the contribution from larger jumps with
unrestricted sources.

## The order split

This combines the affine count of [IndirectOrderCost](IndirectOrderCost.md)
with the smooth divisor and prime-pair argument of
[Returns46](Returns46.md). Put

    h=log X,      P=H+2h,      z=(10hMPJ)^20.

For all sufficiently large X include eligible b=q on the list at
q whenever q≤2X+1, so that its new budget is P. The band count
we prove is

    ≪ X F(M) log z / h².                                          (3)

For z>X^0.01 this follows by counting primes. Otherwise first
discard q>X/z by writing p=mq−1, m≤3z. The [prime-pair sieve](WindowLoss.md#large-factors-of-a-shifted-prime)
costs O(X log z/h²) after summing over m. Here and below a
discard involving q only removes the corresponding incidences.

For the other q write Y=X/q≥z. Composition of the simple steps gives

    r=A p−C,        1≤A≤2M,      0≤C<A.

Indeed each reverse step is x↦m'x−1 with even m'≥2, preserving
the stated shape, and r>A(p−1). There are O(M²) possible pairs.
Put d=ord_r(b)/2. Then d divides e_b and r−1, and r divides b^d+1.

For d<Y^0.2 count the possible r by the product of b^i+1 for
1≤i≤Y^0.2. Each r≥X, and each fixes p for a fixed pair (A,C).
Thus for fixed q and pair the count is O(P Y^0.4/h). Summing
over q≤X/z, even using all integers, costs O(M² P X/(h z^0.6)).

If a prime l>z divides d, then for p=mq−1 one has

    A q m ≡ A+C+1 mod l.

Here l>2A so any solution has l coprime to Aq. There are at most
J choices for l per source and each gives O(Y/z+1) choices of m.
The total is O(M² P J X (1+log h)/z) by Mertens. Both totals
fit (3).

## The smooth part at the first simple prime

It remains that d≥Y^0.2 is z-smooth. Put

    λ=log(2+log M),        σ=λ/log z.

Thus 0<σ<1/4. Use the nonnegative multiplicative weight g supported
on z-smooth integers, with g(1)=1 and
g(l^i)=l^(iσ)−l^((i−1)σ) at primes l≤z. As in
[Escape24](Escape24.md#controlling-the-smooth-part-without-an-extra-logarithm),

    Σ_D g(D) D/φ(D)² ≤ exp(O(1+log M)).                            (4)

Indeed the terms i≥2 in the logarithm of the Euler product sum
to O(1). The terms i=1 cost O(exp λ) by convexity of exp on
[0,λ] and Σ_{l≤z prime} (log l)/l ≪ log z. For any 1≤W≤d,
multiply factors of d until reaching W. The resulting divisor is
at most Wz. Hence

    Σ_{D|r−1, D≤Wz} g(D) ≥ W^σ                                  (5)

by summation over the divisors of this one divisor.

For q≤√X we may take W=X^0.1. Drop q and count r≤2MX by
Brun–Titchmarsh at each D≤X^0.11, using the prime-counting bound
for D=1. Including the possible affine pairs, (4) and (5) give

    ≪ (X/h) exp(O(1+log M)−0.1 h λ/log z).

To see this fits (3), take the smaller of this estimate and
O(X/h). For h λ/log z≤C₀(1+log M) the latter suffices. Otherwise
choose C₀ large enough that the exponential is at most
exp(−0.05 h λ/log z), and use exp(−u)≪1/u.

## Keeping the terminal prime pair

For q>√X put m=(p+1)/q, so z≤m≤3√X. We can take W=(m/3)^0.2
in (5) because m≤3Y. For D≤Wz≤X^0.12 the condition D|r−1 is

    A m q ≡ A+C+1 mod D.

For fixed A,C,m,D, writing g₀=gcd(Am,D), solubility implies
g₀≤2A. The variable q then occupies one residue class modulo
D/g₀. Its interval has length X/m before restriction, so the new
variable has interval length N=Xg₀/(mD)≥X^0.37 eventually.
The number of possible pairs of primes q,mq−1 is

    ≪ (X/h²) M³ · (m/φ(m)²) · (D/φ(D)²).                         (6)

Indeed omit primes dividing 2AmD and use two forbidden classes at
every other sieving prime, as in [Returns46, equation (3)](Returns46.md#a-smooth-divisor-with-the-prime-pair-condition-retained).
Both prime values exceed the sieve cutoff N^0.01. The bound is
O(N (AmD/φ(AmD))²/h²+√N), where √N is absorbed. Using
g₀≤2A and A/φ(A)≤A gives (6).

Summing with (4) and (5), including the O(M²) pairs A,C, bounds
the count for each m by

    ≪ (X/h²) (m/φ(m)²) exp(C₁(1+log M)−0.2 σ log(m/3)).

We may replace the exponential by its minimum with one by
counting the original two prime forms with no D restriction.
Now Σ_{u≤m<2u} m/φ(m)² ≪ 1: expand (m/φ(m))² into squarefree
divisor weights with prime coefficients O(1/l), and sum over
multiples of each divisor. The minimum costs O((1+log M)/σ)
over the dyadic m intervals, by summing trivially until
log(m/3)≥10(C₁+1)(1+log M)/σ and geometrically afterwards.
This is O(F(M) log z), proving (3).

Finally log z ≪ log(2MHJ h) for h≥1. Summing (3) after division
by X over h=log T+j log 2 gives (1) by integral comparison.
For (2a) use M=H=J=exp(√(log(2X))/log log log(2X)) in each
sufficiently large band, using eventual monotonicity. The bound
(3) after division by X is then O(1/(h log h (log log h)²)),
whose sum is O(1/log log log T).
All constants are absolute. This is a written proof using
classical sieve estimates.
