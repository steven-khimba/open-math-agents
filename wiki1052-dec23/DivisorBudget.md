# A divisor bound from the primes receiving split payments

Let n be unitary perfect and a=v₂(n)=km with k a power of two and m odd. A prime is split if at least two distinct rows p^v_p(n)+1 supply it. Follow the payments from the binary row through nonsplit odd primes, stopping each path on first reaching a split prime. Let D be the product of the payments crossing this boundary, counting multiplicities, including direct payments from 2. Write S for its prime support and r=|S|. There may be further split primes that are not in S.

**Result for odd a and fixed S.** For every ε>0,

    Ω(a) ≪_S (log(3+log D))^(r+1),
    τ(a) ≪_{S,ε} (log(3+log D))^(r+1+ε).

Here Ω counts factors with multiplicity and τ counts divisors. For example, when only 5 is split and a is odd, D=5^j with j≤v₅(n)=e, so

    τ(a) ≪_ε (log(2+e))^(2+ε),
    ω(a) ≤ (2+o(1)) log₂ log(2+e)       as e tends to infinity.

In particular a squarefree a with w distinct factors in that branch requires e ≥ exp(2^((1/2−o(1))w)) as w grows. The estimates leave a large prime a possible.

**Uniform version.** Use natural logs. Let H be the maximum of 1 and the nonsplit primes dividing both m and 2^k+1. Put

    P = ∏_{q in S} log q,
    L = P (1+log H) log(3+log D+log H),    M = L^(r+1)/P.

Then for arbitrary a and variable primes in S,

    Ω(m) ≪_r M,          τ(m) ≪_{r,ε} M^(3/2+ε).

For odd a the latter exponent improves to 1+ε and H≤3. Constants are ineffective for practical search sizes in the sense that the logarithmic forms constants are very large.

This combines the [split-layer correction and full-primary arguments](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md), [fixed-base logarithmic forms and terminal counting for 257](../erdos1052-research/research/erdos1052/erdos1052-r257-binary-transfer.md#bounding-prime-factors-of-the-binary-index) and the [regrouping in LayerDensity](LayerDensity.md). The useful change is to move just enough factors of m into the base to put **all** remaining divisor indices above the logarithmic separation threshold, losing only a subpower in the divisor count.

## Normalisation and corrections

Choose any b=ku with u dividing m and write c=m/u. Use all factors

    F_d=Φ_(2d)(2^b),   d|c,    N=bφ(d),    g=bd/rad(d).

They multiply to 2^a+1. By the Möbius expansion in LayerDensity, uniformly as g grows,

    Λ=2^N/F_d=1−μ(rad(d))2^(−g)+O(2^(−2g)).

For a nonsplit odd prime l of the seed with i=ord_l(2^b)/2, move every copy after the initial layer to i. Lifting puts those copies at i l^j for 1≤j≤v_l(c), one at each, with l not dividing i. Only primes dividing c cause moves. The number of affected indices is at most Ω(c)+ω(c), and at most 2ω(c) squarefree indices change. Split payments remain in their original layers.

Each corrected layer now owns whole nonsplit seed powers. Include their descendants down to, but excluding, split primes. The forests are disjoint since every nonsplit child has a unique parent, and every such child y of x satisfies x≥2y−1. Write A for the product of 1+1/x on a forest, C for its total dyadic output exponent and V for its split payments including direct ones. The V multiply to D, and 1≤A<2.

Consider unchanged layers and also layers that only lost a single factor δ, provided δ≤H. Set δ=1 for unchanged layers. Cancellation gives

    A=ΛR,       R=2^(C−N) δ V.

A layer can be empty, in which case A=1. In the original decomposition b=k, a prime-power index l^i can lose only l, and only if l divides 2^k+1, so that δ≤H. Discard any such index gaining copies as well.

## One terminal per separated layer

For g≥K_r L with a sufficiently large constant, R≠1 implies log A≥exp(−O_r(L)). Indeed |C−N|≪1+log D+log H by the displayed identity. Apply [Matveev's rational product estimate](https://mbpapers.math.cas.cz/full/online1st/MB.2025.0035-24.pdf#page=3) to 2, the q in S and δ if present, omitting zero exponents. The field degree is one, the height product is O_r(P(1+log H)) and the logarithm of the coefficient bound is O(log(3+log D+log H)). Thus |R−1|≥exp(−O_r(L)). Since R is bounded and |A−R|≪2^(−g), increasing K_r makes this error less than one third of the separation. As A≥1, the claim follows.

There are O_r(M) such layers in any one decomposition. To see this, link every nonterminal to one child. This covers the forest by disjoint chains ending at distinct terminals x. Each chain costs at most 2/(x−1) in log abundance by doubling the excess over one. A terminal satisfies

    x+1=2^t ∏_{q in S} q^h_q.

All terminal values across the forests are distinct. If all x+1 exceed Z, the sum of chain bounds is O_r(Z^(−1/2)), by bounding 4/(x+1) by 4 Z^(−1/2)/(x+1)^(1/2) and summing geometric series. Thus each separated layer has a terminal with log(x+1)≤O_r(L). There are at most O_r(L ∏(1+L/log q))=O_r(M) exponent tuples, since L≥log q. This also handles empty S.

## When R=1

Then δ=V=1 and C=N. The forest is nonempty for large g, as the seed F_d>1. A positive sign μ(rad(d))=1 makes A<1, impossible. With negative sign, put x=2^g. Then log A=(1+o(1))/x. In fact Λ=(1+1/x)(1+O(x^(−3))) by isolating the first factor of the Möbius product. Thus every row exceeds x−1 for large g, and being odd exceeds x. Terminals are Mersenne primes. Indeed a proper odd power plus one has an odd cofactor, while an even power is 1 modulo 8, and a composite Mersenne index gives a proper divisor.

When g is odd their indices start at g+2 and are odd. Even allowing every such index, the chain bounds sum to at most 2/(3x(1−1/(2x))), a contradiction. When g is even we use the [full-primary negative-layer test](../erdos1052-research/research/erdos1052/erdos1052-split-transfer-layers.md#consecutive-negative-layers-at-full-prime-powers). It requires g not congruent to 2 modulo 3 or to ±1 modulo 5. For clarity, without the terminal 2x−1, the remaining chains contribute at most (1/3+o(1))/x. That terminal needs a parent with successor below 8(2x−1), since otherwise its chain contributes at most (1/2+1/8+o(1))/x. A multiplier 6 needs a child 3. Multiplier 4 gives 8x−5 divisible by 3, which could only be a proper power of 3, forcing g≡2 modulo 3 by reduction modulo 9. This contradicts primality of 2x−1. Thus the parent is 4x−3. For g≡1 modulo 5 this is divisible by 11 but cannot be a power of 11 modulo 8. The other forbidden residues make g+1 divisible by 3 or 5.

In particular, at b=k two consecutive indices l^i and l^(i+1) at large scale cannot both be unchanged with R=1. For g=k l^(i−1) this follows by [the two residue tests](../erdos1052-research/research/erdos1052/erdos1052-compressed-suppliers.md#consecutive-pure-layers-of-prime-power-index). If the exponent of 2 in k is odd use modulo 3 except for l=3, when use modulo 5. If even and positive use modulo 5 except for l=5, when use modulo 3.

## Regrouping and counting

Put B=K_r L, enlarged to exceed the absolute thresholds above. If a<B, the estimates follow from τ(a)≪_ε a^ε and Ω(a)≤log₂ a. Otherwise start at k and multiply by prime factors of m one at a time until b≥B. If any multiplication was needed, u before the last multiplication was below B, and the final factor increases its divisor count by at most two. Hence

    τ(u) ≪_ε B^ε,     Ω(u) ≤ 1+log₂ B.

The elementary divisor estimate follows by using j+1≤2^j≤p^(εj) at large primes and absorbing the bounded suprema of (j+1)/p^(εj) at the finitely many smaller primes.

Half the squarefree divisors of c have even support if c>1. Except for at most 2ω(c) corrections, each of these has R≠1 and hence is counted by O_r(M). Thus ω(c)≪_r log(2M) and ω(m)≪_r log(2M).

Return to b=k for the prime-power indices. Only O(ω(m)(1+log B)) have g<B. At most ω(m) gain copies. The other large indices either count towards O_r(M) or have R=1. No two consecutive indices of the latter kind occur within a prime's list. Charging each such index to its predecessor unless first gives Ω(m)≪_r M+O_r(log²(2M))≪_r M.

Now the regrouped decomposition has only O_r(M) corrections in total. For odd a every unchanged index counts since g is odd, so τ(c)≪_r M. Multiply by τ(u) to conclude. For general a the number E of even-support indices of c is O_r(M). Write T=τ(c) and w=ω(c). For w≤1 use the Ω bound. Otherwise with multiplicities j_i,

    2E=T+∏(1−j_i).

For even w this suffices. For odd w≥3 let d=min(j_i+1). The absolute product is at most T(1−2/d), so E≥T/d and d³≤T, giving T²≤E³. This proves the claimed general bound after multiplication by τ(u).

## Verification and limits

[Lean](DivisorBudget.lean) checks the real separation step, the odd terminal sum comparison and two parity-count inequalities ([axioms](DivisorBudget.log)). The [Python controls](check_divisor_budget.py) check 651 decompositions, 245 moved copies, 55,980 multiplicity patterns and 160 consecutive residue cases ([output](divisor_budget.log)). Run python3 check_divisor_budget.py with SymPy. The proof of the full bounds is written. It uses Matveev's theorem and does not bound the magnitude of an individual prime factor of a.
