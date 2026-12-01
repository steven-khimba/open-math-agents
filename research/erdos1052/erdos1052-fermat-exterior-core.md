# A simple-forest reduction for Fermat residual groups

Let the total binary transfer be \(D=2^b+1\) with \(b\ge8\) a
power of two. The [Fermat transfer theorem](erdos1052-direct-fermat-pure-forest.md)
forces \(a=b\) and an empty binary simple forest. The residual group
has abundance \(2^{b+1}/(2^b+1)\) and dyadic cost \(h=b+1\), so
there are at most \(h\) odd components. Call an odd repeated base
**exterior** here if it is not \(1\bmod 4b\). Every prime divisor
of \(D\) has order \(2b\) for 2 and is \(1\bmod 4b\), since 2 is
a quadratic residue at a prime \(1\bmod 8\).

## Deleting the progression at negligible cost

Delete each repeated prime power with base \(q\equiv1\pmod{4b}\).
Also delete the simple vertices supplying such a base, and the
simple ancestors of those vertices. The retained simple set is
closed under simple children, and its repeated outputs are all
at exterior bases. Denote the retained simple abundance by \(P\)
and the abundance of the exterior repeated powers by \(A_E\).
The deleted abundance \(U\) satisfies
\[
 1\le U\le \exp\!\left(\frac{H_h^2}{4b}+\frac{2}{(4b)^2}\right),
 \qquad H_h=\sum_{j=1}^h \frac1j.
\tag{1}
\]

For each deleted charged simple row choose one of its repeated
receivers in the progression. For a fixed receiver \(q\), the
distinct rows choosing it satisfy \(x\equiv-1\pmod{2q}\). In
increasing order their values are at least \(2qj-1\). By the
[upward path estimate](erdos1052-prime-transfer-spectrum.md#removing-charged-paths),
the log abundance deleted by each path is at most
\(\log((x+1)/(x-1))\le 1/(qj-1)\le1/(j(q-1))\).
Summing over at most \(h\) rows for each receiver bounds these paths
by \(H_h\sum_q1/(q-1)\). Overlap can only decrease the true cost.
The progression similarly bounds the sum by \(H_h/(4b)\), because
the distinct \(q-1\) are positive multiples of \(4b\). Finally the
deleted repeated powers themselves contribute at most
\(\sum_q1/q^2\le 2/(4b)^2\). This proves (1).

Hence
\[
 P=\frac{2}{(1+2^{-b})A_E U}.
\]
For any fixed exterior core (bases and exponents), \(P\) tends to
\(2/A_E\) strictly from below along an unbounded sequence of \(b\).
The retained simple forest supplies each exterior base no more than
its given exponent. Thus a gap just below \(2/A_E\) in the
corresponding charged-forest spectrum bounds \(b\) for that core.
For example, with no exterior core the retained forest is pure and
the [strict pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests)
already gives finiteness.

## Excluding exterior cores \(3^2\) and \(3^3\)

Suppose the only exterior repeated power is \(3^2\). The successor
\(3^2+1=10\) supplies 5, which must be simple because it is outside
the progression and is not one of the repeated bases. This row
remains after deletion: it has no simple children, and its odd
output is 3. Thus 5 is the first row in the retained simple forest
and uses one unit of the total return budget of two at 3. There
are no other repeated receivers in the retained simple forest.

The [exact replay](erdos1052-fermat-exterior-core.py) uses the
existing charged-forest search with first row 5 and at most one
additional unit of return at 3. It proves that the interval
\([9/5-2^{-52},9/5)\) is empty for such forests. With
\(A_E=10/9\), formula (1) puts the retained abundance in that
interval for all sufficiently large \(b\), a contradiction.
Thus only finitely many solutions with Fermat total transfer have
exactly this exterior repeated core. This argument allows arbitrarily
many binary-originating progression bases as \(b\) varies, and
imposes no branching cap in the residual group.

For an explicit threshold, let \(t=\lfloor\log_2 b\rfloor\ge66\).
Then \(H_h\le t+2\), and the main exponent in (1) is at most
\((t+2)^2/2^{t+2}\le68^2/2^{68}<2^{-55}\), since the ratio decreases
as \(t\) increases. The other term of (1) and the correction
\(\log(1+2^{-b})\) together are below \(2^{-55}\). Therefore
\(9/5-P\le(9/5)2^{-54}<2^{-52}\). In particular the exclusion holds
for every \(b\ge2^{66}\).

For exterior core \(3^3\), the successor \(3^3+1=28\) forces simple
7. Its successor has no odd part, so it remains in the retained
forest. There are exactly two possible prefixes through 7: \((7)\)
or \((5,7)\). The former has abundance \(8/7\) and may still supply
three copies of 3. The latter has abundance \(48/35\) and can supply
two more copies of 3, since 5 already supplies one. The same replay
starts from both prefixes and proves the gap
\([27/14-2^{-52},27/14)\) in 107,015 states. Here \(A_E=28/27\),
so the deletion bound gives the same explicit threshold: all
\(b\ge2^{66}\) are excluded for exterior core \(3^3\) as well.
