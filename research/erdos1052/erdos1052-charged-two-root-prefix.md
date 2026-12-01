# Reverse-prefix certificates for two charged unary arms

For fixed binary transfer \(D\) in
\[
 \{25,125,625,289,4913\},
\]
there are only finitely many unitary perfect numbers whose binary
forest has at most two simple seed roots and whose arms are unary.
Here unary means each interior row has one simple child. Repeated
odd factors can occur at arbitrary rows, including interior rows.
The cases \(125,625,289,4913\) are above the existing elementary
[transfer cutoff of 113](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest).

## Reduction to a direct Fermat factor

Fix a total transfer \(D\) from the list. Write \(D_0\mid D\) for
the repeated part of the binary seed itself. The rest of the seed
is the product of its simple prime roots. A unary arm begins at the
odd part of its terminal successor, a divisor of \(D\), and reaches
its seed root by steps \(x\mapsto2^u m x-1\) with odd multipliers
\(m\). The product of the multipliers across the two paths divides
\(D/D_0\). This remains true if the terminal's odd part is treated
as its initial anchor and therefore left outside the budget.

If there are no roots, the seed equals \(D_0\), and if there is
one root the [charged one-root argument](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
gives finiteness. With two roots \(P,Q\), their exact equation is
\[
 D_0P Q=2^a+1.
\]
For \(D_0>1\), the [charged factorisation argument](erdos1052-charged-root-factorization.md#two-roots-and-a-fixed-odd-seed-factor)
reduces any infinite family to a direct Fermat factor \(D_0=2^b+1\)
with \(b\) a power of two. For total transfer a power of 5 the only
possible direct Fermat factor is 5, and for a power of 17 it is 17.
Indeed, the order of 2 modulo the respective prime fixes \(b=2\)
or \(b=4\) if the Fermat factor is divisible by that prime. Its
value is then the prime itself.

The case \(D_0=1\) also has a bounded root for the transfers here.
If \(a\) is odd, one prime endpoint is 3. If \(a\) is even,
\(PQ\equiv2\pmod3\) and all seed divisors are \(1\pmod4\) by
their orders for base two. A root \(P\equiv2\pmod3\) is either
its fixed anchor or its final edge has cost one and is
\(P=2m p-1\). Every possible \(m\) is coprime to 3, so
\(p\equiv0\pmod3\). If the predecessor is prime it is 3, and
if it is the initial anchor it is fixed. Since \(m\mid D\), this
bounds the endpoint in every case. The charged one-root argument
then finishes the unit-factor case as well.

## Weighted reverse markers

It remains to consider roots with direct factor \(D_0=5\) or 17.
In an infinite family both root values grow, since a bounded root
would give a charged one-root equation with a fixed multiplier.
Their total dyadic costs \(S,T\) also grow because their anchors
and total odd multipliers range over bounded sets.

For one path write \(P=2^S Mx-V\), where \(M\) is the product
of its odd edge multipliers and \(x\) its anchor. In the reverse
shift \(V\), the root has a marker at position zero of weight one.
Each further marker, at the cumulative reverse cost of an earlier
prime vertex, contributes \(w2^j\), where \(j\) is its position
and \(w\) is the product of odd multipliers crossed so far. Thus
a reverse edge of cost \(g\) and odd multiplier \(m\) multiplies
the marker weight by \(m\) at the earlier marker and at all
subsequent earlier markers. The initial anchor itself has no marker.

Write \(W\) for the other shift. At any fixed precision \(N\), all
sufficiently large members of an infinite family satisfy
\[
 D_0VW\equiv1\pmod{2^N}.
\]
Here \(S,T,a\) eventually exceed \(N\). Every prime vertex at a
reverse position below \(N\) exceeds the auxiliary primes used in
the sieve: the root is at most \(D 2^N\) times that vertex. Thus
zero residues can be discarded within this fixed window, including
on paths from nonprime anchors, since the anchor is outside the
window.

At a marker store the possible nonzero residues of its prime at
each sieve prime \(\ell\). A reverse edge of cost \(g\) and odd
multiplier \(m\) maps current residue \(r\) to
\((r+1)2^{-g}m^{-1}\) when \(\ell\nmid m\). If \(\ell\mid m\),
the current mask must contain \(-1\), and every nonzero predecessor
is then admitted. These are necessary tests. Residue masks for
different primes need not represent a common choice for the sieve
to be valid as an upper bound.

At bit position \(j\ge1\), let \(V,W\) be the accumulated marker
sums. They are both odd, and the added marker coefficients are odd.
Thus the bit \(((D_0VW-1)\mathbin{\mathrm{div}} 2^j)\bmod2\)
fixes the exclusive-or of the two new marker indicators. Checking
that parity suffices at this bit because the cross term is a multiple
of \(2^{2j}\). Prior weighted contributions can already reach the
current bit, so the verifier computes the parity from the entire
accumulated sums. It tests every allowed odd multiplier at a new
marker, sharing the divisor budget \(D/D_0\) across the two paths.
There is no requirement to spend the whole budget in the inspected
window. In particular any charge outside the window, or included in
the terminal anchor, is covered.

## Finite certificates

The [portable verifier](erdos1052-charged-two-root-prefix.py) starts
with both roots at marker zero and uses the nonzero residues at
each prime through 97. It gives the following exact state counts.

| Total transfer \(D\) | Direct factor \(D_0\) | Odd step budget | First zero precision | Peak states |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 5 | 5 | 49 | 122 |
| 125 | 5 | 25 | 64 | 1516 |
| 625 | 5 | 125 | 77 | 11882 |
| 289 | 17 | 17 | 72 | 294 |
| 4913 | 17 | 289 | 72 | 1300 |

An infinite family would contribute a state to its corresponding
certificate, contradicting rejection. Hence its binary exponent is
bounded. Bounded transfer fixes finitely many residual groups by
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite),
and bounded binary exponent already gives finitely many full
solutions. The argument still requires at most two seed roots and
unary arms. It puts no bound on where the repeated transfer is spent
along either arm.
