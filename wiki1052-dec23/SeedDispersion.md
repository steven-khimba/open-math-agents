# Many smaller seed factors cannot all pay a small set of primes

All logs are binary. Write Y=2^a+1. For each prime q dividing Y allow any X_q=q^e with e≥v_q(Y). For a set S of odd primes, strip all factors of 2 and members of S from X_q+1 and call the remaining integer H_q. Put

    V = (∏ X_q)/Y,       L = log V + ∑ log H_q.

**Result.** In A≤a≤2A, apart from O(A^(27/32)) integers, simultaneously for every integer 1≤r≤(log A)^(1/3), every S of at most r odd primes with product ≤A^(1/32), and every choice of exponents,

    L ≫ (log A)² / (r² log log A).                                 (1)

The constants are absolute. For fixed r this is superlinear in log a. The exceptional set is small even compared with the primes in the interval. No size hypothesis on the largest factor of Y is needed. With no lifts V=1, this is a statement just about the factorisation of Y.

More precisely set T=A^(1/(32r)). Either L≥T^(1/8), or at least order log A/(r² log log A) distinct q have

    q ≥ A^(1/4),     log X_q ≤ T,     H_q > A^(1/32).               (2)

For a unitary perfect n take X_q to be the full powers in n. V counts extra copies at seeds. If S includes every split odd prime, the H_q are products of unsplit nonseed full powers, disjoint across the different q. This follows because every seed already has a supplier, namely 2. Thus either the total extra supply at seeds and the outgoing payments outside S are large, or many distinct seed rows each send a substantial product to new vertices. This is a restriction on transfer sizes, not a contradiction to the available a bits. The exceptional set could still contain every hypothetical solution.

## Counting possible small rows

Discard a with odd part below A^(1/4), costing O(A^(1/4) log A). Also discard a if a prime power X=q^e with q|Y and ord_q(2)/2≥A^(1/4) has log X≤T and H≤A^(1/32) for any allowed S,r.

Indeed t=v₂(X+1)≤2, since q≡7 modulo 8 would make 2 a square of odd order and prohibit q|Y. Thus

    X = 2^t H ∏_{p∈S} p^j_p − 1.

There are at most A^(1/32) choices each for H and the product specifying S. For fixed S of size s≥1 use T=A^(1/(32s)), the largest permitted threshold for that S. The number of exponent tuples is at most (1+T)^s≤2A^(1/32) for large A, uniformly since s≤(log A)^(1/3). Empty S needs just one tuple. Each resulting prime power fixes its base and half-order, and the half-order divides a. So at most 2A^(3/4) values of a arise per candidate. This proves the claimed exception bound without counting the same S again for different r.

## Choosing a group with large orders

Select a=bc with c odd and c≥A^(1/4). If possible take c≤A^(3/4). Otherwise multiply odd prime factors with multiplicity up to the first crossing of A^(1/4). The last factor exceeds A^(1/2), so take this prime alone as c.

Put B=2^b, F=Φ_(2c)(B), N=bφ(c). Use just the q with ord_q(B)=2c. Their half-orders for 2 are at least c. Their original full powers in Y have product P=F/δ for an odd δ dividing c. Indeed Möbius inversion of the lifting formula puts every odd prime's original valuation at its first order index i=ord_q(B)/2 and one additional copy at each i q^j dividing c for j≥1. No copies move into the top index c. This is the [layer correction](ReturnLayers.md) specialised to the binary row.

There are two approximations. If b≥√T, use

    F/2^N = 1+O(2^(−b)),      G=√T,     U=1.

This follows from the Möbius product of (1+2^(−bd))^μ(c/d) over d|c. If b<√T, then c is prime by the choice above. Use

    (F/2^N)(1+2^(−b)) = 1+2^(−a),     G=T,    U=1+2^(−b).

In both cases log P=N+O(log A) and N≫A^(1/8) by φ(c)≥√c for odd c (check each prime power). Thus the number m of distinct q in this group is O(N/log A), since q≥2c+1. It is positive for large A.

## Why one needs many rows below the cutoff

Assume L<T^(1/8). Restrict products below to the group, put V₀=∏ X_q/P and order X₁,…,X_m increasingly. Define

    R = U δ ∏(X_i+1) / (V₀ 2^N),       A_i=∏_{j≤i}(1+1/X_j).

Then R=A_m U F/2^N. Every prefix differs from R, since v₂(R)≤2m−N<0 while v₂(A_i)≥0. Also ∑1/X_j=O(1) because the q are distinct and 1 modulo 2c, and m≤O(A). Telescoping the product therefore gives

    0 < |R/A_i−1| ≪ m/X_(i+1) + 2^(−G),

omitting the first term at the final prefix.

Apply [Matveev's rational product estimate](https://mbpapers.math.cas.cz/full/151/1/mb151_1_3.pdf#page=3) to R/A_i with bases 2, the primes in S and one rational coefficient U δ ∏H_q/(V₀ A_i). As in [CollectiveReturns](CollectiveReturns.md), its log height is at most

    O(D+S_i),   D=1+log A+L+log ht(U),   S_i=∑_{j≤i} log X_j,

where ht uses the larger of the reduced numerator and denominator. Indeed the prefix numerator is at most a constant times ∏_{j≤i}X_j. The integer exponents on the prime bases are O(A) by ∏X_j=P V₀. The product of logarithmic height factors for S is ≤(log A)^r. The dimension constant in Matveev is at most exp(O(r+1)) from the explicit factor 1.4·30^(r+5)(r+2)^4.5. Comparing estimates and absorbing log m yields

    min(G,log X_(i+1)) ≤ K(D+S_i),        log(1+K) ≪ r log log A,

with G on the left at i=m. This use of a moving r only needs logarithmic growth of the displayed constant in the recurrence.

Let j be the number of X with log X<G. Up to that prefix, D+S_i grows by at most a factor 1+K at each step. The next comparison gives G≤(1+K)^(j+1) D even if j=m. For b≥√T one has D≪T^(1/8) and G=√T. For b<√T one has D≪√T and G=T. Hence

    j+1 ≫ log T/(r log log A) ≫ log A/(r² log log A).

This last quantity tends to infinity uniformly in the chosen range of r. Every such row has H_q>A^(1/32) by the initial exclusions. This proves (2) and then (1), since T^(1/8) dominates any fixed power of log A.

## Checks

[Lean](SeedDispersion.lean) checks a union bound, a capped recurrence and the valuation comparison locally ([axioms](SeedDispersion.log)). [Exact controls](check_seed_dispersion.py) replay cyclotomic corrections, the two approximations and prefix inequalities including lifted exponents ([results](seed_dispersion.log)). These are finite algebra checks. The asymptotic argument is written and does not rely on abc.
