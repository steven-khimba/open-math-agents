# A forced reverse order outside a small set

Take any subset J of at least two odd rows in a unitary perfect n.
Write its reduced half abundance as 2^S G/P with G odd, and put
f=P−2^S G. Here S=Σ_J t_i−1, t_i=v₂(X_i+1). For i in J let d_i
be the defect of J minus i. Neither f nor G is assumed bounded.

For any r≥2 different candidate deletions forming a set A,

    ∏_{i in A} d_i > 2^((r−1)S − Σ_{i in A} t_i).               (1)

Consequently at most one deletion can have d_i≤M if

    |J| ≥ 3+ceil(log₂(M²)).

Even with no restriction on the size of J, there are at most two
such deletions if S≥1+3 log₂ M. These statements hold for every
ordering and are elementary.

## Proof

Let g_i=gcd(X_i,P) and W_i be the odd product sent by i outside J.
The g_i are pairwise coprime divisors of P, and ∏_J W_i=G. Indeed
the incoming product from outside J is P and the outgoing odd
product is G by cancellation of internal factors. All copies of
the base of X_i arriving from outside are counted by g_i.

The [adjacent identity](erdos1052-h2-cut-defects-2026-12-13.md)
applied with i added last gives

    2^t_i W_i g_i d_i = P + X_i f.

Multiplying over A gives a strict lower bound P^r on the product of
the left sides. Divide using ∏_A g_i ≤ P and ∏_A W_i ≤ G to get
∏_A d_i > P^(r−1) / (G 2^Σ_A t_i), proving (1). For two deletions
the exponent there is Σ_{J minus A} t_i−1 ≥ |J|−3. For three
it is at least S−1.

## A second uniqueness test by total cost

If d_i,d_j≤M, (1) shows the remaining k=|J|−2 rows have total
cost below 1+2 log₂ M. Also (X_i+1)² M > 2^S by the single deletion
identity, since 2^t_i ≤ X_i+1, W_i≤G and g_i≤X_i. The same holds
for j. Taking the smaller t of these two in that identity yields

    f/P ≤ M 2^((1−S)/2).

Indeed f/P < 2^t W_i g_i M/(X_i P) ≤ 2^(t−S) M.
Removing both rows therefore leaves a half-abundance shortfall
δ ≤ 4M 2^(−S/2), by the reciprocal product inequality.

For k>0 sort the remaining powers x_1<…<x_k. Set V_l=2∏_{i≤l} x_i.
The shortfall at each prefix is at least 1/V_l by integrality and
at most δ+Σ_{i>l}1/(x_i+1). Until δ≥1/(2V_l) we thus have
V_{l+1}≤2k V_l². Stopping at latest at k gives
log₂(1/δ) ≤ 1+2^k log₂(4k). For k=0 the shortfall is 1/2.
Hence S=O(M² log(2M)) whenever two deletions qualify, even without
a bound on the current defect f.

## Computing a witness

To decide if the [defect-only criterion](erdos1052-h2-defect-only-2026-12-13.md)
holds at threshold M≥1 for a given factorisation, start at all odd
rows and test the current defect. While the size is at or above the
displayed threshold, compute every one-row predecessor defect.
Failure to find a qualifying predecessor rules out this M. Otherwise
the unique qualifying predecessor is compulsory. Below the threshold,
use subset dynamic programming on the remaining rows, accepting a
state precisely when its defect is at most M and some one-row deletion
is accepted, with the empty set accepted by convention.

There are fewer than 8M² subsets in this last stage. For m odd rows
the number of defect evaluations is O(m²+M²) with caching, exclusive
of factoring n. This is a bound in the value of M, not its bit length.
It does not give a universal M.

The exact script experiments/h2_reverse_cuts.py verifies 28,186 pair
and 42,248 triple inequalities across all subsets of the five examples.
It reproduces the five optimal thresholds 1,1,2,3,2389, checks the
returned orders and rejects the next smaller positive thresholds.
