# Frontier defect from a smooth-shift leaf

In a fixed-prime-power binary packet, write the gain at a numerical
cut as \(W/Q\) in the usual supplier cancellation, with \(Q\) the
product of open ordinary roots. The numerator \(W\) is supported on
2 and the fixed repeated prime. Let the target be \(R=\alpha/\beta\)
and put \(d=\alpha Q-\beta W>0\). Suppose an open root is a leaf
\(p=C2^k-1>1\), with \(k\ge1\) and odd \(C\ge1\). Write
\(\beta W=B2^S\), with \(B\) odd, and \(S=hk+s\), \(0\le s<k\).
Then
\[
        C^h d \ge \frac{p}{2B}-(B+1).                 \tag{1}
\]
For a Mersenne leaf \(C=1\) the power penalty disappears. For a charged
leaf in a fixed core, \(B,C\) are bounded independently of the binary
exponent. The same lower bound up to a constant holds when the
cut's dyadic span \(S\) is at most a fixed multiple of \(k\).

If the target is normalized as \(q^w/2^D\), with total charge \(w\),
write the cut numerator as \(2^S q^J\) and use the divided defect
\(d= q^{w-J}Q-2^{S+D}\). It is a positive integer because \(J\le w\).
Then the same argument has \(B=1\) and uses the span \(S+D\). For a
Mersenne leaf the exact stronger bound is \(d\ge(p-1)/2\), since its
least possible positive residue is \(p-2^s\).

Indeed \(p\mid Q\) and \(C2^k\equiv1\pmod p\), so
\(T=C^h d\equiv-B2^s\pmod p\). If \(T\ge p/2\), (1) follows. Otherwise
\(B2^s+T=np\) for a positive integer \(n\le B+1\), since
\(2^s\le 2^{k-1}\le p\). Also \(2^s>p/(2B)\). Expanding \(p\) gives
\[
  nC2^k-B2^s=n+T>0.
\]
The left side is divisible by \(2^s\), so \(n+T\ge2^s\), proving (1).

## Roots that must remain when a large leaf is consumed

Take the cut immediately before the first parent \(y\) of \(p\).
Let \(D\) be the product of the other children consumed by \(y\),
let \(P\) be the product of the other open roots, and let \(w\) be the
number of open roots. All children of \(y\) lie in this cut, so
\(D\mid P\) and \(y\ge 2pD-1\).

In a full binary packet of gain \(R/(1+2^{-a})\), every ordinary label
is at most the binary seed \(2^a+1\). Thus \(2^{-a}=O(1/y)\). Cover
future vertices by their upward paths from the current roots and
from future leaves. Every such path begins at or above \(y\) and
contributes at most \(2/(y-1)\) to the log gain. The fixed number of
future charged leaves and the geometric sum over possible neutral
Mersenne leaves give total future log gain \(O_e((1+w)/(y-1))\).
It follows that
\[
  d=O_{R,e}\left(\frac{(1+w)pP}{y}\right)
     =O_{R,e}\bigl((1+w)P/D\bigr).
\]
The same calculation holds in a stabilized rational limit with the
normalization term set to zero. Here the constants can depend on a
fixed representation of \(R\).

Consequently, for sufficiently large \(p\), the product of the roots
left unconsumed at this parent satisfies
\[
   \frac{P}{D}\gg_{R,e}\frac{p}{C^h(1+w)}.                    \tag{2}
\]
For bounded width and bounded \(S/k\), a growing charged leaf cannot
be consumed at a parent which leaves only a bounded product of
other roots. This includes a parent which consumes the entire
frontier. For Mersenne leaves the conclusion needs no restriction
on \(S/k\).

## Short unary continuations of a smooth-shift leaf

The same obstruction applies after a bounded number of multiplier
bits on a neutral unary path. The path composes to \(u=2^b p-A\)
with \(0\le A<2^b\). Write \(K=k+b\) and \(F=2^b+A\), so
\(u=C2^K-F\). Assume \(u\ge 2^{K-1}\), as holds for large \(k\) at
fixed \(b\). If the cut span is \(hK+s\), use
\(T=C^h d\equiv-BF^h2^s\pmod u\). If \(T<u/2\), then
\(BF^h2^s+T=nu\) with \(1\le n\le BF^h+1\). Consequently
\(nC2^K-BF^h2^s=nF+T\) is a positive multiple of \(2^s\) and
\(2^s>u/(2BF^h)\). In both ranges of \(T\) this proves
\[
  C^h d\ge \frac{u}{2BF^h}-(BF^h+1)F.
\]
For bounded \(b,h\), this is again linear in \(u\). The proof of (2)
then bounds the unconsumed-root product when the open root \(u\)
first enters a merge. In particular a bounded neutral unary segment
above a growing smooth-shift leaf does not remove the spectator-root
requirement at bounded width and bounded relative cut span.
