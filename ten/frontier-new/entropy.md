# A subquadratic defect reduction

With the hypotheses and notation of the [quadratic paper argument](README.md), let ρ>1 solve ρ⁴=ρ³+1. Then

    a = O(M^(1+log₂ρ)),     1+log₂ρ ≈ 1.464958418.

Thus M=o(a^(1/(1+log₂ρ))) would suffice. This remains a conditional paper reduction. It gives a lower bound on necessary peak growth, not the desired upper bound.

## Congruence restrictions

Within a constant-R block, consecutive physical primes satisfy q=2^t p−1 by subtracting the two quotient identities using R+f=2^t d. They are strictly increasing. Use the same residue mechanism as in the [one-terminal chain note](../../research/erdos1052/erdos1052-one-terminal-chain.md). Discard the first three physical primes if present, after which all primes exceed 5 and are 1 modulo 3 (a step from a prime above 3 always ends at 1 modulo 3). Every further t is odd. Modulo 5, the two columns below give the possible next residues for t equal to 1 or 3 modulo 4 respectively. A dash would give a multiple of 5.

    p    1    3
    4    2    1
    1    1    2
    2    3    -
    3    -    3

Thus rank in the order 4,1,2,3 never decreases and increases at most three times. If there are at least eight complete cycles, at least one complete copy after the first four contains no increase. All its labels are therefore identical modulo 4 (all 1 or all 3), and the same holds throughout the periodic word. Fewer copies cost O(R) by the earlier estimate for T.

## Counting shifted binary expansions

In forward order, d/R = 2^(-t)(1+f/R). Iteration writes the binary expansion of d/R as the periodic concatenation of blocks of t−1 zeros followed by a one. This includes the all-ones representation of 1. Its least bit period equals T. Indeed any shorter period shifts the preceding one to another one, hence takes the starting boundary to a block boundary with the same infinite suffix, repeating a defect before its first return.

All T shifted expansions therefore represent distinct numbers in (0,1] with denominator dividing R, since shifting doubles modulo one, using 1 for the zero residue. They are separated by at least 1/R. For L=ceil(log₂ R)+1 their L-digit prefixes must all differ.

For b=1 or 3, let c(n) count ordered compositions of n with positive parts congruent to b modulo 4, including the empty composition for n=0. Inductively c(n)≤ρ^n because

    ∑_{j≥0} ρ^(-b-4j) ≤ ρ^(-1)/(1−ρ^(-4)) = 1.

A length-L prefix with at least one one has i leading zeros and j trailing zeros. The gaps between consecutive ones compose L−1−i−j. Summing over i,j≥0 costs at most ρ^(L−1)/(1−1/ρ)². Add one for the all-zero prefix. Thus T=O(R^log₂ρ).

The previous affine return bound allows at most 2R+1 copies. Sum O(R^(1+log₂ρ)) over the strictly descending divisor chain of cyclic blocks with R≤M+2. The remaining O(M log²(2M)) terms are absorbed. This proves the claimed estimate under the same earlier inputs.

The residue transitions are checked in Phase.lean. The binary language argument and asymptotic summation are on paper. The independent audit checked both the rank mechanism and minimal bit period.
