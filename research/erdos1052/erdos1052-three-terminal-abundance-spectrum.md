# The abundance spectrum of pure forests with at most three terminals

A pure simple forest is a set \(F\) of distinct odd primes, possibly
infinite, such that every odd prime factor of \(p+1\), for \(p\in F\),
belongs to \(F\), and every prime is supplied at most once counting
multiplicity. A terminal is a row whose successor is a power of two.
Let \(\mathscr A_3\) be the set of numbers
\[
  \mathcal A(F)=\prod_{p\in F}(1+1/p)
\]
for such forests with at most three terminals. Branching is allowed.

Then \(\mathscr A_3\) is compact and has Hausdorff dimension less than
\(24/25\). In particular it has measure zero and contains no interval.
A finite congruence calculation supplies the dimension bound.

## Counting chains by their binary digits

Above a fixed prime \(p\), a pure unary chain has successive parents
\(p_{j+1}=2^{c_j}p_j-1\), where \(c_j\ge1\) and \(p_0=p\).
Write the \(j\)-th step as \(c_j-1\) zero digits followed by a one.
For any finite word \(d_1,\ldots,d_n\), its integer state is obtained
by starting at \(x_0=p\) and iterating \(x_i=2x_{i-1}-d_i\).
At each one digit the state is an actual prime in the chain.
If these new primes all exceed 13, each state at a one digit
is coprime to \(M=3\cdot5\cdot7\cdot11\cdot13=15015\).

For a starting residue \(r\bmod M\), let \(w_n(r)\) count length
\(n\) words satisfying that necessary residue condition. Exactly,
\[
 w_0(r)=1,\qquad
 w_{n+1}(r)=w_n(2r\bmod M)
  +[\,\gcd(2r-1,M)=1\,]w_n((2r-1)\bmod M).
\]
The [exact replay](erdos1052-three-terminal-abundance-spectrum.py)
computes
\[
 \max_r w_{256}(r)=1339633389047985309182030=:W,
 \qquad W^{25}<2^{8\cdot256}.
\]
Thus from any starting state at most \(W^j\) prefixes of length
\(256j\) are possible. Their associated binary reals
\(u=\sum_{i\ge1}d_i2^{-i}\) lie in at most \(W^j\) intervals of
length \(2^{-256j}\). Finite chains use trailing zeros. This cover
gives upper box dimension at most \(\log_2W/256<8/25\).

The extension of the forest above \(p\) multiplies the abundance by
\(p/(p-u)\). In fact after \(n\) digits,
\(2^{-n}x_n=p-\sum_{i\le n}d_i2^{-i}\), and each actual step
contributes \(2^{c_j}p_j/p_{j+1}\) to the abundance product.
Trailing zero digits leave the quotient unchanged. Taking the
limit proves the formula for an infinite chain too.

## Arbitrary branching with at most three terminals

A prefix on the primes at most \(X\) is downward closed. If it is
nonempty, the sum of \(k_p-1\) over all vertices with at least two
children, where \(k_p\) counts the children of \(p\), equals the
number of terminals minus the number of roots. This follows by
counting its edges in two ways. It is at most two. The same
bound on all finite prefixes proves that an infinite forest
has at most two branching vertices.

For any forest choose a finite cutoff above its branching
vertices and terminals, and above 13. The remaining forest is
an extension of the prefix by at most three disjoint unary
chains, one above each prefix root that has an extension.
For each fixed prefix, its abundance times the product of the
at most three factors \(p/(p-u)\) is a Lipschitz function of the
binary reals on \([0,1]^3\). The simultaneous block covers give
Hausdorff dimension at most \(3\log_2W/256<24/25\).
There are countably many finite prefixes, so this is also a
bound for \(\mathscr A_3\).

For compactness, take a diagonal subsequence of any sequence
of forests so that membership of each fixed prime stabilises.
The limit retains downward closure and the capacity-one
condition. It has at most three terminals, because any four
terminals in the limit would eventually all occur in a member
of the sequence. Every vertex has a terminal descendant since
its downward paths strictly decrease. On an upward path,
successive values satisfy \(p'-1\ge2(p-1)\), so the log
abundance above \(X\) along one path is at most \(2/(X-1)\).
The at most three terminal paths cover the forest. Thus the
log abundance tail is uniformly at most \(6/(X-1)\), and the
abundances converge to that of the limiting forest. This
proves compactness.

## Consequence for transfer mantissas

Erase every charged binary simple row and its simple
ancestors. The remainder is pure. If \(S\) is the support of
the indirect transfer, \(R=\min S\) and \(M_S=\sum_{q\in S}1/q\),
every erased row is greater than \(R\). The
[indirect-support tail estimate](erdos1052-binary-transfer-support-tail.md)
therefore bounds the difference in log abundance by
\(O(e^{2M_S}/\log(3+R))\).

If the remainder has at most three terminals, and that
erasure bound tends to zero as \(a\to\infty\), the numerical
transfer mantissa \(D/2^{\lfloor\log_2D\rfloor}\) tends in
distance to \(\mathscr A_3\). Here the binary abundance and
the mantissa differ by only the factor \(1+2^{-a}\).
When there is no indirect transfer the erasure error is zero.

This rules out a density-one set of numerical mantissas
in this regime. Precisely, for any \(\epsilon>0\), compactness
and measure zero give a finite interval cover of
\(\mathscr A_3\cap[1,2]\) of total length below \(\epsilon\),
with room for a sufficiently small neighbourhood of that
intersection. In each sufficiently large dyadic interval,
the proportion of odd integers whose mantissas land in the
cover is at most \(\epsilon+o(1)\). A finite cover of the
whole compact spectrum, restricted to a neighbourhood of
\([1,2]\), gives the same conclusion for candidates
approaching an endpoint from either side. The estimate
leaves forests with more terminals outside this argument.
