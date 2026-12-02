# Terminal abundances and root congruences at powers of five

Let \(D=5^e\) be the binary transfer of a unitary perfect number, \(W\) its dyadic mantissa, and \(a=v_2(n)\). A star here is a component whose nonroot vertices are all terminal. An isolated seed root is allowed. The [exact replay](erdos1052-star-terminal-sieve.py) gives these restrictions:

- For \(a=2^t\), \(t\ge2\), and \(1\le e\le100\), the binary forest cannot consist of one charged star and any number of pure stars.
- For the same transfer exponents, a binary forest made up entirely of stars forces \(t\le44\) when \(a=2^t\), even with several charged stars.
- For every \(e\), if \(a\ge16\) and \(W\ge171/100\), the binary forest has an internal simple vertex at most \(32768\). If \(v_2(a)\ge13\) this vertex is strictly below a seed root. In this mantissa range, an all-star forest is impossible at every \(a=2^t\) with \(t\ge2\), by the small Fermat-stage exclusions for the other values of \(t\).
- For every \(e\), if \(W\ge243/125\) and \(v_2(a)\ge13\), some terminal has two successive internal ancestors at most \(32768\), both below its seed root. If \(W\ge1999/1000\) and \(v_2(a)\ge16\), there are three successive internal ancestors at most \(262144\), all below the seed root.

## The mass of high-phase seed roots

Write \(a=km\) with \(m\) odd and \(k=2^t\ge4\). In the cyclotomic layer indexed by \(d\mid m\), each simple seed prime has order \(2kd\) for 2, by the [charged-layer decomposition](erdos1052-charged-layer-determination.md#exact-recovery-from-charged-roots-and-direct-valuations). Since it is \(1\bmod8\), the quadratic character of 2 makes it \(1\bmod4kd\). Distinct such roots in increasing order are therefore at least \(4kdj+1\) at position \(j\). Their number is at most \(kd+1\), since their product divides \(2^{kd}+1\).

The sum of \(1/(r+1)\) over these roots is at most \((2+\log_2 k+\log_2 d)/(4kd)\), by the harmonic sum bound. For fixed transfer, write \(J=\Omega(D)\). The [multiplicity bound](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent) gives \(\Omega(m)\le J\). Now \(\sum_{d\mid m}1/d\le(3/2)^J\). Under weights proportional to \(1/d\), the mean exponent of a prime \(\ell\mid m\) is at most \(1/(\ell-1)\), by comparison to the full geometric distribution. Thus \(\sum_{d\mid m}(\log_2 d)/d\le J(3/2)^J\), since \(\log_2\ell\le\ell-1\). The total root mass is at most
\[
 \frac{(3/2)^J(2+\log_2 k+J)}{4k}.
\]
It tends to zero as the dyadic part grows, with no bound on the number of roots or on the odd part \(m\). At \(a=2^t\), the root mass is at most \((1+t)/(4a)\), independently of \(D\), since the cost allows at most \(a\) simple roots and there is only one layer.

## A small internal row at high mantissa

Every terminal has \(p+1=2^c5^j\), for \(c\ge1\), \(j\ge0\), and \(p\ne5\). Other than 3, these primes are \(1\bmod3\). For a real cutoff \(X\), let \(\sigma_X\) bound the sum of \(1/(p+1)\) over candidate terminals with \(p+1\ge X\). Enumerate below \(2^{48}\) with a necessary primality screen. Beyond this limit, in the interval \([2^i,2^{i+1})\) there are at most \(i+1\) integers \(2^c5^j\): at most \(i+1\) choices of \(j\), each fixing at most one \(c\). Thus the reciprocal tail from \(2^{48}\) is at most \(2(48+2)/2^{48}\). This uses no charge budget. The replay verifies that the product of all possible terminal abundances, including 3 and the unseen tail, is below \(128/75\), using \(\prod(1-1/(p+1))\ge1-\sigma_X\) for the tail.

Suppose all internal vertices exceed \(X=32768\). Cover them by ancestor paths from all terminals, allowing overlaps. The first internal prime \(u\) on a path from terminal \(p\) is greater than \(X\) and at least \(2p-1\). Since each successive ancestor is at least twice its child minus one, the log abundance of that internal path is at most \(2/(u-1)\). For paths from terminals with \(p+1<X\), use \(2/X\); for the other paths use \(2/(p+1)\). If \(N\) counts the possible small terminals including 3, the internal contribution is thus at most \(1/(1-2N/X-2\sigma_X)\). The replay verifies that multiplying this bound by \(128/75\) gives less than \((171/100)/(1+2^{-16})\). This contradicts the required simple abundance \(W/(1+2^{-a})\) when \(W\ge171/100\) and \(a\ge16\). The seed roots all exceed \(32768\) when \(k\ge8192\), so the small internal row is then below a root.

## Successive internal rows

At these high phases, the supplier of 3 is a seed root above the cutoff \(X\). All other simple primes except 3 are \(1\bmod3\). If \(p\) is a small internal parent of \(q\), then \(p+1=mq\) with \(m\) even and \(m\equiv2\bmod3\). The replay tests \(m=2,8,14,20,26\) for possible primality of \(mq-1\), and bounds the rest by \(p\ge32q-1\). This can be iterated once to cap the abundance of the first two small internal ancestors of any terminal. For a first parent at least \(32q-1\), the simple bound \(p'\ge2p-1\) suffices for its own parent.

If no terminal path contains \(j+1\) small internal vertices, each terminal has at most \(j\) such ancestors, consecutive from the terminal until the cutoff. The product of their individual path caps is an upper bound on the abundance of the small internal rows because every such row is covered. No terminal at least \(X\) can have a smaller ancestor, and 3 has no small ancestor. Multiplying the path caps with the terminal cap \(128/75\) and the large-ancestor bound above gives a total below \((243/125)/(1+2^{-16})\) for \(j=1, X=2^{15}\), and below \((1999/1000)/(1+2^{-16})\) for \(j=2, X=2^{18}\). These are the stated restrictions, without a cap on branching or on transfer multiplicity.

## The terminal congruence and the finite screen

At \(a=2^t\), \(t\ge2\), the seed has no factor 5 and is \(2\bmod3\). Thus 3 is a simple terminal below a seed root. If all components are stars, multiply their root equations after dividing each by two. With \(j_R\) denoting the total 5-charge at the roots and \(p_i\) the nonroot terminals other than 3, this gives
\[
 3\,5^{j_R}\prod_i p_i\equiv1\pmod{2^{t+1}}.
\tag{1}
\]
For any smaller precision \(h\), the unseen leaves of cost at least \(h\) contribute only a sign. Quotient by signs, so the residues are the cyclic group generated by 5 modulo \(2^h\). For each candidate terminal use its discrete logarithm in this group. A finite knapsack on residues gives the minimum charge needed to fill each residue using a root output \(5^{j_R}\) and any subset of the numerically large terminals with cost \(<h\). Higher-cost terminals may use additional charge but do not change the residue.

Let \(C_3=3W/4\) and \(A_\circ\) be the abundance of the nonroot terminals other than 3. Then \(A_\circ<C_3\). If \(C_3-A_\circ<\eta\), the product \(P\) of all selected terminals with \(p+1<X\) satisfies
\[
 (C_3-\eta)(1-\sigma_X)<P<C_3.
\]
The replay enumerates these small subsets, checking both the remaining charge and (1) with the knapsack. It discards a prefix if it already exceeds the upper endpoint or even the product with all remaining small terminals cannot reach the lower endpoint. For \(\eta=2^{-40}\), \(h=21\), and \(X=2^{30}\), the real check leaves 23 of the exponents 1 to 100. The combined check leaves exactly 61 and 86, after visiting 252,669 states. At \(h=23\), \(X=2^{32}\), these last two exponents have no surviving subset in 51,135 states.

For arbitrarily many charged stars, the root mass bound at \(a=2^t\) gives
\[
 C_3-A_\circ<C_3\left(2^{-a}+\frac{1+t}{4a}\right)<2^{-40}\qquad(t\ge45).
\]
Both congruence precisions are available in (1), proving the bound \(t\le44\).

### A single charged star

If the charged root \(q\) is unique, every pure star has at least two Mersenne terminals and those exponents are at least \(t+1\). Choose one terminal \(u\) per pure star. The other terminal is at least \(2a-1\), so its root's reciprocal contribution is at most \(1/(2(2a-1)u)\). The chosen terminals have distinct odd exponents, giving \(\sum_u 1/u\le4/(3(2a-1))\). The [cubic complement bound](erdos1052-high-phase-neutral-trees.md#application-to-growing-powers-of-two) gives \(q>64a^3\), also true when there is no pure star and \(q=2^a+1\) with \(a\ge32\). Thus
\[
 C_3-A_\circ<C_3\left(2^{-a}+\frac{1}{64a^3}+\frac{2}{3(2a-1)^2}\right)<a^{-2}.
\]
When \(t\ge20\), this is below \(2^{-40}\) and precision 21 is available. If there is a pure star, its smallest terminal exponent \(\tau\) is at least 21, and hence at least 23 by primality of the Mersenne exponent. The same complement theorem gives \(v_2(q-1)=\tau+1\). Therefore the charged root equation gives (1) at precision 23 on its own. Every terminal outside that root has cost at least 23 and contributes only a sign, so (1) modulo signs holds for the full selection at that precision. If no pure star exists, \(q=2^a+1\) gives the precision directly. The [earlier Fermat witnesses](erdos1052-transfer243-pratt-sieve.gp) exclude all \(2\le t<20\) at powers of five independently of the shape, completing this case.
