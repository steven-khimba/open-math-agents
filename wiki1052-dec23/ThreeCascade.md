# Forced divisors of the exponent at 3 and a bound on both exponents

Let n be unitary perfect, a=v₂(n) odd and at least 9, and suppose 3 is the only odd prime supplied by more than one row in ∏(X_p+1)=2n, where X_p=p^v_p(n). Put e=v₃(n).

**If e≡6 modulo 12, then**

    min(a,e) > 2^(2^500).

This is a finite lower bound in a single branch. Neither infinitude of the forced primes nor a contradiction is proved. The input beyond elementary arithmetic and the finite checks is Matveev's theorem. No abc assumption is used.

## Forcing new primes into e

By [ThreeChains](ThreeChains.md), 5 and 7 each occur exactly once and 6·73^31·293 divides e. The unique supplier of 5 is 3 since 3²≡−1 modulo 5 and e/2 is odd.

If D divides e with odd quotient and r is prime with v_r(3^D+1)=1, then the full power of r in n is r^(1+v_r(e/D)) by lifting and unique supply. If the simple row r would force a second supplier of 5, then r divides e/D. For example D=10658 gives r=21317. Its successor supplies 19 exactly once, and 19+1 supplies 5.

The twelve starting paths in [the checker](check_three_cascade.py) give twelve more prime divisors of e in addition to 3, 73 and 293. Each starts at an index D dividing the known divisor with odd quotient in e. Every listed intermediate edge has valuation one and the final row supplies 5. All bases on these paths are above 3.

For the next step choose d dividing e/2, odd, with

    r=4d+1 prime,     r≡4 modulo 5,     v_r(3^(2d)+1)=1.

Then r divides e by the same reasoning, since its simple row pays 5. In fact v_r(e) is odd, since any odd full exponent at r would pay 5. The [certificate](three_cascade.txt) stores 1086 more steps. Each line contains three zero-based indices into the increasingly sorted list of known odd primes before that step and an exponent t. Multiply the three different primes by 73^t to get d. Since t≤30, the possible extra copy of 73 fits. All introduced primes are new. The checker verifies each modular power at r and r². For each distinct prime factor q of r−1 it verifies a witness whose order modulo any prime divisor of r contains the full q-part of r−1. Hence each such divisor is at least r. All factors of r−1 are known by induction, with trial division for the initial paths.

This gives 1101 distinct odd prime divisors of e. The sequence can be checked without any search or probable primality assumptions. Its length certifies only a finite computation.

## A bound for squarefree divisors with arbitrary extra splitting

Here assume only that 3 is split. Starting from the row 3^e, follow odd payments through unsplit vertices and stop at 2 or any split prime. Let U count distinct supplier and target pairs ending at split primes other than 3 in these paths, including direct payments. Write

    L=log₂(min(a,e)+2),      S=2^37 L.

For e=bc with c squarefree odd having k prime factors and b≥2S,

    2^k ≤ 1 + 2k + U + 4S².                                      (1)

The use of the smaller exponent matters if e is much larger than a. The bound also applies to a divisor c formed by choosing just some of the prime divisors of e.

**Grouping.** As in [ReturnLayers](ReturnLayers.md), put F_d=Φ_(2d)(3^b) for d|c. Each odd prime r of 3^e+1 first occurs at index i=ord_r(3^b)/2, with its initial valuation. By lifting, subsequent copies occur once at each i r^j dividing c. Since c is squarefree there is at most one extra copy per r|c. Move it back to i, changing at most 2k groups. Assign the binary payment to d=1. Each child then belongs to a single group. Paths through unsplit odd children decrease strictly in full power, and distinct such paths cannot merge by uniqueness of suppliers.

Discard group 1, all changed groups and groups paying other split primes, costing at most 1+2k+U groups. For each remaining group set N=bφ(d). The Möbius product for F_d/3^N has factors (1+3^(−bt)) to exponents ±1 for t|d. The absolute natural logarithm is at most 3^(−b)/(1−3^(−b)). Thus F_d>1 and |F_d/3^N−1|≤2·3^(−b). Each remaining forest is nonempty since F_d is odd and coprime to 3. Write A for its product of (1+1/X) and m for its number of vertices. Then 1<A<2.

**Separation.** Cancelling all internal payments gives

    A F_d=2^T 3^J,       R=2^T 3^(J−N),      |A−R|≤4·3^(−b).

Here T≥m≥1, with T≤a+1 from the binary budget and T≤2e+2 from A F_d<2(3^e+1). The bound 1/2<R<4 gives |J−N|≤T+2. Thus R≠1 and both exponents have absolute value at most B=4(min(a,e)+2).

Apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7) in degree one with two bases 2 and 3, using both height parameters equal to 2. In natural logs the negative log of the separation is below

    1.4 · 30^5 · 2^4.5 · 4 · (1+ln B) < 2^36 L,

using 1+ln B≤4L. Hence |R−1|>2^(−S). Since b≥2S, the approximation error is below 2^(−S−1), so A−1>2^(−S−1).

**Counting.** If X is the smallest full power in the group then A−1≤2m/X, by bounding 1−1/A by the sum of the reciprocal successors. Thus X<4m·2^S. This smallest vertex has no unsplit odd child, since that child would be smaller. Its successor has form 2^t 3^j with t≥1 and j≥0. Since m≤T≤B, log₂(X+1)≤2S. There are at most (2S)² possible pairs, using t≤2S and j≤2S−1. Distinct groups have distinct smallest powers. This proves (1).

In particular for 3 the only split prime, the number of distinct odd prime factors of e is at most (2+o(1))log₂ L as L grows. Indeed move whole distinct prime factors from the squarefree odd radical into b until b≥2S, or until none remain. Before the last move the product of those moved is below 2S, so their number is o(log S) by the factorial bound. Now apply (1) with U=0. This argument bounds the number of distinct prime factors, not their magnitudes.

## Applying the bound

Use the first 1080 derived primes for c. The six remaining derived primes have product greater than 2^550, so b>2^550. If min(a,e)≤2^(2^500) then L≤2^501 and S≤2^538. The hypothesis on b holds. Since U=0, (1) would require

    2^1080 ≤ 2161 + 4·(2^538)²,

which is false.

## Verification

Run the earlier ThreeChains checks and then `python3 check_three_cascade.py` from this directory. The [output](cascade_checks.log) records the verified counts. [Lean](ThreeCascade.lean) checks only the divisibility implication, separation comparison and final integer count ([axioms](ThreeCascade.log)). The proof combining the certificates, group cancellation and Matveev is written mathematics.
