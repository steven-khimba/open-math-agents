# A size bound that charges each non-Mersenne row

Use the [disjoint assignment](erdos1052-h2-size-2026-12-13.md) for a
unitary perfect n with a = v₂(n) positive. Write s = 2^a+1, S for its
prime divisors, T for the other odd prime divisors of n and
W = n/(2^a s ∏_{p in T} p). Put X_p = p^e_p and X_p+1 = 2^t_p d_p
with d_p odd. Then ∏d_p = W ∏_{p in T} p and Σt_p = a+1 over odd p.

Count by M the rows in T with p+1 = 2^t_p (Mersenne primes of odd
exponent). Put N = |T|−M. For each q in T assign one copy to a row
r with q dividing d_r. Let A_r be the set assigned to r and
w_r = d_r / ∏_{q in A_r} q. Write W_S and W_T for the products of
w_r over the two groups. Thus W = W_S W_T.

Let J count seed rows r other than 3 with A_r consisting of just one
Mersenne row q counted by M, q > 3, w_r = 1 and t_r = 1. Then

    n ≥ 2^(2a) s · (9/8)^N · W^(1/20) / 2^(17+(M+J)/2).      (1)

Here J ≤ M, and J = 0 unless a ≡ 2 mod 4. In fact for such a
singleton X_r = 2q−1 ≡ 5 mod 8, forcing odd e_r and r ≡ 5 mod 8.
Now r+1 divides 2q, so r+1 = 2q. The order of 2 modulo r has
2-adic valuation two by the supplementary law for 2. Since
2^a ≡ −1 mod r this forces v₂(a)=1.

## Seed estimate

Put C = Σ_{r in S} t_r. Each such row costs at most two because
7 mod 8 primes have odd order for 2. We show

    2^C ≤ 4^(N+5) · 2^((M+J)/2) · W_S^(19/20).

Allow a factor four each for r=3, the row assigned 3, and rows
with A_r empty and w_r < 5. There are at most five exceptions in
total since in the last case X_r can only be 3, 5 or 11.
An assignment of any non-Mersenne row among the N pays a factor four.
With no assignment, w_r ≥ 5 suffices since 5^19 ≥ 4^20.

Otherwise all assigned primes are Mersenne primes greater than 3.
They are 1 modulo 3 since their indices are odd. If w_r ≥ 3 then
sqrt(2) · 3^(19/20) ≥ 4. If w_r = 1, cost two would force
X_r = 4 ∏_{q in A_r} q − 1 divisible by 3, contrary to r ≠ 3.
Hence cost one suffices, paid by two factors sqrt(2), or by one
and the additional singleton factor sqrt(2).

## Nonseed estimate

    W_T^(19/20) ∏_{p in T} (p/2^t_p) ≥ (9/2)^N / 162.

The Mersenne ratios multiply to at least 1/2 by distinctness of the
indices and Σ_{j≥2} 2^(−j) = 1/2. For even exponents the ratio is
p/2, at least 9/2 except at 3,5,7, each losing a factor at most 3.
For odd exponents outside M the integer (p+1)/2^t_p is odd and at
least 3. Values ≥ 5 give ratio ≥ 9/2. For value 3 the ratio is at
least 5/2 and d_p is divisible by 3. From b such rows at least b−1
copies of 3 remain in W_T. Since (5/2) · 3^(19/20) ≥ 9/2 the total
loss here is at most 3. This gives 2 · 3³ · 3 = 162.

Multiplying by 2^(a+1−C) and restoring 2^a s and the remaining W
proves (1), since 4^5 · 162 ≤ 2^18.

## Implication for unbounded support

On any infinite family with n ≤ K · 8^a for fixed K, (1) gives

    N log₂(9/8) + (log₂ W)/20 ≤ 17 + log₂ K + (M+J)/2.

In particular the number of odd rows is O_K(1+M). Indeed every
seed row except possibly X_r = 3 uses at least one odd prime copy,
and the total number of copies is N+M+Ω(W). Even counting all
outside rows separately gives at most 1+2(N+M)+log₃ W odd rows.
Hence along distinct solutions with bounded n/8^a, M must tend to
infinity by [bounded-support finiteness](erdos1052-h2-three-quotient-2026-12-13.md).
Conversely, if M is bounded on an infinite family then n/8^a must
tend to infinity. This leaves both growing M and faster size growth
possible. Neither alternative is a proof of H2.

Run python3 -B experiments/h2_weighted_size.py from the research
checkout. It checks twentieth powers by exact rational arithmetic
for every assignment on the five known examples. Each example has
only one assignment. These tests are separate from the written proof.
