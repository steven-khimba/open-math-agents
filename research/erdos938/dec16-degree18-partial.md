# Degree 18 partial scan (superseded)

The completed calculation is now in [`dec16-degree18.md`](dec16-degree18.md).
This file records the earlier bounded intermediate scan.

Under the same homogeneous binary radical hypothesis and fixed-branch scope
as the degree-14 and degree-16 notes, the rigorous unit-root gate applies at
(n=18). The possible even odd-part degrees are (4,6,\ldots,24).

The exact residual search is complete for

\[
 d\in\{4,6,8,10,18,20,22,24\}.
\]

It found eleven pairs. Exact gap checks and linearised lift ranks classify
them as follows:

- four (d=4) pairs are reciprocal with full rank (34/34); lifting
  uniqueness forces exact reflection, which is impossible at even degree
  because it would force (18\mid m_0) while the Pell index (m_0) is odd;
- seven further pairs have exact residual periods (3,2,9), or (24), and
  full lift rank, forcing nontrivial exponent gcd and contradicting minimality;
- (d=10,20,22) have no residual pairs.

Thus all branches in these eight odd-part degrees are excluded. The scan is
not complete for (d=12,14,16), so degree 18 itself is not yet excluded.

## Exact computational boundary

For degree (n), the current recurrence enumerates approximately
(23^r) candidates per reversal sign, where

\[
 r\le \frac12\min(d,2n-3d/2)+O(1).
\]

The worst case occurs near (d=4n/5), giving time
(\operatorname{poly}(n)23^{2n/5+O(1)}) and linear memory. It is therefore a
finite-degree method, not a uniform composite-degree argument.

At (n=18), the unresolved centre (d=14) has seven free reciprocal
coefficients for each sign: (2\cdot23^7=6,809,650,894) raw candidates.
The flanking cases (d=12,16) have six free coefficients in their largest
sign class. This exact exponential boundary is why the partial scan was
stopped rather than presented as a degree-18 theorem.

Reproduce the completed cases with at most two concurrent workers:

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938_residual
for d in 4 6 8 10 18 20 22 24; do /tmp/e938_residual 18 "$d"; done
python3 dec16-degree18-partial.py
```

The canonical data and checker output are in
[`dec16-degree18-partial.log`](dec16-degree18-partial.log) and
[`dec16-degree18-partial-check.log`](dec16-degree18-partial-check.log).
