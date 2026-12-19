# Many simultaneous suppliers at the same scale

Write X = 2^h, L = log h, Y = exp(h/L^10), U = exp(h/L), k = ⌊log L⌋ for sufficiently large integer h. All logs are natural. A simple row is an odd prime p with vₚ(n)=1. Use the full unitary successor identity from [Core](lean-base/Core.lean).

**Claim.** For every unitary perfect n there is a subset R of its simple rows in [X,2X) with the following properties. The discarded simple rows in that band have total reciprocal weight

    O(1/(h L^5) + 1/h³),

uniformly in n. Each p in R satisfies all the following statements simultaneously.

1. At least k distinct primes in (Y,U] divide p+1. No prime greater than Y occurs twice in p+1.
2. For every d | p+1 with d ≤ 2X/Y, more than X/(d h⁴) members x of R have d | x+1. If (p+1)/d is prime, more than X/(d h⁴) members even have (x+1)/d prime.
3. **Every odd prime q dividing p+1** receives more than X/(q h⁴) copies from distinct members of R. In particular its exponent in n exceeds Y/(2h⁴). All such rows are terminal in the simple forest.
4. For each prime r > Y dividing p+1 there are more than r/(2h⁴) distinct primes r′ with x = ((p+1)/r) r′ − 1 in R, counting r itself. These rows pay the entire common factor (p+1)/r. When r is in (Y,U] the common factor is at least X/U, and r/2 < r′ < 2r.

The earlier [receiving-column bound](../research/erdos1052/erdos1052-receiving-columns.md) estimates total valuations. Here the witnesses are distinct simple rows of comparable size. They survive the same deletions and the conclusion applies to composite divisors too.

## Obtaining the medium prime factors

We give details using the [local proof of the quadratic sieve estimate](../research/erdos1052/erdos1052-incoming-height.md#uniform-upper-bound-sieve-and-the-coefficient-average). Only the case of at most two forbidden residues at each odd prime is needed.

First discard p with q² | p+1 for any prime q > Y. Counting multiples up to 2X costs O(X/Y) rows by summing the inverse squares. For each remaining p with fewer than k medium factors, put d equal to the product of all primes in (Y,U] dividing p+1. Then d ≤ U^k = X^o(1). Write p = dm−1. For fixed d count m ≤ N = 2X/d, subject to the original band condition. At odd primes ℓ not dividing d forbid m ≡ 1/d mod ℓ up to N^c for a small absolute c>0. This is valid since p ≥ X. For Y < ℓ ≤ U not dividing d additionally forbid m ≡ 0 mod ℓ. Primes dividing d may be omitted. The whole medium interval is below N^c for large h.

For clarity, use squarefree Selberg weights through z=N^(1/8), admitting only odd primes ≤ N^c not dividing d. For ν(ℓ) forbidden classes the normalised main denominator is the sum over squarefree a ≤ z on the admitted primes of ∏_{ℓ|a} ν(ℓ)/(ℓ−ν(ℓ)). The unrestricted product loses at most half upon truncation, since the expected log a is at most 2∑_{ℓ≤N^c} log ℓ/ℓ ≤ (log z)/2 for small c. The remainder is O(z⁴) by the weight bound in the linked proof. Thus the count is bounded by an absolute constant times

    N ∏ (1−ν(ℓ)/ℓ) + N^(1/2).

The baseline single forbidden class gives O(1/log N) by Mertens. On the medium interval the ratio (ℓ−2)/(ℓ−1) is at most 1−1/ℓ. Omitting primes dividing d changes the bound by at most exp(O(k/Y)). Hence the product is O(log Y/(h log U)) = O(1/(h L^9)).

Summing the errors over d costs X^(1/2+o(1)). The main terms incur the multiplier

    ∑_d 1/d ≤ ∑_{j<k} (9 log L + O(1))^j/j! ≤ L^4

for large h. Indeed Mertens gives the displayed prime sum, and the log of the last upper sum is at most (1+log 9+o(1)) log L by monotonicity of the terms and the factorial lower bound. Dividing by X gives the claimed first exceptional term. This argument works for arbitrary subsets of primes.

## A simultaneous deletion argument

Start with the remaining simple rows S. For each integer 1 ≤ d ≤ 2X/Y use two sets of rows, those with d | x+1, and those with d | x+1 and (x+1)/d prime. Whenever a set has between one and b(d)=⌊X/(dh⁴)⌋ surviving members, delete them all. That set stays empty. At most

    2 ∑_d b(d) ≤ (2X/h⁴)(1+log(2X)) = O(X/h³)

rows are deleted, including all cascades. The final set R satisfies item 2. This is the general [Lean pruning lemma](Prune.lean), applied with indices (d,type).

Given q | p+1 prime, there is another medium prime dividing p+1 since k ≥ 2. Thus q ≤ 2X/Y. By item 2 its witnesses each pay at least one unit of the q valuation. Their sum is bounded by v_q(n) for odd q by the unitary product identity. This proves item 3 and uses no binary contribution. For item 4 apply the second set with d=(p+1)/r. Distinct x give distinct replacement primes, and (x+1)/(p+1) lies strictly between 1/2 and 2.

## Consequences for a possible infinite family

For every surviving p the **entire odd part** of p+1 raised to ⌊Y/(2h⁴)⌋ divides n. Indeed for each maximal odd prime power q^j dividing p+1 we have q^j ≤ 2X/Y using another medium prime. Apply item 2 with d=q^j and count j copies per witness. The same divisibility holds with n replaced by n/(2^a(2^a+1)), since the witnesses are odd rows, where a=v₂(n).

Summing the band losses over h ≥ H gives O((log H)^(−4)) uniformly. Odd full powers of exponent ≥ 2 above 2^H also have negligible reciprocal sum, by summing geometric series separately for bases below and above 2^(H/2). Thus a nonvanishing tail of odd reciprocal mass would require such sets R at arbitrarily large scales. In particular a bounded number of distinct simple suppliers per odd receiving prime rules out this form of escape.

There is also a consequence using the separate [local exponent bound](README.md#explicit-estimate-for-every-odd-exponent) with its external radical hypothesis. For fixed K choose h large enough that Y/(2h⁴) exceeds F(K+1) there. **Every** odd target of every surviving p must then reach more than K other odd vertices. More quantitatively, if t is the number of other reachable odd vertices at any such target, then

    log^[3](h) = O((t+1)²).

Indeed the upper bound F(t+1) (allowing a return to the start) gives log^[4](F(t+1)) = O((t+1)²) by the displayed tower defining F. The lower bound v_q(n) > Y/(2h⁴) gives log^[4](v_q(n)) ≥ log^[3](h) − O(1), since log(Y/(2h⁴)) ≥ √h for sufficiently large h. This does not imply the reachable sets at different targets are disjoint.

This is conditional information about the shape of escape. The sieve and pruning apply to arbitrary subsets of primes, so alone they cannot contradict a dense set of simple rows. The unresolved arithmetic issue is whether the successor equations at the resulting very high powers can coexist with these sets. A limiting family with no escaping mass is also still possible.

## Verification scope

[Prune.lean](Prune.lean) covers the finite deletion theorem and the ledger inequality given a payment bound. [prune.py](prune.py) exercises cascades and the simultaneous prime replacements on synthetic prime bands with deliberately varied thresholds ([output](synthetic.log)). The asymptotic sieve and the application to unitary numbers are paper arguments.
