# A quadratic bound on what binary primes can pay to fixed primes

All logs are binary. For an odd prime p of even order for 2 put

    i=i(p)=ord_p(2)/2,     g=g(p)=ν_p(2^i+1),     H=log p.

For a fixed finite set S of odd primes, any integer e≥1, and
ℓ in S, put c_ℓ=0 if ℓ does not divide p^e+1, and otherwise
c_ℓ=ν_ℓ(p^e+1)−ν_ℓ(e). Fix any positive integer G. Uniformly
in e as p tends to infinity through primes with g≥G,

    Σ_{ℓ in S} c_ℓ log ℓ ≤ H − G H²/i + o(H).                       (1)

This is an unconditional written consequence of the classical
p-adic Subspace Theorem. It strengthens the fixed-place estimate
in [SplitRadical](SplitRadical.md) at binary primes and makes the
one-row loss in [SeedDivisibility](SeedDivisibility.md) explicit
in the limiting relative height. The necessary size threshold is
ineffective.

For e=1 the left side is simply log of the part of p+1 on S.
A single such seed can therefore send at most

    i/(4G)+o(i) ≤ a/4+o(a)

bits to any fixed finite collection of odd primes when p divides
2^a+1. The error in the first inequality is o(i) because H≤i+1.
For S={3} the sum on the left of (1) is
ν₃(p+1)log 3 for odd e, zero for even e.

## Consequences with arbitrary path counts and exponents

Let n be unitary perfect, a=ν₂(n) tending to infinity, b=ν₃(n)
(possibly zero), F=2^a+1, and e_p=ν_p(n). Then

    log n − 2a − 2b log 3
        ≥ Σ_{p | F prime} (g(p) log p)²/i(p) − o(a)
        ≥ (1/a) Σ_{p | F prime} (ν_p(F) log p)² − o(a).            (2)

In particular, if some k primes receive at least ηa bits of the
binary output in total, for fixed k and η>0, the left side is at
least (η²/k−o(1))a. This applies to repeated seeds too. If the
left side is o(a), then for every δ>0 all but o(a) bits of F go
to primes with

    g(p) log p < δ i(p).

For simple seeds alone, no size assumption on n is needed to
sum (1). For any subset U of seeds occurring once in n,

    Σ_{p in U} log [p+1]_S ≤ Σ_{p in U} (H_p − H_p²/i(p)) + o(a), (3)

where brackets mean the part supported on S. Thus if almost all
binary bits go to simple primes and k of those primes carry ηa
bits, at least (η²/k−o(1))a bits of their successors escape
every fixed S, even after removing powers of two. This does not
exclude a growing number of smaller primes, or large exponents at
moving target primes.

## A rectangular array of polynomials

For a contributing ℓ, write ord_ℓ(p)=2d. Then d divides e, e/d
is odd, and 2d divides ℓ−1. By lifting, c_ℓ=ν_ℓ(p^d+1). The
root α_ℓ of T^d+1 congruent to p modulo ℓ is simple, so

    c_ℓ=ν_ℓ(p−α_ℓ).

There are finitely many choices of these algebraic numbers in the
respective local fields. At an unused prime take α_ℓ=0 and omit
the finitely many p in S. The basic bound Σ c_ℓ log ℓ≤H+o(H)
follows from [SplitRadical](SplitRadical.md), or by applying
[Schlickewei's theorem, Bilu 2.3](https://arxiv.org/pdf/0907.2098#page=4)
to (1,p) with forms 1,p−α_ℓ at ℓ and the coordinates at infinity.

It suffices first to obtain the estimate with error o(i). If H/i
tends to zero the initial bound H+o(H) already gives (1), and
if H/i is bounded away from zero the errors are equivalent.
The integer G is always fixed in the Subspace Theorem argument.
The aggregate application below allows unbounded g.

Pass to limits H/i→w, Σ c_ℓ log ℓ/i→s and fix the local roots.
We have w≤1/G. It suffices to treat w>0 and s>0. Put X=2^i,
Z=p. There can be no fixed nonzero rational polynomial relation
P(X,Z)=0 on an infinite subsequence. Indeed choose an irreducible
factor vanishing on that subsequence. For some ℓ the distance
of Z from α_ℓ is exponentially small in i. The polynomial
P(T,α_ℓ) is not identically zero, since otherwise the minimal
polynomial of α_ℓ divides P, impossible for unbounded Z. Thus
P(X,α_ℓ) has exponentially small ℓ-adic absolute value. Apply
Schlickewei to (1,X,…,X^d) with d the degree of P(T,α_ℓ).
Use the coordinate forms at infinity and 2, and replace one
coordinate with nonzero coefficient at ℓ by this polynomial.
The first two places cancel exactly, so the theorem forces
a fixed nonzero polynomial in X to vanish infinitely often,
impossible. The constant case is immediate.

Fix positive integers N,M,k with k≤M and N≥k. Retain the indices

    I = {(u,v) : 0≤u≤N, 0≤v≤M, Gu+v≥k}.

Use the integer vector of values of (X+1)^u Z^v/Z^k on I.
Integrality holds because Z^G divides X+1. Use coordinate
forms at infinity. At 2 and the odd primes in S use respectively
the forms with values

    (X+1)^u X^(N−u) Z^v / Z^k,
    (X+1)^u Z^v (Z−α_ℓ)^(M−v) / Z^k.

Each is a basis of forms on the given vector by triangular
expansion towards larger u or larger v, with nonzero diagonal
at 2 and at every contributing ℓ. At an unused ℓ simply take
the coordinates, giving absolute values at most one.

The product of all absolute values has log divided by i at most

    Σ_I (2u−N + v w − (M−v)s − k w) + o(1).

If the sum were strictly negative, the vector's log norm O_{N,M}(i)
would allow Schlickewei again. A fixed rational linear relation
among the coordinates would give a nonzero polynomial in X,Z
after clearing Z^k, excluded above. Hence the sum is nonnegative.

Divide by N and let N grow with M,k fixed. The full rectangle
cancels the 2u−N terms. Each omitted pair contributes one back
in the limit. The result is

    0 ≤ (M+1)(M(w−s)/2 − k w) + Σ_{j=1}^k ceil(j/G).

Let M grow with k/M→G w. Dividing by M² gives
0≤(w−s)/2−G w²/2. This proves the claimed quadratic loss for
fixed G. The two limits are limits of numerical inequalities
after the arithmetic sequence has already been taken to infinity.

## Passing to all binary primes

Only fixed G is needed. For any fixed cap K, take
G=min(g,K) separately at each prime. The proved inequality has error o(H) uniformly
as p grows. Indeed on a subsequence with H/i tending to zero
the basic fixed-place bound already suffices. For H/i bounded
below use the finitely many choices of G above.

Summing the o(H) errors costs o(a) since Σ H≤a+1 and a finite
initial set of primes contributes O(1). For (3), take G=1.
For (2), put z_p equal to the part of p^e_p+1 coprime to 6.
At every seed t_p=ν₂(p^e_p+1)≤2, since a prime 7 modulo 8
has odd order for 2. With S={3} the preceding inequality gives

    log z_p ≥ (e_p−1)H + G H²/i − log e_p − 2 − o(H).

The number of seeds is o(a) by the factorial bound. At each
p≥5 we may replace (e_p−1)H−log e_p by (g−1)H−log g
by monotonicity. For g≤K this gives at least g²H²/i−O_K(1)
after adding gH²/i, since gH≤i+1. For g>K use just
(g−1)H−log g ≥ g²H²/i − H − log g − gH/i.
The sum of these losses for g>K is O(a log(2K)/K) since
Σ gH≤a+1. Let K grow after the limit. The prime 3 itself
can be omitted at bounded cost in the resulting quadratic sum.

Taking the part coprime to 6 in the unitary perfect identity,
the rows at 2 and 3 supply at least a+b log 3−O(log a)
bits, since ν₃(2^a+1)≤1+log₃ a and ν₂(3^b+1)≤2 when b>0.
Adding the z_p for seeds above 3 proves the first inequality
of (2). Finally ν_p(F)=g+ν_p(a/i) by odd lifting, so the sum
of the log weights of all additional copies is at most log a.
As each weight is at most a+1, replacing g by ν_p(F) after
replacing the denominators i by a loses only O(log a).
This proves the second inequality and the stated consequences.

## Successive valuations for a single rare target

For fixed odd prime ℓ consider the seed payments to ℓ from any
fixed number k of distinct simple seeds. Number them in order of
nonincreasing valuation at ℓ. Pass to limits

    w_j = lim log p_j/a,    c_j = lim ν_ℓ(p_j+1) log ℓ/a.

Put W_j=Σ_{h≤j} w_h. Then simultaneously

    c_j ≤ w_j(1−w_j),        c_j ≤ W_j(1−W_j).                     (4)

In particular **one seed pays at most a/4+o(a) bits, and two
together pay at most 9a/20+o(a)** to ℓ, including ℓ=3. If all
but o(a) bits arriving at that target come from two simple seeds,
its full power has log size at most (9/20+o(1))a. An additional
linear-scale payment must come from other suppliers to exceed
this bound by a fixed positive fraction of a.

The first inequality follows from (1) and i(p_j)≤a. For the
second take Z=∏_{h≤j}p_h, X=2^a, G=1 and α_ℓ=(−1)^j in the
same polynomial argument. Indeed Z divides X+1, ν_ℓ(Z−α_ℓ)
is at least the minimum selected valuation and the denominator
Z^k in the polynomial array is an ℓ-adic unit whenever c_j>0.
No primality of Z was used.

Write r_j=(1−√(1−4c_j))/2. Then r_j≤w_j and W_j≤1−r_j.
Hence Σ_{h<j}r_h+2r_j≤1. For the first two, r₂≤(1−r₁)/2,
so the sum is at most

    c₁+c₂ ≤ r₁−r₁²+(1−r₁²)/4
           = 9/20 − (5/4)(r₁−2/5)².

The same bounds apply to higher seed exponents if log log n=o(a).
Indeed the ℓ-adic lifting correction is at most log e_p=o(a)
in bits, and the residues of the contributing p_j modulo the
retained ℓ powers approach fixed ℓ-adic roots of unity after
extraction. Use their product in place of (−1)^j.

[Finite checks](check_simple_binary.py) verify the triangular
expansions, count of omitted indices, local orders, lifts, product
congruences and two-variable bound. The [output](simple_binary.log)
does not test any ineffective cutoff or the asymptotic argument.
