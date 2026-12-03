# Binary periodicity forces an early nonleaf

Use the fully frozen expansion of [the open-cut grid](open-cut-weighted-grid.md).
The infinite ordinary supplier forest has rational gain \(R=A/B\) and finite
\(q\)-charge. A finite downward-closed cut \(F\) contains all charged vertices.
Write \(S\) for its total dyadic valuation, \(W\) for the total charge, \(P_F\)
for the product of its terminal primes, and \(h\) for the smallest span of a
vertex outside \(F\). The span is the sum of all dyadic valuations in a
vertex's descendant subtree, including its own. A fresh leaf is a leaf
outside \(F\). Such a leaf is neutral, so its label is \(2^k-1\) and its span
\(k\) is prime. Distinct leaf labels give distinct spans.

Write \(Bq^W=2^\nu D\) with \(D\) odd. If \(D>1\), let
\(P=\operatorname{ord}_D(2)\) and fix a prime \(\lambda\mid P+1\). Set
\(C=\lambda P\). If \(D=1\), set \(C=0\). For all sufficiently large \(h\),
put
\[
 E_h=\lceil8\log_2(h+1)\rceil+3,\qquad
 U=\max(h,S+\nu+1)+C+E_h.
\]
If \(U<2h\), then there is a nonleaf outside \(F\) of span at most \(U\).
In particular, for any fixed \(\eta>0\), at all sufficiently large cuts
with \(S\le(2-\eta)h\), a future nonleaf occurs by
\(S+O_{R,q,W}(\log h)\). The last assertion uses the open-cut bound
\(h\le S+O_{R,q,W}(\log h)\). There is no bound on the number, width, or
size of open roots in this assertion, or on how many fresh leaves may
occur after this window.

## Proof

The fully frozen gain tail satisfies
\[
 T(1/2)=\frac{AP_F}{2^{S+\nu}D},\qquad
 T(2^{-\epsilon})\le2,\qquad
 \epsilon=4\log_2(h+1)/h.
\]
Its coefficients are nonnegative. Every nonconstant monomial has at
least one future span as a generator. Below degree \(2h\) each monomial
therefore uses exactly one generator. If every future span at most \(U\)
belongs to a leaf, the coefficient through degree \(U\) is 1 at each
fresh leaf span and zero at other positive degrees. Indeed its unique
future generator then belongs to a fresh leaf, whose own gain factor is
\((1-z^k)^{-1}\), with no old or new descendants.

Write \(\mathcal L\) for the set of fresh leaf spans. For any integer
\(U<2h\) under this leaf-only hypothesis,
\[
 T(1/2)=1+\sum_{k\in\mathcal L\cap[h,U]}2^{-k}+H_U,
 \qquad 0<H_U\le 2^{-U+8\log_2(h+1)}.
\]
Positivity is strict because powers of a future generator give positive
terms at arbitrarily large degrees. The upper bound follows from
\(H_U\le2\cdot2^{-(1-\epsilon)(U+1)}\) and \(U+1\le2h\).
Set \(J=U-E_h\). For large \(h\), every fresh leaf exponent is an odd
prime. For every integer \(0\le j\le J\), the contributions of leaves
strictly after position \(j\) sum to at most \((2/3)2^{-j}\). The maximum
is attained in the bounding geometric series when \(j+1\) is odd.
Also \(H_U\le(1/8)2^{-J}\le(1/8)2^{-j}\). In particular
\[
 \lfloor 2^j T(1/2)\rfloor
   =2^j+\sum_{k\in\mathcal L\cap[h,j]}2^{j-k}.
\]
This identifies the canonical binary digits through position \(J\) with
the displayed leaf indicators. It avoids ambiguity from carries near the
end of the truncation.

If \(D\mid AP_F\), then \(T(1/2)\) is dyadic with denominator dividing
\(2^{S+\nu}\). Taking \(j=S+\nu\le J\) in the floor identity would make
\(T(1/2)\) equal its leaf truncation through position \(j\). But the
remaining terms are strictly positive. This case includes \(D=1\).

If \(D\nmid AP_F\), the digits strictly after position \(S+\nu\) repeat
with period dividing \(P\). To see this, the fractional part of
\(2^{S+\nu}T(1/2)\) has reduced denominator dividing \(D\), and the
successive long-division remainders repeat after \(P\) doublings.
The periodic word contains a 1 since that fractional part is nonzero.
Take \(h>\lambda\). In an interval of \(\lambda P\) consecutive positions
starting at or after \(\max(h,S+\nu+1)\), this recurring 1 supplies
\(\lambda\) ones spaced by \(P\). Their positions represent every
residue modulo \(\lambda\) because \(\lambda\nmid P\). A position
divisible by \(\lambda\) is composite, contrary to its identification
with a fresh leaf span. The definition of \(U\) gives enough positions
before \(J\) for this argument. Both cases contradict the leaf-only
hypothesis.

The conclusion forces an actual outside nonleaf. That vertex can attach
to an old cut root, supply a fresh leaf, or do both. The argument does
not imply that the first such vertex is a fork or that its contribution
has bounded odd denominator in the fully frozen expansion. It also
leaves cuts with \(S\) too close to \(2h\) or larger than \(2h\) open.
The restriction at \(2h\) is needed here because products of future
leaf terms can contribute at composite positions from that degree on.

## Restarting after a known nonleaf

Fix integers \(u_0<U<2h\). Subtract from \(T(1/2)\) the first
contribution of each future nonleaf \(v\) with \(B_v\le u_0\). For a
future vertex \(v\), let \(O_v\) be the terminal roots of \(F\) that are
descendants of \(v\). The subtracted contribution is exactly
\[
 \gamma_v2^{-B_v}
   =\frac{2^{-(B_v-\sum_{r\in O_v}B_r)}}{\prod_{r\in O_v}r}.
\]
All monomials below \(2h\) use one generator, so this subtraction removes
exactly those nonleaf contributions, including when several vertices have
the same span. Define
\[
 M=\max\left(S+\nu,\max_{v\text{ subtracted}}
                     \left(B_v-\sum_{r\in O_v}B_r\right)\right),
 \qquad D'=D\prod_{r\in\bigcup_{v\text{ subtracted}}O_v}r.
\]
Use \(M=S+\nu\) if there is no subtracted vertex. The rational residual
has denominator dividing \(2^M D'\). Its series still has constant term 1
and nonnegative coefficients. Its remainder above \(U\) is the same
strictly positive \(H_U\), with the same bound as before. If no new
nonleaf appears at span in \((u_0,U]\), its coefficients through \(U\)
are again exactly the leaf indicators.

For \(D'>1\), put \(P'=\operatorname{ord}_{D'}(2)\), choose a prime
\(\lambda'\mid P'+1\) and set \(C'=\lambda'P'\). For \(D'=1\), use
\(C'=0\). The previous bit argument shows that the absence of a new
nonleaf is impossible whenever \(h>\lambda'\) in the nondyadic case and
\[
 U\ge\max(h,M+1)+C'+E_h.
\]
In the dyadic case the positive-remainder argument applies at position
\(M\). This restart uses the effective dyadic exponent after subtracting
boundary spans, which can be strictly smaller than the largest
subtracted span.

For example, suppose every future nonleaf of span below \(2h\) has
\(O_v\) contained in a set of primes fixed independently of the cut.
The periods and choices of \(\lambda'\) are then bounded uniformly.
As \(M\le\max(S+\nu,u_0)\), every gap in nonleaf spans that begins at
or above \(
 u_* =\max(h,S+\nu)
\)
is bounded by \(O(\log h)\), counting only the portion of a gap before
\(2h\). More explicitly, there is a uniform \(C_0\) so that every
interval \((u_0,u_0+C_0+E_h]\) with \(u_0\ge u_*\) and right endpoint
below \(2h\) contains a future nonleaf. For \(S\le(2-\eta)h\), disjoint
such intervals give \(\gg_\eta h/\log h\) distinct nonleaf vertices.
There is no bound on the fresh leaf count in this conclusion. It applies
in particular when none of the early outside vertices attach to an old
root. In that case every early nonleaf has exactly one child, since two
future child spans would sum to at least \(2h\) before the vertex's own
positive valuation is added.

## A smaller logarithmic margin

The margin \(E_h\) above can be reduced using the linear contribution of
each future vertex at \(z=1/2\). Put \(L=h+e+1\), where \(e\) bounds the
total charge, and let
\[
 \mu=\sum_{v\notin F}\gamma_v2^{-B_v}\le2RL2^{-h}.
\]
The bound uses at most \(j+e\) vertices per span \(j\), and
\(\gamma_v\le R\). The same telescoping bound used in the open-cut grid
at its analytic radius gives \(T(1/2)\le(1-\mu)^{-1}\), by evaluating
its finite-subtree inequalities at \(1/2\). Positivity and the explicit
linear monomials give \(T(1/2)\ge1+\mu\). Thus the total contribution
of monomials with at least two generators is at most
\(\mu^2/(1-\mu)\). For large \(h\) this is at most
\(8R^2L^2 2^{-2h}\). The contribution of single generators above \(U\)
is at most \(R(U+e+2)2^{-U}\). These estimates give, for \(U<2h\),
\[
 H_U\le 2RL2^{-U}+8R^2L^2 2^{-2h}.
\]
Consequently all the bit arguments hold with
\(
 E_h=\lceil\log_2((2R+8R^2)L^2)\rceil+3
\)
throughout \(U<2h\). For \(U\le2h-\lceil\log_2 L\rceil\) they hold with
\(
 E_h=\lceil\log_2((2R+8R^2)L)\rceil+3.
\)
In particular the margin is \(\log_2 h+O_{R,e}(1)\) whenever the windows
stay a fixed fraction below \(2h\).
