# Large children in both Aurifeuillean packets

Fix an R1 core \(q^e\). If a sequence of witnesses has an ordinary
prime divisor \(\ell\mid m=a/2\) tending to infinity, each of the
two inherited Aurifeuillean packets has an ordinary child of a
seed root of size \(\exp(\Omega(\sqrt{\ell\log\ell}))\). The
seed in either packet can be composite. The constants can
depend on the fixed core.

Remove all seed roots in one of the packets. Let \(D\) be the
product of their ordinary children, \(T\) their descendant forest,
\(\beta\) the sum of shift 2-valuations in \(T\), and \(J\) its
total charge. Unique supply gives the exact identity

\[
 D \prod_{v\in T}(1+1/v) = 2^\beta q^J.
\]

The fixed pair \(\{3,5\}\) supplies gain \(8/5\) outside \(T\),
so \(\beta<\log_2(5D/4)-J\log_2 q\). At most \(J\le e\) leaves
have positive charge. A neutral leaf is \(2^b-1\) for an odd
prime \(b\), since 3 is unavailable. Distinct leaves have distinct
exponents. If there are \(\lambda\) neutral leaves and \(N\)
descendants, summing the increasing odd exponent lower bounds gives
\(N+\lambda(\lambda+1)\le\beta\). Since the exponents are
prime, the prime number theorem strengthens their total cost to
\(\Omega(\lambda^2\log(\lambda+2))\). Each ordinary child of an
original root has a disjoint descendant leaf. Thus the number of
children whose product is \(D\) is at most \(e+\lambda\).

Write \(S\) for the packet seed, \(R\) for the number of its
roots, and \(J_{\mathrm{root}}\) for their total charge. Every
root has order \(4\ell\) for base 2 and hence is at least
\(4\ell+1\). Also \(\log_2 S=\ell+O(1)\). Consequently
\(R=O(\ell/\log\ell)\). Multiplying just the root shifts gives

\[
 D = \frac{S\prod_{r\mid S}(1+1/r)}{2^R q^{J_{\mathrm{root}}}}.
\]

Since \(J_{\mathrm{root}}\le e\), this makes \(\log_2 D
=\ell+O(\ell/\log\ell)\). In particular \(\beta=O(\ell)\),
so there are \(O(\sqrt{\ell/\log\ell})\) ordinary children.
One of them has logarithm at least \(\log D\) divided by that
number, proving the stated growth.

The [Lean and arithmetic replay](../scouting/r1-descendant-compression.zip)
checks the discrete leaf-cost and forest-degree inequalities.
The asymptotic prime counting step and its application above
are mathematical arguments.
