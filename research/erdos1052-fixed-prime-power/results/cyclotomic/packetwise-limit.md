# Prime forests separated by cyclotomic factor

Here \(q^e\) is fixed. Suppose there are witnesses with \(a_i\to\infty\),
and write \(a_i=2^{t_i}m_i\), with \(m_i\) odd. The bounded multiplicity
results give a uniform bound on the number of ordered prime divisors of
\(m_i\) and on their multiplicities. On a subsequence write
\[
 m_i=\prod_{j=1}^s\ell_{i,j}^{h_j}
\]
with \(s,h_j\) fixed. Choose the subsequence so that each \(\ell_{i,j}\),
and also \(t_i\), is eventually constant or tends to infinity. Put
\(x_i=2^{2^{t_i}}\). The divisors of \(m_i\) now have a fixed finite set
of labels \(\boldsymbol\alpha=(\alpha_1,\ldots,\alpha_s)\), with
\(0\le\alpha_j\le h_j\). Write \(d_i=\prod_j\ell_{i,j}^{\alpha_j}\) for
the divisor belonging to a given label.

## Limits retain the individual gains

Let \(S_{i,\boldsymbol\alpha}\) be the ordinary support assigned to the
cyclotomic seed \(\Phi_{2d_i}(x_i)\). Include the fixed core as one
additional label. Choose a diagonal subsequence for the indicator
functions of every label on every prime. For each label, the indicators
stabilize at all fixed finite cutoffs, giving a corresponding limiting
support \(S_{\boldsymbol\alpha}\). Distinct supports are disjoint, and
closure under ordinary shift factors and unique ordinary suppliers are
preserved in each support. These claims follow because each purported
failure involves only a finite set of primes. Any finite set of
\(q\)-charges in the limit is likewise inherited from a finite witness.

For each label the uniform tail estimate in
[the compactness note](limit-abundance.txt) applies unchanged to the
ordinary support of that label. Its vertices form the same kind of
supplier forest and the total charge is at most \(e\). Hence if the gains
of the finite packets converge, that limit is exactly the product over
the limiting support, taken in increasing finite cutoffs.

For the label \(\boldsymbol\alpha\), set
\[
 U_i=\frac{\Phi_{2d_i}(x_i)}{x_i^{\varphi(d_i)}}.
\]
The exact packet equation has gain \(K_i/U_i\), where
\(K_i=2^{k_i}q^{J_i}\), \(k_i\) is an integer and \(0\le J_i\le e\).
The bounds \(2/3<U_i\le3/2\) and \(1\le K_i/U_i<2\) leave finitely
many values for \(K_i\). Take a further subsequence so that it is fixed
at \(K\) for each label. The expression for \(U_i\) is the finite product
\[
 U_i=\prod_{u\mid\operatorname{rad}(d_i)}
     (1+2^{-A_i u})^{\mu(\operatorname{rad}(d_i)/u)},\qquad
 A_i=2^{t_i}d_i/\operatorname{rad}(d_i).
\]
Every exponent \(A_i u\) for a fixed subset of prime labels is eventually
constant or tends to infinity. Thus \(U_i\) has a rational limit.

## Which packets must contain infinitely many primes?

If \(t_i\to\infty\), or if some escaping prime in this packet has
multiplicity at least 2, then \(A_i\to\infty\) and \(U_i\to1\).
Every charged packet of this kind has gain limit \(K=2^kq^J>1\).
A finite nonempty prime set cannot have this abundance. Its largest
ordinary prime must divide any denominator of its abundance, since no
odd shift from a member of the set can supply this prime. See
`largest_prime_dvd_abundance_denominator` in
[the Lean lemma](PacketDenominator.lean). The reduced denominator of
\(K\) is a power of 2. Hence the limiting packet has infinite support.

Now let \(t_i=t\) be fixed, and suppose an escaping prime occurs in the
packet but every escaping prime in it has multiplicity 1. Let \(b\)
be the product of all the fixed prime powers in this packet and let
\(r\ge1\) count the escaping primes in it. Put \(x=2^{2^t}\) and
\(U_b=\Phi_{2b}(x)/x^{\varphi(b)}\). In the finite product above all
subsets containing an escaping prime contribute a factor tending to 1.
For the remaining subsets, the Möbius sign gains a factor of
\((-1)^r\). Therefore
\[
 U_i\longrightarrow U_b^{(-1)^r},\qquad
 \rho(S_{\boldsymbol\alpha})=K U_b^{-(-1)^r}.
\]
If \(r\) is odd, this target has a power of 2 in the denominator
and is strictly greater than 1. The equality to 1 is impossible
because \(\Phi_{2b}(x)\) is an odd integer greater than 1, multiplied
only by a power of 2 and a nonnegative power of \(q\). Thus every such
label has infinite support even at zero charge.

If \(r\) is even, the target denominator divides a power of 2 times
\(\Phi_{2b}(x)\). Every ordinary prime divisor of \(\Phi_{2b}(x)\)
belongs to the separate, fixed label \(b\), since that seed factor is
constant and unique supply assigns its divisors to it. None belongs
to the limiting escaping packet. Therefore its abundance cannot be
the product of a finite nonempty support either. In this case the
claim of infinite support holds whenever the target is greater than 1.

## Consequence for infinite chains

Each infinite limiting packet has infinitely many Mersenne leaves or
at least two infinite pure prime tails. For finitely many Mersenne
leaves this follows by covering it with finitely many upward chains
and applying the single-ray irrationality theorem to its rational
gain. The finite prefix outside a single tail has rational abundance.

In particular, when \(t_i\to\infty\), every squarefree divisor label
charges for sufficiently large (i). With finitely many Mersenne
leaves in the entire colored forest, this forces at least
\(2^{s+1}\) distinct pure infinite tails. When \(t_i=t\) and exactly
(v>0) prime labels escape, the labels with an odd number of escaping
primes, each taken to exponent 1, force at least
\[
  2^v\prod_{j {\rm fixed}}(h_j+1)
\]
distinct pure infinite tails under the same finiteness hypothesis.
These conclusions exclude a rational product assembled by putting
single tails into different cyclotomic packets. The possible
interaction of two or more tails within a single packet remains.
