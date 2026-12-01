# Three charged unary paths at direct seed 17

Fix three positive odd anchors. Each path takes prime values above
its anchor and follows steps \(x\mapsto2^u m x-1\), with \(u\ge1\)
and positive odd \(m\). Suppose the product of the odd step
multipliers over all three paths divides 289. Then there are only
finitely many solutions of
\[
17 P_1P_2P_3=2^a+1
\]
with endpoints of these paths. In particular there are only finitely
many unitary perfect numbers at binary transfers 289 and 4,913 with
at most three unary seed arms, allowing repeated outputs on interior
rows.

## The weighted residue sieve

The [charged layer count](erdos1052-charged-layer-count.md) reduces
an infinite family to \(a=4m\) for growing odd primes \(m\), with
all three roots growing. Indeed 17 fixes the two-part of \(a\) at
4, and 17 times the product of bounded roots must equal the first
Fermat factor 17, leaving no bounded root. Each growing root has
order \(8m\) for 2, and is \(1\bmod16\) by quadratic reciprocity.

Write \(P=2^S Mx-V\) as in the
[weighted two-root certificate](erdos1052-charged-two-root-prefix.md).
At reverse position \(j\), let \(M_j\) be the product of the odd
multipliers crossed so far. The marker adds \(2^jM_j\) to the
shift. Since all odd multipliers here are \(1\bmod16\), the first
four bits of the shift are the first four marker indicators, and
are ones. The full shifts obey \(17V_1V_2V_3\equiv-1\) at each
fixed precision in a sufficiently large member of the family. The
three new marker indicators have fixed parity at each successive
bit, since the current shifts and every marker weight are odd.

Track each path's residue mask at its last marker. Moving backward
across a marked step of gap \(g\) with multiplier \(m\) imposes
\(2^g m r_{\mathrm{earlier}}=r_{\mathrm{current}}+1\) modulo every
auxiliary prime. When this prime divides \(m\), the current mask
must contain \(-1\) and the preceding mask admits every nonzero
residue. Otherwise one can invert the coefficient. At any inspected
position the actual earlier prime tends to infinity, so zero can
be excluded and the inspected position is strictly above the anchor.

To couple the three paths, recover the endpoint residue from the
earlier mask at the last marker \(j\) as
\[
P\equiv 2^jM_j r_{\mathrm{earlier}}-
       (V_{\mathrm{seen}}-2^jM_j)\pmod\ell .
\]
The exact subtraction matters: earlier weighted contributions can
carry above bit \(j\). Taking the shift modulo \(2^j\) would not
preserve the odd residues. The verifier checks the reconstruction
on the prime path \(53,211,14347\), where the earlier prefix is 69
at marker 4.

The [coupled pure-root certificate](erdos1052-three-root-coupled.md)
computes the quotient residues of \((2^{4m}+1)/17\) in terms of
\(m\) modulo a period for each auxiliary prime. Here the admissible
classes of \(m\) are carried on the least common multiple of the
periods and intersected across the restrictive tests. These are
necessary tests even though each arm's residue masks for different
primes are independent. The marker search enumerates odd multipliers
subject to the total budget, leaving some budget available for
unseen edges if needed.

The [exact replay](erdos1052-three-charged-prefix.py) uses the
auxiliary primes through 43. Run
`python3 erdos1052-three-charged-prefix.py` in this directory.

| Odd step budget | First zero precision | Peak states |
| ---: | ---: | ---: |
| 17 | 136 | 12,420 |
| 289 | 150 | 91,347 |

## Application to binary transfers 289 and 4,913

At total transfer \(T=289\) or \(T=4913\), the binary simple
abundance is \((T/2^{\lfloor\log_2 T\rfloor})/(1+2^{-a})<4/3\).
The binary group cannot supply 3,
because it would be a simple row and its abundance alone would
reach \(4/3\). Thus \(a\) is even and every simple seed root is
\(1\bmod3\). The direct repeated part \(D_0\) of \(2^a+1\) is
then \(2\bmod3\), hence a nontrivial power of 17.

In the three-arm case each arm is a charged path from anchor 1,
including the terminal's odd output as the first multiplier if
needed. The total odd step multiplier divides \(T/D_0\).
An infinite family must have \(D_0\) times the product of bounded
roots equal to the first Fermat factor 17, by the charged layer
count and the order of 2 modulo 17. Therefore it requires
\(D_0=17\) and all three roots growing, excluded by the
certificate. Fewer arms are covered by the
[charged single-root result](erdos1052-charged-root-factorization.md)
and the [two-arm certificate](erdos1052-charged-two-root-prefix.md).
At fixed transfer, bounded binary exponent gives only finitely
many full solutions by the
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).
