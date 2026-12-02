# Residue constraints on transfer to a different prime

Let \(p^E\) be an odd repeated origin, and take a distinct odd repeated prime \(q\). In the simple forest of \(p^E\), select any nonempty set of sites contributing to \(q\), with exponents \(h_v>0\). Put \(M=\#\{v\}\), \(H=\sum_v h_v\), and \(u=\min_v h_v\). Write

\[
 N=p^E+1,\qquad d=v_q(N),\qquad t=v_2(N),\qquad
 R=\frac{N}{q^{d+H}}.
\]

Thus \(R\) measures the part of the source size left after counting both the direct transfer and the selected simple sites. The selection can skip other sites in the same forest. Let \(r\) count the selected sites with no selected ancestor, and let \(A_1,\dots,A_r\) be the coefficients of their private subtrees in the [zero-evaluation bound](erdos1052-first-return-frontier.md#a-gap-at-every-low-deficit-selection). Then there is a nonzero signed integer \(c\) such that

\[
 c\equiv N/q^d\pmod{q^u},\qquad v_2(|c|)=t,
 \qquad
 |c|<2^{1+r-M}R\exp\left(-\tfrac12\sum_{i=1}^{r}A_i^{-1}\right).
 \tag{1}
\]

## Proof

Retain the selected sites and their simple ancestors. Evaluate every other subtree at its actual root. At retained vertices use \(F_v(X)=a_vX^{h_v}\prod_wF_w(X)-1\), with \(h_v=0\) away from the selection. The coefficient \(a_v\) includes all the frozen output and is even. For the product \(F\) of the retained root polynomials, there is an integer \(W\) with \(WF(q)=N\). Every root is a simple prime distinct from \(q\), so \(v_q(W)=d\). The roots are odd, so \(v_2(W)=t\).

Put \(W'=W/q^d\). The constant term \(F(0)\) is odd by the recursion, and all nonconstant terms have degree at least \(u\). This gives both congruences in (1) with \(c=W'F(0)\). If \(A\) is the leading coefficient of \(F\), cancellation of retained simple factors gives \(Aq^H/F(q)=\prod_v(1+1/x_v)<2\), where \(x_v\) are the retained physical rows. Consequently \(W'A<2R\). The purely polynomial estimate \(|F(0)|/A\le 2^{r-M}\exp(-\tfrac12\sum_i A_i^{-1})\) uses only the even coefficients and the retained tree. Applying it with markers for \(q\) gives (1).

Equivalently, compute \(\lambda\) as the least absolute value in the single class modulo \(2^{t+1}q^u\) specified by \(c\equiv N/q^d\pmod{q^u}\) and \(c\equiv2^t\pmod{2^{t+1}}\). This class omits zero. The test

\[
 R>2^{M-r-1}\lambda
 \tag{2}
\]

uses only the source and the selected valuations and nesting count. It therefore applies before the successor factorisation is known. A necessary restriction on the signed constant can also be lifted back to the original source by \(p^E\equiv q^d c-1\pmod{q^{d+u}}\).

## How many source exponents pass the test?

Fix \(p,q\) and take \(1\le E\le X\). Count source exponents for which some selection is possible with minimum at least \(u_0\ge1\), \(R\le R_0\), and \(M-r\ge k\). The count is at most

\[
 O_{p,q}\!\left(\frac{R_0}{2^k}
                  \left(\log(2X)+\frac{X}{q^{u_0}}\right)\right).
 \tag{3}
\]

Indeed, \(|c|<2^{1-k}R_0\) leaves at most \(2^{2-k}R_0\) nonzero integers to consider. For a proposed \(d,c\), the necessary congruence \(p^E\equiv q^dc-1\pmod{q^{d+u_0}}\) fixes at most one class modulo \(\operatorname{ord}_{q^{d+u_0}}(p)\). For fixed \(p,q\) this order is at least a positive constant times \(q^{d+u_0}\), by lifting the order from \(q\). Also \(d\le O_{p,q}(1)+\log_q X\). In fact when \(q\mid p^E+1\), the least positive exponent sending \(p\) to \(-1\) modulo \(q\) divides \(E\) with odd quotient, and lifting the exponent gives this bound. Summing \(1+O_{p,q}(X/q^{d+u_0})\) over the possible \(d\) proves (3). This estimate does not require the shape of the forest to be fixed as \(E\) varies.

For example, with \((p,q,u_0)=(5,7,6)\), \(R_0=100\) and \(k=1\), the exact signed residue test leaves 40 source exponents through 100,000. The replay uses modular exponentiation for this screen. Each of the 40 is a candidate for the residue condition only.

## Two-prime cycles and the external input

Consider a component with exactly two repeated origins \(p^E,q^F\), external input \(I=p^a q^b\) and external output \(O\). Let \(s_p,s_q\) be the respective self-transfers, and \(x,y\) the complete cross-transfers from \(p\) to \(q\) and from \(q\) to \(p\). Direct and indirect suppliers both count. Exact balance gives \(E=a+s_p+y\) and \(F=b+s_q+x\), so for the full selection in each direction the two remainders satisfy

\[
 R_pR_q=I\,p^{s_p}q^{s_q}(1+p^{-E})(1+q^{-F}).
 \tag{4}
\]

When each direction has at least one simple supplier, multiply (2) for the two groups. With no self-transfers, writing \(k_p=M_p-r_p\) and \(k_q=M_q-r_q\), this gives

\[
 2^{k_p+k_q-2}\lambda_p\lambda_q<I(1+p^{-E})(1+q^{-F}).
\]

If some suppliers are omitted, multiply the right side of (4) by the product of their omitted cross factors. A large least residue in one direction consumes the shared budget even when the other residue is small.

The component's gap \(G=2^C O-I\), where \(C=c_p+c_q\) is its dyadic cost, gives a separate constraint. Write \(O_p,O_q\) for the external outputs of the two groups and set

\[
 B_p=2^{c_p}O_pq^x-p^{a+y},\qquad
 B_q=2^{c_q}O_qp^y-q^{b+x}.
\]

These are positive integers by the group abundance identities, after cancelling self-transfer. Expanding the product of the two abundances gives

\[
 G=\frac{B_pq^b}{p^y}+\frac{B_qp^a}{q^x}
      +\frac{B_pB_q}{p^yq^x}.
 \tag{5}
\]

In particular \(x\log q+y\log p>\log I-2\log G\). This conclusion concerns the sum. A useful bound on each direction from (5) depends on how the input splits. For fixed total repeated support, a power-saving gap \(G\le I^{1-\eta}\), with \(\eta>0\) fixed, already bounds \(I\). Apply [Matveev](https://www.mathnet.ru/eng/im314) to \(\log(2^CO/I)=\log(1+G/I)>0\). Its coefficients on the fixed logarithms are \(O(\log I)\), since \(2^CO<2I\). A lower bound by a negative power of \(\log I\) eventually exceeds \(I^{-\eta}\).

The [ordered transfer bound](erdos1052-ordered-transfer-cost.md) already gives a site-count obstruction for fixed receiving support. The additional information in (1)–(4) is the signed residue and the shared input constraint. A family can still escape if small sites make every useful selection's remaining factor large. The argument also allows self-transfer to increase the right side of (4), and the counting constants in (3) depend on the receiving prime.

The [exact replay](erdos1052-cross-transfer-residue.py) checks the congruence, the squared product inequality behind (1), (2), and the two-prime product and gap identities on genuine local successor cycles. These local cycles have external valuation deficits.
