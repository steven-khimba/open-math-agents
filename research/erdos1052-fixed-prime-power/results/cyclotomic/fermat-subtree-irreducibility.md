# Large Fermat roots require unbounded ordinary subtrees

Fix an odd core \(q^e\). Suppose a sequence of putative
unitary-perfect witnesses has \(a=2^t m\) with \(t\to\infty\)
and \(m\) odd. Fix an odd divisor \(d\) of each \(m\), set
\(E=2^t,\ X=2^E\), and take the packet with seed
\(H(X)=\Phi_{2d}(X)\). Let \(p\) be a root of this packet
whose ordinary descendant subtree has bounded size.
Then

\[
 \log p=o(2^t).
\]

In particular this applies to the pure Fermat branch \(m=1\).
If a packet in the theorem
has boundedly many seed roots, at least one must have an
unbounded ordinary subtree along an escaping sequence.

## Irreducibility on the escaping tori

Use the [bounded-shape gcd argument](r1-primitive-subtree-irreducibility.md).
Fix a rooted ordinary tree shape and write
\(P_v=M_v\prod_{z\text{ child of }v}P_z-1\), where
\(M_v=2^{b_v}q^{j_v}\) is the corresponding shift multiplier.
The root polynomial \(P\) evaluates to \(p\). The coordinates
\(X,M_v\) are rational \(\{2,q\}\)-units and have logarithmic
heights \(O_d(E)\), since \(p\le H(X)\) and each \(M_v\le p+1\).

On a connected exceptional torus translate through an actual
point at \(t_0\), use integral monomial coordinates with seed
coordinate \(X=2^{E_0}T^u,\ E_0=2^{t_0},\ u\ge1\). At the
actual rational points, \(u\mid 2^t-2^{t_0}\). If
\(u=2^b u_0\) with \(u_0\) odd, then \(b\le t_0\) by taking
the valuation of the difference for \(t>t_0\).

The polynomial \(H(2^{E_0}T^u)\) is irreducible over
\(\mathbb Q\). To see this, take a root \(z\) and put
\(\zeta=2^{E_0/2^b}z^{u_0}\). Then \(\zeta^{2^b}\) is a
primitive \(2d\)-th root of unity, so \(\zeta\) is primitive
of order \(2^{b+1}d\). In \(K=\mathbb Q(\zeta)\) the
ramification index at 2 is \(2^b\). The normalized valuation of
\(z^{u_0}=2^{-E_0/2^b}\zeta\) is \(-E_0\), coprime to \(u_0\).
In \(K(z)\), the extension of this valuation gives \(z\) a
valuation with denominator \(u_0\). The ramification index
and field degree over \(K\) are therefore at least \(u_0\),
and the binomial equation bounds the degree above by \(u_0\).
Since \(K\subseteq\mathbb Q(z)\), this gives
\([\mathbb Q(z):\mathbb Q]=u_0\,2^b\varphi(d)\), exactly the
degree of the substituted polynomial. Irreducibility also
holds in the rational Laurent ring with any other independent
torus coordinates.

## A common factor would contradict the packet gain

If the restricted seed and root polynomials share a factor
on the translate, the entire restricted \(H\) divides \(P\).
Clear the fixed coefficient denominators. Evaluation at the
S-unit points then shows that the seed value divides \(Dp\)
outside \(\{2,q\}\) for some fixed integer \(D>0\). Every fixed
odd prime \(s\) eventually fails to divide \(X^d+1\).
Indeed, for \(t\ge v_2(\operatorname{ord}_s(2))\), the order of
\(X\) modulo \(s\) is odd. Since \(H(X)\mid X^d+1\), for large
\(t\) the seed meets neither \(q\) nor the prime divisors of
\(D\). It follows that \(p=H(X)\) and that the bounded subtree
is the whole packet.

Pass to fixed total charge \(j\) in the subtree and to a
subsequence on which each vertex either stays fixed or
escapes. Its exact gain is \(2^Bq^j/p\), where \(B\) is the
sum of dyadic shift valuations. Since
\(p/2^{\varphi(d)E}\to1\), the integer
\(B-\varphi(d)E\) is bounded and may be fixed, say at \(B_0\).
Its limiting gain is \(2^{B_0}q^j\). It is also the gain of
the fixed ordinary vertices. If those vertices are nonempty,
their largest prime occurs in the reduced denominator of the
gain, because it is larger than every ordinary prime that
could supply it within the fixed set. This contradicts the
dyadic denominator. Hence the fixed set is empty and
\(2^{B_0}q^j=1\), which forces \(j=B_0=0\). Thus any common
factor would require the exact neutral gain
\(X^{\varphi(d)}/H(X)\). For \(d=1\), this gain is less
than 1. For general \(d\), put \(s=d/\operatorname{rad}(d)\)
and \(V=X^s\). The cyclotomic Möbius product gives

\[
 \log(H(X)/X^{\varphi(d)})
 =\mu(\operatorname{rad}(d))\log(1+1/V)+O(V^{-3}),
\]

since the next contributing divisor of \(d\) is at least
\(3s\). If the leading coefficient is positive, the
proposed neutral gain is below 1. Otherwise its logarithm
is \(1/V-1/(2V^2)+O(V^{-3})\). Every ordinary vertex is
then \(\gg V\). Exactly as in the
[neutral signed packet argument](escaping-cyclotomic-subtrees.md),
bounded-ratio vertices lie on unary chains from Mersenne
leaves and have fixed forms \(2^kV-C\) on a subsequence.
Their first-order coefficients must sum to 1, and their
second-order coefficients are positive. Their gain alone
exceeds the proposed full gain, again a contradiction.

Now apply the outside-\(S\) gcd estimate to a hypothetical
subsequence with \(\log p\ge\epsilon_0 E\) for fixed
\(\epsilon_0>0\). Outside a finite union of proper torus
translates, the upper bound is \(o(E)\) in the sense that its
coefficient can be chosen arbitrarily small. On each translate
that still contains an escaping subsequence, use the same
estimate in Laurent coordinates after clearing monomial
units. Coprimality there follows from the preceding argument,
and their heights are still \(O_d(E)\) with a translate-dependent
constant. Dimension decreases each time, so no escaping
subsequence remains. In dimension one, a Bézout identity for
the two coprime Laurent polynomials already bounds the
outside-\(S\) common divisor by a fixed integer after clearing
coefficients. The gcd input is [Levin–Wang, Theorem 1.12(a)](https://arxiv.org/pdf/1903.03876#page=6).

This rules out exponentially large roots of any fixed bounded
ordinary subtree shape. It leaves open packets with many
smaller roots and packets with unbounded root subtrees.
