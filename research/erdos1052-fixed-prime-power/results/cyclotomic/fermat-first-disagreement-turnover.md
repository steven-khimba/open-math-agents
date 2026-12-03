# The first finite–limit disagreement forces an early opposite label

Fix a repeated prime power \(q^e\). Take finite Fermat witnesses
with \(a=2^t\to\infty\), and pass to a stabilized ordinary limit
\(T\). Let \(S\) be one of the finite ordinary forests, and put
\(X=2^a\). Then
\[
  \log\rho(T)-\log\rho(S)=\log(1+1/X).
\]
Write \(x\) for the smallest differing label. For all sufficiently
late witnesses there is a differing label \(y\) on the opposite
side with
\[
   x<y\ll_e x(1+\log x).
\]
At the first such \(y\), let \(R_S(y),R_T(y)\) be the products of
divergent roots on the two sides, as in the
[disagreement frontier](finite-limit-disagreement-frontier.md).
Then
\[
   R_S(y)R_T(y)\ge xy\gg_e \frac{y^2}{1+\log y}.
\]
In particular a family whose divergent terminal product stays
bounded by a fixed subquadratic power of the cutoff at its
first switch is impossible. The claim allows any number of
ordinary branches.

## Uniform control at the first switch

Suppose first \(x\in S\setminus T\). Up to the first \(T\)-only
label the partial log gain difference in favor of \(S\) is at
least \(\log(1+1/x)\). Common labels cancel and extra \(S\)-only
labels only increase it. The full log difference in that direction
is negative. Thus there must be a \(T\)-only label and the
total log gain of those labels above the cut is at least
\(\log(1+1/x)\gg1/x\). The
[uniform tail estimate](limit-abundance.txt),
\(O_e((1+\log y)/y)\), bounds the first such label
by \(O_e(x(1+\log x))\).

If \(x\in T\setminus S\) and \(x\le X/2\), the same argument
subtracts the full signed discrepancy \(\log(1+1/X)\).
For \(x\ge3\), the remaining amount is at least
\[
   \frac1{x+1}-\frac1X
    \ge\frac1{x+1}-\frac1{2x}
    \ge\frac1{4x}.
\]
This gives the same bound. Finally, if \(x\in T\setminus S\)
and \(x>X/2\), there is a known finite-only Fermat root
\(r\le X+1\). For \(q=3\) take a charged Fermat root; for
\(q\ne3\) take the unique supplier of isolated ordinary 3.
These roots are absent from the limit, by the
[finite–limit disagreement argument](fermat-finite-limit-disagreement.md).
Thus the first opposite label satisfies \(y\le r\le2x+1\)
in the remaining case.

At the cut through \(y\), the divergent subtree on the side
of \(x\) still has a root of label at least \(x\). A common
ordinary label cannot consume a divergent vertex, since
its ordinary children are the same in both forests. On the
other side \(y\) itself is a divergent root. This gives
the stated quadratic lower bound. Stabilization makes \(x\)
and \(y\) tend to infinity.

## A singleton prime-unary exclusive complement is impossible

Now take \(q=3\). Suppose the full Fermat seed \(r=2^a+1\)
is prime and its shift has exactly one ordinary child \(p\).
Then \(p\) is absent from \(T\) for all sufficiently late
members of the sequence. In particular the finite-exclusive
part cannot consist of \(r\) alone.

In fact the [prime-power factor argument](intersection-cut-defect-bridge.md#exact-exclusive-paths-for-the-repeated-prime-3-with-no-delayed-ordinary-attachment)
shows that \(s=a-1=2^t-1\) is prime and that \(r\) spends just
one charge. Thus \(t\) is an odd prime on this late range, and
\[
   p=(2^s+1)/3,\qquad p\equiv1\pmod3.
\]
If \(p\) belonged to \(T\), its exact descendant closure
would be present there. Together with the fixed core this
is the entire finite ordinary forest except \(r\). This
cut contains all charges that can survive in the limit,
because the charged root \(r\) escapes. Set \(V=2^s\).
The exact gain of the omitted part of \(T\) would be
\[
    (1+1/(2V))(1+1/(2V+1))=1+1/V .
\]
Every new label is therefore greater than \(V\). The fixed
core roots have no ordinary supplier in \(T\), and \(p\) is
the only other cut root.

If \(p\) has a first supplier \(z\) in \(T\), a unary step
needs an odd shift valuation since both labels are neutral.
The unit valuation gives \(2p-1<V\), so any unary supplier
has \(z\ge8p-1\). In a mixed step an additional ordinary
child is outside the cut and exceeds \(V\), giving the same
bound. The upward path from \(z\) contributes at most
\(2/(8p-2)=3/(4V+1)\) to the omitted log gain.

Every other omitted vertex is covered by a path starting
at a new neutral leaf. Its exponent is odd and exceeds \(s\).
The exponent \(s+2=2^t+1\) is composite because \(t\) is odd,
so the eligible exponents start at \(s+4\). The whole sum
of those path bounds is at most \(8/[3(16V-2)]\).
Consequently the omitted log gain is at most
\[
    \frac{3}{4V+1}+\frac8{3(16V-2)}
    <\frac1{V+1}\le\log(1+1/V).
\]
The strict inequality holds at \(V\ge16\) after clearing
denominators, with positive difference numerator
\(8V^2-71V+2\). This contradicts the exact tail.

The same comparison applies if the binary part of the cut
has several roots, all neutral, of product \((V+1)/3\):
its first future supplier cannot consume all these roots
at once. If it did, use that product in place of \(p\) in
the path cap, which is unchanged. If no old root is
consumed, the new-leaf bound alone is already too small.
For example, the [primitive-root result for \(3^{11}\)](fermat-exact-seed-transport.md#ordered-prime-refinement-for-core-311)
gives this hypothesis for a late prime Fermat seed with
singleton exclusive complement. In an infinite such family,
each binary root of a cut is eventually supplied in \(T\),
because the later cuts are cofinal and their binary root
products have disjoint primitive order sets
\(2(2^t-1)\). Hence eventually the multiple-root cut must
use at least two distinct first suppliers.

## The two-label exclusive case in core \(3^{11}\)

There is a similar restriction when the finite-exclusive set is
exactly \(\{r,p\}\), where \(r\) is the prime Fermat seed and \(p\)
its sole ordinary child. For core \(3^{11}\) at \(t\ge94\), put
\(s=a-3\) and \(V=2^s\). The
[ordered-prime refinement](fermat-exact-seed-transport.md#ordered-prime-refinement-for-core-311)
gives \(s\) prime, all binary roots of the intersection cut
neutral, and their product
\[
  P=(V+1)/3.
\]
The three factors \((1+2^{-a})(1+1/r)(1+1/p)\) telescope
to \(1+1/V\). All omitted labels therefore exceed \(V\).
The cut has already spent every charge that can survive
in the limit.

As before, the first future supplier involving old binary
roots cannot consume all these roots at once. To see the
stronger path bound needed here, suppose it does so at
\(z\). If its shift has no fresh child, it is \(2^bP\),
where \(b\) is odd by neutrality and \(b\ge3\) because
\(z>V\). If \(b=3\), then
\[
   z=8P-1=(2^a+5)/3\equiv2\pmod5 .
\]
If \(b\ge5\), or if it has a fresh child exceeding \(V\),
the full shift is at least \(32P\). The uncharged
[path comparison at residue 2](residue-path-gain-caps.md)
gives log gain at most \((11/7)/(8P-2)\) in the \(b=3\)
case. It allows arbitrary forks with a second child at
least 7. That condition holds along the omitted paths:
every old binary root grows by primitive order and every
fresh ordinary label exceeds \(V\). In the larger-shift
cases the generic bound \(2/(32P-2)\) is smaller.

An omitted neutral leaf can have exponent \(s+2=a-1\).
If this leaf exists, its label \(4V-1\) is also 2 modulo 5
and its whole path has log gain at most \((11/7)/(4V-2)\).
The exponent \(s+4=a+1\) is composite since \(t\) is odd.
Moreover \(a-3\) prime forces \(t\equiv1\pmod4\) by
reduction modulo 5. Thus \(s+6=a+3\) is composite too.
All other neutral leaf-path contributions sum to at most
\(8/[3(256V-2)]\). The covered log gain would therefore
be at most
\[
  \frac{11}{7(8P-2)}+\frac{11}{7(4V-2)}
        +\frac8{3(256V-2)}
   <\frac1{V+1}.
\]
After clearing denominators the latter difference has
numerator \(160V^3-22443V^2+1794V+16\), positive for
\(V\ge256\). This contradicts the exact target log gain.
If none of the old roots is supplied, omitting the first
summand shows the same contradiction.

In a putative infinite family with this same two-label
exclusive shape, a later intersection cut contains every
fixed label in the limit eventually. Its binary terminal
products have disjoint primitive order sets \(2(2^t-3)\).
Hence no binary root of an earlier intersection cut is
permanent in the limit. The earlier cut must produce at
least two distinct first suppliers, just as in the
singleton-exclusive case.

The [Lean comparison proofs](FirstDisagreementTail.lean) check
the strict numerical contradictions in both exclusive cases.
