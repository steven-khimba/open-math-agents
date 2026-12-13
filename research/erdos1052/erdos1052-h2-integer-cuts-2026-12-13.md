# Exact integer cuts and upward transfers

This strengthens the [earlier cutoff bound](erdos1052-h2-unrestricted-cuts-2026-12-13.md)
without abc, an asymptotic error, or a limit on support. Logarithms are
base two. The key distinction is between a repeated power that could
receive a transfer and the actual prime multiplicities sent to it.

## A bound for every partition

Partition the full prime powers of a unitary perfect n into arbitrary
lists low and high, with high nonempty. Put U = ∏low (x+1),
V = 2 ∏low x, g = gcd(U,V), A = U/g, B = V/g. Then

    min_high(x+1) ≤ (A+1) · #high.                              (1)

Indeed the high abundance is B/A > 1, hence B ≥ A+1. Therefore

    1/(A+1) ≤ 1−A/B = 1−∏high (1−1/(x+1)) ≤ Σhigh 1/(x+1).

[H2IntegerCut.lean](../../experiments/H2IntegerCut.lean) proves (1)
directly from the product formula on lists, including cancellation by
the gcd. No assumption on which rows are prime powers is needed there.
From lefttosolve-work:

    root=$PWD
    cd open-math-agents/.oma/formal-conjectures
    export PATH="$root/lean-toolchain/bin:$PATH"
    LEAN_NUM_THREADS=2 lake env lean "$root/erdos1052-research/experiments/H2IntegerCut.lean"

The pinned Lean 4.33.1 run reported only propext, Classical.choice
and Quot.sound for IntegerCut.reduced_cut. The applications below
are written deductions. The exact gcd and bound passed all 28 integral
cutoffs in the five examples via experiments/h2_cut_check.py.

## Actual transfers across a threshold

Write X_p = p^e_p and a = e₂ > 0. For 0 ≤ y ≤ a take as high
the rows X_p ≥ 2^y. Let L(y) = Σlow v₂(X_p+1), h(y) = #high.
Put m_rp = v_p(X_r+1) for odd primes p, and define

    F(y) = Σ_{X_r < 2^y ≤ X_p, p odd} m_rp log p.

For nonempty low, A = 2^(L−1+F). Indeed odd primes based in low
cancel completely from U, since their total in all successors is
exactly their exponent in n. Odd primes based in high do not divide V.
Exactly one copy of 2 cancels. It follows that

    y ≤ L(y) + F(y) + log h(y).                                (2)

For empty low, (1) gives y ≤ 1+log h since A=1. In both cases:

    y ≤ L(y) + F(y) + log(2 h(y)).                             (3)

## Consequence for the largest costs

Sort the odd costs t_i = v₂(X_i+1) in decreasing order, write
S_j = Σ_{i≤j} t_i, and put d = a+1−S_j. For 0 ≤ y ≤ t_j−1
the first j costs are high, so L(y) ≤ d and h(y) ≤ j+1+d.
Put b = d+log(2(j+1+d)). By (3), F(y) ≥ y−b throughout this
interval. Integration gives the simultaneous bounds

    max(t_j−1−b,0)² ≤ 2 Σ_{r,p odd} m_rp log p · max(log(X_p/X_r),0)
                    ≤ 2 Σ_{p odd} (e_p²−Σ_{r odd} m_rp²)(log p)².

For the first bound each transfer contributes only on the interval
(log X_r, log X_p], truncated to [0,a]. For the second, p^m_rp
divides (X_r+1)/2 ≤ X_r for odd r, and Σ_{r odd} m_rp ≤ e_p.
A sharper coefficient is Σ_{r odd} m_rp(e_p−m_rp), which vanishes
for a single supplier of the entire exponent. In particular a prime
power supplied entirely by a single row cannot help cover a deficit.
The transfer form also vanishes for any number of suppliers all of
whose full powers exceed the receiving power.

When t_j−1>b, the intervals for genuine upward transfers must cover
every point of (b,t_j−1]. A single uncovered threshold suffices to
exclude the assignment. The inequality does not exclude families
whose costs are spread across sufficiently many rows.
