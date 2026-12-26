# A spacing bound for the exceptional pairs and a second large child

Use binary logs, a=v₂(n), s the number of seed primes dividing Y=2^a+1, R=n/8^a. Use M,K from [SeedChildren](SeedChildren.md). No abc input is used.

**Pair bound.** For odd a tending to infinity,

    K ≪ √a / log² a,        Σ_{paired j} j ≪ a / log² a.          (1)

Consequently the finite odd-case estimate there implies

    M ≥ (s log(9/4) − log R − 300) / log(3/√2) − O(√a/log² a).

For bounded R and s/(√a/log² a)→∞ this gives liminf M/s ≥ 1.07830. The pairs cannot occupy a fixed proportion of the binary budget even with no size hypothesis.

**More generally**, with absolute implied constants, for either parity

    M log(9/2) ≥ s log(81/8) − log R − O(√a/log a),              (2)

and for even a

    M log 9 ≥ s log(81/2) − log R − O(√a/log a).                  (3)

For bounded R and s/(√a/log a)→∞ the respective lower limits for M/s are at least 1.53915 and 1.68453. Neither density condition is automatic.

## Two applications of the same collision

Suppose z>1 is odd, 2^D≡1 mod z, and 2^j≡r/s₀ mod z with r,s₀ positive, s₀ invertible and r/s₀ not an integral power of two (allowing negative exponents). Put L=floor√D. The integers

    2^u r^v s₀^(L−v),     0≤u,v≤L

are distinct by multiplicative independence. Modulo z they belong to the same translate of the powers of two, so take at most D residues. There are more than D integers, giving

    log z < L log(2 max(r,s₀)).                                    (4)

For a pair p_j=12·2^j−13 put 2d_j=ord_{p_j}(2). Then d_j divides a and 6·2^j−7. Apply (4) modulo p_j with ratio 13/12. Since p_j>2^j, we obtain j²<50d_j≤50a.

For two indices i<j let g=gcd(d_i,d_j). Then

    g ≥ d_i d_j/a > (ij)²/(2500a).

Now g is coprime to 6 and 2^i≡2^j≡7/6 mod g. Apply (4) again, this time modulo g with D=j−i. Thus j−i≥(log g)²/16, also true for g=1. In particular with i≥(2500 a^(3/2))^(1/4) we have j−i≥log²(a)/64. Discarding the lower indices costs O(a^(3/8)), and packing the others up to √(50a) proves (1).

## A uniform count for fixed coefficients

Fix even U≥2 and positive odd B. Count prime powers, taking at most one per prime base, of the form

    X=p^e=UB·2^j−(U+1),     X | Y,     j≥1.

There are O_{U,B}(√a/log a) of them. If (U+2)/(UB) is not a power of two, the denominator improves to log² a.

First discard p|a, costing O(log a). A common factor of UB and U+1 forces a fixed p, so for now assume coprimality. With p∤a the order D_j of 2 modulo X divides 2a and p^(e−1)(p−1), hence divides p−1 and X−1. The ratio (U+1)/(UB) is not a power of two by coprimality. Equation (4) gives j²≪D_j≤2a.

For i<j above a^(3/8), gcd(D_i,D_j)≫a^(1/2). Its dyadic part is at most U+2 because it divides UB·2^i−(U+2) and 2^i>U+2. Take the odd part and divide it by its gcd with c=gcd(UB,U+2). The resulting z is still ≫a^(1/2). It divides both (UB/c)2^i−(U+2)/c and the corresponding expression at j. The reduced coefficients are coprime, so z is coprime to both. Thus 2^(j−i)≡1 mod z. This alone gives j−i≥log z. When the ratio is not a power of two (4) gives j−i≫log² a. Packing as before proves both estimates.

## Charging rows with fewer than two large children

Use the completely multiplicative weight f of [SeedWeights](SeedWeights.md) with the following replacement. On odd primes q<81 put f(q)=q. For q≥81 occurring once outside the seeds put f(q)=min(81,h_q²), where h_q is the odd part of X_q+1. For all remaining q≥81 use f(q)=81. Thus f(q)≤q. Put W_p=f(h_p) and t_p=v₂(X_p+1).

The same proof gives

    ∏_{p seed} W_p / 2^t_p ≤ C R f(V)/V,                         (5)

where V=∏_{p seed} X_p/Y and C is absolute. Indeed h_q f(h_q)≥min(81,h_q²) as f is the identity on odd integers below 81. For e_q≥2 and q sufficiently large, h_q≥81^e_q by the even and odd bounds in SeedWeights. Smaller q cost at most q+1 each. For p≥81² with p dividing V multiply W_p by 81, absorbing this into V/f(V) in (5). Call the result W'_p. Discard the bounded number of smaller bases at bounded cost.

If W'_p<81 then X_p divides Y, and h_p consists of a bounded odd factor x<81 made up of small primes, times large prime factors q≥81 outside the seed set occurring once, with q=B2^j−1 for B in {1,3,5,7}. Each B>1 costs at least 9 in W'_p. Zero large factors leaves X_p bounded. Just one large factor gives exactly the preceding fixed-coefficient case with U=2^t_p x, since t_p≤2. Over finitely many choices this costs O(√a/log a) rows.

For the other rows write k for the number of large factors with B=1. When W'_p≥81 simply count all simple Mersenne recipients ≥81 from that seed. These counts sum to at most M. If k=0 then W'_p≥81. If k=1 then W'_p≥9, and for t_p=1 in fact W'_p≥25. Indeed below 25 the second large factor must have B=3 and x=1, giving h_p≡−1 mod 3 and X_p divisible by 3. Also t_p=2 always forces W'_p≥3, since a product of Mersenne primes ≥81 is 1 mod 3 and again p=3 would be required. Thus

    (W'_p/2^t_p) (9/2)^k ≥ 81/8,
    (W'_p/2^t_p) 9^k ≥ 81/2              if t_p=1.

These follow by checking k=0,1,≥2. Multiplication in (5) proves (2) and (3), since each discarded row costs a bounded factor. For even a every t_p is one.

[Lean](PairSpacing.lean) checks local numerical steps of the spacing argument ([axioms](PairSpacing.log)). [Exact controls](check_pair_spacing.py) replay both kinds of collision, including the reduction of the shared modulus, and the final row prices ([output](pair_spacing.log)). The asymptotic arguments are written proofs.
