# Mersenne leaf costs and mass of small primitive roots

Fix a core \(q^e\). In a binary primitive seed packet of order \(n\) for 2, put \(s=v_2(n)\). Let \(S\) be the product of its distinct primitive ordinary seed primes, and \(M(u)\) the number of Mersenne primes \(2^k-1\) with exponent \(k\le u\). These estimates do not require a bound on the number, depths, or sizes of the ordinary root subtrees.

## A dyadic saving for every neutral root

For a seed prime \(p\), let its rooted ordinary subtree have total dyadic valuation \(B\) and charge \(J\). Ordinary cancellation gives its gain \(2^Bq^J/p\). Define its positive integral deficit by

\[
 \Delta_p=2^Bq^J-p.
\]

Distinct root subtrees are disjoint, so at most \(e\) have positive charge. If the subtree is neutral, every leaf is a Mersenne prime. Let \(k\) be the least exponent of its Mersenne leaves. Every ordinary vertex lies on an upward path from a leaf, and a path from \(r\) has gain at most \((r+1)/(r-1)\). This follows by comparing its growth to \(v\mapsto2v-1\) and telescoping. Cover by all such paths, allowing repeated counting at mergers. Summing over the distinct Mersenne exponents, the whole subtree gain \(\rho\) satisfies

\[
 \rho-1\le2\log\rho
 \le 2\sum_{j\ge k}\frac{2}{2^j-2}\le 16\,2^{-k}.
\]

The first inequality uses \(\rho<2\); the last follows from \(2/(2^j-2)\le4\,2^{-j}\) for \(j\ge2\). The least leaf alone gives \(\rho-1>2^{-k}\). Hence

\[
 \log_2(p/\Delta_p)< k\le \log_2(p/\Delta_p)+4.
\]

For neutral roots, \(p=2^B-\Delta_p\). Since \(p\equiv1\pmod {2^s}\) and \(B\ge s\), one has \(\Delta_p\equiv-1\pmod{2^s}\). For \(s\ge1\), every such root with \(p\le2^L\) therefore has a Mersenne leaf with exponent at most \(L-s+5\). These selected leaves are distinct. Consequently

\[
 \#\{p\mid S:p\le2^L\}\le e+M(L-s+5),\qquad
 \sum_{p\mid S,\,p\le2^L}\log_2p\le L\bigl(e+M(L-s+5)\bigr).
\]

For odd primitive order one may use \(L+4\) in place of \(L-s+5\), from \(\Delta_p\ge1\). In a Fermat packet \(n=2^{t+1}\), the exponent saving is \(t+1\) before the absolute constant. If \(L\) is the largest root logarithm, the mass estimate gives \(\log_2 S\le L(e+M(L-s+5))\). In particular, if all root logarithms are \(o(\log S)\), this escaping sequence would force infinitely many Mersenne primes, with the displayed quantitative lower bound on their counting function at the root scale. This implication makes no conjectural assumption on the actual distribution of Mersenne primes.

## The mass of low-gain components

Discard every charged component and every component containing a Mersenne leaf exponent at most \(K\), for a positive integer \(K\). The discarded components number at most \(e+M(K)\), so if every root logarithm is at most \(L\), their root log mass is at most \(L(e+M(K))\). Write \(D\) for the product of the remaining root primes. If the remaining forest has dyadic cost \(B_D\), its gain is \(2^{B_D}/D\). The same path cover, now counted across every remaining component at once, gives

\[
 0\le \log(2^{B_D}/D)\le\sum_{j>K}\frac{2}{2^j-2}\le 4\,2^{-K}
\]

for \(K\ge1\). Thus the remaining primitive product lies just below a dyadic power, with relative deficit at most \(4\,2^{-K}\). If \(s\ge1\), summing the individual root deficits also gives

\[
 (2^s-1)\sum_{p\mid D}\frac{1}{p}\le 8\,2^{-K}.
\]

For example, when \(L=o(\log S)\), one can let \(K\to\infty\) as long as \(M(K)=o(\log S/L)\). Then asymptotically all the primitive log mass lies in entirely neutral components whose collective gain differs from 1 by \(O(2^{-K})\). This describes the dispersion required of a witness when no root carries a macroscopic part of the packet.

## A fixed absolute deficit carries negligible mass

For each fixed bound \(D_0\), the total logarithm of the roots satisfying \(\Delta_p\le D_0\) is \(o(n)\) as \(n\to\infty\) through even primitive orders. The claim includes charged components. For any one of the finitely many pairs \((d,j)=(\Delta_p,J)\),

\[
 2^B\equiv d/q^j\pmod p.
\]

Except for the finitely many primes dividing the denominator, every such root prime divides both \(2^n-1\) and \(d^n-q^{jn}\). The ratio \(d/q^j\) is positive and odd in numerator and denominator. It is multiplicatively independent of 2 unless it is 1. In the independent case, the rational S-unit gcd bound gives logarithm \(o(n)\) for the product of these distinct primes. In the dependent case \(d=q^j\), the equation \(p=q^j(2^B-1)\) and ordinary primality force \(j=0\), so \(p\) is a Mersenne prime. A Mersenne prime other than 3 has odd primitive order for 2, whereas \(n\) is even and growing. Summing over the finite pairs completes the bound. [Corvaja and Zannier, rational S-unit gcd bound](https://arxiv.org/abs/math/0311030)

In particular, for packets with \(\log S\asymp n\), asymptotically all mass has unbounded absolute deficit. In the dispersive regime the same mass can simultaneously have exponentially small relative deficit by the preceding estimate. These conclusions constrain the number and shape of roots, while allowing both an unbounded root count and a distribution over subexponential roots.

## Consequences for dispersive packets

Let \(N=\log_2 S\), let \(L\) be the largest root logarithm, and let \(R\) be the number of roots. All root subtrees together have total dyadic valuation at most \(N+1\): ordinary cancellation gives \(S\rho=2^Bq^J\) with \(\rho<2\). Choosing distinct neutral leaves in at least \(R-e\) root subtrees makes the sum of their distinct prime exponents at most \(N+1\). The standard upper bound \(\pi(u)=O(u/\log u)\) therefore gives \(R=O_e(\sqrt{N/\log N})\) and \(L\gg_e\sqrt{N\log N}\). Using the actual Mersenne count in the small-root mass bound can be much stronger than the unrestricted prime count used here.

If \(L=o(N)\), set \(z=N/L\) and \(K=\lfloor z\sqrt{\log(2+z)}\rfloor\). Since \(M(K)\le\pi(K)=O(K/\log K)=o(z)\), discarding the active components leaves \((1-o(1))N\) primitive log mass entirely in neutral components. Their combined gain is \(1+O(2^{-K})\), an explicit rate even when the Mersenne distribution is unknown.

There is also a complementary constraint on the discarded mass. Suppose the packet has normalized form

\[
 S=\frac{2^E}{c}(1+O(2^{-H})),
\]

with fixed odd \(c\), integer \(E\), and growing \(H\). For example \(H=E\) for a Fermat seed, and \(H=\ell/2+O(1)\) for either first Aurifeuillean factor. Put \(C=S/D\), where \(D\) is the neutral passive product and \(B_D\) its dyadic valuation. Then

\[
 \frac{cC}{2^{E-B_D}}=(1+O(2^{-H}))\frac{2^{B_D}}{D}=1+O(2^{-\min(K,H)}).
\]

If \(cC>1\) and \(K,H\to\infty\), the exponent \(E-B_D\) is positive. The odd integer \(cC\) and the even integer \(2^{E-B_D}\) differ by at least 1, giving

\[
 \log_2(cC)\ge\min(K,H)-O(1).
\]

Thus any dyadic closeness achieved by discarding the active components also puts a lower bound on their log mass. In particular, if every passive neutral component has least leaf exponent greater than \(K\), the charged and low-leaf components jointly carry at least \(\min(K,H)-O(1)\) log mass unless the whole packet is neutral with \(c=1\) and no active component.
