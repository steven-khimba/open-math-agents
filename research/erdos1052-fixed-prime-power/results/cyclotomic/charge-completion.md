# Exact completion of selected cyclotomic packets

The fixed-core balance has binary exponent \(a\), one repeated odd prime power \(q^e\), and ordinary primes of exponent one. Each ordinary prime has one supplier. The closure of a seed is obtained by taking its ordinary prime divisors and repeatedly taking the ordinary factors of their shifts \(p+1\), with \(q\) treated by its allowable multiplicity. Closures of disjoint seed factors have disjoint ordinary support by supplier uniqueness.

## Matching-charge descent for a divisor of the binary exponent

Let \(A\mid a\) with \(a/A\) odd. Take the ordinary set \(S_A\) belonging to the seed \(2^A+1\), which divides \(2^a+1\). Let \(J_A\) count the factors of \(q\) supplied by this seed and by the shifts of \(S_A\). Let \(C_r\) be the ordinary closure of \(q^r+1\), and let \(j_r\) count the factors of \(q\) supplied in that closure. Suppose
\[
C_r\subseteq C_e,\qquad J_A=r-j_r.
\]
The containment and its required absence of ordinary collisions follow whenever \(r\mid e\) and \(e/r\) is odd, by divisibility of the core seeds. The statement also applies when containment can be shown separately.

Then
\[
N=2^A q^r\prod_{p\in S_A\cup C_r}p
\]
is unitary perfect. Indeed \(S_A\) and \(C_r\) are disjoint, and the two seed-closure equations give
\[
(2^A+1)(q^r+1)\prod_{p\in S_A\cup C_r}(p+1)
=2^u q^{J_A+j_r}\prod_{p\in S_A\cup C_r}p
\]
for an integer \(u\). The abundance of \(N\) is therefore a power of 2. It exceeds 1, and comparison with the original witness gives
\[
\frac{\sigma^*(N)}{N}
\le 2\frac{(1+2^{-A})(1+q^{-r})}{(1+2^{-a})(1+q^{-e})}
<4.
\]
The strict upper bound uses \((1+2^{-A})(1+q^{-r})\le(3/2)(4/3)=2\) and the strictly larger than one denominator. Thus the power of 2 equals 2. The combination of the integer
identities and its final dyadic comparison are checked in
[Lean](MatchingCharge.lean).

For odd \(e\), the choice \(r=1\) is always inherited. A binary divisor with charge 1 gives a number with squarefree odd part, since \(q^1\) is ordinary in the lower-core witness. Graham's classification gives \(A\in\{1,2,6\}\), with \(q\) belonging to the corresponding example. For \(A\ge5\) only \(A=6\) and \(q\in\{3,5,7,13\}\) are possible. [Graham, *Unitary perfect numbers with squarefree odd part*](https://www.fq.math.ca/Scanned/27-5/graham.pdf)

The case \(A=2^t\ell\) applies to the combined packets labeled 1 and \(\ell\), for any odd prime \(\ell\mid a/2^t\). More generally take all labels dividing an odd divisor of \(a/2^t\). For \(A=a\) this descends to a smaller core with the exact same binary exponent whenever the two core closures have the same residual charge.

## Completion for a coalition with dyadic limiting normalization

Some separate packets, or combinations of packets and fixed companion supports, have limiting abundance
\[
R=2^k q^J>1.
\]
Assume the fixed auxiliary core \(q^r\) has an admissible ordinary closure \(C_r\), disjoint from the support of the coalition, and that \(J=r-j_r\). The abundance of the core and its closure is exactly \(F=2^B/q^J\). Require either \(F<2\) and \(R<2\), or that \(C_r\) is contained in the original fixed core. In the first case \(1<RF<4\). In the second, \(R\rho(C_r)\le2\) by the original balances, and \(RF=R\rho(C_r)(1+q^{-r})<4\). In both cases \(RF\) is a power of 2 greater than 1 and less than 4, so it equals 2.

Suppose the coalition's ordinary support stabilizes along a subsequence and has exactly its limiting abundance \(R\), as in [packetwise compactness](packetwise-limit.md). It is infinite, since every finite nonempty prime set has a largest prime in its reduced abundance denominator, whereas \(R\) has a power of 2 in the denominator. Suppliers in the limit are inherited from the finite witnesses, so the coalition supplies at most its finite budget of \(q\). In particular, if its actual \(q\)-demand is at most \(J\), adjoining the auxiliary core and \(C_r\) gives a valid infinite exact configuration at core \(q^r\). The odd shifts demanded by \(C_r\) are furnished inside that closure. The odd shifts demanded by the coalition are supplied inside it, except for at most \(J\) copies of \(q\). The two supplies of \(q\) fit the bound \(j_r+J=r\).

Any positive gap at \(q^r\) rules out this infinite configuration by taking finite downward-closed prefixes that contain \(C_r\). The prefixes have abundance strictly less than 2 since the configuration is infinite, and converge to 2. For \(r=1\) and \(J=1\), the auxiliary \(q\) becomes an ordinary prime with at most one supplier. No charge source has to escape or be deleted. Hargrave's Theorem A gives the required squarefree gap \(1/17{,}645{,}000{,}000\). For higher \(r\), use a certified gap for that core, or conclude an infinite exact configuration at that smaller core. [Hargrave, *Unitary perfect numbers with nearly squarefree odd part*, Theorem A and Corollary 2.2](https://doi.org/10.5281/zenodo.24709184)

Two useful instances of the squarefree completion are \(q=5\), when \(R=5/4\) excludes 3 and the complement is \(\{3,5\}\), and \(q=7\), when \(R=7/4\) and the complement is \(\{7\}\). The complement for \(q=3\) and \(R=3/2\) is \(\{3\}\).

For a fixed core \(q^e\) with \(q\ge7\), \(e\) odd, and \(v_2(a)=1\), this upgrades the [Aurifeuillean escape bound](t1-aurifeuillean-limits.md). For an escaping prime \(\ell\) of multiplicity \(h\), the first untouched factor and the selected positive quotient at each later level have limiting normalization 1. A unit-charge packet of any of these types is excluded by squarefree completion, using \(C_1\subseteq C_e\). The first stripped factor instead has an extra odd factor 5 in its limiting gain. Include the disjoint fixed support \(\{3,5\}\), whose gain \(8/5\) removes that factor. Its ordinary support also lies outside \(C_e\), so completion again excludes unit charge. All \(h+1\) selected factors have positive charge for sufficiently large \(\ell\) by the Aurifeuillean bounds. The escaping \(\ell\) must therefore spend at least \(2(h+1)\) units in total. The same argument applies to the relevant packet types for \(q=7\) and even \(e\), since the auxiliary prime 7 needs no strict ordinary descendants.

## Further matching choices

For \(e\equiv2\pmod4\), the square seed is inherited. Hargrave's list of collision-free square cores below 20,000 with gain below 2 is \(q=3,5,11,139,181,199,271\), all with certified gaps. For \(q=3\) the closure of \(3^2+1\) spends one unit of 3, so its effective charge is 1. For the other six the effective charge is 2. Thus either a binary divisor with that exact charge yields an actual smaller-core witness by the finite descent above, or a more general coalition with that limiting numerator is excluded by its gap. The hypotheses here include the indicated prime range and inheritance. [Hargrave, Corollary 7.4a and the non-dead square census](https://doi.org/10.5281/zenodo.24709184)

The completion also works with several auxiliary primes if supplier bounds are tracked separately. For example \(K=3^2\cdot5^2\) has forced ordinary closure \(\{7,13\}\). Its gain with this closure is \(64/45\), and the residual capacities are two copies of 3 and one of 5. Thus a disjoint coalition with limit \(45/32\), no 3 or 5 in its ordinary support, and at most these demands gives an infinite exact configuration with core \(K\). The certified gap for \(K\) excludes this case. This complement can match an Aurifeuillean stripped factor whose odd gain numerator includes 5. Admissibility and disjointness of the specific packet still need to be established. [Hargrave, fixed-core gap for \(3^2\cdot5^2\)](https://doi.org/10.5281/zenodo.24709184)

The forest power identities and gap results used here come from Hargrave. The additional step is matching the charge of a selected binary-seed forest to the residual charge of an auxiliary closure, then comparing the completed power-of-two abundance with 4. In the exact divisor case the output is a second unitary perfect number, rather than a bound on the abundance of the original forest alone. [Hargrave, Theorem F and §7.1](https://doi.org/10.5281/zenodo.24709184)
