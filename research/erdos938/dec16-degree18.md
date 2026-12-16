# Composite cover degree 18 is excluded

## Result and precise scope

Assume the homogeneous binary radical hypothesis used in
[`covers.md`](covers.md). On the actual (D=23) Pell conic, no fixed
algebraic intruder component has minimal degree (n=18). This is a
conditional fixed-branch result, not a uniform statement about witnesses
which vary outside every fixed algebraic relation, and it does not prove
consecutiveness or solve Erdős 938.

The new LTS reduction numbered 2619917 describes the relevant two-square
branch by (u^2v^3+2=t^2), with (t) odd, squarefree (v\equiv7\pmod8),
and (3\nmid v), plus the exact `noIntervening` obligation. The work here is
inside its (v=23) subfamily. Since (23\equiv7\pmod8) and (3\nmid23),
those new congruences are already saturated and do not further prune these
cover factors. The varying `noIntervening` condition remains outside this
fixed-component calculation.

## Exhaustive residual calculation

The unit-root theorem in [`outside.md`](outside.md) applies at (n=18).
After the existing (d=0,2) exclusions, all possible odd-part degrees are
(d=4,6,\ldots,24). The complete residual counts over
(\mathbf F_{23}) are

\[
\begin{array}{c|rrrrrrrrrrr}
d&4&6&8&10&12&14&16&18&20&22&24\\ \hline
\#&4&2&2&0&6&0&2&2&0&0&1.
\end{array}
\]

The exact data are in [`dec16-degree18-residual.log`](dec16-degree18-residual.log).
[`dec16-degree18.py`](dec16-degree18.py) independently verifies degrees,
coprimality, both coefficient gaps, support periods and all lift ranks.
[`dec16-degree18-independent-lift.log`](dec16-degree18-independent-lift.log)
is a separate assembly and rank computation with the same classification.

## Affine pruning is exact

The centre search uses the final two free reciprocal coefficients rather
than enumerating all (23^2) choices. Write (A=A_0+E), where (E) begins
in degree (j_1) and (A_0(0)=1). If (A^pB^q=1), then below degree
(2j_1)

\[
B=A^{-p/q}=A_0^{-p/q}\left(1-\frac pq\frac E{A_0}\right)
 \pmod {Z^{2j_1}}.
\]

This follows from uniqueness of the formal (q)-th root because
(q\in\{2,3\}) is invertible modulo (23). Hence all initial reversal
residuals are jointly affine in the two coefficients. The engine solves the
resulting finite-field system exactly, retains every solution when its rank
drops, and subjects every survivor to the unchanged full multiplication and
gap test. [`dec16-affine-pruning-check.py`](dec16-affine-pruning-check.py)
made 25,392 direct-versus-affine comparisons. The pruned engine also
reproduced the complete degree-14 and degree-16 pair sets exactly.

## Eliminating the 19 residual pairs

- Four reciprocal (d=4) pairs have full lift rank (34/34). Reversal
  therefore lifts exactly and would force (18\mid m_0), impossible because
  the Pell index (m_0) is odd.
- Eleven full-rank pairs have residual periods (2,3,6,9), or (24).
  Root-of-unity substitution and lifting uniqueness force the exact support
  to have a nontrivial gcd, contradicting minimal parametrisation.
- Four pairs have full homogeneous rank but inconsistent augmented rank:
  two (30/30) systems augment to (31), and two (28/28) systems augment
  to (29). To account for ramification, let (pi=\sqrt{23}). The baseline
  gap error is divisible by (pi^2=23). At order (pi), full homogeneous
  rank forces the coefficient correction to vanish. Dividing the remaining
  equation by (pi^2) and reducing gives the displayed inconsistent
  augmented system. Thus these pairs have no (23)-adic lift.

These three cases exhaust all 19 pairs, proving the stated degree-18
exclusion.

## Reproduction

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938_residual
/tmp/e938_residual 18 > /tmp/degree18.log
python3 dec16-affine-pruning-check.py
python3 dec16-degree18.py
```
