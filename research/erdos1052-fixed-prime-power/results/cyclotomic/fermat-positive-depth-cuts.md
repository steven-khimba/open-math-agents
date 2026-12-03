# Positive substitutions in a Fermat supplier forest

Take the ordinary forest below a pure Fermat seed
\(F=2^E+1\), where \(E=2^t\) and \(t\ge2\), for a
fixed odd prime power core \(q^e\), in which all seed
prime factors are ordinary. This holds for sufficiently
large \(t\) for each fixed core. Two consequences
use the substitution of \(+1\) at a cut vertex,
which can hide a long run of unit shifts at once.

## Half-span bound for the other valuation

Let \(u\) be any ordinary vertex other than a sole
seed root equal to \(F\), and set \(k=v_2(u-1)\).
Then
\[
                            2k<E .
\]
This complements the [shift half-span bound](fermat-half-span-transport.md)
for \(v_2(u+1)\).

Write \(u=1+2^kK\) with \(K>0\) odd. Along the upward
path from \(u\) to its component root write the affine
map as \(x\mapsto Cx-D\) with \(0\le D<C\). Each step
has even multiplier at least two. Let \(P\) be the
product of the remaining seed roots. Exactly
\[
           F=A2^k+T,\qquad A=PCK,\quad T=P(C-D)\le A .
\]
Here \(T>1\). If \(P>1\) this is immediate. Otherwise
\(T=1\) would require every upper multiplier to be
2, since the maps \(x\mapsto Mx-1\) carry positive
integers to at least themselves, and equality at 1
requires \(M=2\). The path is nonempty because \(u\)
isn't the sole seed root. At its last step the
preceding vertex would be \((F+1)/2=2^{E-1}+1\),
a multiple of 3 larger than 3, since \(E\ge4\).
This is impossible for an ordinary prime.

It follows that \(k\le E\) and \(T=1+2^k m\) for an
integer \(m\ge1\). Hence \(A\ge T\ge2^k+1\), so
\(F\ge(2^k+1)^2>2^{2k}+1\), proving \(2k<E\).
Putting \(d=E-2k\), we have \(A=2^{E-k}-m\).
In particular
\[
  m<2^d,\qquad K<2^d/m,\qquad
  P\mid m^2+2^d .
\]
The bound on \(K\) uses \(K\le A/T\);
the divisibility uses \(mA-2^dT=-(m^2+2^d)\).
These give complementary-root and odd-part
bounds when \(k\) approaches half the binary exponent.

For \(t\ge3\), the next value \(k=E/2-1\) is
also excluded. Then \(d=2\), so \(K<4\) and its
only odd possibilities are 1 and 3. Since
\(k=2^{t-1}-1\equiv3\bmod4\), the label
\(2^k+1\) is divisible by 3, and \(3\cdot2^k+1\)
is divisible by 5. Both are larger than their
divisors. Thus \(k\le E/2-2\) for \(t\ge3\).
The [Lean check](FermatPositiveHalfSpan.lean) covers
the affine inequality and this boundary test.

In particular any run of \(\ell\) pure unary unit
shifts has \(\ell\le E/2-3\) for \(t\ge3\)
and \(\ell\le E/2-2\) at \(t=2\).
Its top vertex has minus-one valuation at least
\(\ell+1\), and cannot be a sole seed root since its
last unit step would have the same composite
predecessor.

### Side mass pays for a unit run

Let \(D_{\mathrm{up}}\) be the total shift valuation on
the strict ancestor path above \(u\). In the affine
transport, \(v_2(C)=D_{\mathrm{up}}\), so the positive
proxy \(T\) agrees with 1 modulo
\(2^{\min(E,D_{\mathrm{up}}+k)}\).
Since \(T>1\) and \(T\le PC\), this gives
\[
 \min(E,D_{\mathrm{up}}+k)\le
 D_{\mathrm{up}}+S_{\mathrm{side}}(u)+e\log_2q ,
\]
where \(S_{\mathrm{side}}(u)\) is the dyadic mass outside
the subtree of \(u\) and its strict ancestor path.
Indeed \(PC\) is \(2^{D_{\mathrm{up}}}\) times the
side-root product times the ancestor charge; ordinary
cancellation bounds that side-root product by its
dyadic and core-prime mass.
For the top \(u\) of a run of \(\ell\) unit vertices
we have \(k\ge\ell+1\) and
\(D_{\mathrm{up}}+\ell+1\le B\le E+1\), since a child
lies below the run. Consequently
\(\ell\le S_{\mathrm{side}}(u)+e\log_2 q\).
This charges the length to mass outside the run's
whole subtree and its ancestor path.

## A depth moment that counts unit runs

For each ordinary vertex \(v\), put \(b_v=v_2(v+1)\)
and let \(D_v\) be its cumulative dyadic depth from
its root, including the vertex. Put \(B=\sum_v b_v\).
A unit vertex in the following count is a **non-root**
ordinary vertex with one ordinary child \(w\) and
exact shift \(v+1=2w\). Partition these vertices into
maximal consecutive unit runs, of lengths \(\ell_R\).
Then
\[
 \sum_v b_v^2 + \sum_R\ell_R^2
       + \sum_i g_i^2 + (B-E)^2
 \ \le\ 2\sum_{\{u,v\}\text{ incomparable}}b_ub_v
                  +O_{q,e}(E).
 \tag{1}
\]
The pair sum is over unordered pairs. The effective
depth gaps \(g_i\) are defined below. In particular
the sum of squared unit-run lengths is paid by
incomparable mass, even if every individual shift
in those long runs has valuation one.

### Effective depth

For a nonunit vertex set \(J_v=D_v\), and use
\(-1\) as its possible proxy. For vertex \(v\) in
a unit run ending at \(w\), set \(J_v=D_w+1\) and
use \(+1\). Indeed, if \(s\) unit steps remain from
\(v\) to the child below \(w\), then
\(v_2(v-1)\ge s+1\), so the proxy agrees with the
root label through depth \(D_w+1\) after transporting
through the ancestors. Set
\[
     H_v=\max_{u\preceq v}J_u,\qquad
     M_v=\min(H_v,E)
\]
where the maximum is over vertices on the path from
the root through \(v\). The \(g_i\) are the successive
gaps of the ordered distinct \(M_v\)'s together
with 0 and \(E\).

At a threshold \(h\) cut each path at its first
vertex with \(J_v\ge h\), using its designated
proxy. The frontier is an antichain. Write \(a(h)\)
for its size and \(W(h)=\sum_{H_v<h}b_v\) for the
retained span. The product of root proxies is
\(1\bmod2^h\) for \(h\le E\), because the path above
each mark adds the valuations of the ancestors'
shift multipliers.

For \(h\ge4\) the cut omits seed roots (whose
\(J_v=1\)) and ordinary 3 when needed (its depth
from the seed root it supplies is 3). The root
that is \(2\bmod3\) in the actual packet therefore
has a proxy of form \(6u-1\) for odd \(u\), so the
root-proxy product is different from 1. The
[negative-path norm bound](fermat-depth-cut-budget.md)
still applies when some marks are positive. Negative
paths now terminate only at marks of value \(-1\),
and a \(+1\) proxy has the same absolute size as
a \(-1\) proxy. Thus the product has magnitude
at most \(2^{W(h)+a(h)}q^e\). As before,
\(W(h)\ge h-a(h)-O_{q,e}(1)\), also for \(h\le3\).

### Summing the effective cuts

Each vertex contributes to \(a(h)\) at exactly
\(M_v-M_{\mathrm{parent}(v)}\) thresholds, using
depth zero before a root. Group each unit run together with the ordinary child
below its last vertex. These groups are disjoint:
each bottom child is nonunit and has a unique parent.
The group's frontier count telescopes from its top
parent to that bottom child. The common unit score
is at most the ordinary depth of the bottom child,
so the increment is at most the sum of the actual
shift valuations in the group. At all remaining
vertices the increment is at most \(b_v\). Thus
\(\sum_h a(h)\le B\), as with the ordinary depth
cut.

Both \(a(h)\) and \(W(h)\) are constant on the
integer bands determined by the \(M_v\)'s.
Using the right endpoint of each band in the lower
bound on \(W(h)\) yields
\[
 \sum_{h=1}^E W(h)\ge
        \frac{E^2+\sum_i g_i^2}{2}-B-c_q E,
        \qquad c_q=\max(3,e\log_2q+1).
\]
On the other hand this sum is \(EB-\sum_v b_vM_v\).
At the \(j\)-th vertex of a run of length \(\ell\),
we have \(M_v-D_v\ge\ell-j\): the unit score
is the last depth plus one, and clipping at \(E\)
loses at most one since every depth and score is
at most \(B\le E+1\). For any other vertex
\(M_v-D_v\ge-1\). Before clipping the run bonus contributes
\(\ell_R(\ell_R+1)/2\) per run, and clipping loses
at most \(B(B-E)_+\) in the weighted sum. Thus
\[
 2\sum_v b_v M_v \ge
        2\sum_v b_vD_v+\sum_R(\ell_R^2+\ell_R)
                    -2B(B-E)_+.
\]
Substitute
\(2\sum_v b_vD_v=B^2+\sum_v b_v^2
-2\sum_{\{u,v\}\text{ incomparable}}b_ub_v\).
This proves (1) with an error at most
\(2B+2c_qE+2B(B-E)_+\), even after dropping
the extra positive \(\sum_R\ell_R\) term.

## The full minus-one depth profile

A positive mark costs no factor of two in the proxy
norm bound, because it never starts a negative path.
This permits use of every large minus-one valuation,
including those at forks. At each nonroot vertex set
\[
  J_v=D_v-b_v+\max(b_v,v_2(v-1)).
\]
Choose \(+1\) if the minus-one valuation is larger than
\(b_v\), and \(-1\) otherwise. Keep the original root
score \(J_v=D_v=1\). Define \(H_v,M_v,g_i\) as above
using these scores. Then
\[
 \sum_v b_v^2+2\sum_v b_v(H_v-D_v)
      +\sum_i g_i^2+(B-E)^2
 \ \le\ 2\sum_{\{u,v\}\text{ incomparable}}b_ub_v+O_{q,e}(E).
 \tag{2}
\]
Here each \(H_v-D_v\) is nonnegative. It includes the
improvement propagated from any usable minus-one
congruence of an ancestor.

For the proof use the same cuts but replace \(a(h)\)
in the proxy bound by \(a_-(h)\), the number of negative
marks. The negative paths end only at those marks.
A vertex that can be a negative mark has \(J_v=D_v\),
so it occurs at no more than \(b_v\) thresholds:
all such thresholds are strictly greater than the
parent's effective depth, which is at least the
parent's ordinary depth. Therefore
\(\sum_{h=1}^E a_-(h)\le B\), even if some positive marks
appear at very many thresholds. Ordinary 3 still has
score 3 when it is the protected child of a seed root.

By ordinary cancellation, \(v-1<2^{B_v}q^{J_v'}\),
where \(B_v,J_v'\) are the span and charge of the full
subtree of \(v\). Thus every score is at most
\(B+e\log_2q\) and replacing \(H_v\) by \(M_v\)
loses \(O_{q,e}(E)\) in the weighted sum.
The effective band sum now gives
\[
 EB-\sum_v b_vM_v
 \ \ge\ \frac{E^2+\sum_i g_i^2}{2}-B-O_{q,e}(E).
\]
Substitution proves (2). The explicit unit-run
version above uses shorter scores and consequently
only the one-bit clipping error. The full profile
includes at least \(\ell_R(\ell_R+1)/2\) in
\(\sum_v b_v(H_v-D_v)\) for every nonroot unit run.

The [exact replay](check_fermat_positive_depth_cuts.py)
checks the signed congruences, proxy norm and the
summation identities on 500 synthetic forests.
It treats prime-specific nontriviality separately
in the proof above.
[Replay output](fermat-positive-depth-cuts.out)

## Several positive substitutions at once

Let \(\mathcal C\) be a nonempty antichain of ordinary
vertices, omitting seed roots and ordinary 3 when present.
Put \(k_v=v_2(v-1)\) for \(v\in\mathcal C\) and
\[
  h=\min_{v\in\mathcal C}(D_v-b_v+k_v).
\]
Then the whole seed satisfies the exact bound
\[
 (2^h+2)\prod_{v\in\mathcal C}v \le 2^E+2.
 \tag{3}
\]
In particular \(h+\sum_{v\in\mathcal C}\log_2 v<E\).
For an antichain of tops of unit runs, this bounds
the sum of the run lengths plus their minimum
transported precision, with no bound on the number
of runs or the number of unmarked children.

To prove this, evaluate the forest formally after
replacing each mark by \(1+X_v\). The root product is
a multiaffine polynomial with nonnegative integer
coefficients. The recursion multiplies polynomials
with positive constant terms by a multiplier of at
least 2 and subtracts 1, so that the constant term
stays positive. Every subset of the marked variables
below a vertex has a coefficient at least as large
as the constant term. At a marked vertex the
polynomial is \(1+X_v\). At another vertex the
subset splits between its child subtrees and the
coefficient before subtraction is a product of the
respective coefficients. Subtracting 1 decreases
only the constant. Thus every nonempty subset at
a seed root has coefficient strictly larger than
that root's constant, since no root is marked.
In the product over seed roots every nonempty
subset therefore has coefficient at least \(T+1\),
where \(T\) is the product of the root constants.

The charged seed or the seed supplying ordinary 3
ensures \(T\ne1\) as in the depth-cut proof; all
root proxies are positive here. Evaluating at
\(X_v=v-1\) and summing over all subsets gives
\[
 2^E+1\ge T+(T+1)\left(\prod_{v\in\mathcal C}v-1\right).
\]

The ancestor congruence gives
\(T\equiv1\bmod2^{\min(h,E)}\).
If \(h\ge E\) then \(T\ge2^E+1\), impossible.
Thus \(h<E\), \(T\ge2^h+1\), and (3) follows.

The same argument permits an odd positive surrogate
\(r_v\le v\) at each mark. Discard marks with \(r_v=v\)
and use
\[
 h=\min_{v\in\mathcal C}
       \bigl(D_v-b_v+v_2(v-r_v)\bigr).
\]
With \(r_v(1+X_v)\) at each mark, the coefficient
inequalities are unchanged. Evaluate at
\(X_v=v/r_v-1\) to obtain the exact restriction
\[
       (2^h+2)\prod_{v\in\mathcal C}\frac{v}{r_v}
                        \le 2^E+2 .
\]
For a fixed precision \(h\), one can therefore use
the least positive odd residue of each label at
its required transported precision. The bound
controls the product of the discarded multiplicative
factors for the whole antichain, even when the small
residues differ from vertex to vertex.

## A forbidden interval for positive residues at half precision

Let \(v\) be an ordinary label in any packet whose
root product is \((2^E+1)/M\) for an odd positive
integer \(M\). Let \(1<r<v\) be odd. Then
\[
        v_2(v-r)\ge E/2 \quad\Longrightarrow\quad
        r>2^{E/6}.
\]
Thus at precision \(\lceil E/2\rceil\), a nontrivial
least positive residue cannot lie between \(3\) and
\(2^{E/6}\). This includes roots and arbitrary forest
topology. It applies to both the pure and prime-index
packets.

Write \(v=r+2^kK\) with \(K\) a positive odd integer
and \(k\ge E/2\). Transport to the root by \(x\mapsto
Cx-D\) and let \(P\) be \(M\) times the product of
the other seed roots. Each path step has multiplier
even and at least two, so \(0\le D<C\). The identity
for the whole binomial is
\[
    2^E+1=2^kPCK+T,\qquad T=P(Cr-D)>1.
\]
In particular \(k<E\). Set \(X=2^{E-k}\) and
\(s=2k-E\ge0\). There is an integer \(m\ge1\) with
\[
      T=1+2^km,\qquad PCK=X-m.
\]
Since \(T\le PCr\), we have \(mK2^s<r\).
In particular, writing \(R=r-1\), we have
\(mK2^s\le R\) and \(\max(m,K)\le R/2^s\).
Subtracting \((r-1)PC\) from \(T\) gives the exact
complementary expression
\[
   KP(C-D)=(mK2^s-r+1)X+Rm+K.
\]
If \(mK2^s<R\), positivity forces
\(X<Rm+K\le rR/2^s\). Thus
\(2^E=X^2 2^s<r^4\).

Otherwise \(mK2^s=R\), and the complementary expression
reduces to \(P(C-D)=1+m^2 2^s\). A path of length \(L\)
has \(C-D\ge C/2^L\), since applying any step to
a positive input \(x\) gives \(Nx-1\ge Nx/2\)
for its even multiplier \(N\ge2\). Also
\(L\le v_2(C)=v_2(X-m)=v_2(m)\), since \(P,K\)
are odd and \(0<m<X\). Consequently
\[
\begin{aligned}
 X &= m+PCK
      \le m+ K2^{v_2(m)}(1+m^22^s)\\
   &\le \frac{R}{2^s}\left(2+\frac{R^2}{2^s}\right).
\end{aligned}
\]
It follows that \(2^E=X^2 2^s\le R^2(2+R^2)^2<r^6\),
as required.

The corresponding negative residues satisfy
\[
        v_2(v+r)\ge E/2 \quad\Longrightarrow\quad
        r+2>2^{E/6}
        \qquad(r>0\text{ odd}).
\]
Suppose instead that \(2^E\ge(r+2)^6\). Write
\(v=2^kK-r\) with \(K>0\) odd and \(k\ge E/2\).
In the same affine transport write \(U=P(Cr+D)\),
so \(2^E+1=2^kPCK-U\) and \(U<(r+1)PCK\).
If \(k>E\), this last identity gives
\(2^E+1>2^{E+1}-(r+1)>2^E+1\), so \(k\le E\).
With \(X=2^{E-k}\), \(s=2k-E\), we have
\(U=2^k m-1\) and \(PCK=X+m\) for an integer
\(m\ge1\). Write \(d=mK2^s\). The two affine
coefficients give
\[
\begin{aligned}
 KPD &= (d-r)X-rm-K,\\
 KP(C-D)&=(r+1-d)X+(r+1)m+K .
\end{aligned}
\]
Since \(D\ge0\), we have \(d\ge r+1\). If \(d\ge r+2\),
positivity in the second line and \(m,K\le d/2^s\)
give \((1-(r+1)/d)2^k<r+2\). This would give
\(2^k<(r+2)^2\), contradicting \(2^k\ge(r+2)^3\).
Thus \(d=r+1\), and \(P(C-D)=1+m^2 2^s\).
Here \(m<X\), since \(m2^s\le r+1<2^k\).
The path bound above now gives
\[
 X=PCK-m\le
     \frac{r+1}{2^s}\left(1+\frac{(r+1)^2}{2^s}\right).
\]
Therefore \(2^E=X^2 2^s<(r+2)^6\), again a contradiction.
