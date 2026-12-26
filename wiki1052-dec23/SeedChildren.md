# Counting simple Mersenne primes even when a is odd

Let n be unitary perfect, a=v₂(n), S the set of s prime divisors of 2^a+1, and R=n/8^a. Count by M the distinct primes q≥31 of the form 2^j−1 that occur once in n and divide p^v_p(n)+1 for some p in S. Write K for the number among them for which

    p = 12·2^j−13 is that supplier and v_p(n)=1.

All logs in the finite bounds are binary. Put L=log R+300. Then

    odd a:      s log(9/4) ≤ L + (M/2) log(9/2) + K/2 ≤ L + M log 3,    (1)
    a≡2 mod 4:  s log(25/2) ≤ L + M log 25,                               (2)
    4 | a:      s log(25/2) ≤ L + M log 5.                                (3)

Every index counted in K is 1 modulo 3. These bounds use neither abc nor prime tables. When R is bounded above and s grows, the respective lower limits for M/s are at least 0.73814, 0.78466 and 1.56932. In the odd case, K=o(s) would raise the bound to 1.07830. The odd case has no condition on how many seeds are 3 modulo 8, unlike the last estimate in [OddExponent](OddExponent.md). The quantities here count children, not seed primes.

## Proof

Use the weight f from [SeedWeights](SeedWeights.md), including weight q at odd q<25. Write X_p=p^v_p(n), h_p=oddpart(X_p+1), t_p=v₂(X_p+1), and W_p=f(h_p). Every seed has t_p≤2 since primes 7 modulo 8 have odd order for 2. For even a the order has dyadic part at least four, so every seed is 1 mod 4 and t_p=1.

Every Mersenne prime ≥31 has odd order for 2 and hence lies outside S. The weight-one primes are precisely those Mersenne primes ≥31 occurring once in n. Let k_p be the number of these dividing h_p. The odd part of the unitary perfect identity means each copy can be supplied only once, hence Σ k_p=M. The multiplicative weight calculation in SeedWeights applies for every a, as the local estimates for nonseeds are independent of a. Using the exact size identity there gives

    ∏_{p in S} W_p / 2^t_p < 2^156 R,                            (4)

where the product includes each denominator.

Exclude p=3,11 and any row with h_p≤24. There are at most 26 excluded seeds, since there are twelve possible odd parts and two possible binary costs, and the full powers X_p are distinct.

If W_p<25, then h_p is a product of the k_p weight-one primes times either a small odd integer x=W_p<25 or a single prime q≥25 of weight 9 with q+1=3·2^u. Indeed any other prime outside the small range has weight 1 or 25, and 9·3>25. In the second case h_p≡−1 mod 3 since each weight-one prime is 1 mod 3. Thus t_p=1 would imply 3|X_p and is impossible. In particular with k_p=0 a nonexcluded row has W_p≥9, and W_p≥25 if t_p=1.

### Odd a

Suppress p in W,t,k. Let b be one if the row supplies a pair counted by K and zero otherwise. We claim

    (W/2^t)² (9/2)^k 2^b ≥ (9/4)².                              (5)

For k=0 this follows above. For t=1 and k≥2 even W=1 suffices. For t=1 and k=1, W=1 would give X_p=2q−1≡5 mod 8. This would require p≡5 mod 8 and odd exponent. The supplementary law for 2 then forces the order divisible by four, impossible for odd a. Hence W≥3 and (5) follows.

For t=2 we have W≥3, since W=1 gives X_p≡0 mod 3. For k≥2 this suffices. For k=1 only W=3 requires attention. In that case X_p=12q−1 with q=2^j−1 the weight-one prime. The exponent is odd as X_p≡3 mod 8, so p+1 divides 12q. Also X_p≡−1 mod 3 forces p≡−1 mod 3. Thus 12 divides p+1 and p is either 11 or 12q−1. The first was excluded, so p=X_p, b=1 and (5) is exact. If j≡2 mod 3 then 2^j≡4 mod 7 and 7 divides 12·2^j−13, impossible. Since j is a prime ≥5, this proves j≡1 mod 3.

### Even a

For a≡2 mod 4 we have W·25^k≥25 by the k=0 bound. For 4|a we claim W·5^k≥25. It remains to check k=1 and W<5. In this case h_p=xq for x=1 or 3 and q≡−1 mod 8. But h_p≡1 mod 8 by the order argument in SeedWeights, impossible.

Taking products proves (1)–(3) from (4). Each excluded row costs at most a factor 25 in the unsquared bounds since W≥1. The overhead 156+26 log 25 is less than 300.

## Interpretation for the unrestricted question

For odd a, if M/s approaches log(9/4)/log 3 along a bounded-R sequence with s growing, then (1) requires M−K=o(s). In particular almost every counted child must give both primes simultaneously. More generally the finite bounds also apply if R grows, with its precise cost in L. They do not exclude an unbounded supply of these prime pairs or settle finiteness.

[Lean](SeedChildren.lean) checks local numerical comparisons and residues ([axioms](SeedChildren.log)). [Finite controls](check_seed_children.py) check low-weight possibilities, the index exclusion and disjointness on the five known examples ([output](seed_children.log)). None of those five has a child meeting the threshold, so the example check alone is vacuous for disjointness. The general proof is written.

## Finite restriction on K

Through index 8191 the only possible pair is **j=7, q=127, p=1523**. The replay enumerates prime indices starting at 5 with j≡1 mod 3, removes proper divisors below 100000 of the proposed p, and applies the necessary Lucas–Lehmer condition for q proved in [JointPrefix](JointPrefix.md). This leaves 7, 607 and 3217. The latter two fail 2^((p−1)/2)≡−1 mod p, necessary since p≡3 mod 8. Both members of the first pair are prime by trial division. Their primality does not show that they occur together in a unitary perfect number.

In the surviving case ord_1523(2)=1522 since 1522=2·761 with 761 prime by trial division, the order is even and is not two. Thus 761 divides a. Since all the counted children together use Σ j≤a+1 of the binary valuation budget, for odd a

    K ≤ 1_{761|a} + floor((a+1)/8192).

This can replace K in (1). In particular when a≤8190 and 761 does not divide a the K term disappears.
