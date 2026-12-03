# Large internal charges force terminal and child-side mass

Fix a core \(q^e\) and an ordinary charged vertex \(x\) with local charge \(j\). Let \(A_0\) be the product of multipliers on the path strictly above \(x\), including side ordinary children. Write the terminal as \(p=A_0x-B_0\) with \(0\le B_0<A_0\), and set \(d=A_0+B_0\). If the local shift is \(x+1=2^bq^jD\), with ordinary child product \(D\), then
\[
 T=q^j,\qquad p=TA-d,\qquad A=A_0,2^bD.
\]
Write \(C=(q^e+1)/p\). Assume \(T\ge(4d)^6\). The [shifted terminal spacing](core-shifted-terminal-spacing.md) gives \(3j\le e\) and complementary identities
\[
 dC=TB-1,\qquad A+dB=TK,\qquad A(dB)=d^2TR+dK,
 \qquad R=q^{e-3j}.
\]

If \(q^{4j-e}\ge6d^3\), then \(R\le T/(6d^3)\) and in particular \(4j>e\). In the preceding proof \(K\le3d^2R\). Hence \(dK\le T/2\), and for \(U=\min(A,dB)\) the nonzero congruence \(T\mid U^2+dK\) yields
\[
 U\ge\sqrt{T/2},\qquad
 p\ge T\sqrt{T/2}-d,\qquad
 C\ge T\sqrt{T/2}/d^2-1/d.
 \tag{1}
\]
It also forces \(b\log_q 2+\log_q D\ge j/2-\log_q A_0-O_q(1)\). This is a lower bound on mass below or at the charged shift, after removing the entire above-path contribution.

## Stronger bound when the smaller factor dominates the carry

In the same notation, if \(4j>e\) and
\[
 q^{15j-4e} > 4\cdot18^3d^{14},
\]
then
\[
 U>\frac{q^{(e-j)/4}}{2^{1/4}\sqrt{18}}.
 \tag{2}
\]
Indeed let \(a=2(e-3j)-j\), \(b_0=j-(e-3j)\), \(L=KU-d^2R\), and \(H=18d^4\), as in the shifted proof. If \(dK/T\ge1/2\), that proof gives \(q^{b_0}\le6d^3\) and \(q^{-a}\le7d^4\), contrary to the hypothesis because \(15j-4e=2b_0-a\). Otherwise it gives \(K^2L\le Hq^a\) and the positive integer \(M=(L^2+dK^3)/R\). If \(dK^3\ge R/2\), then \(q^{b_0}\le 2dH^{3/2}q^{a/2}\), again contradicting the hypothesis. Thus \(L^2>R/2\), so \(K^4<2H^2q^{a-b_0}\). The identity \(KU=d^2R+L\) gives (2) because \(r-(a-b_0)/4=(e-j)/4\), where \(r=e-3j\).

## Consequence for concentration along a sequence

Fix \(q\) and \(\epsilon>0\). Along any sequence with \(e\to\infty\), there can be at most two vertices satisfying \(j\ge(1/4+\epsilon)e\) and \(\log_q A_0=o(e)\), uniformly for the selected vertices. The conditional hypotheses of (1) hold for such vertices. Their terminal roots therefore have size at least \(q^{3j/2}/2\) for sufficiently large \(e\).

Two such marked vertices cannot belong to the same component. If one is an ancestor of the other, the latter's multiplier product contains a factor at least \(q^j\) from the former's charged shift. If their paths first meet at a fork, each upward multiplier at that fork includes the root of the other side branch, which is at least the label of the other charged vertex. In either case an above-path product is exponential in \(e\). The marked vertices therefore have distinct terminal roots. Three of those roots would have total product exceeding \(q^e+1\) since \(3\cdot\tfrac32(\tfrac14+\epsilon)>1\), contrary to the exact seed product.

This statement controls a class of highly charged vertices with small above-path mass. The [signed antichain bound](core-charge-antichain-spacing.md) controls mixed signs without restricting above-path multipliers.
