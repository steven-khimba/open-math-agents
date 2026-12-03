# A signed rational grid for cyclotomic packets

Let a finite ordinary supplier packet of bounded
core charge have gain \(R<2\), and let \(\Gamma\)
be a fixed positive rational with
\[
                       |R-\Gamma|\le\varepsilon.
\]
Assume the reduced denominator of \(\Gamma\) has
no ordinary prime factor belonging to the packet.
The dyadic and repeated-prime factors in its
denominator are permitted. Then the cut restrictions
below apply on either side of \(\Gamma\).

## Removing terminal contributions

Take the numerical cut \(Y=2^x\) and discard any
whole components whose least leaf exceeds \(L\).
Keep a selected terminal \(p=Q2^k-1\).
Suppose all other cut components were discarded.
Write \(\rho_p\) for the gain of the component
of \(p\). If that component has another vertex,
or if \(\Gamma\ne1\), then for sufficiently large
\(k\),
\[
          Q\gg
      \bigl(\varepsilon+L^{-1}+(x+1)2^{-x}\bigr)^{-1}.
\tag{1}
\]
Here \(L=+\infty\) is allowed when there was no
other component. The constants depend only on
the core budget and \(\Gamma\).

Indeed rounding the terminal label from \(p\) up
to \(p+1\) in the cancellation expression for
\(\rho_p\) gives the rational
\[
 V=\frac{2^{B_p-k}q^{J_p}}{Q}
   =\rho_p\frac{p}{p+1}.
\]
It is the exact gain of the component with
its terminal removed. If that downward set is
nonempty, its largest remaining prime divides
the reduced denominator of its gain: smaller
odd labels plus one are strictly smaller than
that prime. Thus \(V\ne\Gamma\) by the
disjoint-denominator hypothesis. If the set is
empty, \(V=1\) and the stated assumption gives
the same conclusion. Since \(\operatorname{den}(V)\)
divides \(Q\), absolute rational separation gives
\(|\Gamma-V|\ge1/(cQ)\), where \(c\) is the
denominator of \(\Gamma\).

The discarded gain is bounded by the
[fresh-leaf path cover](limit-abundance.txt),
namely \(O_e(L^{-1}+(x+1)2^{-x})\) including
the original numerical tail. Also
\(\rho_p-V=\rho_p/(Q2^k)\). Therefore
\[
 \frac{1}{cQ}\le
   \varepsilon+O_e(L^{-1}+(x+1)2^{-x})
                   +\frac{\rho_p}{Q2^k}.
\]
Move the last term to the left for large \(k\)
to obtain (1). In particular at the cut \(Y=p\),
if \(2^k/(1+\log_2p)\) is sufficiently large, then
\[
               \min\{L,\varepsilon^{-1}\}\ll Q.
\tag{2}
\]

There is an arbitrary-width version. Keep any
set \(F'\) after the discards, and mark some of
its terminals \(p_i=Q_i2^{k_i}-1\). Put \(U\)
for the product of its unmarked terminals and
\(G=\prod_i Q_i\). Rounding all marked terminals
to their successor integers again gives the
exact gain \(V\) of the downward set with those
terminals removed. Its reduced denominator
divides \(UG\). Provided \(V\ne\Gamma\) as above,
\[
 \frac1{cUG}\ \le\
   \varepsilon+O_e(L^{-1}+(x+1)2^{-x})
         +\rho(F')\sum_i\frac1{p_i+1}.
\]
This comparison works even when the gain of
the original cut exceeds \(\Gamma\).

## Application to a stabilized cyclotomic lane

Use the [packet normalization](packetwise-limit.md)
at a fixed repeated core. In a subsequence
with fixed packet labels, write the normalized
seed as the product of binomial factors
\((1+2^{-A_i u})^{\pm1}\). The factors of fixed
exponent give the fixed rational part. If
\(K_i\) is the least exponent among the varying
factors, then the total packet gain satisfies
\[
                      |R_i-\Gamma|=O(2^{-K_i}).
\]
The number of factors is bounded along this
subsequence, so this follows by summing their
small logarithms. When no fixed factor remains,
the denominator of \(\Gamma\) is dyadic. When a
fixed cyclotomic factor appears in its
denominator, its ordinary primes belong to the
separate fixed packet, as in the packet-limit
argument. In both situations the
disjoint-denominator hypothesis holds.
For every sufficiently high-shift terminal at
its own numerical cut, (2) now gives
\[
                 \min\{L,2^{K_i}\}\ll Q.
\]
Thus the local requirement for a separate small
leaf extends to packets whose limiting gain is
approached from above as well as below, unless
the odd part of the terminal already accounts
for the cyclotomic precision.

For example, at a fixed height with \(X=2^{2^t}\),
take the packet indexed by two distinct escaping
odd primes \(u,v\). Its exact cyclotomic seed is
\[
        \frac{(X^{uv}+1)(X+1)}{(X^u+1)(X^v+1)}.
\]
The normalized gain approaches its rational
limit from above, because the two terms
\(1+X^{-u}\) and \(1+X^{-v}\) occur in its
gain numerator and \(1+X^{-uv}\) in its
denominator. Here \(2^{K_i}=X^{\min(u,v)}\),
and the fixed ordinary factors in the limit
denominator come from \(X+1\), in the separate
Fermat packet. Thus (2) gives the bound
\(\min\{L,X^{\min(u,v)}\}\ll Q\) in this
positive-error case.

## The first overshoot from below

There is an additional exact restriction if
\(R>\Gamma=a2^\kappa/c_0\ge1\), with \(a,c_0\) odd.
Let \(p\) be the first prime that takes the
numerical cut gain above \(\Gamma\). Its shift is
\(p+1=2^b q^j S\), where \(S\) is the product of
the cut terminals it consumes. Write \(U\) for
the product of the other terminals immediately
before the step. The previous cut has terminal
product \(SU\); the next cut has product \(pU\).
Suppose the previous span \(B\) is at least
\(\kappa\), so the two defects relative to
\(\Gamma\) are integers. They satisfy
\[
                  D_{\rm new}
                         =2^b q^j D_{\rm old}-aU .
\]
Thus \(-D_{\rm new}\) is positive and congruent
to \(aU\) modulo \(2^b\). Meanwhile
\(-D_{\rm new}\le a p U\,\varepsilon/\Gamma\).
If \(aU<2^b\), it follows that \(p\ge\Gamma/\varepsilon\).
Consequently a first overshoot at
\(p<\Gamma/\varepsilon\) requires \(aU\ge2^b\):
the terminals that it does not absorb must
supply at least its shift valuation, up to the
fixed coefficient \(a\). Also every vertex
after the overshoot has label at least
\(\Gamma/\varepsilon\), since even its own gain
would otherwise exceed the remaining gain.

The [exact replay](check_signed_packet_cut_grid.py)
checks 11,634 signed separation inequalities
and 1,263 overshoot identities.
[Lean checks the defect recurrence and overshoot lower bound](SignedPacketCut.lean).
