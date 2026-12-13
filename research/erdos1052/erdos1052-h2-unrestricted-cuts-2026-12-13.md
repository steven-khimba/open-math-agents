# A necessary inequality at every size cutoff, with no bound on support

Let n be unitary perfect with a = v₂(n) positive. All logs below are
base two. Write X_p = p^e_p for each full prime power in n and
t_p = v₂(X_p+1) for odd p. The product of the successors X_p+1 is
2n, so the odd rows have total cost a+1.

For 0 ≤ y ≤ a call a row high if X_p ≥ 2^y, low otherwise.
The binary row is high. Put

    L(y) = sum of t_p over low rows,
    J(y) = {odd p : log p < y ≤ e_p log p},
    W(y) = sum over J(y) of (e_p+1) log p.

For every ε > 0, uniformly in n and y,

    y ≤ L(y) + W(y) + ε a + O_ε(1).                         (1)

The error is independent of both the number of primes and the
largest odd prime power. The abc input is the one used in the
[fixed quotient proof](erdos1052-h2-fixed-quotient-2026-12-13.md).

## Proof

Let I be the product with multiplicities of odd primes supplied by
low successors to high bases, and O the product supplied by high
successors to low bases. For each odd prime p its total multiplicity
in all successors equals e_p. Every prime of I belongs to J(y):
a low odd row x has every odd factor of x+1 at most (x+1)/2 < 2^y.
Consequently I divides the product of X_p over J(y).

Cancel all internal odd factors in the product over high rows. The
remaining dyadic factor is 2^(1−L) since high odd rows pay a+1−L.
Thus, putting A = 2^L I and B = 2O,

    B/A = product over high rows of (1+1/X_p),    1 < B/A ≤ 2.

In particular O ≤ A. Every prime of AB divides R = 2O ∏_{p in J(y)} p.
It follows that log R ≤ 1+L+W and log B ≤ 1+L+W.

For any fixed positive integer m the [Lean cut lemma](../../experiments/H2QuotientGap.lean)
gives T^(m+1) ≤ K_m R^(m+1) B for T = floor(2^y / number of high rows).
There are at most a+2 rows since every odd row has positive cost.
When 2^y ≥ a+2, log T ≥ y−log(a+2)−1. Otherwise y < log(a+2).
Combining gives

    y ≤ (1+1/(m+1))(1+L+W) + log(a+2) + O_m(1).

If L+W ≥ y there is nothing to prove. Otherwise L+W ≤ a, so
choosing m large and absorbing the logarithm proves (1).

## Consequences for concentration of dyadic costs

Integrating the positive part of y−L(y) gives

    ∫₀ᵃ max(y−L(y),0) dy ≤ Σ_{odd p} (e_p²−1)(log p)² + o(a²).   (2)

Indeed the interval where p contributes to W has length at most
(e_p−1) log p. The little-oh is uniform as a tends to infinity by
first fixing ε and then letting ε tend to zero in (1).

Order the odd rows by decreasing t_i and put S_j = t_1+...+t_j.
For y ≤ t_j−1 the first j rows are high, so L(y) ≤ a+1−S_j.
Since t_j−1 ≤ a, (2) implies simultaneously for every j

    max(S_j + t_j − a − 2, 0)² ≤ 2 Σ_{odd p} (e_p²−1)(log p)² + o(a²).

In particular, if some row has cost at least (1/2+η)a for fixed η>0,
the repeated rows must have total squared logarithmic weight at least
(2η²−o(1))a². If the sum on the right before the factor two is o(a²),
then t_j ≤ a+1−S_j + o(a) uniformly. Iterating gives S_j ≤
(1−2^(−j))a+o(a) for each fixed j. Thus no fixed number of rows
accounts for all but o(a) of the dyadic cost in that regime.

The argument still permits widely distributed costs or substantial
repeated prime powers. It does not imply a uniform bound on a.

## Verification scope

The linked Lean file proves the arbitrary-list product estimate and
the ABC bound from the cancellation identity, positivity and a prime
cover. It does not yet derive the identity from unitary perfection or
formalise the asymptotics. The standalone command in the fixed quotient
note checked QuotientGap.gap and QuotientGap.cut_gap on Lean 4.34.1
using only propext, Classical.choice and Quot.sound. Run
`python3 -B experiments/h2_cut_check.py` for direct integer checks at
all 28 positive integral cutoffs in the five known examples, including
five cutoffs with I > 1 in the largest example.
