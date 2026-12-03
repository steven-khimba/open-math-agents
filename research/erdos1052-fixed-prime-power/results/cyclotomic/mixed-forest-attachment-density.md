# Density at a cut through an infinite supplier forest

Take a supplier forest of distinct ordinary primes, with
finite total \(q\)-charge and rational gain \(A/D\le2\).
A component may continue indefinitely upward. Each individual
vertex has a finite descendant subtree because ordinary
children are smaller primes. Let \(B_v\) be the total
dyadic valuation of its subtree shifts.

Take a finite downward-closed cut \(F\) containing all charged
vertices. Write \(S\) for the sum of its dyadic shift valuations,
and \(h=\min_{v\notin F}B_v\). Exhausting the forest makes \(h\)
tend to infinity. In fact at most \(k+e\) vertices can have
a given span \(k\), where \(e\) bounds total charge. Every vertex
has a leaf below it, each leaf path has at most one vertex of
span \(k\), there are at most \(e\) charged leaves, and neutral
leaves with span at most \(k\) have distinct Mersenne exponents.

An open cut root is a vertex of \(F\) whose supplier is still
outside \(F\) or never occurs. Let \(a_r\) be the span of the
first outside supplier of an open root \(r\), or infinity if
there is none.

## Bounds at a comparable-scale cut

Fix \(C>0\) and \(0<\delta\le1\), and assume \(S\le Ch\).
Use the [hybrid expansion](open-cut-weighted-grid.md) with
\(L=\lfloor\delta h\rfloor\). Freeze the open roots whose
subtrees are charged or have a leaf exponent below \(L\).
Expand the other open roots as neutral tree polynomials.
Put
\[
 M=\sum_{\substack{r\text{ frozen}\\a_r\le2S}}\log_2 r .
\]

First, \(S\ge h-O(\log h)\), even if the frozen root mass
is large. To see this, use the fully frozen expansion. If
\(S<h\), at degree \(S\) only the constant term has occurred,
so its integer grid needs no odd denominator. The first
possible nonconstant degree is \(h\), giving the inequality.

In the hybrid expansion, for each \(S\le u\le2S\) the odd
denominator through degree \(u\) divides
\[
 D_F(u)=\prod_{\substack{r\text{ frozen}\\a_r\le u}}
                  r^{\lfloor u/a_r\rfloor}.
\]
Thus \(\log_2D_F(u)\le 2CM\).
The positive-series bound at
\(z_0=2^{-4\log_2(L+1)/L}\) and rational separation show that
the gap after \(u\) to the next supported degree is
\(O_{C,\delta,q,e,D}(\log h+M)\).
This also bounds the portion of a gap that ends beyond \(2S\):
apply the same inequality at its left endpoint in the window,
or at \(u=S\) for the initial gap. The rational separation of
the positive difference from its integer target is
[checked in Lean](ForestRationalGrid.lean).

Consequently at least \(c h/(\log h+M)-1\) degrees are
supported in \([S,2S]\). Let \(N\) count the following
vertices of span at most \(2S\):

- Every vertex outside \(F\).
- The passive cut vertices that are descendants of an outside
  vertex of span at most \(2S\).

Every monomial through degree \(2S\) is a sum of spans
of these vertices and contains at least one outside span.
All these generators are at least \(L\), so such a sum uses
at most \(d=\lceil 3C/\delta\rceil\) terms for large \(h\).
The number of possible sums is at most \(\binom{N+d}{d}\).
Therefore
\[
 N+1\gg_{C,\delta,q,e,D}
 \left(\frac{h}{\log h+M}\right)^{1/d}.
\]
With all open roots frozen, the same statement holds with
\(N\) counting only outside vertices and with
\(d=\lceil2C\rceil\), at the price of counting all attached
open roots in \(M\).

## A consequence for mixed paths and fresh leaves

Use the fully frozen version at comparable-scale cuts.
Suppose the number of fresh leaf exponents in \([h,2S]\)
is bounded, and the total log mass \(M\) of open roots attaching
by span \(2S\) is at most a fixed power of \(\log h\).
The number of such attaching roots is at most \(M/\log_2 3\).
Every outside vertex of span at most \(2S\) is on an upward
path from one of these old roots or from one of the fresh
leaves in \([h,2S]\). Thus if all these path segments had
polylogarithmic length, their total number of vertices
would be polylogarithmic in \(h\). The lower bound on \(N\)
contradicts this. In fact some segment must have length
\(\gg h^\eta\) for a fixed \(\eta>0\) at all sufficiently
large cuts satisfying these hypotheses.

This condition permits infinite paths and arbitrarily
many future leaves. It leaves open forests with larger
attaching mass, denser fresh leaves, long continuing paths
or no comparable-scale cuts.

## A power bound near the first future span

Suppose \(S\le h+O(h^\beta)\) for some fixed \(0\le\beta<1\).
Set \(u=\max(S,h)\). The two-cut estimate uses a lower
cut comprising all spans below \(L\). For large \(L\)
it contains every charged vertex. Its number of frozen
roots is \(O_{e}(L)\), each with \(\log_2 r=O_{q,e}(L)\).
The first supplier outside the lower cut has span at
least \(L\), and the first supplier outside \(F\) has
span at least \(h\). The odd-denominator cost through
degree \(u\) is therefore
\[
  \log_2 D(u)=O_{q,e}\!\left(L^2+(u-h)L\right).
\]
The analytic part of the gap estimate is
\(O(h\log L/L)\). Taking
\(L=\lfloor h^{\min(1/3,(1-\beta)/2)}\rfloor\) bounds
the distance from \(u\) to the next supported degree by
\[
  O_{q,e,D}\!\left(h^{\max(2/3,(1+\beta)/2)}\log h\right).
\]
In particular, this bound needs no restriction on the
size or number of open roots in \(F\).

If every future vertex of span \(h\) is a fresh leaf,
there must be another future span in this same window
above \(h\). A term supported there has exactly one future
anchor because its degree is below \(2h\). An anchor at
span \(h\) has no passive descendants and contributes only
at degree \(h\) in this range. The supported degree above
\(u\) must therefore have a future anchor of strictly
larger span.
[Two-cut estimate](open-cut-weighted-grid.md)

## An exact mixed example

Freeze the charged cut root 11 and keep the neutral
cut subtree \(7\to13\) passive. A future prime 43
supplies 11, and 31 is a fresh leaf. The mixed future
root 554527 has shift \(2^5\cdot43\cdot13\cdot31\), so its
subtree span is 18. The positive tail series is
\[
 \frac{1-z^3-z^4}
 {(1-\tfrac4{11}z^4)(1-z^3-z^4)(1-z^5)-\tfrac4{11}z^{18}}.
\]
At \(z=1/2\) it gives precisely the gains of 43, 31 and
554527. Through degree 120, exact rational recurrence
checks nonnegative coefficients and odd denominators
dividing \(11^{\lfloor u/4\rfloor}\) at degree \(u\).
The passive subtree contributions cancel below degree 18.
