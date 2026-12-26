# Many different odd suppliers of large split payments

Let n be unitary perfect, a=v₂(n), m the number of odd prime divisors and h=Ω(oddpart(a)), counting multiplicity. Logs are binary. A payment from p to q means the q-part of X_p+1, where X_p=p^v_p(n). Include X₂=2^a. The payments entering each odd q multiply to X_q.

**Claim with the rational abc input below.** Suppose log a=O(h) and m=O(h) as a grows. For every fixed 0<δ<1 there are ≫_δ h **distinct odd primes p** each paying at least 2^(a^(1−δ)) to an odd prime q that receives at least this much from a second supplier. The constants also depend on the constants in the growth hypotheses. The suppliers can be chosen from disjoint trees rooted at large primes from different factors of 2^a+1. The targets need not be distinct. In fact the selected edges can be required to carry a total log weight ≫_δ a^(1−δ) h.

The [independent patterns argument](LayerPatterns.md) gives many targets, but allows the binary row itself to account for every matched layer. Here the number of odd suppliers is linear in h. It is not a proof of finiteness. The new elementary ingredient is that extra copies of the root prime from any number of suppliers need not be charged to the tree.

## A tree with an unrestricted power at its root

Fix c>0 and an integer k≥1. Suppose A grows, a≤A^(3/2), and an odd prime p satisfies

    p | 2^A+1,       log p ≥ c A.

Take any rooted tree of at most k distinct odd prime rows, rooted at p. Each edge uses the full payment from parent to child. For each nonroot v let I_v be X_v divided by the selected incoming payment. For each v let O_v be the odd part of X_v+1 divided by all selected outgoing payments. Set

    W=∏_{v≠p} I_v,      V=∏_v O_v.

Then for sufficiently large A,

    log(WV) ≫_{c,k} A.                                            (1)

There is **no factor at the root** in W. Even if X_p=p^e has an unbounded exponent and only one copy comes from 2, the conclusion holds. No abc input is used in (1).

Suppose to the contrary log(WV)=o(A) along a sequence. Write t_v=v₂(X_v+1), B_v for the sum of t over the subtree at v, T=B_p. By cancellation

    1 < 2^T V/(W p^e) < 2,      T≤a+1.

Choose a fixed integer L so large that 4(k+1)/L<min(c,1). By subdividing the unit cube in the simultaneous approximation of B_v/A there are 1≤Δ≤L^k and nonnegative integers m_v with |b_v|≤A/L for b_v=Δ B_v−A m_v. Put D=A/Δ and n_v=m_v−Σ_{children w} m_w. Then n_v≥0 since A n_v=Δt_v−b_v+Σ b_w>−A. Also M=m_p≥1 since T≥cA−log V. We have M=O_{k,L}(√A) and D≫_{k,L} A.

As in [TreeObstruction](TreeObstruction.md), form

    F_v(x)=O_v 2^t_v x^n_v ∏_{children w}(F_w(x)/I_w) − 1,
    G(x)=W F_p(x),          H(x)=1+2^A x^Δ.

Then G is integral, G(1)=W p^e and its degree is at most M. Its expansion has ≤2^k terms indexed by antichains S where expansion stops. Each is an integer coefficient of magnitude ≤WV times 2^b x^j, with

    b=T−Σ_{v in S} B_v,      j=M−Σ_{v in S} m_v,
    |b−Dj|≤R=(k+1)A/(LΔ).

Indeed each denominator I_w occurs at most once. Also G has a positive root in (0,1). Some n_v is positive, so F_v changes sign between zero and one. At any positive root of a child the parent equals −1, and all values at one are positive.

## Removing common factors with all their multiplicities

Factor G=KJ in ℤ[x], putting into K **every copy** of every irreducible factor of G dividing H, and normalising K(0)=1. This is possible by Gauss's lemma since H(0)=1. Thus gcd(J,H)=1. Each root of K has absolute value 2^(−D), with repetitions allowed. The positive root survives in J, so f=deg K≤M−1 and

    log |K(1)| ≤ D f + f log(1+2^(−D)) ≤ D(M−1)+o(1).
    log |J(1)| > T−1−D(M−1)−o(1) ≥ D−D/L−1−o(1) > log W.

In particular p divides J(1), since G(1)=W p^e. This is where keeping just the ordinary gcd could fail, because J might still share a factor with H.

Here are the size and divisibility details for the quotient. Write K(x)=∏_{i=1}^f(1−α_i x), where α_i^Δ=−2^A. The coefficient of x^j in 1/K is a sum of products of exactly j such numbers, and is integral by recursion from K(0)=1. For f>0 there are binom(f+j−1,j)≤2^(2M) summands when j≤M. For f=0 use the constant series 1. In complex absolute value the coefficient is at most 2^(Dj+2M). At any place over 2 with v₂(2)=1 its valuation is ≥Dj since each α_i has valuation D.

Consequently J=G/K has coefficients J_j satisfying

    |J_j| ≤ 2^k W V 2^(Dj+R+2M),        v₂(J_j)≥Dj−R.

This follows by convolving the displayed terms of G with the inverse series. For any root ξ of H, |ξ|=2^(−D) and v₂(ξ)=−D. Thus

    B=∏_{H(ξ)=0} J(ξ)

is a nonzero rational with v₂(B)≥−ΔR and

    log |B| ≤ Δ (log(M+1)+k+log(WV)+R+2M).

Indeed B equals the integer resultant of H and J divided by 2^(A deg J), so it has no other denominator primes. Since p divides both H(1) and J(1), it divides that resultant by reduction modulo p. It is odd, hence divides the nonzero integer 2^ceil(ΔR) B. Therefore

    c A ≤ log p ≤ 2(k+1)A/L + o(A),

because Δ is bounded independently of A and M=O(√A). This contradicts the choice of L, proving (1).

## Applying it at many different exponents

Use the external [explicit_abc_bound, lines 461–467](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467) with a fixed parameter on 2^A+1. Its statement gives

    log rad(2^A+1) ≥ (1−η)A−O_η(1)

for every fixed η>0, by removing the prime 2. This theorem statement was checked at the linked revision. The external proof was not independently rebuilt. Only this radical estimate is required.

Take 0<ε<min(δ/4,1/4). Use the chain of [LayerRank](LayerRank.md), a₀=2^v₂(a) followed by multiplying by the odd prime factors of a in decreasing order with repetitions. For each of the last floor(εh) indices put A=a_i. Then A≥a^(1−ε) by the ordering, and g=a_{i−1}≤A/3. Every new prime dividing 2^A+1 but not 2^g+1 persists in Y. The sets of new primes are disjoint as i varies. At η=1/12 the sum of logs of new primes in each layer is at least

    (11/12)A−O(1)−log(2^g+1) ≥ A/2

eventually. If m≤Ch, then all but at most εh/4 layers have ≤4C/ε new primes. So at least εh/2 layers each admit a distinct choice of p with log p≥c A for fixed c=ε/(8C), enlarging C to ≥1 if necessary.

Let E=a^(1−2ε). Put in Q every odd q with log(X_q/M_q)>E for M_q a largest incoming payment. At every q outside Q select a parent attaining M_q. If a chosen p is outside Q, its selected parent must be 2, since the incoming payment from 2 alone has log >E. If p is in Q, leave it without a parent. In either case start a tree at p and follow selected children outside Q. These trees are disjoint since no chosen root has a selected odd parent and each child has just one parent. This argument also excludes reachable cycles.

At least εh/4 of these trees have at most k=ceil(4C/ε) rows. In each, log W≤mE=o(A). Unselected payments from all its rows to destinations outside Q have total log ≤mE as well, since all selected children were included. By (1), the payments to Q from each such tree have total log ≫_{c,k} A. At most km edges share this total, so one edge has log ≫ A/(km)≥a^(1−δ) eventually. Its odd supplier belongs to this tree alone. At its target another payment has log ≥E/m≥a^(1−δ) eventually, by the definition of Q and m=O(log a). This proves the claim.

## Verification scope

[Lean](SeedSuppliers.lean) checks that the prime survives in the quotient, the degree-to-size inequality, the final numerical contradiction, and a counting step ([axioms](SeedSuppliers.log)). The [finite replay](check_suppliers.py) enumerates 36 rooted partial trees in the five examples, six with additional input at the root. It tests coefficient bounds, integrality, and divisibility in 388 systems. No repeated common polynomial factor occurs there, so [the replay](suppliers.log) also includes 36 synthetic systems deliberately having repeated factors and a surviving positive root. Those systems are polynomial tests only. Neither the tree theorem nor its global application is fully formalised.
