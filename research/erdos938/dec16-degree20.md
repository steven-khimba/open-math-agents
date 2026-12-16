# Minimal degree 20 is excluded on the \(D=23\) Pell conic

Assume the homogeneous binary radical hypothesis in [covers.md](covers.md). This calculation concerns fixed algebraic components of intervening powerful integers. The [unit-root theorem](outside.md) applies at \(n=20\). Hence the reduction is an exhaustive reciprocity and coefficient-gap search over \(\mathbf F_{23}\) for each even odd-part degree \(4\le d\le26\).

For \(d=4\), the [ramified check](dec16-even-quartic-sweep.md) excludes two imprimitive candidates and two singular candidates that have no lift modulo \(\pi^3\), where \(\pi=\sqrt{23}\). The [degree-20 audit](dec16-degree20-audit.log) records the remaining completed cases, using the same homogeneous lifting Jacobian as the degree-18 proof. In particular all \(d=8,16,20\) candidates have full rank and support period with a nontrivial common divisor with 20. Exact root-of-unity symmetry follows by lifting uniqueness. The cases \(d=6,10,12,14,18,22,24,26\) have no residual candidate.

The twelve residual cases are exhausted. The four quartic candidates and ten higher-degree candidates are excluded by the checks above. Thus no fixed algebraic intruder branch on this Pell conic has minimal degree 20 under the stated hypothesis. The unbounded degree question and arbitrary intervening powerful integers outside all fixed algebraic components remain open.

## Replay

From this directory:

~~~sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938-degree20
python3 -B dec16-quartic-ramified.py /tmp/e938-degree20
for d in 6 8 10 12 14 16 18 20 22 24 26; do /tmp/e938-degree20 20 "$d"; done
python3 -B dec16-degree20-check.py
~~~

The scanner's affine and quadratic pruning keeps every solution of the early reciprocity equations and then verifies each full residual candidate against both gaps by direct multiplication. The checker reads the saved scan outputs and audits their counts and lifts. An active output with suffix .pending is excluded from that audit.
