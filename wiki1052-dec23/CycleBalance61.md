# A balanced return at twice the starting log height

Use the notation of [the parity certificate](CycleResultant61.md).
Assume additionally X_1=I D_1 with log I=o(H), log X_1∼H and
log X_k∼2H. All the previous small-coefficient assumptions remain.
Write U_j=X_j/D_j for j≥2. These U_j are the extra incoming factors,
unrelated to the temporary numerators in the certificate.

**No such cycle exists for k≤3.** For any fixed k, every extra
incoming factor has log at most (1/2+o(1))H. The proof of this
balance statement uses just positivity and divisibility. In particular
the three-vertex case does not require any Diophantine approximation
hypothesis on the limiting proportions.

## Proof

Set C_k=(A_k X_k+B_k)/D_1 and U_1=I. Then

    C_i D_{i+1}=A_i U_i D_i+B_i,     D_{k+1}=D_1.

Write L_i=A_i U_i and

    T=∏ C_i − ∏ L_i.

The product of the row ratios gives

    T=(∏ L_i)(∏(1+B_i/(A_i X_i))−1)>0.

Each log D_{i+1}=log X_i+o(H) for i<k. Thus the heights
are nondecreasing up to o(H), and Σ log U_i=H+o(H) by
telescoping. Consequently T is a positive integer of log o(H).

Fix 2≤j≤k. Composing the first j−1 rows and then all k rows gives

    (∏_{i<j} C_i) D_j=P D_1 + R,       P=∏_{i<j} L_i,
    T D_1=Σ_{i=1}^k B_i (∏_{l<i} C_l)(∏_{l>i} L_l),

where R is the same sum terminating at j−1 with the last product
also stopping at j−1. Let S be the part of the full sum with i≥j.
Every omitted term is divisible by U_j. Hence, for G=gcd(U_j,D_j),

    P D_1 ≡ −R,        T D_1 ≡ S       (mod G).

In particular G divides the strictly positive integer T R + P S.
Since C_k occurs in none of the sums and k is fixed,

    log G ≤ Σ_{i≠j} log U_i + o(H).

The common prime base gives G=min(U_j,D_j). If log U_j/H→u
along a subsequence then 0≤u≤1 and log D_j≥H−o(H), so the left
side divided by H tends to u. Thus u≤1−u as claimed.

For k=2 the only extra factor after the first would have u=1.
For k=3 both must have u=1/2. Hence the three full log heights
normalised by H tend to 1, 3/2, 2 and the two payment shares tend
to 2/3 and 3/4. The parity certificate with (a,b)=(3,2),(4,3)
gives log D_1=o(H), a contradiction.

For k≥4 the balance bound still allows three or more smaller
extras. It does not show that an arbitrary large component contains
a cycle with the required height ratio and small coefficients.

## A uniform margin for three marked vertices

In fact for k=3 we can drop the assumption log X_3∼2H and deduce

    liminf log X_3 / H ≥ 13/6.

Take a subsequence with a finite limiting ratio s<13/6. The
calculation for T now gives log T ≤ (s−2)H+o(H), so s=2+t
with 0≤t<1/6. Write u_j=lim log U_j/H after extraction.
Then u_2+u_3=1+t. Bounding T R + P S as before gives

    min(u_j,1) ≤ t + (1+t−u_j).

This excludes u_j≥1 and gives u_j≤1/2+t, hence u_j≥1/2.
Write x=lim log X_2/H=3/2+v with 0≤v≤t.
First use (1) of the parity certificate with (2,1) and (1,1).
Keeping the individual log heights in the errors and dividing by H gives

    1 ≤ |x−2| + |s−x| = 1+t−2v.

Thus v≤t/2. Now take (3,2) and (4,3) in the same inequality to get

    1 ≤ 4|2x−3| + 2|3s−4x| = 8v + 2|3t−4v| = 6t.

Here 3t−4v≥t≥0. This contradicts t<1/6. The margin applies to the selected
cycle only, with the first incoming payment filling its target up
to o(H) and all nonclosing coefficients of log o(H).

[Integer replay](check_cycle_resultant61.py) and [output](cycle_resultant61.log)
check the two divisibility identities and the resultant calculation.
The cycles are synthetic, not additional unitary perfect numbers.
