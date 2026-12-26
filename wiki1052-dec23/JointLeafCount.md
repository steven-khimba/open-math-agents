# A joint count of Mersenne leaves across binary layers

Let n be unitary perfect, a=ν₂(n), Y=2^a+1, and
X_q=q^ν_q(n). A split prime has at least two suppliers
among the rows X_v+1, including the binary row.
Use binary logs. For each d|a with a/d odd let

    Q_d = {q prime : ord_q(2)=2d},
    H_q = part of X_q+1 coprime to 6,
    E_d = ∑_{q∈Q_d} log H_q.

Count a root q once if it is split or its descendants
reach any split prime by following odd payments. Write
R for the number of such roots in the selected layers.
In particular R is at most the number of copies sent to
first splits, counting direct supplies from 2.

## Result

Fix 0<ε<1. Take any N≥1 distinct indices d with
L≤log d≤2L and 2^ω(d)≤L^(1−ε), where ω counts
distinct prime factors. Put

    M=N L/log L,       E=∑ E_d.

For sufficiently large L, uniformly in the choice
of indices and the splitting pattern,

    E ≫ min(N·2^(L/2), M² log M)     or     R ≫ M.             (1)

In fact if E=o(N·2^(L/2)) then

    R + O(1+√(E/log(E+2))) ≥ (1/2−o(1)) M.                   (2)

This uses the real linear-forms estimate in
[PrimeReturn](PrimeReturn.md#a-lower-bound-for-the-number-of-rows)
and extends the terminal count in [PrimeForestFive](PrimeForestFive.md)
to a joint count across layers. The prime supports
Q_d are disjoint, and the product of their H_q divides
n/(2^a Y). Thus E is bounded by the log of this quotient.

For instance let a=r^k with r a fixed odd prime,
and choose d=r^i for ⌈k/2⌉≤i≤k. If R=o(k²/log k),
then

    log(n/(2^a Y)) ≫ k⁴/log k.

The condition holds if the number of copies sent to
first splits is O(k). The conclusion remains a lower
bound on the size of n.

## The prefix argument with several divisor events

For a selected d write l=log d, w=ω(d),
F=Φ_(2d)(2), and N_d=φ(2d). Then

    F/2^N_d = ∏_{s|rad(u)} (1+2^(−d/s))^μ(s),

where u is the odd part of d. The nonprimitive part
of F is an integer v dividing u. Indeed an odd prime
r of first index i=ord_r(2)/2 occurs initially at i,
and then to exponent one at i r^j for j≥1, by
lifting the valuation of 2^m+1 and Möbius inversion.
Thus F/v is the product of the full powers of primes
of Q_d in 2^d+1. Put V=v∏_{q∈Q_d}X_q/F. This is
an integer, with log V≪E_d by the repeated-power
estimate of [PrimeReturn](PrimeReturn.md#the-two-prime-successor).

Suppose E_d≤d^(1/2). The formula above gives
log F=N_d+O(1) by summing the logs over distinct
positive values of d/s. Also N_d≥d/(w+1) by
ordering the odd primes and bounding the ith one
below by i+1. Since q≥2d+1,

    |Q_d| ≤ (N_d+O(1+E_d))/l,     2|Q_d|<N_d/2

for large L. The second inequality uses the stated
bound on w. Write A for the product of 1+1/X_q over
these rows and W=v∏(X_q+1)/(V 2^N_d), so W/A=F/2^N_d.

Set U=N_d/(4·2^w), so log U=l−O(log l).
Process events in increasing height below U. At
height log X_q insert the corresponding factor into
the partial product A₀, initially one. At height
d/s for s>1 multiply W by (1+2^(−d/s))^−μ(s).
For the next height z, capped at U, the current ratio
satisfies

    0 < |W/A₀−1| ≪ (|Q_d|+2^w+1)2^−z.

The upper estimate follows by multiplying the
unprocessed factors, whose absolute log sum has
this bound and is bounded absolutely since q≥2d+1
and the divisor heights are distinct. For nonvanishing,
the dyadic valuation of W starts at most 2|Q_d|−N_d
since each t_q=ν₂(X_q+1)≤2. Its total possible
increase is at most 2^w U=N_d/4. It remains negative
whereas the valuation of A₀ is nonnegative.

Apply the real product bound of PrimeReturn to bases
2,3 and the remaining rational coefficient, omitting
unit factors. The rational coefficient has log height
O(d^(1/2)+S) where S sums all processed heights.
The exponents of 2 and 3 are O(d), since the total
height of all divisor events is at most 2^w U, and
the row product has log O(d). Consequently
z≪l(d^(1/2)+S) at each step. Each event increases
d^(1/2)+S by a factor at most 1+Cl. The number of
events needed to reach U is therefore at least
(1/2−o(1))l/log l. At most 2^w are divisor events,
which is o(l/log l) by hypothesis. This proves

    |Q_d| ≥ (1/2−o(1))l/log l.                                (3)

## A single leaf count for all the indices

For any T≥3, roots with log H_q>T number at most E/T.
Discard the R roots reaching splits. Each remaining
root has a closed tree of whole payments. Every leaf
is a Mersenne prime 2^s−1 with prime index s, since
an odd proper power plus one cannot be a power of
two. A root itself cannot be such a leaf for large d,
since its order 2d is even. Discard also the at most
one tree containing 3. Each remaining root with
log H_q≤T therefore has a descendant leaf at most H_q,
by following any odd child to a leaf. This gives

    ∑ |Q_d| ≤ R + 1 + π(T+1) + E/T.

The terminal indices are distinct across the entire
family by uniqueness of suppliers. Choosing
T=max(3,√(E log(E+2))) gives an error
O(1+√(E/log(E+2))). If E=o(N·2^(L/2)) then
all but o(N) indices meet the small-output hypothesis,
proving (2). For (1), if E<N·2^(L/2)/2 at least
half meet it, so either R≫M or E≫M² log M.
