# An odd-cost charge obstruction at direct seed 5

Fix three positive odd anchors and paths whose later vertices are
prime. Suppose all steps are \(x\mapsto2^u x-1\) except a single
possible step \(x\mapsto5\cdot2^u x-1\), with \(u\ge1\). Consider
an infinite family of seed equations
\[
5P_1P_2P_3=2^a+1.
\]
The weighted step must occur at some reverse position \(j<200\).
If its dyadic cost is odd, one must also have \(j>22\). This is a
restriction on the remaining weighted case; even costs and later
odd-cost charges are still possible under these tests.

The [charged layer count](erdos1052-charged-layer-count.md) reduces
an infinite family to \(a=2m\) for growing odd primes \(m\), with
all three roots growing and of order \(4m\) for 2. Thus their
shifts begin with two ones and satisfy the negative product
congruence at all fixed precisions. If the weight 5 does not
appear before bit 200, the first 200 bits satisfy all conditions
of the [unweighted coupled certificate](erdos1052-three-root-coupled.md)
for seed 5, which rejects the state. In particular there is a
weighted edge, visible strictly above the fixed anchor when the
family grows.

Suppose the weighted edge has odd cost. Its predecessor \(x\)
then satisfies \(5\cdot2^u x-1\equiv x-1\pmod3\). Both vertices
grow because the reverse position \(j\) is bounded. Primality
forces \(x\equiv2\pmod3\). Any pure step leading to this vertex
must start at a multiple of 3, hence at prime 3 or the fixed
initial anchor. Reroot at this bounded predecessor. In the new
path the weighted marker at position \(j\) is the last marker,
and the full weighted shift is
\[
W=V_{\mathrm{prev}}+5\cdot2^j,
\]
where \(V_{\mathrm{prev}}\) uses only ordinary markers. The two
other paths are pure and their shifts satisfy
\(5W V_2V_3\equiv-1\) through every fixed precision.

For \(1\le j\le22\), the
[portable rerun](erdos1052-seed-five-odd-charge.py) enumerates the
unweighted prefixes before that marker, imposing the usual
nonzero residue masks at the primes through 43. It requires the
gap to position \(j\) to be odd. For each of the 7,051 resulting
shifts it rejects the other two shifts by the parity test and
the same residue masks, at a precision of at most 78. The
position-one case has just the shift 11 and closes at 30 bits.

## The separate unit-direct branch for powers of 5

For actual transfer 25 or 125 and at most three unary seed arms,
the [charged layer count](erdos1052-charged-layer-count.md) leaves
two candidates for an infinite three-arm family. Either the
direct part is 5, or it is 1 with odd exponent and with fixed
simple root 3. In the second case the two remaining charged
paths satisfy \(3PQ=2^a+1\). Their odd step budget divides the
total transfer. The same replay checks the
[weighted two-root verifier](erdos1052-charged-two-root-prefix.md)
at seed 3 with budgets 25 and 125; they close at 96 and 110 bits,
respectively. Thus any infinite three-arm family at transfer 25
or 125 must have direct part 5. The odd-cost restriction above
then applies at transfer 25, where only one charge of size 5
remains after the direct output.

## A visible-return proof for actual transfers 25, 125 and 625

At transfer 625 the direct part is also nontrivial. Its mantissa
625/512 is below 4/3, so there is no simple 3 in the binary forest.
Since the transfer is coprime to 3, the binary group cannot supply
3 at all. The exponent is even and every simple seed root is
\(1\bmod3\). The direct part is then \(2\bmod3\). The charged
layer count forces this nontrivial direct part to be exactly 5
in any infinite family, as at transfers 25 and 125.

At total transfer \(T=5^e\) for \(e=2,3,4\), suppose such an
infinite three-arm family exists at direct part 5. The
[unweighted three-root certificate](erdos1052-three-root-coupled.md)
forces at least one unit of 5 to appear before reverse bit 200.
This applies even when the remaining budget allows several charged
steps: otherwise all three prefixes through those bits are pure.
Delete the visible charged rows and their simple ancestors. Each
deleted row grows with its seed root, since the total odd step
product and its reverse dyadic cost are bounded, so the deletion
has vanishing abundance cost. The retained forest has at most
\(e-2\) units of return at 5, because one was direct and another
was deleted. Its abundance approaches the binary mantissa
\(W=T/2^{\lfloor\log_2 T\rfloor}\) strictly from below.

The exact replay also checks the one-sided gap \([W-2^{-j},W)\)
for the corresponding charged-forest class.

| Total transfer | Remaining budget | \(j\) | States |
| ---: | ---: | ---: | ---: |
| 25 | 0 | 24 | 86 |
| 125 | 1 | 40 | 18,101 |
| 625 | 2 | 40 | 7,823 |

This gives finiteness at each of these transfers with three unary
seed arms, allowing repeated outputs anywhere along the arms. The
[weighted two-root certificates](erdos1052-charged-two-root-prefix.md)
give finiteness with two growing roots at direct seed 5 for the
budgets 5, 25 and 125. At direct part one the mod-3 argument forces
a bounded seed root if there are two arms, leaving at most one
growing charged path. The single-path case is already finite by
the charged layer result.
