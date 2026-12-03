# Large Fermat roots cannot concentrate their shift valuations at finitely many vertices

Fix an odd prime power core \(q^e\). Suppose pure Fermat
packets occur with \(t\to\infty\), and put \(E=2^t\).
Select any nonempty collection of ordinary root components,
and let \(p\) be the product of their Fermat roots. Suppose
\(\log_2 p\ge\epsilon E\) for a fixed \(\epsilon>0\).
For any fixed \(L\), the sum of the dyadic shift valuations
**outside** the \(L\) largest-shift vertices of the selection
is \(\gg_{q,e,\epsilon,L}E\).

The theorem allows arbitrarily many ordinary leaves,
branches, and nonunit unary shifts in the selected forest.
In particular, a bounded number of leaves cannot account
for all but \(o(E)\) of the dyadic span in a selection
carrying a positive fraction of the root logarithmic mass.
The selection may be the whole packet.

## Polynomial with moving coefficients

Suppose along a subsequence that at most \(L\) marked
vertices leave unmarked dyadic span \(W=o(E)\). The
number of marks can be fixed. Denote their shift
valuations by \(b_1,\ldots,b_L\). Take variables
\(X_1,\ldots,X_L\) evaluating to \(2^{b_1},\ldots,2^{b_L}\).
Write the tree recursively as
\[
 P_v=c_v\prod_{w\text{ child of }v} P_w-1
\]
where \(c_v\) is the true shift multiplier
\(2^{b_v}q^{j_v}\) at an unmarked vertex and
\(X_iq^{j_v}\) at the \(i\)-th marked vertex.
Take \(P\) to be the product of the selected root polynomials.
This integer polynomial is multiaffine
in the marked variables, since a mark appears only
once. It evaluates exactly to \(p\).

If the selection has \(n\) vertices, the coefficient
\(\ell^1\) norm is at most \(2^n2^Wq^e\). This follows
by using the product of the child norm bounds, each
at least 1, and charging a factor of 2 for the
subtracted constant at each vertex. Since \(n\le W+L\),
the coefficient height is \(o(E)\). The degree is bounded
even when the shape and the number of unmarked vertices
vary without bound.

## Removing every asymptotically small exponent relation

Pass to a subsequence on which the ratios of
\(a=(E,b_1,\ldots,b_L)\) to \(E\) converge to
\(\lambda=(1,\lambda_1,\ldots,\lambda_L)\).
The ratios are bounded by the component gain bound
and the fixed \(q\)-charge. Choose a rationally
independent basis of the span of these limits from
the listed entries, starting with the entry 1.
Write the corresponding indices as \(i_0=0,i_1,\ldots,i_s\).
There is a fixed positive integer \(M\) and fixed
integers \(c_{ij}\) such that
\(\lambda_i=\sum_j c_{ij}\lambda_{i_j}/M\).
For \(i=0\) choose \(c_{00}=M,\ c_{0j}=0\) for \(j>0\).

Set \(z_j=\lfloor a_{i_j}/M\rfloor\) and
\(Z_j=2^{z_j}\). Then, at the actual points,
\[
  2^{a_i}=2^{s_i}\prod_j Z_j^{c_{ij}},
  \qquad s_i=o(E).
\]
Here \(s_0=E\bmod M\) can be fixed at \(r\) on a
subsequence. Thus the seed becomes the fixed polynomial
\(G(Z_0)=1+2^r Z_0^M\). The root polynomial after
substitution is a Laurent polynomial of bounded degree,
with coefficients in \(\mathbb Z[1/2]\) and height \(o(E)\).
A fixed monomial clears its negative degrees, changing
the evaluated root only by a power of 2. Write \(P'\)
for this polynomial.

For any fixed nonzero integer vector \(m\),
\(\sum_j m_j z_j\) is asymptotic to a nonzero constant
times \(E\), by rational independence. Thus no fixed
nontrivial character of the new S-unit tuple can have
logarithmic height \(o(E)\). This removal of all
small-height relations uses the limiting exponent ratios,
rather than assuming they are independent.

## Large common divisibility forces the whole seed

The polynomial \(G\) is irreducible over \(\mathbb Q\).
Write \(M=2^b m\) with \(m\) odd. For large \(t\),
\(r=2^b u\) and \(\gcd(r,m)=1\) if \(m>1\), because
\(r\equiv2^t\pmod M\). For a root \(x\) of \(G\),
\(\zeta=2^u x^m\) is a primitive \(2^{b+1}\)-st
root of unity. In \(\mathbb Q(\zeta)\) the normalized
valuation above 2 of \(x^m\) is \(-r\), since the
ramification index is \(2^b\). Its extension to
\(\mathbb Q(\zeta,x)\) gives \(x\) valuation \(-r/m\),
whose reduced denominator is \(m\).
Thus the degree above \(\mathbb Q(\zeta)\) is at least
\(m\), and is exactly \(m\) by the binomial equation.
When \(m=1\) it is immediate. The total degree is \(M\),
proving irreducibility. The same holds in the polynomial
ring with the other \(Z_j\).

If \(G\) and \(P'\) are coprime infinitely often,
apply Grieve and Wang's moving gcd theorem
(Theorem 1.2) on that subsequence. Degrees are fixed
after taking a subsequence; a constant \(P'\) would
already have height \(o(E)\) at evaluation, impossible.
The seed has constant term 1, coefficient heights
are \(o(E)\), and maximum S-unit coordinate height
is comparable to \(E\). Their exceptional alternative
would give a nonzero fixed character of height
\(o(E)\) on an infinite subsequence, which was
excluded above. The other alternative makes the
log gcd arbitrarily small relative to \(E\).
It contradicts divisibility of both values by \(p\)
outside 2. [Grieve and Wang, Theorem 1.2](https://arxiv.org/abs/1902.09109)

Therefore \(G\) divides \(P'\) for infinitely many
indices. Since the leading coefficient of \(G\) in
\(Z_0\) is a unit in \(\mathbb Z[1/2]\), polynomial
division by \(G\) keeps the quotient in
\(\mathbb Z[1/2][Z_0,\ldots,Z_s]\). Evaluation at the
actual powers of 2 shows that \(2^E+1\) divides \(p\)
outside 2. Both are odd, so \(p=2^E+1\), contradicting
that the factor was proper whenever the selection is a proper
part of the seed forest.

## The whole packet

Assume \(W=o(E)\) as above. Discard marks whose
shift-to-\(E\) ratios tend to zero, adding only \(o(E)\)
to \(W\). The remaining marks have valuations
\(\gg E\), and there is at least one, since the total
packet span is \(E+O_{q,e}(1)\). No root is marked,
since every Fermat root has shift valuation 1.

Replace each marked shift multiplier by zero in the
tree recursion. All resulting labels are odd. The
product \(P_0\) of the root proxies agrees with \(2^E+1\)
modulo \(2^H\), where \(H\) is the least remaining
marked shift valuation. The same norm bound gives
\(|P_0|\le2^{o(E)}\). For large \(t\), the proxy product
is therefore exactly 1, using its congruence modulo
\(2^{\min(H,E)}\).

Some seed root \(r_*\) is \(2\bmod3\), since their
product is \(2^E+1\equiv2\bmod3\). If the repeated core
is \(q=3\), its shift multiplier contains 3.
If \(q\ne3\), the shift of \(r_*\) has ordinary child 3,
whose proxy is still \(2^2-1=3\). In either case
the proxy at \(r_*\) equals \(6D-1\) for an odd
integer \(D\). It is neither \(1\) nor \(-1\), contradicting
that the integer product of all root proxies is 1.
Thus the whole packet obeys the same nonconcentration
bound; this case requires no moving gcd theorem.

The same argument covers a proper selection whose complement
has logarithmic mass \(o(E)\). Use its exact ordinary
root product \(P_{\mathrm{rest}}>1\) in place of its proxies.
The product of \(P_{\mathrm{rest}}\) with the proxies of
the selected roots is still \(2^{o(E)}\) in absolute
value and congruent to 1 modulo \(2^{\min(H,E)}\).
It would equal 1 as an ordinary integer, impossible
because \(P_{\mathrm{rest}}>1\) divides it.

### An elementary quantitative bound for marked cuts

The same proxy argument has a finite form. Mark \(L\)
vertices of any selected forest, put \(H\) equal to the
least marked shift valuation, and let \(W\) be the total
unmarked shift valuation in the selection. Let \(P_{\rm rest}\)
be the product of the unselected Fermat roots. If the
selection is the whole packet, assume the marks omit its
roots and the ordinary prime 3 (when present). Then
\[
 \min(H,E)\ \le\
 W+L+e\log_2 q+\log_2 P_{\rm rest}+1.
\]
To see the improvement over the crude coefficient norm,
apply the proxy recursion after replacing the marks by
\(-1\). At each unmarked vertex the actual absolute
multiplier times the magnitudes of its child proxies is
a number \(U\ge2\). The proxy has absolute value \(U-1\)
if it is positive and \(U+1\) if it is negative.
Choose one negative child at every negative unmarked
vertex. These choices give disjoint paths that each start
from a marked \(-1\) and on which magnitudes follow
\(x_{i+1}\ge2x_i+1\). The relative inflation factors on
one path have product at most
\(\prod_{i=0}^{k-1}(1+1/(2(2^{i+1}-1)))<2\).
All positive-vertex factors are at most 1.
Thus the absolute product of selected proxies is at most
\(2^{W+L}q^e\). After multiplying by \(P_{\rm rest}\)
it agrees with 1 modulo \(2^{\min(H,E)}\), and cannot
equal 1 by the argument for the whole packet or because
\(P_{\rm rest}>1\). Its absolute value is therefore at
least \(2^{\min(H,E)}-1\), which gives the bound.

For one mark, the [exact affine transport](fermat-half-span-transport.md)
also controls the product of the other components.

## Long unit runs cannot absorb the missing mass

The same nonconcentration theorem holds if the \(L\)
marks are allowed to be either individual shifts or
disjoint neutral unit runs of any lengths. A run counts
for its full length in the marked dyadic span. Thus
no fixed number of individual vertices **and** long
unit runs can carry all but \(o(E)\) of the dyadic mass
in a selection carrying a positive fraction of the
seed logarithm. This applies also to the whole packet.

Indeed, a marked run of length \(u\) has exact affine
form
\[
             x\longmapsto 1+Y(x-1),\qquad Y=2^u.
\]
Use one new variable for the whole run. The resulting
polynomial is still multiaffine in the marked variables.
Each compressed run costs only a bounded factor in
the coefficient norm, since for \(\|P\|_1\ge1\),
\(\|1+Y(P-1)\|_1\le 3\|P\|_1\). Hence its coefficient
height is \(O_{q,e}(W+L)=o(E)\), with \(W\) the
unmarked dyadic span. The marked run lengths simply
replace some of the marked single-shift valuations
in the moving gcd argument.

For the whole packet discard any sublinear marks.
Set the remaining marked variables to zero, giving
\(+1\) at the tops of the marked runs and \(-1\)
at the marked shifts. The proxy product has absolute
value \(2^{o(E)}\) and agrees with the seed modulo
an exponential dyadic power. The root that is
\(2\bmod3\) cannot be part of a marked unit run:
a prime or core factor 3 must occur in that root's
shift, and a sole ordinary child 3 in a unit shift
would give a seed root of 5. This root and its
ordinary child 3, if present, remain untouched by the
marks themselves. Its proxy therefore still has
form \(6D-1\) for odd \(D\), so the proxy product
cannot be 1. This gives the same contradiction.

For a **proper** selected forest there is a further
extension to repetitions of uncharged unary gap words
whose single-period spans are \(o(E)\). Neither the
period nor the word has to be fixed.
A word of total span \(G\) acts by \(x\mapsto2^Gx-C\);
\(n\) repetitions act by \(\alpha+Y(x-\alpha)\)
with \(Y=2^{nG}\) and \(\alpha=C/(2^G-1)\).
Here \(0<C<2^G\), so the coefficient denominators
and numerators cost \(O(G)=o(E)\) per mark.
There are boundedly many marks, hence the coefficient
height stays \(o(E)\).

For each witness, localize the polynomial division at
the period denominators \(2^G-1\) and at 2.
No prime factor of the Fermat seed divides \(2^G-1\):
its order for base 2 is \(2E\), whereas
\(0<G=o(E)\). Thus the localization keeps every
seed prime, even though its additional denominators
move with the witness. The same divisibility
contradiction proves the extension for a proper
selected forest. This extension does not use a
rational proxy for the whole packet.
