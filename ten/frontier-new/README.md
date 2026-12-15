# A quadratic bound from peak defect

For an even unitary perfect number, let M be the maximum reduced denominator minus numerator of half abundance over nonempty prefixes of any ordering of the odd full powers. **Under the inputs of the [defect-only argument](../../research/erdos1052/erdos1052-h2-defect-only-2026-12-13.md), including constant-form abc,**

    a = v₂(n) = O(M²).

In particular, a uniform asymptotic upper bound M = o(√a) for some choice of ordering would suffice. No such ordering is known. The estimate applies even to nonoptimal orders. It replaces the exponential dependence in the periodic step. This is a paper deduction with individual Lean lemmas. The full deduction and the abc dependency have not been checked in the target project.

## Periodic phase lemma

Take the simple closed tail of the [bounded-state argument](../../research/erdos1052/erdos1052-h2-defect-cycles-2026-12-13.md). Within a constant-R block each forward transition has

    R + f = 2^t d,     R p = 2^S + f,

where S is the cumulative exponent after that transition, d and f are consecutive positive odd defects ≤ M, t ≥ 1 is the increment of S and p is prime. The positive odd R is fixed. Backwards, f determines both d and t. Once a state repeats, the repeated part is cyclic, with distinct states per minimal cycle. Write T for the sum of its increments.

For a cycle realised at least once, R divides 2^T−1. Indeed at the two ends R divides the corresponding powers of two plus the same defect (the starting cut also has R dividing its denominator). Cancel the smaller power modulo odd R. Extend the cycle of labelled exponents periodically in both directions, increasing the exponent by T per turn. At every **positive** exponent r in this extension we have R dividing 2^r+f by periodicity modulo R. Primality is asserted only on physical transitions.

Let h be the first strictly positive exponent in this extension. Its incoming increment t is at least h. Thus 2^h divides R+f. If R>M, then 2^h+f ≤ R+2f < 3R. This odd multiple of R equals R, so 2^h divides 2f. Oddness gives h=1 and **R=f+2≤M+2**. This proves the cap in all cases.

Moreover the largest state D on a cycle satisfies 2D≤R+D, hence D≤R. Consequently

    T ≤ ∑_{i=1}^R v₂(R+i) ≤ R + floor(log₂(2R)).

The last bound counts multiples of each power of two separately.

## Choose a small virtual quotient

Take the first exponent r of the extension with 2^r>R. Its predecessor satisfies 2^(r−t)≤R, even if r−t≤0. Since 2^t≤R+f≤2R,

    Y = (2^r+f)/R is an odd integer with 1 < Y ≤ 2R+1.

This choice of the phase is essential. Fixing f first could cost an exponential factor in T. At this phase the successive virtual quotients x_i=(2^(r+iT)+f)/R, i≥0, satisfy

    x_0=Y,    x_{i+1}=2^T x_i − f(2^T−1)/R.

Modulo Y this affine map is a permutation because Y is odd. Its orbit returns to zero within Y steps. Every positive return gives a composite quotient since x_i>Y. Every physical occurrence of the phase has index ≥0 by minimality of r among phase exponents with quotient necessarily above one, **except possibly** earlier exponents with 2^S≤R. Those cannot give primes since f≤R and the quotient would be an odd integer ≤2. Thus at most Y consecutive complete cycles can occur, counting a possible prime x_0. Their cost is O(R²).

## Global accounting

Write L=log₂(2M). By the linked defect-only argument the final closed segment starts at s=O(ML), including the possible simple closing transition. Crossing the large-prefix threshold from below adds O(L). The remaining R values form a divisibility chain with first log₂ R = O(√M L). Each block with R>4M² has at most one transition by the adjacent-state argument there. There are O(√M L) such blocks, each costing O(√M L), hence O(M L²) total.

Below that threshold there are O(L) distinct blocks. In each, at most 2M transitions outside complete cycles cost O(ML) altogether per block by deterministic backward iteration and 2^t≤R+M. Cyclic blocks have R≤M+2, and each strict decrease at least halves R. Summing their complete-cycle costs gives O((M+2)²) by the geometric series. Since L²=O(M), the total including entry and transients is O(M²).

## Verification

Run ./verify.sh in this directory. Phase.lean proves a bounded crossing for an unbounded sequence with bounded gaps (only one crossing is needed), an alternative Euler obstruction of period at most RY, the finite permutation return lemma and the cyclic cap from the two divisibilities. The exponent extension, instantiation, cost sums and earlier reductions are paper arguments. The Python control independently enumerates compatible phases using the original cycle generator and checks the stronger orbit bound. The logs are local evidence only.
