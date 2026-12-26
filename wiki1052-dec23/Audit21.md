# A two-fifths correction at the square-root cut

I found no contradiction in [Weighted20](Weighted20.md). Using
the distribution of the allowed residue classes inside a short
interval improves the correction exponent from 2/3 to **2/5**.
This also gives asymmetric restrictions on both steps of the
payment walk. All logs are natural.

For x≥2 put Z(x)=log(3x)/log log(3x). In the first theorem of
Weighted20 one may replace F₀ by

    min(F(x), √x exp(C Z(x)^(2/5)))                                  (1)

for an absolute C. The first-copy bound has no abc input. As in
[HighCut](HighCut.md), use rational abc for all copies. In
particular the set above the new threshold still accounts for
at most (1/2+o(1)) log n in a unitary perfect number.

## The directed estimate

Fix 0<β≤1/2 and put

    α=(1+1/β)/2,     γ=α−1,     κ=1/(1+α)=2β/(1+3β),
    U(x)=Z(x)^κ,     λ=β^(−1) (2β)^(−κ).

For a constant C_β independent of fixed real x,y, take sources
and targets satisfying respectively

    e_r ≥ r^β exp(x U(r)),     e_s ≥ s^γ exp(y U(s)).

If λx+y>C_β, the first copies from these sources to these
targets weigh o(E_source+E_target), in the notation of Weighted20.
With rational abc the same holds including multiplicities.
In particular at β=1/2 we can use **2x+y>C_(1/2)**, even if
one of x,y is negative.

### Source filtering

Use [HighCut's source estimate](HighCut.md#a-uniform-estimate-on-one-source)
without imposing r<s. Retain orders 2d with

    d≥e_r/exp((log log e_r)²),     s>d²/(log d)^4.

Group L≤log d<2L in dyadic L and write Z=L/log L, U=Z^κ.
Set w(1)=1 and extend multiplicatively by

    w(p^k)=k⁴ b(p),   b(p)=1 if p≤U,
                        U (log Z / log p)^(1/α) otherwise.

For A depending only on β we have

    Σ_(m≤exp(4L)) w(m)/m ≤ exp(AU),
    Σ_(m|N) w(m)^(−α) ≤ exp(AU)       when log N≤6L.                (2)

The logarithm of the first Euler product is bounded by a
constant times Σ b(p)/p. Above U, use
Σ_(p>U) 1/(p log^(1/α) p) ≪_β (log U)^(−1/α)
by partial summation of the Chebyshev bound. Below U even
the trivial count suffices. For the inverse product the local
logarithm is ≪ b(p)^(−α) by convergence of Σ k^(−4α).
The large-prime sum is ≪ log N/(U^α log Z) ≪ U since
U^(α+1)=Z. The small-prime contribution is O(U) by the
chosen cutoff. In particular it would not be enough simply
to repeat the previous O(√Z) estimate with this smaller U.

For s≤d³ write s=2dm+1 and discard when

    w(m) > (m/d) exp((A+1)U).

As in Weighted20, m≤d² and (2) bounds the count discarded at
each d by d exp(−U). The log cost per target is at most 3 log d.
Sum over d|e_r using Σ d≤e_r(1+log e_r) and log d∼log e_r.
This costs o(e_r log r) uniformly. At the target end the
remaining divisors satisfy

    d^(2α) ≤ ((s−1)/2)^α exp(α(A+1)U) w(m)^(−α).                   (3)

### Counting representatives in an interval

The extra input is the prime-field exponential sum bound of
Bourgain, Glibichuk and Konyagin, as stated in
[Bringer, Theorem 2.1](https://perso.univ-st-etienne.fr/grekos/SB13.pdf#page=10).
For a multiplicative subgroup of size ≥s^(1/3), every nontrivial
additive Fourier coefficient is O(|G| s^(−c)) for an absolute
c>0. This named result is external. Only this fixed exponent
case is used here.

For d≥s^(1/3), the solutions to r^d=−1 modulo s form a
multiplicative coset of size d because 2d|s−1. Multiplication
by a scalar preserves the bound. Counting integers 1≤r≤R in
this coset therefore gives at most

    d R/s + O(d s^(−c) log s).                                      (4)

Complete residue periods give the main term exactly. For a
remaining interval, Fourier inversion costs the maximum
nonzero coefficient times O(log s), since the normalised
absolute Fourier sum of an interval is O(log s) by the
geometric series estimate. No distribution result for primes
inside the interval is needed.

At fixed d, the source conditions imply

    log r ≤ β^(−1) log d + O_(β,x)(U(s))

for large s. Indeed log e_r≤log d+O((log log d)²) and
U(r)=o(log r). In particular all these r have log r=O_β(log s)
eventually. For d<s^(1/3) the elementary root count with
representatives gives a total at most

    s^(max(1/3,1/(3β)−2/3)+o(1)),

summing over the divisors of s−1. This exponent is strictly
below γ. For larger d the error terms of (4) total
s^(1/2−c+o(1)), since d≤√s (log s)². This too is negligible.

To estimate the main term, first drop

    d < √s exp(−log s / √log log s).

The total main term here is at most

    s^γ exp(−2α log s / √log log s + O_(β,x)(U(s))) τ(s−1),

which is negligible by the standard elementary divisor bound
log τ(s−1)=O(log s/log log s). On the remaining range
log d∼(log s)/2. In (4) one can now take

    R = d^(1/β) exp((−λx+o(1)) U(s)).

Indeed source representatives with log r∼log s/(2β) have
U(r)/U(s)→(2β)^(−κ), and any sequence violating this R
bound by a fixed positive multiple of U(s) in the logarithm
would necessarily be in that range by the coarse bound.
The log-log squared error from the order cutoff is o(U(s)).

Insert (3) in dR/s and sum over m|(s−1)/2 by (2). There are
boundedly many blocks for this s, each with log(s−1)≤6L and
U≪_β U(s). The total retained supplier count is at most

    s^γ exp((C_β−λx+o(1)) U(s)).

This is o(e_s) as claimed. Small targets allow only bounded
retained sources and conversely bounded exponents allow only
bounded source bases, so summation and the abc upgrade work
as in HighCut.

For (1) the minimum threshold still exceeds
√r exp(10(log log(3r))²) for sufficiently large r. In
particular r<s on the retained source edges. Apply the last
count with β=1/2 and x=0, together with the original upper
bound √s (log s)² τ(s−1). Their minimum is o of (1)
when C>C_(1/2), proving the simultaneous pointwise version.

## Two-step constraint in the critical window

Set z_p=log(e_p/√p)/Z(p)^(2/5). Give each row mass
e_p log p/log n in a unitary perfect number. Take c>C_(1/2)/3.
For every fixed t>0 the total mass above c+t is at most the
mass below c−2t, up to o(1). Indeed payments from z_r≥c+t
to z_s≥c−2t have negligible weight by the directed estimate.
Both flow marginals agree with the given masses up to total
O(1/log n), by the unitary identity. This uses all copies
with the abc input. Thus, for each fixed B>0,

    2 E[min((z−c)_+,B)] ≤ E[min((c−z)_+,2B)] + o(1).

One may integrate the fixed-t comparisons by bounded convergence
of the positive part of the violation. This does not assume
integrability of the untruncated z values.

For a concrete path formulation, use the normalised payment
probabilities proportional to ν_s(r^e_r+1) log s at each
row and start with the row mass above. For any fixed t>0,
up to o(1) probability a two-step path (r,s,v) with both
z_r≥c+t and z_v≥c+t must have z_s<c−2t. More generally
each fixed number of steps obeys the corresponding edge
restrictions by the near equality of marginals and a union
bound. This does not exclude alternating high and low rows.

## Audit and checks

The original dual exponent 1/2 in Weighted20 and its small-prime
cutoff are consistent. The estimate for β<1/2 there must indeed
allow multiple representatives per residue class. Formula (4)
above improves the main term by accounting for the fraction of
a residue period actually available, even when R<s.

I reproduced the 160,000 divisor products and 12 source/target
filter runs of the original script. I separately checked the new
inverse-divisor product and (3) summed over each filtered divisor
set for β in {1/2,1/3,1/4}, L in {8,16,32}, and 1≤N≤10,000,
giving 90,000 paired checks with filter multiplier 100.
The numerical checks do not prove the uniform estimates.
