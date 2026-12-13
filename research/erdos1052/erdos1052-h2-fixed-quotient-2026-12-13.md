# Finiteness for every bounded seed quotient support

For every fixed integer k there are finitely many unitary perfect n with
a = v₂(n) positive and at most k distinct prime factors in
u = n/(2^a (2^a+1)). This argument uses the constant form of abc from
[OpenAI Math](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Main.lean).
It does not use a numerical enumeration or the preceding five-prime argument.
The bound may depend on k. The outstanding question is a uniform bound
on k, or a direct argument in the unbounded case.

## Relative gaps

For each positive integer m there is a constant K such that for integers
0 < A < B and R > 0 divisible by every prime of AB,

    T (B−A) ≤ B   implies   T^(m+1) ≤ K R^(m+1) B

for every nonnegative integer T. Indeed divide A+(B−A)=B by the gcd g.
The radical of the primitive triple divides R (B−A)/g. Apply abc with
ε = 1/m, raise to the mth power and use g ≥ 1. This gives
B^m ≤ K [R(B−A)]^(m+1), proving the claim.

[H2QuotientGap.lean](../../experiments/H2QuotientGap.lean) checks this lemma
using the standalone ABC dependency (Lean 4.34.1). The integer conversion
is reused from H2ABCSideProduct.lean. Run from lefttosolve-work:

    cd abc-downstream/standalone
    export PATH="$PWD/.build/toolchain/bin:$PATH"
    LEAN_NUM_THREADS=3 lake env lean ../../erdos1052-research/experiments/H2QuotientGap.lean

The run reported only propext, Classical.choice and Quot.sound. The
subsequence, matrix and unitary-perfect arguments below are on paper.

## Choosing the scale

For each odd prime p of n let X_p be its full prime power in n.
The product formula for unitary divisors gives

    (2^a+1) ∏ (X_p+1) = 2n.

Thus u is integral and the odd parts of the X_p+1 multiply to u. Write
Q for the set of primes of u. Outside Q every odd p divides 2^a+1.
It cannot be 7 modulo 8, since 2 would have odd order there by the
supplementary law for 2. Hence v₂(X_p+1) ≤ 2 by reducing powers
modulo 8. Outside Q at most one row has X_p+1 a power of two (X_p=3).

Assume an infinite sequence of distinct solutions and fix |Q| by
subsequence extraction. If all exponents of primes in Q in n were
bounded, so would be Ω(u) and therefore the number of outside rows,
as each except possibly one consumes a prime of u with multiplicity.
Bounded support gives finiteness: take the full prime powers including
2^a in increasing order and pass to a subsequence of constant length
on which each is constant or tends to infinity. The constant rows
alone would have abundance product two in the limit, impossible since
multiplying that constant product by the remaining growing rows
would give strictly more than two on every member of the sequence.

Index Q in increasing order. Pass to subsequences so each exponent in n
is constant or tends to infinity. Among the latter take X = p^e of
maximum size at each stage, fixing its index. Write H = log X. Then
H tends to infinity and log p = o(H). Every base in Q with exponent
tending to infinity likewise has logarithm o(H).

Extract limits of log q/H in [0,∞] for every base q in Q. Let q_i be
exactly those with strictly positive finite limit. Their exponents f_i
in n are constant by maximality of X. A base of infinite limiting ratio
cannot divide X+1 or any q_i^f_i+1, since these have logarithm O(H).
Consequently

    X+1 = C ∏ q_j^c_j,       q_i^f_i + 1 = D_i ∏ q_j^a_ij.

Every prime of C or any D_i is 2 or one of the o(H)-logarithm bases.
Their multiplicities need not be bounded. In contrast c_j and a_ij are
at most f_j by the product formula. Fix them on a further subsequence.

## Simultaneous cancellation

Let M = diag(f_i) − (a_ij). Each diagonal a_ii is zero. For w_i = log q_i,

    (Mw)_i = log D_i − log(1+q_i^(−f_i)) > 0

because D_i is even. For any vector v with Mv ≥ 0, a negative minimum
of v_i/w_i would give (Mv)_i ≤ (v_i/w_i)(Mw)_i < 0 there, impossible.
Applying this also to the negative of a kernel vector proves invertibility.
The inverse is nonnegative. Put L = |det M| and h = L c M^(-1), a
nonnegative integral row by the adjugate formula. For an empty matrix
use L=1 and empty products. All weights are fixed.

Set A = X^L and B = C^L ∏ D_i^h_i. Substitution and hM = Lc give

    B/A = (1+1/X)^L ∏ (1+q_i^(−f_i))^h_i.

In particular A < B, log B = LH + o(1), and for some fixed δ > 0
we have (B−A)/B ≤ exp(−δH) eventually. Indeed choose δ less than
half the minimum of 1 and the positive limits f_i log q_i/H.
With no selected primes take δ = 1/4. All logs here are natural.
The log of the ratio is then at most (L+Σ h_i) exp(−2δH).

Take R as twice the product of all Q bases with log q = o(H).
It covers AB, including p, and log R = o(H) because k is fixed.
Take T = floor(exp(δH)) and fix m with (m+1)δ > L. The relative gap
bound, after taking logs, dividing by H and passing to the limit,
gives (m+1)δ ≤ L, a contradiction.

## Local version for unbounded support

The cancellation only needs a fixed finite collection of distinct
odd bases q_i with fixed exponents, log q_i/H tending to positive
finite constants, and log rad(p C ∏D_i) = o(H). Here X = p^e
is any other full odd row with e tending to infinity, and C,D_i are
the successors after stripping the selected bases. There is no bound
on the number of other primes in this formulation. In particular
a surviving sequence must avoid such a finite selection at every
growing-exponent row. This does not control a large collective radical
spread across arbitrarily many small bases.
