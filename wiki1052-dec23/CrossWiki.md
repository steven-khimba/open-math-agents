# A cost in extra odd factors when a is odd

The [search](search_cross.py) returned [522 distinct public declarations](cross.json) marked proved or solved across 214 identified problems plus unassigned entries. It excludes #1052 by problem ID. These labels describe individual declarations only.

The useful technique from Erdős #479 is to separate prime divisors by exact order and account separately for primes dividing the index. See the [proof of the order lemma](https://wiki.lefttosolve.com/api/decl/2783782) and the [exceptional prime lemma](https://wiki.lefttosolve.com/api/decl/2783770). The related [old layer argument](../erdos1052-research/research/erdos1052/erdos1052-pure-prime-square.md) already used the residue of squarefree layers to force transfers. Here we charge the *extra* copies after removing the entire seed and one copy of each other base. This avoids counting a high valuation already present in the seed as money available for a return to 3.

For comparison, [coin representations](https://wiki.lefttosolve.com/api/decl/2839103) suggest shortening sums of powers of two, but their shortest-length hypothesis is unavailable for our prescribed representations. [Queens coding](https://wiki.lefttosolve.com/api/decl/2917546) requires distinguishing the objects being counted. Walks can merge at one prime so the endpoint alone cannot do this. The proof below explicitly pays for these collisions.

## Result

Suppose n is unitary perfect, a=v₂(n) odd, Y=2^a+1, S the primes dividing Y and T the other odd primes dividing n. Write e_p=v_p(n) and

    W = n / (2^a Y ∏_{q in T} q),     w_p=v_p(W).
    R = #{p in S other than 3 with p≡3 mod 8 and v_p(Y) odd}.
    b = #{p dividing a with p≡3 mod 8}.

Then

    2^ω(a) − 1 − 2b ≤ R ≤ w_3 + 2 Σ_{p>3} w_p,
    W ≥ (5/9) 3^R.

In particular, at fixed W, ω(a) is bounded in this odd case. This gives no upper bound for a even when it is prime.

## Layers

For squarefree d dividing a, Φ_{2d}(2) ≡ 3 mod 8 by Möbius inversion on 2^d+1. Only the divisor 1 contributes modulo 8, and 3 is its own inverse. Every prime p of Y has order 2h with h odd dividing a. If p≡5 mod 8, the quadratic supplement for 2 forces the order divisible by four. If p≡7 mod 8, it forces odd order. Thus each squarefree layer has a prime 3 mod 8 of odd multiplicity.

For p fixed, lifting gives v_p(2^d+1)=v_p(2^h+1)+v_p(d/h) for h dividing d, and zero otherwise. Hence the layers containing p have indices h, hp, hp², ... dividing a, with multiplicity one after the first. Each p dividing a spoils at most two squarefree indices. Discard these incidences for p≡3 mod 8 and discard index 1. Each remaining index supplies a different prime counted by R, since p does not divide a and the whole valuation occurs there.

## Payments

The product of odd parts of p^e_p+1 over all odd p is W times the product of T. In particular every copy of 3 they produce counts towards w_3 because 3 divides Y.

For each r counted by R with even e_r reserve one unit of w_r, possible by parity. For odd e_r, if r≡2 mod 3 the row contributes a 3. Otherwise (r^e_r+1)/4 is odd and 2 mod 3. Choose one prime q≡2 mod 3 in it. For each q let t_q count these choices.

* If q belongs to S then t_q≤w_q. Even if q itself made a reservation, at most 2w_q charges are needed. Every such q is at least 11 since 5 cannot divide Y. The same cost covers seed reservations at primes not selected.
* If q belongs to T then t_q≤e_q=w_q+1. For odd e_q the row q contributes a 3, covering one choice. These contributions are distinct from the direct ones since q is outside S. For even e_q one needs at most 2w_q charges.

Each p≥11 covers two charges per extra copy since p≥9. At 5 the even case costs at most w_5+1, and 5^w≥(5/9)3^(w+1) for w≥1. No charge uses 7 since 7≡1 mod 3 and cannot be a seed. Multiplication proves both bounds.

[Exact controls](check_three.py) test the layer, routing and cost steps separately. They do not prove the general result or exhibit further solutions.
