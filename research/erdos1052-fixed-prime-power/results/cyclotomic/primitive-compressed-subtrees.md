# Primitive root bounds with arbitrarily long runs of unit shifts

Fix the repeated odd prime \(q\). In the primitive-root irreducibility arguments, a bounded number of ordinary vertices can be replaced by a bounded number of ordinary leaves and a bounded number of exceptional unary vertices. An exceptional unary vertex is one whose shift is not twice its sole ordinary child. No bound is placed on lengths of runs of unit shifts. This extension gives the same sublinear logarithmic height of individual roots in the following cases:

- Binary Fermat packets, with heights tending to infinity.
- Binary first Aurifeuillean packets of escaping prime divisors at height one, in particular both R1 packets.
- Binary fixed-height packets with a fixed odd label and an escaping prime, whenever the irreducibility and constant-strip argument rule out the neutral whole seed.
- The three even-core growth regimes of the [core-side theorem](exponent-seed-subtree-irreducibility.md).

A separate consequence below excludes all purely unit unary roots in binary fixed-height packets attached to a growing power of a fixed odd prime.

## Compressing the root polynomial

A run of \(u\) unit shifts has composition

\[
 x\longmapsto 1+2^u(x-1).
\]

Replace that entire run by the variable \(T=2^u\). Retain as vertices the ordinary leaves, all forks, and the exceptional unary vertices. Their multipliers remain of the form \(X=2^b q^j\). A bounded number of leaves bounds the number of forks. With the bounded exceptional unary count, the resulting compressed shape belongs to a finite set and has boundedly many S-unit variables. The root is a multilinear Laurent polynomial in these variables, in fact an ordinary polynomial, formed by the displayed composition and by \(X\prod\text{children}-1\) at the retained vertices. The monomial containing all variables has coefficient 1 and equals the exact product of all ordinary shifts after cancellation of their ordinary children. Every other monomial omits at least one variable. Heights are bounded by a fixed multiple of the logarithm of the seed size.

Pass to a subsequence so that each compressed variable is fixed or tends to infinity. The ordinary vertices that stay bounded form a finite downward-closed set even though the full subtrees can now be unbounded. To see the only point requiring care, a run of unit shifts from any fixed odd prime \(p_0\) has length less than \(\operatorname{ord}_{p_0}(2)\). Indeed, at that many steps the next value \(1+2^u(p_0-1)\) is a proper multiple of \(p_0\). Thus a long run cannot grow out of a fixed bottom vertex. Using the fixed compressed shape, each bounded-prime prefix stabilizes in finitely many nodes. Once a retained multiplier or any child value escapes, all its ancestors escape. Moreover, vertices above any numerical cutoff \(N\) are covered by at most the fixed number of upward leaf paths. Their total gain is bounded by the fixed power of \((N+1)/(N-1)\) and tends uniformly to 1 as \(N\to\infty\). The full subtree gains therefore converge to the gain of the finite fixed part.

Use these compressed polynomials in the irreducibility arguments from the [binary Aurifeuillean proof](r1-primitive-subtree-irreducibility.md), [other binary packets](primitive-seed-binomial-irreducibility.md), or [even core packets](exponent-seed-subtree-irreducibility.md). A common factor on a lower-dimensional torus translate still forces the whole stripped seed to equal the root prime. The minimal S-unit subblock containing the leading seed term again establishes a fixed ratio between that term and the full product of multipliers. Indeed every compressed monomial comparable to the leading term can omit only fixed variables. The fixed-part denominator argument now applies without change. In particular any packet with a nontrivial constant to strip is impossible, as is every even-core packet by its positive total dyadic valuation. For binary packets in which the whole seed is the primitive root, only the neutral case remains. The Fermat seed lies above its leading dyadic power, and the first Aurifeuillean plus factor does also. The first Aurifeuillean minus factor is excluded by the ordinary neutral ladder, whose forced composite vertex applies regardless of chain length. This proves the claimed extension for the listed regimes.

## Purely unit unary roots in odd prime-power packets

Now suppose the entire subtree of a primitive root is an uncharged leaf followed by \(u\ge0\) unit shifts. Write its leaf \(2^k-1\). Then

\[
 p=1+2^{u+1}(2^{k-1}-1)=2^{k+u}-2^{u+1}+1.
\]

Let the primitive index be \(2^{t+1}r^j\), where \(t\) and odd prime \(r\) are fixed and \(j\to\infty\). The index divides \(p-1\). Its odd part therefore gives

\[
 k\equiv1\pmod{\operatorname{ord}_{r^j}(2)}.
\]

The order is a fixed positive multiple of \(r^j\) for sufficiently large \(j\), by lifting the exponent from the order modulo \(r\). In particular \(k\gg_r r^j\), and the root is exponentially large in the packet parameter. It remains to apply the compressed S-unit argument and rule out the possibility that the root is the entire stripped seed. If any fixed factor \(C>1\) is stripped, this is already impossible by the gain comparison above. Assume it is not.

When \(t\ne1\), put \(X=2^{2^t r^{j-1}}\). The primitive seed polynomial is

\[
 H(X)=\frac{X^r+1}{X+1}=X^{r-1}-X^{r-2}+\cdots-X+1.
\]

If \(p=H(X)\), the neutral matching argument gives \(2^{k+u}=X^{r-1}\). Thus

\[
 2^{u+1}=X^{r-1}-H(X)+1=X^{r-2}-X^{r-3}+\cdots+X.
\]

For \(r\ge5\), division by \(X\) leaves an odd integer greater than 1, impossible for a power of 2. At \(r=3\), this forces \(u+1=\log_2 X\) and \(k=\log_2 X+1\). If \(\log_2 X\) is odd, this is an even leaf exponent greater than 2. If \(\log_2 X\) is even, the same even-exponent composite ladder applies.

When \(t=1\), use the two [prime-power signed factors](primitive-seed-binomial-irreducibility.md). One is normalized above 1 and so cannot be neutral. The below-1 sign has neutral \(\log\rho=Y^{-1}+O(Y^{-3})\), where \(Y=2^{(r^{j-1}-1)/2}\). Its leading exponent is \(k+u=(r-1)r^{j-1}\) by exact neutral matching. The formula for this unary root gives instead

\[
 \log\rho=-\log\big(1-2^{1-k}+2^{-(k+u)}\big).
\]

Since \(r\ge3\), the last term inside the logarithm is \(o(Y^{-2})\). Matching the leading term forces \(2^{1-k}=Y^{-1}\) eventually, since their ratio is a power of 2. But the resulting quadratic coefficient of the logarithm is \(1/2\), whereas the required gain has zero quadratic coefficient. This contradiction excludes the other sign. Thus no purely unit unary primitive root exists for sufficiently large \(j\) at any fixed binary height.

## Root counts from fast-run congruences

For an R1 packet of primitive order \(4\ell\), let \(d_\ell=\operatorname{ord}_\ell(2)\) and \(N\) be the packet's binary logarithm. A purely unit unary root has leaf exponent \(k\equiv1\pmod{d_\ell}\) by the same root-minus-one formula. Distinct such roots have distinct Mersenne leaves. The total cost of the selected leaf exponents is at most \(N+1\), because ordinary cancellation of the entire packet gives \(2^Bq^J=S\rho<2S\). Thus if there are \(R_0\) purely unit unary roots,

\[
 \frac{d_\ell R_0(R_0+1)}2\le N+1.
\]

With largest root logarithm \(L\), their full log mass is at most \(L\sqrt{2(N+1)/d_\ell}\). In particular they carry negligible mass whenever \(L=o(\sqrt{Nd_\ell})\).

An elementary order count makes this a power-scale restriction for most prime labels. In a dyadic interval \([X,2X]\), every prime \(\ell\) with \(d_\ell\le X^{1/2-\epsilon}\) divides the product of \(2^j-1\) over \(1\le j\le X^{1/2-\epsilon}\). The logarithm of that product is \(O(X^{1-2\epsilon})\), so there are \(O(X^{1-2\epsilon}/\log X)\) such primes. Consequently almost all prime labels satisfy \(d_\ell\ge\ell^{1/2-\epsilon}\) for any fixed \(\epsilon>0\), after a harmless adjustment of \(\epsilon\) between interval endpoints. For these labels, if \(L=o(\ell^{3/4-\epsilon/2})\), asymptotically all the packet mass comes from root subtrees with a fork, a charged vertex, or a non-unit shift. This density statement concerns the labels and does not assume that putative witnesses choose labels at random.

## Neutral prime-power exceptions for arbitrary unary paths

The neutral case of a whole prime seed in the fixed-odd-prime-power argument can be excluded for any unary path, without bounding its number of non-unit steps. This allows the fixed-exceptional-step compressed theorem for unary paths to extend to both signed half-packets and the unsigned prime-power packets.

Suppose a neutral unary path had proposed gain

\[
 \rho=1+V^{-1}+\beta V^{-2}+O(V^{-3}),\qquad V=2^A,\quad \beta<1,
\]

as in the below-1 signed normalization or in an unsigned neutral prime-power packet. The upper endpoint for this gain is eventually smaller than \(1+1/(V-1)\), so every ordinary prime is greater than \(V-1\). The maximum gain of a path from its leaf \(r\) is \((r+1)/(r-1)\), forcing \(r\le2V+O(1)\). Since \(r\) is a Mersenne prime, one must have \(r=2V-1\). In particular \(A\) is even for large \(A\).

Let \(p_j\) be the last vertex of the initial run of unit shifts from \(r\). The gain through that vertex equals

\[
 \frac V{V-1}(1-1/p_j).
\]

The path either ends there or its next vertex is at least \(4p_j-1\). In the latter case its remaining gain is at most \(4p_j/(4p_j-2)\), by the same telescoping cap. Thus in either case the full gain is at most \((V/(V-1))(1-1/(2p_j-1))\). The proposed gain is within \(O(V^{-2})\) of \(V/(V-1)\), so \(p_j\gg V^2\). Since \(p_j=1+2^{j+1}(V-1)\), the initial unit run has at least \(A-O(1)\) steps.

But this long unit run contains a composite. If the odd part of \(A\) is at least 3, put \(u=2^{v_2(A)}\). The ladder vertex \(1+2^{2u-1}(V-1)\) is a proper multiple of \(2^u+1\), and its index \(2u-1\le2A/3\) lies inside the run for large \(A\). If \(A=2^s\), the ladder vertex at index 1 is divisible by 7 for odd \(s\ge3\), and the vertex at index 5 is divisible by 13 for even \(s\ge4\). Thus the neutral unary path cannot exist.

In the unsigned prime-power case the proposed gain is \((1+V^{-1})/(1+V^{-r})\), so \(\beta=0\) for odd \(r\ge3\). In the below-1 signed prime-power case the proposed log gain is \(1/V+O(V^{-3})\), so \(\beta=1/2\). This gives the stated extension without restricting the lengths or locations of the allowed exceptional unary steps.

## Negligible mass for fixed lower templates at odd prime powers

The prime-power count also applies when the bottom of the root subtree has a fixed template rather than being entirely unit unary. Suppose a root is obtained from a variable uncharged Mersenne leaf \(2^k-1\) by a fixed finite list of ordinary suppliers with fixed multipliers, optionally with fixed ordinary side subtrees, and then an arbitrarily long final unary run of unit shifts. For each fixed template there are positive integers \(a,c\) such that the root takes the form

\[
 p=1+2^u(a2^k-c),\qquad u\ge0.
\]

This follows from the affine shift equations in the lower template and the formula for a final unit run. At primitive order \(2^{t+1}r^j\), it forces \(a2^k\equiv c\pmod{r^j}\). If \(v_r(a)\ne v_r(c)\), this is impossible for sufficiently large \(j\). Otherwise remove that common fixed power of \(r\). The surviving values of \(k\) lie in at most one progression modulo \(\operatorname{ord}_{r^{j-O(1)}}(2)\gg_r r^j\). Since \(k\le\log_2 S+O(1)=O(r^j)\), only boundedly many leaf exponents are possible in each packet. A leaf belongs to at most one root by ordinary supplier uniqueness. Thus each template accounts for only boundedly many roots.

Each such root has sublinear log height by the compressed S-unit argument. If its shape has fixed ordinary side subtrees, a nonempty fixed set already excludes the common-factor case by the gain denominator argument. If there are no side subtrees, any neutral exception is ruled out by the arbitrary-unary ladder just proved. Consequently the entire logarithmic mass of these roots is \(o(r^j)\), for any fixed finite list of templates. This estimate allows arbitrarily long final unit runs and makes no assumption on the number of roots outside these classes.
