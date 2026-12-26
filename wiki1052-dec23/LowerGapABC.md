# An explicit improvement using only rational abc

**Proposed theorem.** Assume rational abc. Every unitary perfect
number n with sufficiently large a=ν₂(n) satisfies

    m = ω(n)−1 ≥ (1+10⁻⁷) log₂ a.

The [all-prime version](FixedAbundancy.md) strengthens this to a
bound in terms of n and treats every fixed unitary abundancy ratio.
The coefficient is explicit. The starting point is not. Rational
abc here means that for nonzero integers A+B=C we have

    log max(|A|,|B|,|C|) ≤ 1.01 log rad(ABC) + log gcd(A,B,C) + O(1).

In fact this fixed exponent suffices. Divide out the gcd to recover
the usual setting. This conditional argument is independent of
the higher-dimensional geometry in [LowerGap](LowerGap.md).
All logarithms are binary.

## Counting the exceptional rows

Use the odd prefix and inequality (1) of [LowerGap](LowerGap.md).
Suppose the displayed lower bound fails along a sequence a→∞.
Write L=log a, ε=2⁻¹⁶. A row is good if i≤r and H_i≥(1−ε)S_i.
Write b for the number of other rows, including the tail i>r.
Every bad row up to r loses at least

    1−log(2−ε) ≥ ε/2

in log growth, and every tail row costs one. Hence

    b ε/2 ≤ m−log(S_{r+1}/S₁) ≤ m−L+log S₁.

Since S₁=1+log(m+1), m≥L−log S₁ and m<(1+10⁻⁷)L,
we have b≤0.014m eventually. Also S₁→∞. At a good row,

    log D_i ≤ εS_i,   (2−ε)S_i ≤ S_{i+1} ≤ 2S_i.

## A square identity

For three consecutive good rows put S=S_i, d=D_i, f=D_{i+1},
g=D_{i+2}, so log d, log f, log g are at most εS, 2εS, 4εS
respectively. By (3) of LowerGap, for any integer u,

    W_i² = 2d V + E,      W_i = 2d X_i + d−f,
    V = 2f X_{i+1}+u,    E = (d+f)²−4dg−2du.                       (6)

We use u=0, f−g or 2f. In all cases W_i,V are positive for
large a, log W_i is between (1−ε)S and (1+ε)S+2, and
|E|≤2^(5εS+5). If E≠0, apply abc to (6), bounding the log gcd
by log |E| and the radical by W_i · 2d · rad(V) · |E|. It follows
that

    2(1−ε)S ≤ 1.01 ((1+7ε)S + log rad V) + 5εS + O(1).

Thus log rad V ≤ 0.94 S forces E=0 and

    W_i² = 2d V,     log rad W_i ≤ log rad V + εS+1.               (7)

One further use of abc gives, for t=d−f or t=−d−f, if t≠0,

    log rad Z + log rad W_i > 0.95 S,                              (8)

where Z=X_i or X_i+1 respectively. Indeed W_i=2d Z+t and
log |t|≤2εS+1 bounds the log gcd. The lower bound (1−ε)S for
log W_i and abc prove (8). All thresholds are uniform because
S≥S₁→∞ and the abc constant is fixed.

## Very high exponents cannot occur close together

Call an exponent high if e_i≥2¹⁴. Suppose i<j≤i+11 are both high
and rows i through j+1 are good. Start with V_j=2D_j X_j and
use V_l=W_l for i≤l<j. Then

    log rad V_j ≤ 1 + (ε+2⁻¹⁴)S_j.

Going backwards from l=j−1 to i, apply (7) to V=V_{l+1}.
The initial bound plus all possible increases at indices ≥l
is at most

    12 + (2ε+2⁻¹⁴) 2¹¹ S_l < 0.20 S_l

for large a, by S_k≤2^(k−l)S_l and a geometric sum. Thus each
application is valid and V_l²=2D_l V_{l+1} throughout. At i
inequality (8) with Z=X_i forces D_i=D_{i+1}, since
log rad X_i≤2⁻¹⁴ S_i. Therefore V_i=2D_i X_i.

This is impossible by coprimality. In detail let w_l be the
logarithm of the q_i-part of V_l. We have w_i≥H_i, and

    w_{l+1} ≥ 2w_l−1−εS_l.

Hence w_j ≥ 2^(j−i) (H_i−1−11εS_i), while q_i does not divide
X_j, giving w_j≤1+εS_j. The bounds contradict one another.

Cut the good rows into maximal consecutive intervals. Within an
interval of length h the first h−1 rows contain at most
(h−1)/12+1 high exponents by spacing. We will count those rows
only, so their total over all intervals is at most m/12+b+1.

## Counting radicals of the shifts

Set T_i=X_i+1 and R_i=log rad(T_i)/S_i. For any three consecutive
good rows, if R_{i+1}≤0.46 then take V=2f T_{i+1} in (6).
Its log radical is at most 1+(2ε+0.92)S. By (7) and (8) with
Z=T_i, we have

    R_i + 2 R_{i+1} > 0.94.

In particular R_i+2R_{i+1}≥0.92 whether or not R_{i+1}≤0.46.
Sum over the at least m−2−3b triples, counting each row with
weight at most three. This gives

    ∑_{i good} R_i ≥ (0.92/3)(m−2−3b).                             (9)

For the upper bound, first set aside good rows whose successor
is bad or missing. Their cost is included below. Each odd q_j dividing T_i is a prime factor
of n. At index max(i,j)+1 it divides B and N and hence D.
If i,i+1 are good and j≤i, this gives y_j≤2εS_i. For any fixed
j, sum y_j/S_i over such i. Since S grows by a factor at least
2−ε after each good row, this costs at most 4.01ε per j.

If j>i and j,j+1 are good, we have y_j≤2εS_j, forcing
e_j≥(1−ε)/(2ε)>2¹⁴. Thus the only possible recipients with
j>i are among at most m/12+b+1 high exponents counted above
or at most 2b+1 indices where j or j+1 is bad or missing.
Each such recipient contributes at most 2.01 in total over all
good i, since y_j≤log T_i≤S_i+1 whenever q_j divides T_i,
S₁→∞, and the same geometric series applies.

The prime 2 costs O(1) in total. The at most b+1 good rows i
where i+1 is bad or missing cost at most 1.01 each. Consequently

    ∑_{i good} R_i ≤ 4.01εm + 2.01(m/12+3b+2) + 1.01(b+1) + O(1).

At b/m=0.014 the limiting upper and lower coefficients are
0.26612119 and 0.29378667 to eight decimal places, respectively.
For b≤0.014m the right side is at most 0.267m+O(1) whereas
(9) is at least 0.293m−O(1). Since m tends to infinity this
proves the claim conditional on rational abc.

This gives no bound on a if m grows faster. In particular it
does not settle finiteness.

## Verification

[Nine local Lean checks](LowerGap.lean) cover the two recurrences,
common divisibility, square identities, the nonzero middle term,
and numerical inequalities in the radical count. The final count
check takes a cost at most 1 for the prime 2, valid eventually
since the sum of 1/S_i over good rows is O(1/S₁).
[Axiom report](LowerGap.log). [Exact finite checks](check_lower_gap.py)
cover the numerical margins, the five standard examples and
10,000 synthetic transitions ([log](lower_gap.log)). Neither
check verifies the whole proof or the abc hypothesis.
