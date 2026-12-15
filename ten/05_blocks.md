# 5. Searching for an exact extensible solution

Run `python3 ten/05_blocks.py` and `python3 ten/05_ladder.py` from the research checkout. The first run also supplies the models for test 2.

* Dropping coprimality gives solutions of the abundance equation at **every** exponent. The odd rows 2^k+1 for k=1,...,a telescope to 2^(a+1)/(2^a+1), checked through 1024. Already 3 and 9 collide.
* Require coprime odd integers, initially permitting composite blocks. For each of the five solutions, or an empty starting set, try each larger exponent through 26. Write the missing abundance as A/D. Add an entire divisor x>1 of D as one block, divide A by the binary part of x+1, and replace D by D/x times the odd part of x+1. The latter strictly decreases. A common factor with an already used row makes completion impossible. This grammar misses cyclic payments and can miss powers funded by multiple rows. Its 21,914,905 states gave ten extensions including duplicate destinations, eight distinct destinations. Only three distinct destinations had exclusively prime-power blocks.
* Restore the exact prime-power condition separately. Enumerate a=1,...,60 and zero to three distinct repeated odd bases p≤101 with 2≤e≤19 and p^e≤10^7. For each selection all simple primes are forced by descending closure, since the supplier of any simple prime is either fixed or a larger simple prime. Check every multiplicity and verify exact abundance. The 6,730,980 selections recovered all five controls and no other solution. Compare every increasing-exponent pair by cancelling common odd rows and checking the resulting replacement ratio. Simple primes had no additional cutoff.

## A four-step identity and why it stops

The relaxed results contain a ladder 18 → 22 → 26. For a≡2 mod 4 put t=2^a, x=(8t+3)/5, y=2x−1. Direct expansion gives

    (x+1)(y+1)/(xy) = 16(t+1)/(16t+1).

It also sends the true solution 60 to 87360. At the next step 205=5·41 fails both the prime-power and the old-support tests. More generally a≡2 mod 12 always gives 7|x and 13|y by periodicity modulo 7 and 13. Repeating forever violates coprimality.

## An elementary obstruction to every bounded-step nested construction

Consider any chain of exact abundance models where the odd blocks are pairwise coprime and each extension keeps all earlier blocks. Put U(a)=2^a+1. For a<b<c in the chain, U(a) divides the product of the old odd blocks by the abundance equation. The reduced denominator of the extension b→c is U(c)/gcd(U(b),U(c)). It divides the product of the added blocks, so it is coprime to U(a). Thus if U(a)|U(c) then U(a)|U(b). Equivalently, if c is an odd multiple of a, every intermediate exponent must also be an odd multiple of a. This follows by reducing powers of 2 modulo U(a), where the order is exactly 2a.

In particular the set S of exponents a whose next exponent is less than 3a contains no pair in an odd-multiple relation. In fact

    sum over a in S, a≥2, of 1/(a log a) is finite.

Here are details to avoid any density assumption. Fix the 2-adic valuation s, divide by 2^s and discard 1. The resulting integers m form a primitive set, meaning none divides another. The sets of multiples m·k where all primes of k are ≥m are disjoint, since m must be an initial segment of the sorted prime factors. Each set has natural density (1/m) times the product of (1−1/p) over p<m. That product is at least 1/(2(1+8 log m)). Indeed normalise the reciprocal weights 1/k of integers supported on primes <m by the finite Euler product. The expectation of log k is Σ log p/(p−1) ≤ 4 log m, since log(m!) ≥ Σ floor(m/p) log p and floor(m/p) ≥ m/(2p). At least half the weight therefore lies below or at m^8, where the harmonic sum is at most 1+8 log m. Sum the densities over finite subfamilies then pass to the supremum. Rescaling back costs a factor at most 2^(−s) in the reciprocal sum, and the discarded powers of two contribute a convergent series.

The other exponents, with next exponent at least 3a, grow at least geometrically. Hence the same convergence holds for the whole chain. This excludes every infinite bounded-gap extension chain, even with coprime composite blocks. It allows sparse chains and replacements that remove old rows. This is a paper argument, not Lean-checked.
