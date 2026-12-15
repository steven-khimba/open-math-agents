# 6. Excluding all fixed prime transfers below 2^161 in the three-unary-arm reduction

**Scope.** This result uses the existing [three-arm reduction](../research/erdos1052/erdos1052-three-unary-prime-charges.md) and [two-pure-arm limit argument](../research/erdos1052/erdos1052-prime-transfer-two-pure-limits.md). It excludes the two limiting equalities for every prime transfer 3 < q < 2^161. Subject to those reductions, there are only finitely many solutions in this range with at most three unary seed arms. This does not exclude individual solutions, forks or additional arms. The bound concerns the transfer q, not the binary exponent a. The argument and computations have not been formalised in Lean.

## Exact covering proof

Write T=q/2^floor(log₂ q). The reduction requires T=A times the two limiting arm abundances, where A=4/3 or 8/5. Each arm starts from a distinct Mersenne prime 2^e−1 with e≥3, since 3 is already used. Above a terminal the primes evolve by p' = 2^u p−1 with u≥1. The reciprocal abundance starts at (2^e−1)/2^e. A step of cost u from cumulative cost j subtracts 2^(−j−u), by telescoping the abundance product.

At total bit depth K=192, write x/2^K for the reciprocal retaining only marked positions through K. All later subtractions together amount to at most 2^(−K). Therefore x gives a closed interval [(x−1)/2^K,x/2^K]. Processing one more bit doubles the previous integer if unmarked. A mark doubles it and subtracts one, allowed only if the resulting odd number could be prime. A failure of Fermat's congruence proves compositeness. Overretaining composites is safe. Every unbounded jump is covered, as is a path stopping at any vertex.

For all e>K the entire reciprocal interval lies in [1−2^(−K),1] since the total loss is at most 2^(1−e). Include two copies of that cell to allow two distinct large terminals. For smaller e use each terminal family only once. The result is 516,929 pairs of cells per parity case.

For A=C/D, a pair x,y forces

    C·2^(2K+B) / (Dxy) ≤ 2^B T ≤ C·2^(2K+B) / (D(x−1)(y−1)).

At B=160 no such interval contains an integer below 2^(B+1). For transfers q<2^(B+1), the quantity 2^B T is precisely such an integer. This rules out both limiting equations simultaneously. In fact the grid check is independent of primality of q. The earlier reduction requires a prime q.

## Reproduction and checks

Run from the research checkout with normal Python assertions enabled.

* `python3 ten/06_count.py` enumerates binary marks at increasing depths, rejects via Fermat witnesses, and computes inclusive integer bounds by ceiling and floor. See [the full log](06_count.log).
* `python3 ten/06_independent.py` independently enumerates jumps, testing the weaker set of bases 2, 3 and 5 via a different modular expression. For each cell it takes the largest grid integer below the upper bound and verifies by cross multiplication that even this integer is too small. It found the same family sizes and [all 1,033,858 strict exclusions](06_independent.log).
* The preliminary [hyperbola test](06_prime_chain_hyperbola.md), interval union in `06_windows.py`, and smaller grid checks in `06_verify.py`, `06_grid.py`, `06_primes.py` and `06_binary.py` document the route to this stronger test. Residual points in coarse covers were resolved by refinement.
