# Moving the truncation past both ends of a signed residue

Use the notation of the [open-cut grid](open-cut-weighted-grid.md).
For a finite downward cut \(F\) containing all charged vertices, let
\(S\) be its dyadic valuation sum, \(h\) its least future span, and
\(P_F\) its terminal prime product. Write the limiting gain as \(A/B\)
and \(Bq^W=2^\nu D\), with \(D\) odd. The fully frozen gain tail
satisfies \(T(1/2)=AP_F/(2^{S+\nu}D)\).

The [positive-deficit test](terminal-sparse-defect-window.md) only uses
one truncation. Here we may vary the truncation, which also handles
signed deficits, including bounded-size mixed terminal subtrees.

## The signed test

Fix a terminal prime \(r=2^k-\delta\) of \(F\) with
\(r\ge 2^{k-1}\), and a signed presentation
\[
  \delta=\sum_{i=1}^{N_0}\varepsilon_i2^{k-s_i},
  \qquad 1\le\ell\le s_i\le k,\quad \varepsilon_i\in\{-1,1\}.
\]
Suppose every future vertex of span at most \(U\) is a fresh leaf.
Let \(L\) count those leaves and choose \(V\) with
\(\max(h,S+\nu)\le V\le U\). Put
\[
 d=\lfloor U/h\rfloor,\quad
 M=\left\lceil (U+\lfloor\log_2 D\rfloor+1)/\ell\right\rceil,\quad
 Q=s_2(D)\binom{L+d}{d}(1+N_0)^M .
\]
Write \(\epsilon=4\log_2(h+1)/h\). For sufficiently large \(h\), a
contradiction follows whenever an integer \(m\) satisfies
\[
 2m<k,\qquad
 2^m>4Q,\qquad
 2^m>2D\,2^{\epsilon U},\qquad
 U-V+1>2mQ .
\]

Indeed, through any degree \(u\le U\) the coefficients \(a_j\) of the
tail \(T\) count multisets of fresh leaf spans. There are at most
\(\binom{L+d}{d}\) counted multisets in total through \(U\).
For \(V\le u\le U\), the positive integer
\[
 E_u=AP_F2^{u-S-\nu}-D\sum_{j\le u} a_j2^{u-j}
\]
satisfies \(0<E_u\le 2D\,2^{\epsilon u}\) by the analytic tail bound.
It is the negative of the second term modulo \(r\).

Expand the second term as a sum of powers \(2^{u-j+b}\), where \(b\)
runs over the set bits of \(D\), with repetitions for the leaf
multisets. For any power with exponent \(x\ge k\), replace it by the
signed sum of powers with exponents \(x-s_i\), using \(2^k\equiv\delta
\bmod r\). No exponent becomes negative and every replacement lowers
it by at least \(\ell\). At most \(M\) replacements along any branch
are needed. The resulting signed integer \(Y_u\) has at most \(Q\)
terms, all with exponents in \([0,k-1]\).

There are at most \(Q\) choices of a counted multiset, a bit \(b\),
and a replacement sequence of length at most \(M\), including the
empty sequence. For each such choice the final exponent has the
form \(u-j+b-\sum_i s_i\), with slope one in \(u\). It is in
\([0,m-1]\) or \([k-m,k-1]\) for at most \(2m\) values of \(u\).
The bound on \(U-V+1\) lets us select a common \(u\) that avoids
both ends for every term that can actually occur. We have
\[
 2^m\mid Y_u,\qquad |Y_u|\le Q\,2^{k-m-1}<r/2 .
\]
Also \(2^m\le r/2\) by \(2m<k\) and \(r\ge2^{k-1}\). If \(Y_u<0\), the least positive
residue of \(-Y_u\) is \(|Y_u|\ge2^m\). If \(Y_u>0\), the least positive opposite residue exceeds \(r/2\). If \(Y_u=0\), the smallest positive integer with the
required residue is \(r\). Thus in every case \(E_u\ge2^m\),
contradicting the analytic bound. The lower-end avoidance is what
handles a signed fold even when the folded value is negative.

## Mixed terminal subtrees

A neutral terminal subtree with span \(k\) and vertex count at most
\(K\) has the normalized tree polynomial
\[
 P_r(z)=\sum_{I\text{ an antichain}}(-1)^{|I|}
                   z^{\sum_{v\in I} B_v}.
\]
This follows by expanding the recursion
\(P_v=\prod P_c-z^{B_v}\). A nonempty antichain either consists of the
root or is a union of antichains below distinct children.
Substituting \(z=1/2\) gives \(r=2^k P_r(1/2)\).
Thus \(2^k-r\) has the displayed signed presentation, with at most
\(2^K-1\) terms and minimum \(s_i\) at least the smallest leaf span
\(\ell\) in the subtree. For large \(\ell\), bounded \(K\) gives
\(r\ge2^{k-1}\).

In particular, suppose \(S\le C h\), \(U-V\gg h\), \(U=O(h)\), and a
neutral terminal subtree has bounded size and minimum leaf span
\(\ell\gg h\). If the number of fresh leaves through \(U\) satisfies
\(\binom{L+\lfloor U/h\rfloor}{\lfloor U/h\rfloor}=o(h/\log h)\),
then the whole window cannot be leaf-only. Indeed \(M\) is bounded
and \(Q=o(h/\log h)\), so a sufficiently large
\(m=O(\log h)\) meets the test. This allows bounded-size genuinely
mixed subtrees and window locations above \(2h\).
