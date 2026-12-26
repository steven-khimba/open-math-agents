# A three-term bound for a prime power over the seed

Use binary logs. Let P=p^e be an odd prime power and let M=p^f
with 1≤f≤e divide 2^a+1. Suppose

    P = A 2^(t+h) − B 2^h + C,          A 2^t > B > C ≥ 1,       (1)

where A,B,C,t are positive integers, h is a nonnegative integer,
t+h≤a+1, and log(2ABC)≤E with E≥1. For h sufficiently large suppose also
that at least c₀ h/log h distinct primes q≤h with 2 primitive
divide A 2^t−B, for some fixed c₀>0.

**Claim.** Under these hypotheses alone,

    log M ≪ a^(2/3) E^(1/3).                                      (2)

The constant can depend on c₀ and the absolute threshold on h.
The proof uses no abc estimate. The hypothesis on primes
arises from an actual run of unit steps in [the application](FreeStep.md).
The underlying resultant argument builds on [VariableBranching](VariableBranching.md).
The new issue is that the trinomial can have no positive real root.
The common roots must be analysed even for M=P.

## Approximation and the common part

Suppose along a sequence that log M / (a^(2/3) E^(1/3)) tends to
infinity. Then E=o(a) and E=o(log M), since log M≤a+1.
By the prime assumption h≪t+E, since the product of those primes
has log ≫ h (at least half exceed c₀h/(2 log h)). Consequently
t≫log M and E=o(t). In particular

    log P=t+h+O(E),      P/(A 2^(t+h))=1+o(1).

Let L=⌊(a/E)^(1/3)⌋. Simultaneous approximation by pigeonholing
L²+1 points in the unit square gives 1≤Δ≤L² and integers n,j≥0
with |Δt−an|, |Δh−aj|≤a/L. Put D=a/Δ and N=n+j. Thus

    |t−Dn|, |h−Dj| ≤ D/L,      n≥1,      D≥EL.

Here n≥1 follows from t≫log M≫a/L, and D≫a^(1/3), with N=O(Δ).
Put

    H(x)=1+2^a x^Δ,      G(x)=A 2^(t+h) x^N − B 2^h x^j + C.

Write H=K R with K the primitive polynomial gcd of H and G,
K(0)=1 and g=deg K. These are integer polynomials and K divides
G in ℤ[x] by Gauss's lemma. The roots of H are simple and of the
form 2^(−D)ζ with ζ^Δ=−1.

We give details to control shared prime factors at x=1.
Put b₁=Δ(t+h)−aN and b₂=Δh−aj. At a root ρ of R each term
of G(ρ) is an integer coefficient times a root of unity times
2^(b/Δ), b in {b₁,b₂,0}. Thus

    Z=2^max(0,−b₁,−b₂) ∏_{R(ρ)=0} G(ρ)

is a nonzero integer. Indeed the product is rational by symmetry
and the indicated power clears all negative exponents in its
expansion since deg R≤Δ. Its log absolute value is
O(ΔE+a/L)=O(a/L), using |b₁|,|b₂|≤2a/L. The resultant of R and
G differs from Z by a signed power of two since the leading
coefficient of R divides 2^a. By the integer resultant identity
gcd(R(1),G(1)) divides the resultant. In particular v_p(R(1))<f
eventually as log |Z|=o(log M) and G(1)=P. Therefore K(1)>1
and K(1) divides P. Positivity follows from K(0)=1 and H having
no positive root.

Since all its roots have the same modulus,

    K(1)=2^(Dg)(1+O(Δ 2^(−D))).                                   (3)

## The degree via a second resultant

Put α=A 2^(t+h−DN), β=B 2^(h−Dj). At any shared root,

    α ζ^N − β ζ^j + C = 0.                                       (4)

There are at most two phase pairs (ζ^N,ζ^j), since βζ^j lies on
circles of radii β and α centred at 0 and C, respectively. Each
realised pair has exactly m=gcd(Δ,N,j) lifts. The ratios to a single
lift are precisely the m-th roots of unity. Thus g=m or 2m. This
also covers j=0, when there is just one possible pair.

All shared roots have the same multiplicity ℓ in G, either one or
two. Indeed write Θ=x d/dx. If ΘG vanishes at a shared root, then

    Nα ζ^N = jβ ζ^j.

This requires j>0. Combining with (4) gives βζ^j=NC/(N−j)
and αζ^N=jC/(N−j). Both phases must be 1. Since β=α+C
the two circles touch, so all shared roots have the same pair.
At them Θ²G=N j C≠0 and g=m. In this case m≤N/3 since m divides
both j and N, and m=N/2 would give j=m, ζ^m=1 and m dividing
Δ, contradicting ζ^Δ=−1.

Suppose g<N. For simple roots, m divides N and g=m or 2m,
so g≤2N/3. When j=0, g=m is a proper divisor of N and thus
g≤N/2. Together with the double-root case this proves

    N−ℓg ≥ g/2.

Write G=K^ℓ Q in ℤ[x] and T=Θ^ℓ G. By the product rule every
term of T at 1 contains K(1) or Q(1) as a factor. Both values are
positive powers of p (allowing exponent zero) since G(1)=P.
By (3) and log P=DN+O(E+D/L), their gcd has log at least

    D min(g,N−ℓg) − O(E+D/L+Δ 2^(−D)) ≥ Dg/2 − o(D).

The odd integer gcd(K(1),Q(1)) divides both K(1) and T(1), hence divides Res(K,T).
Yet at the roots ρ of K, the nonzero values

    T(ρ)=N^ℓ α ζ^N − j^ℓ β ζ^j

all have log absolute value bounded above by O(E+D/L+log(2Δ)).
As before, multiply their product by a power of two, this time
with exponent ⌈g max(0,−b₁,−b₂)/Δ⌉. Every monomial in the
expansion is now an algebraic integer, and the product after
scaling is rational, hence a nonzero integer. It differs from
Res(K,T) by a signed power of two. Its log absolute value is
at most O(g(E+D/L+log(2Δ)))=o(Dg), a contradiction. It matters
here that the product runs over just g roots.

## The full-degree case

Thus g=N. If j=0, G(0)=C−B<0 and G has a positive root, impossible
since it divides H over the rationals. For 0<j<N we have m≤N/2,
so g=N forces m=j=N/2 and both phase pairs occur.

Write u=ζ^j. The quadratic αu²−βu+C has no negative real root.
If all the shared phases were real, they would all have u=1.
Then at most j−1 roots could be shared, since ζ=1 is excluded
by ζ^Δ=−1. This contradicts g=N. Hence some u is nonreal, and
its conjugate is the other quadratic root. Their product gives
α=C, and their sum gives β/C=u+u^(-1).

## Why a common factor cannot persist

The identity A/C=2^(DN−t−h) implies DN is an integer, since a
rational power of 2 that is rational has integer exponent.
Then (β/C)² is rational and an algebraic integer, hence is 1,2
or 3 by nonreality and positivity. It cannot be 3 since
(B/C)² 2^(2h−DN) has even valuation at 3. Consequently both
A/C and B/C are integer powers of two, allowing negative
exponents. Their exponents are O(E) in absolute value.

We have h/t→1 since n=j and D/L=o(D). Write A/C=2^v,
B/C=2^w. Apart from primes dividing 2C, any prime q in the
hypothesis divides 2^(t+v−w)−1. Removing primes of C leaves
≫h/log h such primes. Indeed discard first the primes below
c₀h/(4 log h). Larger primes of C number O(E/log h)=o(h/log h).
Thus q−1 divides the same positive integer t+v−w of order h
for ≫h/log h distinct q. This contradicts even the elementary
divisor bound τ(m)≤2√m. This proves (2).

The proof uses no assertion of irreducibility for H or G.

## Checks

[Exact polynomial tests](check_free_step.py) include 3,384 resultants,
140 shared factors and 28 cases with multiple shared roots. In ten
cases the two factors at 1 have a nontrivial gcd. The example
4u³−3u+1=(u+1)(2u−1)² at u=2 gives 27 and common divisor 3.
The path 31,61,121,241 with 241 dividing 2^12+1 shows that a
full-degree common factor can occur even for genuine prime powers
at small parameters. [Transcript](free_step.log). The tests exercise
the identities separately from the asymptotic assumptions.
