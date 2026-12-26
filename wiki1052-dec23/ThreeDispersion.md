# The part of σ*(2ᵃ+1) coprime to 6

Research note. The proof below is elementary. Novelty has not been established. The [stronger result](MixedThree.md) gives exponent 1/2 uniformly and 1 away from a sparse set of prime squares.

Let σ*(n) denote the sum of the unitary divisors of n, equivalently the product of q^e+1 over exact prime powers q^e in n. Write [n]₆ for the largest divisor coprime to 6. All logs are binary.

**Theorem.** As a tends to infinity through all positive integers,

    [σ*(2^a+1)]₆ ≥ a^(1/3−o(1)).

For squarefree a the exponent improves to 1−o(1). For a prime a≥5 a single factor contributes at least a/18. The theorem permits arbitrary increases in the positive exponents of the primes dividing 2^a+1.

More precisely, let K=2^w be the exact power of 2 in a and m=a/K. For each q|Y=2^a+1 take X_q=q^e with e≥v_q(Y), and write H_q=[X_q+1]₆. For J≥1 put b(J)=max(1,J(J−1)/2). Then

    ∑_{q|Y prime} log H_q ≥ w + ∑_{p^J exactly in m} b(J) log p
                         − O(1+log(w+1)+Ω(m)).                      (1)

Here Ω counts prime factors with multiplicity. Indeed b(J)≥J(J+1)/6 and b(J)≥J/3. The sum of logs of all distinct prime powers dividing m dominates Ω(m) log(Ω(m)+1) up to an absolute factor by the factorial bound. Thus the error is little-oh of the main term uniformly. For squarefree a the main term is log a.

## Exact order groups

Every seed q|Y is 1 or 3 modulo 4 and cannot be 7 modulo 8, since 2 would have odd order. Thus t=v₂(X_q+1)≤2. For e≥2,

    H_q ≥ q²/16.

For even e the 3-part is 1 and t=1. For odd e≥3 the 3-part is at most (q+1)e by lifting, and q^e/(4(q+1)e)≥q²/16 since q≥3.

Set B=2^K. For each d=p^j|m with j≥1 other than d=3 when K=1, put

    x=B^(p^(j−1)),   F_j=(x^p+1)/(x+1),   u=p if p|B+1 and 1 otherwise.

The integer P_j=F_j/u is greater than 1. For p≥5 this follows already at x=2 from (2^p+1)/3>p and monotonicity of the quotient for x≥2. For p=3 the only exception is x=2. Its prime factors are exactly those with ord_q(B)=2d, taken with their valuations in B^d+1. Indeed any old factor divides x+1 and evaluation of the alternating sum at −1 forces it to be p, which occurs once by lifting. Fermat gives x≡B modulo p. Thus the groups are disjoint, and every q in a group is 1 modulo 2Kd, by the order formula for powers of 2.

In any group with a repeated base (e≥2) the preceding bound already pays log d up to an absolute constant. Otherwise the product of its X_q is P_j. Choose a member minimising h=v₃(X_q+1). We have

    P_j ≡ ±1 mod 3^h,      2^(t−1) H_q 3^h = 1+kd,    k≥1.            (2)

This gives H_q≥d/(2·3^h). For p=3 all the X_q are 1 modulo 3 and h=0. Losing the omitted d=3 costs at most log 3.

## Recovering the first power of each prime

Suppose p≥5. When K=1, u=1, F_j≡p modulo 3 and v₃(F_j−1)=v₃(p−1), by subtracting 1 and lifting in x^(p−1)−1. When K>1, F_j≡1 modulo 3 and v₃(F_j−1)=1+v₃(p−1), since v₃(B−1)=1. In particular for p≡1 mod 3, even after division by u=p, h≤1+v₃(p−1). For K>1 and u=1 this same bound holds for every p≥5. In all these cases with h≥1, d≡1 modulo 3^(h−1), whence 3^(h−1) divides k+1 by (2). Thus H_q≥d/12.

Now let p≡2 modulo 3. For K=1 and j=1,

    v₃(F₁+1)=v₃((2^p+4)/3)=v₃(p−2).

Hence 3^h divides 2k+1 and H_q≥p/6. In particular for a prime a the d=a group suffices for the stated a/18 bound. For K>1 and u=p, reserve the base p from B+1 to pay for j=1 instead. It occurs at least twice in Y by lifting, so H_p≥p²/16. These reserved bases are distinct, of order 2 for B, and outside all the indexed groups.

## Successive powers cannot all lose heavily

Only p≡2 modulo 3 with K=1 or u=p remains for 2≤j≤J. Write c=1 in the first case and c=p in the second. For groups with all exponents one, h≤v₃(F_j+c), since F_j/u≡−1 modulo 3.

The polynomial f(X)=(X^p+1)/(X+1) has derivative −p(p−1)/2 at −1 and (p−1)/2 at 1. Both are units modulo 3. The inputs x for a given p are all congruent to the same sign modulo 3. The divided difference therefore gives, for j>i,

    v₃(F_j−F_i)=v₃(x_j−x_i)=1+v₃(p^(j−i)−1).

Likewise v₃(F_j−f(±1))=1 at the appropriate sign, with f(±1)+c=p+1. If 9 divides p+1 all valuations v₃(F_j+c) equal 1. Otherwise choose an index i of maximal valuation among 2,…,J if nonempty, and discard that single group. For every other index j in that range,

    v₃(F_j+c) ≤ 2+v₃(|j−i|),

by the difference identity and lifting at p². The sum of these bounds is O(J) by v₃(J!)≤J/2. Thus (2) pays for all weights j log p except possibly the largest, with total error O(J). The first index was paid separately. This proves the claimed b(J) bound for each odd p.

## The binary part

When K>1 the primes in B+1 are 1 modulo 2K. If any was reserved above, use p²≥Kp to pay log K as well as log p from that one reservation. Otherwise a repeated base here suffices. If all exponents are one, take the least v₃(X_q+1) in this group. Since B+1≡−1 modulo 3, this minimum is at most v₃(B+2)=1+v₃(K−1) by lifting. Moreover 3^v₃(K−1)≤3w by lifting at 4 when w is even, and directly when w is odd. Hence H_q≥K/(18w). This proves (1).

In a unitary perfect number with only 3 supplied by multiple rows, take the actual full powers X_q. Every factor of every H_q is paid as a full power to an unsplit nonseed. These recipient sets are disjoint, so (1) is a lower bound for their combined log size. Nothing here bounds a from above.

[Local Lean checks](ThreeDispersion.lean) cover the numerical recovery and one-index loss ([output](ThreeDispersion.log)). [Finite checks](check_three_dispersion.py) exercise the orders, repeated powers and difference identity ([results](three_dispersion.log)). The full proof is written, without a complete Lean verification.
