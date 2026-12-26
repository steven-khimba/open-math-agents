# A uniform bound with a variable number of factors

This replaces the arity-dependent constants in [FixedBranching](FixedBranching.md). The argument uses simultaneous approximation and a univariate polynomial gcd. It needs neither abc nor a lifting theorem. All logarithms are binary.

Let a,k,w,t_i,D_i be positive integers, U an integer ≥ 2 and P a positive power of an odd prime p. Suppose

    P | 2^a + 1,      P w = U ∏_{i=1}^k (D_i 2^t_i − 1) − 1.
    T = Σ t_i,        A = k + 1 + log(U w ∏ D_i).

Then, with no restriction on k,

    T ≤ 2A + 32 k a (A/a)^(1/(k+1)).                         (1)

The prime power hypothesis applies to P only. For example, w may contain p. The same proof allows replacement of a by any positive a' with P dividing 2^a'+1.

## A more precise obstruction

Take any integer Δ ≥ 1 and nonnegative integers n_i. Write

    b_i = Δ t_i − a n_i,     E = Σ |b_i| / Δ,     D = a/Δ.

The following pair of inequalities cannot both hold.

    log P > A Δ + Σ |b_i| + log Δ,                            (2)
    D > E + k + 1 + log w + log Δ,    D ≥ 2 + log Δ.          (3)

To prove this form integer polynomials

    G(x) = U ∏ (D_i 2^t_i x^n_i − 1) − 1,     H(x) = 1 + 2^a x^Δ.

Their values at 1 are multiples of P. Write H=K L with K the primitive gcd of G,H normalised by K(0)=1, and G=K Q. The factors are integral by Gauss's lemma. Write g=deg K. The roots of H are simple and all have absolute value 2^(−D). Neither K nor L has a positive real root.

### The nonzero part of the product

The number

    B = ∏_{L(ρ)=0} G(ρ)

is nonzero rational, with empty product 1. Its denominator divides 2^S where S=Σ max(−b_i,0). Indeed at odd primes all ρ are units and at 2 their normalised valuation is −D, so each factor has valuation at least −S/Δ. Equivalently, writing ρ=2^(−D)ζ with ζ^Δ=−1, multiplication of each factor by 2^(S/Δ) makes it an algebraic integer. The remaining nonnegative fractional power of 2 in 2^S B is also an algebraic integer. In the complex absolute value,

    |G(ρ)| ≤ 1 + U ∏(1+D_i) 2^(Σ max(b_i,0)/Δ).

Therefore 2^S B is a nonzero integer of log absolute value ≤ A Δ + Σ |b_i|. The resultant Res(L,G) is B times a power of 2 up to sign, since the leading coefficient of L divides 2^a. By the integer resultant identity it is divisible by gcd(L(1),G(1)). The same divisibility at odd p holds for 2^S B, also when L is constant since then L=1.

Write P=p^v and j=v_p(Δ). The derivative H'(1)=2^a Δ gives

    min(v_p(K(1)), v_p(L(1))) ≤ j.

If v_p(K(1)) ≤ j then v_p(L(1)) ≥ v−j, impossible by (2) and the product bound. Hence v_p(L(1)) ≤ j and v_p(K(1)) ≥ v−j. Since G(1)=P w, we conclude

    |Q(1)| ≤ w p^j ≤ w Δ.                                     (4)

### A missing positive root costs a full step

Put N=Σ n_i. If N=0 then T=E, contradicting (2) since log P ≤ T + log(U ∏ D_i). Otherwise G has degree N and a positive root. Indeed at x=(D_i 2^t_i)^(−1/n_i) for any n_i>0 it is −1, and at 1 it is positive. H has no positive root. Thus g ≤ N−1.

Since K(0)=1, its roots give

    |K(1)| ≤ 2^(Dg) (1+2^(−D))^g ≤ 2^(Dg+1)

by g≤Δ and (3). Also G(1) ≥ 2^(T−k), using U≥2. Now T ≥ DN−E, so

    log |Q(1)| ≥ D−E−k−1 > log(w Δ),

contradicting (4). This proves the obstruction. The plus sign in 2^a+1 matters in the positive-root step.

## Simultaneous approximation

We always have T ≤ a + A, since P≤2^a+1 and G(1)≥2^(T−k). If A≥a this proves (1). Otherwise put L₀=floor((a/A)^(1/(k+1))). For L₀≤16k we have (a/A)^(1/(k+1))<16k+1≤32k, so T≤a+A suffices.

For L₀>16k, divide the unit k-cube into L₀^k equal boxes. Two of the fractional part vectors of h(t_i/a), 0≤h≤L₀^k, occupy the same box. Subtract in increasing order of h to find

    1 ≤ Δ ≤ L₀^k,     |Δt_i − a n_i| < a/L₀

with n_i nonnegative. Then E < D/16, D ≥ A L₀ and log Δ ≤ k log L₀ ≤ D/2. These imply (3) since k+1+log w ≤ A. Hence (2) fails. Using log P ≥ T−k−log w yields

    T ≤ A + A Δ + k a/L₀ + log Δ ≤ A + (k+2) a/L₀,

where log Δ ≤ Δ and A L₀^(k+1) ≤ a. This implies (1), since L₀ ≥ (a/A)^(1/(k+1))/2.

## A consequence for growing branching

If T ≥ δa for a fixed δ>0 and a/A tends to infinity, then (1) forces

    (k+1) log(64 k / δ) ≥ log(a/A)

eventually. In particular k ≥ (1−o(1)) log(a/A) / log log(a/A). This is a quantitative replacement for requiring k to tend to infinity. It also applies after absorbing any discarded factors into U and recomputing A and T.

In a unitary perfect number, take a=v₂(n), P the exact power of a seed prime in 2^a+1, and P w its full power in n. Assign nonseed primes as in the [seed accounting](../erdos1052-research/research/erdos1052/erdos1052-h2-seed-forks-2026-12-13.md). For n ≤ K·8^a with K fixed the combined A over occupied seed rows is O_K(1+M)=o(√a), where M counts nonseed Mersenne primes of odd exponent. A row of size log(Pw) ≥ δa thus has T ≥ δa−o(a) and at least

    (1/2−o(1)) log a / log log a

assigned children, in every assignment. This leaves both highly branched and diffuse families possible. It does not bound a.
