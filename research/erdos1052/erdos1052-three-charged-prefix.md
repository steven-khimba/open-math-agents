# Three charged unary paths at direct seed 17

Fix three positive odd anchors. Each path takes prime values above
its anchor and follows steps \(x\mapsto2^u m x-1\), with \(u\ge1\)
and positive odd \(m\). Suppose the product of the odd step
multipliers over all three paths divides 289. Then there are only
finitely many solutions of
\[
17 P_1P_2P_3=2^a+1
\]
with endpoints of these paths. Combining the prefix result with
abundance gaps also gives finiteness of unitary perfect numbers at
each binary transfer \(17^e\) for \(2\le e\le7\) with at most three
unary seed arms, allowing repeated outputs on interior rows.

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

## Visible returns and abundance gaps at larger powers of 17

Consider total transfer \(T=17^e\) with \(e\ge4\), and an infinite
three-arm family whose direct part \(D_0\) is nontrivial. The same
charged layer reduction gives \(D_0=17\) and all three roots growing.
If the product of multipliers visible before reverse bit 150 divided
289, their state would survive the exact budget-289 certificate,
regardless of multipliers farther down the paths. This contradiction
forces at least three units of 17 to be spent at visible rows.

Delete each of those rows and its simple ancestors. Each deleted
prime tends to infinity, since it is at bounded reverse dyadic cost
from a growing root and the total odd step product is bounded. The
number of deleted rows is bounded by the fixed precision, so their
abundance tends to 1. The retained forest is closed under simple
children and supplies at most \(e-4\) more units at 17: one was direct
and at least three were deleted. Its abundance tends strictly from
below to \(W=17^e/2^{\lfloor\log_2(17^e)\rfloor}\).

The replay checks that \([W-2^{-j},W)\) contains no forest with that
remaining charge budget, using the
[charged forest gap search](erdos1052-semiprime-three-intervals.py).

| \(e\) | Total transfer | Remaining budget | \(j\) | States |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 83,521 | 0 | 12 | 21 |
| 5 | 1,419,857 | 1 | 24 | 321 |
| 6 | 24,137,569 | 2 | 52 | 29,933 |
| 7 | 410,338,673 | 3 | 52 | 12,846 |

This gives finiteness in all four cases with nontrivial direct part.
For two rather than three arms the same deletion argument works:
the [two-root certificate](erdos1052-charged-two-root-prefix.md)
at direct seed 17 and budget 289 already forces those three observed
units below reverse bit 72. At most one growing root reduces to the
charged single-root result.
For 83,521 it covers every solution with at most three unary seed
arms: its mantissa is below \(4/3\), so the no-simple-3 argument
above forces the direct part to be nontrivial.

## The unit-direct cases for higher powers of 17

For \(e=5,6,7\) the direct part can a priori be one. If \(a\) is
even, the three-root product is \(2\bmod3\), and some seed root
\(P\) is \(2\bmod3\). This root is \(1\bmod4\) because the order
of 2 modulo \(P\) has two-part at least four. Thus its last step
has cost one and is \(P=2\cdot17^j x-1\). Here \(x\equiv0\bmod3\),
so \(x=3\): it cannot be the initial anchor 1. This root is
bounded, since \(j\le e\). In an infinite family with three
roots, the charged layer count makes it the fixed Fermat factor
\(2^b+1\). For \(j>0\) this would give
\(2^{b-1}\equiv-1\pmod{17}\) and hence \(b-1\equiv4\pmod8\),
which is impossible for a power of two \(b\). Thus \(P=5\) and
the simple rows 5 and 3 supply abundance \(8/5\), greater than
the binary mantissa at each of these three transfers.

If \(a\) is odd, seed root 3 is fixed and its successor has no
odd output. The other two roots obey \(3PQ=2^a+1\). The replay
checks the [weighted two-root verifier](erdos1052-charged-two-root-prefix.md)
at seed 3 and budget \(17^5\), with zero states at 91 bits and
peak 55,652. Thus the case \(e=5\) is excluded. For \(e=6,7\),
the same certificate forces at least six units of 17 to appear
before reverse bit 91 in the two growing arms. Deleting those
charged rows and their simple ancestors has vanishing abundance
cost and leaves at most \(e-6\) returns. The root 3 stays in that
forest. The gaps in the table allow even the larger budget
\(e-4\), and so exclude both cases. When there are at most two
roots and the direct part is one, the same mod-3 arguments force
a bounded root, leaving at most one growing charged path.
