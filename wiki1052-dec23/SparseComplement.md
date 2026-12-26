# A large prime power forces a large binary cofactor

Let n be unitary perfect, a=v₂(n)>0, Y=2^a+1 and E=max(0,log(n/8^a)). All logarithms are binary. For **each** prime r dividing Y put

    P = r^v_r(Y),   D = Y/P,   d = log D,   s = 1 + popcount(D).

The following necessary condition has an absolute implied constant and uses no abc input.

    a ≪ 1 + E² + E d + d²/log(2+d).                              (1)

Thus if d=o(√(a log a)), E must be at least of order √a or a/(1+d), whichever is smaller. In particular for bounded n/8^a every D has at least order √(a log a) bits. For such a bounded ratio, whenever log P ≥ δa for fixed δ>0, we also have

    d s ≫ a log a                                                (2)

for sufficiently large a, with constants allowed to depend on δ and the ratio bound. If d=o((a² log a)^(1/3)) in that regime, then s ≫ √(a log a).

## Localising the size estimate

Use the [weighted size argument](../erdos1052-research/research/erdos1052/erdos1052-h2-weighted-size-2026-12-13.md). Write S for primes dividing Y and T for all other odd primes of n. For odd p write X_p=p^v_p(n), X_p+1=2^t_p h_p with h_p odd. Unitary perfection gives

    Σ t_p = a+1,   ∏ h_p = W ∏_{q in T} q,   W = n/(2^a Y ∏_{q in T} q).

Indeed Y divides the odd part of n. Assign each q in T to one p with q dividing h_p, calling q a child of p. Write u_p for h_p divided by its assigned product. The products W_S,W_T of u_p over S,T multiply to W. Separately, W is the product of the excess powers X_p/p^v_p(Y) on S and X_q/q on T.

For q in T put B_q=(q+1)/2^t_q, integral since even exponents give t_q=1 and odd ones give v₂(q+1). Count N with B_q>1, and M₀ with B_q=1 assigned anywhere **except** r. Put C=Σ_{p in S} t_p. Then

    2^C ≤ 4^(N+M₀+4) W_S^(19/20).

Indeed t_p≤2 on S since primes 7 mod 8 have odd order for 2. Reserve four for r, and charge every other nonempty row to one distinct child. Empty rows with u_p≥5 pay from u_p^(19/20), and the rest have X_p in {3,5,11}.

The nonseed estimate in the linked proof gives W_T^(19/20) ∏_{T}(q/2^t_q) ≥ (9/2)^N/162. Use this in

    n/(2^(2a) Y) = W 2^(1−C) ∏_{T}(q/2^t_q) ≤ 2^E.

It follows that N+log W ≪ R₀=1+E+M₀, hence C ≪ R₀. Also Σ_T log B_q ≪ R₀ by the same identity after accounting for the factors 1+1/q. For exponent one the product is at most 2 by unitary perfection, and for repeated bases the product is at most W since 1+1/q ≤ X_q/q.

All children outside r have product at most

    ∏_{p in S except r} h_p · ∏_{q in T} h_q ≤ 2 D W · W ∏_T B_q.

Here the first factor uses ∏(1+1/X_p)≤2 and the second uses (X_q+1)/(q+1)≤X_q/q. The M₀ indices t_q are distinct primes with sum at most d+O(R₀), using q≥2^(t_q−1). Thus M₀² log(2+M₀) ≪ d+1+E+M₀ and

    R₀ ≪ R = 1+E+√(d/log(2+d)).

We use only π(x)≪x/log(2+x) for x≥2. Primes in (m,2m] divide the central binomial coefficient ≤4^m, giving O(m/log m) such primes for m≥2. Summing dyadic intervals above √x and counting smaller integers trivially gives the estimate, so the j-th prime is ≫ j log(2+j).

## Two reductions of the same multiple

Write X_r=P w, so w divides W. The children of r satisfy

    Σ t_q ≥ log X_r − t_r − log u_r − Σ_T log B_q ≥ a−d−O(R),
    q | D(X_r+1) = w 2^a + D + w.                                (3)

When B_q=1, every positive multiple of 2^t−1 has at least t binary ones. Reduce bit positions modulo t and carry any colliding pair cyclically. The number of terms decreases, never to zero, and the final distinct positions must represent exactly 2^t−1. Thus t_q≤2 popcount(w)+popcount(D)≪R+s. Summing distinct prime indices bounds their total by O(R²+s²/log(2+s)).

For B=B_q>1, t=t_q, write a=kt+j, 0≤j<t. Since B 2^t ≡ 1 modulo q, both expressions below are positive multiples of q.

    w 2^j + (D+w) B^k,      w + (D+w) 2^(t−j) B^(k+1).

Choose the smaller shift. Comparing with q≥B 2^(t−1) gives

    t/2 ≤ 1+log(D+2w)+(a/t)log B.

Alternatively write (3) as J=s+1 terms with coefficients w,w and the individual bits of D. The exponents lie in [0,a]. Their residues modulo t have a circular gap g≥t/J, including the wraparound gap. Shift by 0≤b<t so all residues lie in [0,t−g]. Multiply by 2^b B^K with K=floor((a+b)/t). Each term c 2^i reduces to

    c 2^((i+b) mod t) B^(K−floor((i+b)/t)).

The positive sum is at most (2w+popcount(D)) 2^(t−g) B^K. Hence

    t/J ≤ g ≤ 1+log(2w+popcount(D))+(a/t)log B.

Solving the two quadratics and summing using Σ√(log B)≤√(N Σ log B)≪R yields

    a−d ≪ R² + s²/log(2+s)
           + min{ R(d+R)+√a R, s R(R+log(2+s))+√(as) R }.       (4)

## Consequences

Use the first option, s≤d+2 and absorb the term in √a R by Young's inequality. Since d√(d/log(2+d)) ≪ 1+d²/log(2+d), this proves (1).

For bounded ratio, (1) implies d ≫ √(a log a), so R is comparable to √(d/log a) and dominates log(2+s). If log P≥δa, the left of (4) is at least δa−1. Either s²/log(2+s) ≫ a, which suffices since d≥s−2, or the second option forces s R² ≫ a. Both imply (2). In the smaller d range stated above the first option is o(a), forcing the large binary weight directly.

These arguments allow d proportional to a with dense binary digits, and allow large E. They do not prove finiteness.
