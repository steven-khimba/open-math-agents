# An effective thick frontier in finite binary packets

Let an ordinary finite supplier forest have distinct odd prime labels,
unique suppliers, a fixed finite palette of repeated factors, and at
most \(e\) vertices with a positive odd delivery. Suppose its gain is
\[
  G=\frac{R}{1+\epsilon},\qquad R=\alpha/\beta>1,\quad \epsilon>0,
\]
where \(\alpha,\beta\) are positive integers. The ordinary labels
are outside the palette. For example, the fixed-core \(3^{11}\) and
\(3^{19}\) Fermat packets have \(R=6561/4096\) and
\(4782969/4194304\), respectively, with
\(\epsilon=2^{-2^t}\) and charge budgets 8 and 14.

For every rational \(1<L<\varphi=(1+\sqrt5)/2\) and \(B\ge2\) there is an
effective \(Z=Z(B,L,e,\alpha,\beta)\) with the following property.
If \(\epsilon\le Z^{-2}\), some numerical cut at a label \(x\) in
\([B,Z]\) has frontier product
\[
    Q(x)>x^L .
\]
This strengthens the qualitative finite-family transfer in the
[frontier-mass note](limiting-forest-frontier-mass.md). It allows all
ordinary branching and does not rely on a nested family of packets.

## A uniform tail function

For \(X\ge3\), the log gain of labels at least \(X\) is at most
\[
    U(X)=\frac{2\log_2(X+1)+4e+10}{X-1}.
\]
Indeed below \(X\) there are at most \(\lceil\log_2(X+1)\rceil\)
neutral leaves of the form \(2^b-1\) and at most \(e\) charged
leaves. Each upward path from a low leaf contributes at most
\(2/(X-1)\) starting with its first label at least \(X\). High
charged leaves give another \(2e/(X-1)\). High neutral leaves
give at most \(8/(X+1)\) by their distinct exponents and the
geometric doubling bound. Overlap in the path cover only
increases the estimate. The function \(U\) is decreasing.

Set \(T(X)=R(U(X)+X^{-2})\). If at a cut every unprocessed label
is at least \(X\) and \(\epsilon\le X^{-2}\), then
\[
    d=\alpha Q-\beta W\le\beta W T(X).
\]
Here \(W/Q\) is the exact cut gain. The omitted gain minus one
is at most \(R U(X)\), and the normalization adds at most
\(R\epsilon\). Every such \(d\) is a positive integer because
the full finite gain is strictly below \(R\).

Choose \(L_1\) with \(L<L_1<1/(L-1)\). Enlarge \(B\) to an
effectively computable \(B_0\ge3\) such that
\[
   \beta R x^L T(x^{L_1})<1\qquad(x\ge B_0).
\]
For an explicit selection, choose rational \(0<\gamma<L_1-L\).
For \(x\ge3\), using \(\log_2 x\le2x^\gamma/\gamma\) gives
\[
  \beta R x^L T(x^{L_1})
  \le \beta R^2(8L_1/\gamma+8e+25)x^{L-L_1+\gamma}.
\]
Choose \(B_0\) so the right side is below one on
\([B_0,\infty)\). In the subsequent choices of cutoffs
one may use powers of 2 and the rational tail upper bounds
obtained from \(\log_2(2^k+1)\le k+1\).

## Thin cuts force a spine

Suppose every numerical cut from \(B_0\) through \(Z\) is thin,
meaning \(Q(x)\le x^L\). Take consecutive labels \(x<y\) from
this interval. Since \(W(x)\le R Q(x)\le R x^L\), if
\(y\ge x^{L_1}\) the tail bound would give
\(d\le\beta R x^L T(x^{L_1})<1\), a contradiction. Here
\(\epsilon\le Z^{-2}\) and \(y\le Z\), so the normalization
bound required for this use of \(T\) holds. Thus \(y<x^{L_1}\).

If \(y\) does not consume \(x\), then both \(x\) and \(y\)
remain roots at the cut through \(y\). Thinness gives
\(xy\le Q(y)\le y^L\), hence \(y\ge x^{1/(L-1)}\), another
contradiction. Thus every new label in this interval consumes
the immediately preceding largest label. All new vertices
lie on a single rising path. They may graft old roots, but
those roots come from the original frontier, and each can be
grafted at most once.

At a cut through an active label \(x\), write \(P\) for the
product of the other frontier roots and \(C=\alpha P\).
The visible continuation through \(Z\) has gain at most
\(x/(x-1)\) by the path bound. The gain beyond \(Z\), including
the normalization, is at most \(1+T(Z)\). Consequently
\[
  \frac{d}{Cx-d}\le
  \frac{1+xT(Z)}{x-1},
  \qquad
  d\le C+CxT(Z).
\]
In particular, for labels with \(C xT(Z)<1\), integrality
gives \(1\le d\le C\).

If the next vertex is \(y=MDx-1\), then \(M\) is its binary
and repeated multiplier and \(D\) the product of grafted
old roots, with \(D=1\) if there is no graft. The new
spectator coefficient is \(C'=C/D\), and the ledger is
\[
   d'=M d-C'.
\]
When both cuts satisfy their integer defect bounds, this gives
\(M\le2C'\). The spectator product is nonincreasing.

## A computable deadline

Write \(\ell_0=\lceil\log_2(B_0+1)\rceil\). Every root of the
cut below \(B_0\) owns a distinct leaf, and there are at most
\(\ell_0+e\) such leaves. Hence its receipt product is at most
\(D_0=R\lceil B_0\rceil^{\ell_0+e}\). Choose
\(X_0>B_0\) with \(\beta D_0 T(X_0)<1\). If no ordinary
label in \([B_0,X_0]\) existed, the integer defect at the
earlier cut would be less than one. Thus the first cut under
consideration has largest label \(x_0\) at most \(X_0\).
Thinness gives \(Q(x_0)/x_0\le x_0^{L-1}\), so take the
integer \(P_0=\lceil X_0^{L-1}\rceil\) as a uniform bound
for its spectator product. Put
\(C_0=\alpha P_0\), \(K_0=2C_0P_0\).
There are at most
\[
  A_0=e+\lfloor\log_2 P_0\rfloor
\]
exceptional steps on the visible spine, since a step is
exceptional only if it grafts an original root or has a
positive odd delivery. Every update between cuts satisfying
their integer defect bounds multiplies the active label by
at most \(K_0\).

In a run with no exceptional step, \(C\) is fixed and the
integer defects lie in \([1,C]\). The next neutral multiplier
is the unique power of 2 with \(C<Md\le2C\). If a run starting
at a label at most \(H\) lasts \(C\) steps, some defect state
recurs. The resulting block of at most \(C\) multipliers
repeats whenever the run continues. Its starting label \(p_*\)
is at most \((2C)^C H\). Modulo \(p_*\), the composed block
is an affine permutation. Within at most \(p_*\) repetitions
the block returns to residue zero and gives a larger label
divisible by \(p_*\). Thus such a neutral run cannot have
as many as
\[
    K(H)=C_0+C_0(2C_0)^{C_0}H+1
\]
steps. This bound also works if a repeated state never occurs
because the run is shorter.

Set \(H_0=\lceil X_0\rceil\) and
\[
    H_{j+1}=K_0^{K(H_j)+1} H_j
      \qquad(0\le j\le A_0).
\]
If all cuts encountered meet their integer defect bounds,
this recursion bounds the labels in each neutral run and
at its next exceptional step. Let \(H=H_{A_0+1}\).
Choose \(Y>H\) with \(\beta R P_0H T(Y)<1\), then choose
\(Z\ge Y\) with \(C_0 Y T(Z)<1\). All choices are effective.

Under the assumption of a thin interval through this \(Z\),
every encountered label at most \(Y\) meets its integer
defect bound. Moreover at a cut with active label at most
\(H\), the inequality \(W\le R P_0H\) and the tail bound
at \(Y\) force another label at most \(Y\). Otherwise the
integer defect would be less than one, even if the whole
finite packet had already ended. Inductively each supposed
run must either meet its next exceptional step within the
recursion's bound, or persist until the affine-period
contradiction. After at most \(A_0\) exceptional steps only
the latter possibility remains. This proves the claimed
thick cut.

The numerical deadline is very large. Its role is to make the
bounded-scale conclusion effective, and its proof places no
limit on the original leaf count or the branching outside the
thin interval.

The [Lean algebra check](FrontierSpineLedger.lean) verifies the
graft ledger and the bound `d ≤ C + CxT(Z)` from the tail comparison.
