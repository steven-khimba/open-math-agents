# A size bound for all fixed unitary abundancy ratios

**Proposed theorem under rational abc at exponent 1.01.** Fix a
rational number A/B>1 with A,B positive integers. Among integers
n with unitary divisor sum σ*(n)=(A/B)n,

    ω(n) − (1+10⁻⁷) log₂ log₂ n → +∞    as n→∞.

In particular, for unitary perfect numbers the number of distinct
odd prime divisors is eventually at least (1+10⁻⁷) log₂ log₂ n,
which implies the corresponding bound in terms of a=ν₂(n).
Equivalently, writing k=ω(n), the size bound for fixed A/B is

    log₂ n = o(λ^k),    λ = 2^(1/(1+10⁻⁷)) < 2.

This is conditional. No assertion of priority is intended.

## Include every prime power in the ordering

Use m=ω(n) **including 2 if present**. Write X_i=q_i^e_i in
increasing order, H_i=log₂ X_i and y_i=log₂ q_i. Put

    B_i = A ∏_{j<i} X_j,    N_i = B ∏_{j<i} (X_j+1),
    D_i = B_i−N_i,          S_i = log₂(m B_i).

Since B∏(X_j+1)=A∏X_j, for every i≤m we have

    N_i/B_i = ∏_{j≥i} (1−1/(X_j+1)),
    1 ≤ D_i ≤ m B_i / X_i.

Thus H_i≤S_i, log₂ D_i≤S_i−H_i and S_{i+1}=S_i+H_i≤2S_i.
Here D_{m+1}=0, which we never use as a positive integer.
The elementary estimate alone gives log₂ n≤2^m log₂(mA).

## Transfer of the quantitative proof

Suppose along a sequence n→∞ we have m≤(1+10⁻⁷)L+C for
some fixed C and L=log₂ log₂ n. We have S₁=log₂(mA) and
S_{m+1}≥log₂ n, so m→∞. Call a row good if H_i≥(1−ε)S_i,
where ε=2⁻¹⁶, and let b count the remaining rows. Then

    b ε/2 ≤ m−log₂(S_{m+1}/S₁) ≤ m−L+log₂ S₁.

It follows that limsup b/m ≤ 2·10⁻⁷/ε < 0.014. There is
no tail. The recurrence D_{i+1}=D_i X_i−N_i still holds exactly.
Therefore equations (6)–(9) of [the quantitative proof](LowerGapABC.md)
apply unchanged, as do the spacing proof and the interval count.
Only triples through index m are used. No step requires odd X_i,
including the valuation argument where the cost of 2D_i is bounded
by 1+log₂ D_i even for q_i=2.

Every prime divisor of T_i=X_i+1 divides A or n. Count all primes
of A separately. Their total contribution to the sum of R_i over
good rows is at most

    log₂ rad(A) · (2−ε)/((1−ε)S₁) = o(1).

Every remaining prime is a q_j. At index max(i,j)+1 it divides
both B and N. The upper bound argument of LowerGapABC uses the
logarithm of D at that index only when the index is good, so the
zero final deficit is harmless. It gives the same upper bound
0.267m+O(1) against the lower bound 0.293m−O(1). This contradicts
m→∞ for every fixed C, completing the conditional argument.

Fixed abundancy leaves k free to grow. Even this uniform form of
the bound does not imply finiteness for A/B=2.
