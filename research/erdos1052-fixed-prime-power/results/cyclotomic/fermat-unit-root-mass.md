# Mass and root counts for unit chains in a Fermat packet

Fix a core \(3^e\) and a putative witness with binary exponent \(E=2^t\), where \(t\to\infty\). Its ordinary binary-side roots are the distinct prime factors of \(F_t=2^E+1\). Call a root a unit-chain root when its entire descendant subtree is neutral and consists of a Mersenne leaf \(2^k-1\) followed by \(g\) shifts of valuation 1. Its span is \(B=k+g\), and
\[
 p=1+2^g(2^k-2)=2^B-2^{g+1}+1.
\]
The results below place no bound on \(g\), the number of roots, or the number of other leaves.

## An exponent progression and a count of unit-chain roots

The Fermat order condition gives \(v_2(p-1)\ge t+2\). Since \(v_2(p-1)=g+1\), we have \(g\ge t+1\). The [variable Fermat-divisor bound for an initial unit run](fresh-mersenne-constant-gap.md) gives
\[
 g\le 2\cdot2^{v_2(k-1)}-3.
\]
Thus \(k\equiv1\pmod{d_t}\), where \(d_t\) is the smallest power of 2 strictly greater than \((t+3)/2\). Also fix any finite set of odd primes \(r\) for which 2 is primitive modulo \(r\), and let \(m\) be the odd part of the least common multiple of their \(r-1\). For all sufficiently large \(t\), each unit chain exceeds those moduli and its initial unit run has at least \(r-2\) steps for every chosen \(r\). The same [unit-run sieve](fresh-mersenne-constant-gap.md) forces \(r-1\mid k-1\). In particular all eligible leaf exponents satisfy \(k\equiv1\pmod{m d_t}\). Distinct roots use distinct leaf exponents.

Put \(\Lambda_t=m d_t\) and \(X_t=\sqrt{E\varphi(\Lambda_t)\log E}\), using natural logarithms. For every fixed \(\alpha>0\), the total base-2 logarithmic mass of unit-chain roots with \(p\le2^{\alpha X_t}\) is at most
\[
 (\alpha^2+o(1))E.
\]
To see this, note that \(k\le\log_2(p+1)\), and that the total of their \(g\) is \(O(X_t\log X_t)=o(E)\), since \(g\le2\cdot2^{v_2(k-1)}\) and the elementary sum of \(2^{v_2(k-1)}\) over distinct integers up to \(x\) is \(O(x\log x)\). The sum of prime exponents \(k\le\alpha X_t+O(1)\) in the progression \(1\pmod{\Lambda_t}\) is \((\alpha^2+o(1))E\) by the prime number theorem in arithmetic progressions with the Siegel–Walfisz range \(\Lambda_t=O(\log E)\).

The full number \(N\) of unit-chain roots satisfies
\[
 N\le (2+o(1))E/X_t.
\]
Indeed, the sum of their leaf exponents is at most the total dyadic valuation of the binary forest, which is \(E+O_e(1)\) by ordinary cancellation and the total gain being less than 2. The count of eligible primes up to \((1+\eta)X_t\) is \((2+2\eta+o(1))E/X_t\), and their sum is \(((1+\eta)^2+o(1))E\). A set with more eligible primes than that initial segment cannot have a smaller sum. Let \(\eta\) decrease to zero.

## A stronger bound on the mass of all roots of sublinear bitlength

For each fixed \(1/2<\alpha<1\), the unit-chain roots whose leaf exponent is at most \(E^\alpha\) have total log mass \(M_\alpha(E)\) satisfying
\[
 \limsup_{E\to\infty}\frac{M_\alpha(E)}E
 \le \frac{16}{\varphi(m)}\log\frac{1}{2(1-\alpha)}.
\]
This treats all unit-chain roots in that range and does not assume a distribution of witness heights.

Apply the [short-polynomial bound](short-polynomial-root-mass.md) to \(p=2^B-(2^{g+1}-1)\). It gives
\[
 B/2\le(\lfloor E/B\rfloor+1)(g+2)+2.
\]
Because \(g\le2k\) and \(k\le E^\alpha\), we have \(B=o(E)\) uniformly. For \(k\ge\sqrt E\), the inequality therefore implies
\[
 2^{v_2(k-1)}\ge(g+2)/2\ge(1/4-o(1))k^2/E.
\]
The contribution of \(k<\sqrt E\) is \(o(E)\), by the progression \(1\pmod{d_t}\) and the elementary \(O(\sqrt E\log E)\) bound for its unary valuations. The latter elementary bound also shows that the total \(g\) for \(k\le E^\alpha\) is \(o(E)\), so only the sum of eligible \(k\)'s matters.

For fixed \(\tau>0\), partition the remaining k-exponents into bands \([L,(1+\tau)L]\) starting at \(L=\sqrt E\). In each band define \(d_L\) to be the least power of 2 at least \((1/4-o(1))L^2/E\), with the uniform lower-bound coefficient just obtained. Each eligible exponent satisfies \(k\equiv1\pmod{m d_L}\), and \(d_L\asymp L^2/E\). The interval [Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708) gives the count
\[
 \frac{2\tau L+O(1)}{\varphi(m d_L)\log(\tau L/(m d_L))}
 \le (16+o(1))\,\frac{\tau E}{\varphi(m)L\log(E/L)}.
\]
Here \(\varphi(m d_L)\ge\varphi(m)d_L/2\), and the logarithm in the denominator is \(\log(E/L)+O_{m,\tau}(1)\). Both errors are uniform in this range. Multiply the count by \((1+\tau)L\), sum the geometric bands, and use
\[
 \sum_{\sqrt E\le L\le E^\alpha}\frac1{\log(E/L)}
 \longrightarrow\frac{1}{\log(1+\tau)}\int_{1/2}^{\alpha}\frac{dx}{1-x},
\]
where the sum is over band starts. Let \(\tau\downarrow0\) to obtain the bound.

Consequently, if unit-chain roots carry at least \((f-o(1))E\) logarithmic mass for fixed \(f>0\), then
\[
 \liminf_E\frac{\log\big(\max_{p\text{ unit chain}}\log_2p\big)}{\log E}
 \ge 1-\tfrac12\exp(-f\varphi(m)/16).
\]
Indeed, if all their root logarithms are bounded by \(E^\alpha\), the same is true of their leaf exponents up to an immaterial constant. Choosing \(\alpha\) below the displayed threshold contradicts the mass bound. For the verified primitive-root moduli \(11,13,19,29\), one obtains \(m=315\), \(\varphi(m)=144\), and the threshold for \(f=1\) is \(1-\tfrac12e^{-9}>0.99993\).

## Consequence of uniformly small high edge multipliers

Suppose additionally that at all sufficiently high binary-side suppliers, uniformly in the witnesses, each edge multiplier is below 32. The [local multiplier argument](local-multiplier-terminal-geometry.md) puts any neutral high chain into an initial unit run and a bounded suffix of gap 3, with at most the transition \((3,1)\). A Fermat root needs at least \(t+1\) trailing unit shifts, since any nonunit pure shift resets \(v_2(p-1)\) to 1. Thus a component with no low vertex, no charge, and no supplier of 5 must be a unit chain throughout.

All other components are bounded in number, since there are finitely many low vertices, at most \(e\) charged vertices, and at most one supplier of ordinary 5. Their compressed shapes have uniformly bounded numbers of leaves and exceptional unary shifts. Indeed high forks are impossible under the edge bound, and every maximal neutral part away from the single 5-supplier has boundedly many gap-3 steps. Their log masses are \(o(E)\) by the [compressed-tree Fermat theorem](primitive-compressed-subtrees.md). Therefore the unit-chain roots carry \((1-o(1))E\), and the near-linear exponent bound applies with \(f=1\). The whole forest is not assumed to have bounded leaf count. This conclusion is a root-size constraint, and is consistent with the separate sublinear height bound \(\max_p\log_2p=o(E)\) from the compressed-shape argument.

## A fixed nonunit first gap

The [deficit-divisor obstruction](fermat-unit-tail-deficit-divisors.md)
excludes this entire fixed-gap template for sufficiently large
Fermat height. The roughness argument below still gives
constraints at finite heights and when the first gap varies.

An additional mass bound applies to neutral chains consisting of a Mersenne leaf of exponent \(k\), one fixed odd gap \(g_0>1\), and then a run of \(u\) unit shifts. The first prime above the leaf has
\[
 p_0-1=2^{k+g_0}-2^{g_0}-2.
\]
For any divisor \(d>1\) of \(k+g_0-1\), this is \(-2^{g_0}\bmod (2^d-1)\). The unit-run labels are \(1+2^j(p_0-1)\), so one of the first \(d\) labels (including \(j=0\)) is divisible by \(2^d-1\). This is a proper divisor of any of these labels since \(d\le k+g_0-1\) and \(p_0>2^{k+g_0-1}-1\). Thus \(u<d-1\) for every such divisor. At a Fermat root the earlier nonunit step resets the valuation to 1, so \(u\ge t+1\). In particular all prime divisors of \(k+g_0-1\) exceed \(t+2\).

Write \(c=g_0-1\), a fixed even positive integer, and suppose root logarithms are at most \(K\). To count the eligible distinct exponents \(k\le K+O(1)\), put \(y=\min(t+2,\lfloor(\log K)/10\rfloor)\) and \(M=\prod_{r\le y}r\) over primes. For \(k>y\), primality makes its class modulo \(M\) reduced, and the roughness condition also forbids \(-c\bmod r\) when \(r\nmid c\). The fraction of reduced classes retained is
\[
 \prod_{r\le y,\ r\nmid c}\frac{r-2}{r-1}=O_c(1/\log y)
\]
by Mertens' product estimate. As \(M\le K^{1/5}\) for all large \(K\), summing Brun–Titchmarsh over those classes bounds the count by \(O_c(K/(\log K\log y))\), including the smaller exponents. The logarithmic mass is therefore \(O_c(K^2/(\log K\log y))\). In particular this template carries \(o(E)\) mass below \(K=O(\sqrt{E\log E})\), or even below \(K=o(\sqrt{E\log E\log t})\) when \(\log K\asymp\log E\). No bound on the number of roots with this first shift was used.

At scales \(k\ge E^{2/3+\eta}\) with any fixed \(\eta>0\), a root in the one-fixed-initial-nonunit template also forces \(k+g_0-1\) to be prime. Its normalized deficit has logarithm \(u+O_{g_0}(1)\), so the short-polynomial estimate gives \(u+O_{g_0}(1)\gg k^2/E\), which exceeds \(\sqrt{k+g_0-1}\) at these scales. The proper-divisor obstruction then rules out every composite value of \(k+g_0-1\).

## Aggregate span overhead with no restriction on the trees

Let \(N\) be the number of all Fermat roots. For each root \(p\) of span \(B_p\), let \(k_p=\log_2(r_p+1)\), where \(r_p\) is its smallest ordinary leaf. The leaf may be charged. Then
\[
 \sum_p(B_p-k_p)\ge \frac{E}{2(N+1)}-O_e(N).
\]
To see this, write \(\Delta_p=3^{J_p}2^{B_p}-p\) for the integral deficit of the rooted component. The [path cover](limit-abundance.txt) bounds its gain minus one by \(O_e(2^{-k_p})\), using the distinct neutral Mersenne exponents and the bounded number of charged leaves. Thus \(\log_2(2\max(3^{J_p},\Delta_p))\le B_p-k_p+O_e(1)\). The short-polynomial inequality applied to \(P(T)=3^{J_p}T-\Delta_p\) gives
\[
 B_p-k_p\ge\frac{B_p^2}{2(E+B_p)}-O_e(1).
\]
Finally \(\sum_p B_p=E+O_e(1)\) and Cauchy–Schwarz gives
\(\sum B_p^2/(E+B_p)\ge(\sum B_p)^2/(NE+\sum B_p)\). This proves the bound irrespective of leaf counts, branching, or unary depth. For example, an upper bound \(L\) for the average span overhead forces \(N\gg_e\sqrt{E/(L+1)}\) when \(L\ge0\).

## Sharper unit-chain mass constant from exact rounding

The [two-sided deficit bound](fermat-deficit-lattice.md)
improves the coefficient \(16\) in the sublinear unit-chain
mass estimate to \(4/\log 2\). In the notation above,
\[
 \limsup_{E\to\infty}\frac{M_\alpha(E)}E
 \le \frac{4}{\varphi(m)\log 2}
            \log\frac{1}{2(1-\alpha)} .
\]
Indeed, for \(k\le E^\alpha\), the log deficit \(g+1+O(1)\)
is at least \(B^2/(E+B)-O(1)\). Discard
\(k\le\sqrt E(\log E)^{1/4}\), whose mass is \(o(E)\)
by the progression \(1\bmod d_t\) and the elementary sum
of the \(g\)'s. On the remaining range the lower bound is
\((1-o(1))k^2/E\) uniformly. Thus the necessary dyadic
valuation condition is \(2^{v_2(k-1)}\ge c_E k^2/E\)
with \(c_E=1/2-o(1)\).

Retain the rounding to a power of two in this last bound.
For each power of two \(d\), take the band
\[
  \sqrt{\frac{dE}{2c_E}}<k\le L_d=\sqrt{\frac{dE}{c_E}}.
\]
Every eligible \(k\) in the band belongs to \(1\bmod md\).
Divide each band into a fixed number of equal-width
subintervals and apply the same interval
Brun–Titchmarsh bound as above. The logarithm in its
denominator is \(\log(E/L_d)+O(1)\), uniformly away
from \(\alpha=1\). On summing the weighted prime
counts, then letting the fixed number of subintervals
increase, the numerator uses the integral of \(k\)
over the band, which is \(dE/(4c_E)\).
The contribution of one band is consequently bounded
by \((2+o(1))E/(\varphi(m)\log(E/L_d))\), with an
arbitrarily small relative error from the subdivision.
Boundary bands can be included whole as their
contributions are \(o(E)\). Neighboring upper endpoints
have log spacing \((\log 2)/2\). The Riemann sum yields
the coefficient claimed. The contribution of the
unit counts \(g\) is still \(o(E)\).

If the unit-chain roots carry a fraction at least \(f-o(1)\),
their maximum log size therefore has exponent at least
\[
  1-\tfrac12\exp\bigl(-f\varphi(m)(\log 2)/4\bigr)
\]
on the \(E\) scale. With \(f=1\) and the same explicit
\(m=315\), this is \(1-2^{-37}\).
