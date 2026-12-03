# Separation at an optional Mersenne start

Consider an ordinary prime forest for the q = 3 branch. The label of a parent
\(y\) has the form
\[
y+1=2^b3^j\prod_{x\text{ child of }y}x,\qquad b\ge1,\quad j\ge0.
\]
Ordinary labels are distinct and coprime to 3, and each vertex has at most one
parent. Write \(G(V)=\prod_{x\in V}(1+1/x)\) for the gain. All estimates below
apply to finite forests and to countable forests, by taking limits of
nonnegative finite sums and products.

## Gain on an upward path

If a path starts at \(x\), then its gain is at most \((x+1)/(x-1)\).
Indeed, \(y\ge2x-1\) for each edge, and
\[
1+\frac1y\le
\frac{1-1/y}{1-1/x}.
\]
Multiplying along a path and including the starting factor proves the bound.
The gain strictly above an already included vertex \(x\) is therefore at
most \(x/(x-1)\).

At a charged leaf \(x=2^b3^j-1\), where \(j\ge1\), the first parent has
\(y+1\ge4x\). A parent with positive charge or a second child satisfies the
inequality directly. In the remaining case \(y=2^g x-1\) with \(x\equiv-1
\pmod3\). Odd \(g\) would make \(y\) divisible by 3. By the path bound at \(y\),
the full path gain from the charged leaf is at most
\[
(1+1/x)\frac{4x}{4x-2}=1+\frac3{2x-1}.
\]

## Gap in the contribution of fresh neutral leaves

Let \(p=2^k-1\) be a neutral ordinary leaf, so \(k\) is an odd prime. The
exponents of the larger neutral leaves are distinct odd primes and hence
start at \(k+2\) and increase by at least 2. Thus the sum of the increments
of their upward path gain bounds is at most
\[
u=\sum_{i\ge0}\frac{2}{2^{k+2+2i}-2}
 \le \frac{4}{3(2p+1)}.
\]
For \(u<1\), the product of nonnegative increments \(1+d_i\) is at most
\((1-\sum_i d_i)^{-1}\). The possible minimum including \(p\) and possible
maximum omitting \(p\), if only these fresh neutral leaves are allowed,
therefore have ratio at least
\[
(1+1/p)(1-u)
\ge 1+\frac{2p-1}{3p(2p+1)}>1+\frac1{4p}.
\]

This estimate also separates cut completions with arbitrary finite or
infinite branching. Fix a finite downward-closed cut, and suppose all fresh
neutral leaves other than the optional \(p\) exceed \(p\). Every new vertex
is covered by an upward path from a fresh leaf or from an open cut vertex.
To see this, descend from the new vertex along a child until reaching the
cut or a leaf. Strict descent of positive integer labels makes this finite.
Overlap of the upward paths only increases the product of their upper
bounds. Let \(L\le U\) bound the gain already committed, and let \(V\) bound
the aggregate upper gains on paths starting at charged fresh leaves and
strictly above open cut vertices. Then
\[
\begin{aligned}
G_{\rm absent}&\le U V/(1-u),\\
G_{\rm present}&\ge L(1+1/p).
\end{aligned}
\]
The two possibilities are separated whenever
\[
(U/L)V<(1+1/p)(1-u).
\]
For an explicit sufficient condition, assume \(U/L\le1+1/(16p)\) and
\[
\sum_{x\ {\rm open}}\frac1{x-1}
 +\sum_{x\ {\rm fresh\ charged}}\frac3{2x-1}
 \le\frac1{32p}
\]
in all candidate completions. Then \(V\le1/(1-1/(32p))\), and the ratio
condition holds. A charged-leaf cost cap \(c\) and lower label bound \(m\)
allow the second sum to be replaced by \(3c/(2m-1)\).

The inequality applies at a cut after all smaller fresh neutral starts have
been decided and their contribution included in the bounds on the retained
gain or the open paths. In particular it allows arbitrarily many larger
neutral leaves and gives a deterministic test when other residual terms
are sufficiently small. A large open-path term can cover this gap.

## Gap in the next mark on a pure path

Let \(x\) be the current label on a path that may receive only neutral
unary parents. The permissible exponents \(b\) of the next parent
\(y=2^b x-1\) lie in one parity class. Compare taking \(y\) with
stopping or taking a parent \(z\) at any larger permissible exponent.
Then \(z+1\ge4(y+1)\), so the ratio of minimum added gain in the first
case to maximum added gain in the second case is at least
\[
  \frac{1+1/y}{1+2/(4(y+1)-2)}
  =1+\frac1{2y}.
\]
Thus a residual uncertainty strictly smaller than \(1+1/(2y)\), in
multiplicative ratio, cannot hide the next-mark choice. An earlier
permissible exponent, if available, must already have been ruled out.
The allowed parity is essential. The lemma assumes there are no new
grafts or charges on this particular path.

A different exact compression test uses the current minimum total gain
\(B\), given by stopping every current pure path at its last selected
mark and omitting all remaining optional starts. If \(T>B\) is the
required gain, any single new mark or start \(r<B/(T-B)\) is impossible,
since it would already make the gain at least \(B(1+1/r)>T\). If a
coordinate has current integer mantissa prefix \(v\), the possible
mark labels reached by first taking only unmarked digits are
\(2^i(v+1)-1\), \(i\ge1\). All labels in that list below the threshold
can be skipped simultaneously by a shift of \(v+1\). The minimum \(B\)
is invariant under these skips. At \(T=B\), no further positive
contributions are possible.

## Stronger gaps from the exponent modulo 6

Suppose \(k\ge5\). Every larger neutral prime exponent is congruent to
1 or 5 modulo 6. If \(k\equiv5\pmod6\), the possible positive offsets
are \(6i+2,6i+6\), with \(i\ge0\). Their summed increments satisfy
\[
 u\le\frac{2}{4p+2}\frac{1+1/16}{1-1/64}
   =\frac{68}{63(2p+1)}.
\]
If \(k\equiv1\pmod6\), the possible offsets are \(6i+4,6i+6\), giving
\[
 u\le\frac{2}{16p+14}\frac{1+1/4}{1-1/64}
   =\frac{80}{63(8p+7)}.
\]
For these two sums, use
\(2^d(p+1)-2\ge 2^{d-d_0}(2^{d_0}(p+1)-2)\), where \(d_0\) is the
first possible offset. Substitution in \((1+1/p)(1-u)\) gives a
present-to-absent ratio greater than \(1+4/(9p)\) when \(k\equiv5\),
and greater than \(1+5/(6p)\) when \(k\equiv1\). These improved ratios
can replace the threshold in the cut test.

## Bounding open paths by their first possible parent

An open cut vertex \(x\) only needs to be charged for its future path.
If every possible first parent is at least \(m_x\), the increment
\(1/(x-1)\) in the isolation test can be replaced by \(2/(m_x-1)\).
This follows by applying the path bound at the first new vertex.

For example, let \(s_x\) be a lower bound for the first prime of the
form \(2^b x-1\) whose residue is allowed for a neutral unary parent.
Then \(m_x=\min(s_x,6x-1)\) is valid with arbitrary grafts and remaining
charge. A parent with positive charge has \(y+1\ge6x\), and a parent
with at least two children has \(y+1\ge10x\), since ordinary labels are
at least 5. If no charge remains, \(m_x=\min(s_x,10x-1)\) is valid.
Trial division or a compositeness witness can raise \(s_x\).
