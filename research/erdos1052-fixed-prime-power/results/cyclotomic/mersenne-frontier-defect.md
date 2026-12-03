# A Mersenne root needs spectators when it is consumed

Consider a rational-gain ordinary forest, or a finite fixed-core
binary packet. At a downward cut let \(Q\) be the product of its
ordinary roots and let \(W\) be its exact numerator from binary
and repeated receipts. For a limiting target \(R=\alpha/\beta\),
write the positive integer defect as
\[
  d=\alpha Q-\beta W=\alpha Q-B2^N
\]
when the odd part \(B\) of \(\beta W\) is fixed. This is automatic
after the last charged vertex of a fixed-core limiting forest.
In a finite \(q^w\) binary gain lane \(R=q^w/2^D\), divide out
the current charge factor from the defect. Then at every cut
one can use
\[
   d=q^{w-J}Q-2^{S+D}
\]
with current charge \(J\). Here the effective coefficient
\(\alpha=q^{w-J}\) is at most \(q^w\) and \(B=1\).

## The local congruence

If a Mersenne prime \(u=2^k-1\) remains a root of the cut,
reduce \(N\) modulo \(k\) to \(s\in[0,k)\). The relation
\[
     d+B2^s=n u
\]
holds for an integer \(n\ge1\). If \(B=1\), it immediately gives
\[
                    d\ge (u-1)/2 .
\]
For general \(B\) there is the uniform bound
\[
                    d\ge u/(2B)-(B+1).
\]
Indeed if \(d\ge u/2\) this is immediate. Otherwise \(B2^s\ge
u/2\), and \(n\le B+1\) since \(2^s\le2^{k-1}\).
Also \(n2^k-B2^s=n+d>0\) is a multiple of \(2^s\). Thus
\(d\ge2^s-n\ge u/(2B)-(B+1)\). These inequalities apply
at **every** cut until the Mersenne root is supplied. They do
not impose a constraint on other branches or on the root count.

There is a charged version. If \(u=2^kq^j-1\) is an ordinary
frontier root in the normalized \(q^w\) lane, write the power
of 2 in the defect as \(N=k h+s\), \(0\le s<k\). Then
\(q^{jh}d+2^s\equiv0\bmod u\), whence
\[
                   d\ge (u-1)/(2\cdot q^{jh}).
\]
For \(j=0\) this is the preceding exact bound.

## The retained root product at the supplier

Let \(y\) be the first supplier of the Mersenne leaf \(u\)
and use the numerical cut immediately before \(y\).
Write \(Q=uD_{\mathrm{old}}P\), where \(D_{\mathrm{old}}\) is the product of the other roots
consumed by \(y\), and \(P\) is the product of those retained.
Let \(K\) be the number of roots in this cut, and \(e\) an
upper bound on the number of still possible charged leaves.
The stage at \(y\) need not be unary.

From each cut root the path starting at its first future
supplier contributes log gain at most \(2/(y-1)\). At most
\(e\) charged fresh leaves contribute another
\(2e/(y-1)\). The neutral fresh leaves contribute at most
\(8/(y+1)\) by their distinct exponents. Thus the whole
remaining log gain is at most \((2K+2e+8)/(y-1)\).
For a finite binary packet of gain \(R/(1+2^{-a})\),
the logarithmic normalization costs at most \(2^{-a}\).
All labels of that packet are at most \(2^a+1\), so this
cost is at most \(1/(y-1)\). For an exact rational limit
the cost is zero.

Since \(d/(\alpha Q)=1-\rho(\mathrm{cut})/R\) is at most the
remaining log gain including normalization, and \(y\ge
2uD_{\mathrm{old}}-1\), it follows that
\[
       d\le \alpha(2K+2e+9)P .
\]
In the normalized \(q^w\) lane this proves
\[
  \boxed{\quad P\ge
   \frac{u-1}{2\cdot q^w(2K+2e+9)}.\quad}                  \tag{1}
\]
Thus even an actual finite witness needs substantial retained
root mass when a large Mersenne leaf is consumed. In particular
a merge consuming the whole frontier cannot consume a large
largest neutral leaf. Indeed in that case \(P=1\) and
\(K\le e+\log_2(u+1)\), by taking one distinct leaf below each
root and using the size of the largest neutral leaf.

## An actual finite spine family is bounded

Suppose a fixed \(q^w\) binary packet has one ordinary spine
with all off-spine vertices singleton neutral Mersenne leaves.
Allow arbitrary spine length, arbitrary odd charges on the
spine, arbitrary attachment times, and arbitrarily many leaves
per graft. If \(m\) side leaves attach at a graft with \(r\)
strictly later side leaves, the numerical cut before the graft
has at most \(r+m+1\) roots. Its retained product \(P\) uses only
later side leaves that have already appeared by that numerical
cut. Hence (1) bounds every leaf \(u\) at this graft by
\[
              u\le C_{q,w}(r+m+1)\prod_{\ell\text{ later}}\ell .
\]
Writing \(H_r\) for the log product of the last \(r\) side
leaves, with suffixes taken at graft boundaries, gives
\[
 H_{r+m}\le(m+1)H_r+m(\log C_{q,w}+\log(r+m+1)),\qquad H_0=0.
\]
Since \(m+1\le2^m\), divide by \(2^{r+m}\) and sum over
grafts backwards. The additive terms are bounded by the
convergent sum of \(n(\log C_{q,w}+\log(n+1))/2^n\).
Thus \(H_r=O_{q,w}(2^r)\). At a graft containing the largest
side leaf \(2^k-1\), one has \(m\le k\), so its inequality
above gives \(k\ll_{q,w}2^r+\log(r+k+1)\). In particular the
largest leaf must be followed by at least
\(\log_2 k-O_{q,w}(1)\) smaller side leaves in strictly later
grafts.

Thus this family has no unbounded run of binary exponents
if a largest side leaf is followed by a bounded number of
later grafts, even with arbitrarily many leaves per graft.
Indeed, for the last graft the largest leaf satisfies
\(u\le C_w(m+1)\) with \(m\le\log_2(u+1)\), so its labels
and leaf count are bounded. Induction backwards over a
bounded number of grafts bounds \(P\) and \(r\) in the
same inequality at each stage. This includes increasing
graft order despite arbitrarily many pending leaves and an
arbitrarily long spine. The bottom spine label must also remain bounded
along any putative unbounded sequence: if it escaped, the
gain of the whole spine would tend to one by the upward
path bound. Passing to a fixed subset of the bounded side
leaves would give the exact target \(R\) as their product
of gains. Its odd denominator is the product of the side
Mersenne labels, while the fixed \(q^w\) target has dyadic
denominator and exceeds one. This is impossible.

Once all leaf labels are bounded, at any later numerical
cut the frontier comprises the current spine head \(x\)
and a subset of the bounded side leaves. Thus \(Q(x)\ll x\)
uniformly over the sequence. That contradicts the
[effective thick-frontier theorem](effective-thick-frontier-cut.md)
as the finite normalization tends to zero.

The same bounded-family conclusion allows charged singleton
side leaves if their labels are uniformly bounded. They add a
bounded factor to each retained product above and at most
\(e\) roots to each root count. Apply the backward argument
to the graft groups containing neutral leaves. If the bottom
spine label escapes, the fixed side-leaf gain still has an
ordinary denominator, because its numerators use only
2 and the repeated prime. In particular for the \(3^{11}\)
Fermat branch at \(t\ge94\), every charged ordinary label
other than the unique charged terminal is below \(2^{95}\)
by the [charge-supplier cutoff](../scouting/fermat-e11-reserved-cuts.md).
The charged terminal cannot be a side leaf. Hence the
finite-family exclusion applies there to arbitrary singleton
side leaves with increasing neutral graft order, or with a
bounded number of neutral graft groups after a largest neutral leaf.

## A sharper ordered-leaf deadline in a rational one-ended component

In the [one-ended mantle notation](one-ended-fresh-leaf-barrier.md),
let \(A2^{-r}/M\) be the rational mantle, \(p\) the old spine
label, and \(p'<2^b C p\) its new supplier. Suppose at least
one attached side root is a Mersenne singleton \(u\), and
let \(C\) be the full product of attached side roots. If
their total span is \(S_{\mathrm{side}}\), the exact positive
defect recursion gives
\[
    t=(\delta'+M)/2^b
       \equiv -A2^{B+S_{\mathrm{side}}-r}\pmod u .
\]
The local congruence implies \(t\gg_A u\) for large \(u\).
Hence \(\delta'\gg_A 2^b u\). Substituting into the real tail
bound \(\delta'\le M(1+8p'/L_{\mathrm{next}})\) gives
\[
                L_{\mathrm{next}}\ll_{A,M} p\,C/u .
\]
Here \(L_{\mathrm{next}}\) is the smallest still pending
side leaf just after the graft. In particular a single
Mersenne graft has \(C=u\), and another pending leaf is
at most a fixed multiple of the **old** spine label \(p\).

If singleton Mersenne leaves join in increasing exponent order
\(k_j\), this excludes \(k_{j+1}\ge(\varphi+\varepsilon)k_j\)
when the cumulative spine shift span before join \(j\) is
\(o(k_j)\). In fact
\[
  k_{j+1}\le \log_2 p_j+O(1)
     \le \sum_{i<j} k_i+o(k_j)
     \le \frac{k_j}{\varphi+\varepsilon-1}+o(k_j).
\]
The first bound uses the preceding deadline and the second
uses the exact multiplicative spine recursion. The last bound
is incompatible with the hypothesized geometric ratio because
\(\varphi(\varphi-1)=1\).

The [Lean algebra check](MersenneFrontierDefect.lean) verifies
the positive modular multiple bound and the graft congruence.
