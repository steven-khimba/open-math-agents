# The quartic odd part at degrees 20 and 22

Under the same homogeneous binary radical hypothesis and 23-adic unit-root gate as the [degree-16 exclusion](dec16-degree16.md), minimal fixed algebraic covers of degrees 20 and 22 in the D=23 Pell family cannot have odd-part degree 4. Other odd-part degrees at 20 and 22 remain open.

At degree 22 the reciprocal residual enumeration finds no candidate at all. At degree 20 it finds four. In two cases the gap Jacobian has full column rank and the reduced factors both use only even powers. The exact factors inherit this symmetry by lifting uniqueness, so the cover is imprimitive. The other two cases have Jacobian rank 36 in 38 unknowns. Their first inhomogeneous rational-prime lift is inconsistent, but this alone leaves open a correction at the ramified uniformiser.

Put pi = sqrt(23) and write potential lifts as F + pi U + pi^2 V and D + pi S + pi^2 T, with F and D the integer representatives of the residual factors. In the gap positions the residual error is a multiple of pi^2. The order-pi equations therefore require (U,S) to belong to the Jacobian kernel modulo pi. For each of its 23^2 elements, the order-pi^2 equations have the same linear Jacobian in (V,T), with additional known quadratic term U^2 D^3 + 6 F U D^2 S + 3 F^2 D S^2. The integer difference of the original gap from its target is divided by 23 before reduction. A representative of the order-pi Jacobian term that vanishes modulo 23 contributes only from order pi^3 onwards.

For both singular residual pairs every kernel vector yields an inconsistent order-pi^2 equation. The checker uses a computed basis of the left nullspace to test its image condition. This rules out a lift modulo pi^3 and therefore a characteristic-zero branch.

## Reproduction

From this directory, build and run the complete residual enumeration in the quartic case, then run the ramified check.

```sh
clang++ -O3 -std=c++17 -Wall -Wextra dec16-residual.cpp -o /tmp/e938-quartic
/tmp/e938-quartic 22 4
python3 -B dec16-quartic-ramified.py /tmp/e938-quartic
```

The [first-pass sweep](dec16-even-quartic-sweep.log) marks the two singular degree-20 cases open at the linear stage. The [ramified replay](dec16-quartic-ramified.log) resolves both. These finite checks give no uniform classification over all degrees.
