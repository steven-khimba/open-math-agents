# A pure path to a Mersenne prime cannot start at a large proper power

Consider a path of odd prime powers with distinct bases, read upwards
from X=2^t−1 by maps y↦2^g y−1, 1≤g≤8. If its top is p^e with
e≥2, then t and p^e are bounded absolutely.

This claim uses [the short path estimate](PathPrices.md#short-paths-above-nearly-pure-powers-of-two)
and thus the finite path bound, the base-2 Artin density input and
the Dedekind zeta ERH input to dense divisibility. It avoids abc.

Indeed the cost s above X is o(t) for t tending to infinity and
is bounded for bounded t by the path height estimate. Hence

    p^e = 2^T−C,        T=t+s,       1≤C<2^(s+1).

Suppose t tends to infinity. First e is bounded. Use the
[two-logarithm estimate, Theorem 4, pp. 4–5](https://irma.math.unistra.fr/~bugeaud/travaux/BBMshortDEF.pdf#page=4)
with α₁=p, α₂=2, b₁=e, b₂=T. The positive rationals are
multiplicatively independent. With natural logs the parameter
b' is e+T/ln p=O(e), because e ln p∼T ln 2. Thus

    −O((ln(2e))² ln p) ≤ ln |T ln 2−e ln p|
                        ≤ −(1−o(1)) e ln p.

For the upper bound use ln(1+C/p^e)≤C/p^e and ln C=o(T).
It follows that e≪(ln(2e))², as claimed.

Fix e on a subsequence and write T=ej+r with fixed 0≤r<e.
Set α=2^(r/e) and Q=2^j. Subtracting e-th powers gives

    0 < α−p/Q ≪ C/Q^e = Q^(−e+o(1)).

If r=0 this contradicts the integer gap 1/Q. Otherwise α is
irrational by the 2-adic valuation of a putative rational e-th
root. Apply [Ridout's theorem, statement named ridout](https://math.mit.edu/~drew/abc-lean/)
with S={2} and ε=1/2. The rational p/Q is reduced and has height
comparable to Q. Its approximation error times the 2-adic
absolute values of the numerator and denominator is at most
Q^(−e−1+o(1)), strictly below the height to power −5/2 eventually.
This contradicts finiteness of the exceptions.

The classical approximation argument can also be replaced by
rational abc on p^e+C=2^T, since the log radical is at most
(T/e+o(T)) ln 2 and the three terms have no common divisor.
