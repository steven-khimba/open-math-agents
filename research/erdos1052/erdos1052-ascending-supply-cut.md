# Size cuts count only transfers into larger prime powers

Let \(C\) be a strongly connected component on repeated origins of a unitary perfect number. Include each repeated origin in \(C\) and all its simple descendants, and write \(V\) for these physical rows, \(N=|V|\), and \(I\) for the external incoming odd product. A physical row has value \(x=p^{e_p}\). An internal transfer from \(x\) to \(q^{e_q}>x\) is counted at its actual supplier row, even if the repeated origin of that supplier is larger than \(q^{e_q}\).

For a cutoff \(X\le\max V\), let \(V_X=\{x\in V:x\ge X\}\). Let \(I_X\) be the portion of the external input going to \(V_X\), and put

\[
 U_X=\prod_{\substack{x\in V,\ x<X\le q^{e_q}\in V\\ q^{e_q}\text{ repeated}}}q^{v_q(x+1)},
 \qquad P_X=I_X U_X.
\]

A simple row in \(V_X\) has its supplier in \(V_X\). Its supplier is in the same origin group and is larger than it, since an even successor is divisible by twice the simple prime. The full incoming product from outside the cut is therefore \(P_X\). Let \(c_X\) be the dyadic cost of \(V_X\), and \(O_X\) its outgoing odd product. Cancelling internal supply gives

\[
 A_X=\prod_{x\in V_X}(1+1/x)=\frac{2^{c_X}O_X}{P_X}.
\]

Write \(\Delta_X\) for the least positive residue of \(-P_X\) modulo \(2^{c_X}\). The numerator exceeds the denominator, so \(A_X\ge1+\Delta_X/P_X\). Combining \(\log(1+t)>t/(1+t)\) with \(\log A_X<|V_X|/X\) gives

\[
 X< |V_X|\left(1+\frac{I_X U_X}{\Delta_X}\right)\le 2N I_X U_X.       \tag{1}
\]

This estimates the supply across each cutoff separately. Once a recipient falls below the cutoff, transfers into it cease to contribute, even though their suppliers remain below the cutoff. The residue term also keeps the exact dyadic cost in the estimate.

## The number of supplier rows that can increase the bound

Write \(L=\log(\max V)\) and \(F=\log I\). List the physical rows that send to a larger repeated prime power in \(V\) as \(y_1<\cdots<y_m\), and let \(h_j\) be the total log weight from \(y_j\) to such larger recipients. Because each odd successor factor product divides \((y_j+1)/2\), we have \(h_j<\log y_j\). Apply (1) at \(X=y_j\). Only earlier rows can supply \(U_X\), so

\[
 h_j < F+\log(2N)+\sum_{i<j} h_i.
\]

The same estimate at \(X=\max V\) gives \(L<F+\log(2N)+\sum_{j=1}^m h_j\). Induction now gives

\[
 L<2^m\bigl(F+\log(2N)\bigr).                              \tag{2}
\]

The [component balance](erdos1052-compressed-suppliers.md#the-budget-identity-for-a-component) gives \(N\le c_C<1+\log_2 I\) and \(I\le D_{2^a}\), where \(D_{2^a}\) is the binary transfer. Consequently, if each component has at most a fixed number of rows supplying a larger repeated prime power, all its repeated prime powers are bounded by a fixed power of \(D_{2^a}\). The estimate allows arbitrary repeated support and arbitrary numbers of transfers to smaller prime powers.

## Transfers that cross few cutoffs

Put \(K=F+\log(2N)\). For each internal transfer from \(x\) to a larger repeated power \(w=q^{e_q}\), write \(h_{x,w}=v_q(x+1)\log q\). At a cutoff \(X=e^t\), inequality (1) gives

\[
 t-K < \sum_{\log x<t\le\log w} h_{x,w}.
\]

If \(L>K\), integrate this inequality from \(K\) to \(L\) against \(dt/t^2\). Since \(\log w\le L\), the result is

\[
 \log(L/K)+K/L-1
 \le \sum_{x<w} h_{x,w}
     \left(\frac1{\max(K,\log x)}-\frac1{\log w}\right)_+.     \tag{3}
\]

Fix \(B>1\). If \(w\le Bx\), the positive part in (3) is at most \(\log B/(K\log x)\). Indeed, when it is positive its denominator is \(\max(K,\log x)\log w\ge K\log x\), and its numerator is at most \(\log w-\log x\le\log B\). For the other transfers the positive part is at most \(1/\log x\). Let \(b\) count the rows that send to at least one internal repeated power \(w>Bx\). Summing separately at each supplier, with \(\sum_w h_{x,w}<\log x\), gives

\[
 L\le K\exp\left(1+b+\frac{N}{K}\log B\right).
\]

The bound also holds when \(L\le K\). Since \(N<1+F/\log 2\) and \(K\ge F+\log 2\), we have \(N/K<1/\log 2\). Therefore if \(b\) stays bounded, all repeated powers are at most a fixed power of \(D_{2^a}\), even when the number of transfers with \(x<w\le Bx\) grows. Equivalently a very large \(L/K\) forces many distinct suppliers with \(w>Bx\), for each fixed \(B\).

Integrating against \(dt/t\) instead gives a bound in terms of the total distance spanned. For \(L>K\), let \(J_x\) be the largest \(\log(w/x)\) among the ascending internal transfers from \(x\), with \(J_x=0\) if there are none. Then

\[
 L-K-K\log(L/K)
 \le \sum_{x<w} h_{x,w}
    \left(\log\frac{\log w}{\max(K,\log x)}\right)_+
 \le \sum_{x\in V}J_x.
\]

For the second inequality use \(\log(\log w/\log x)\le\log(w/x)/\log x\) and the bound on total outgoing weight at \(x\). Since \(\log u\le u/2\) for \(u\ge1\), we obtain \(L\le 2K+2\sum_x J_x\). This holds also for \(L\le K\). In particular, if every ascending transfer has \(w\le Bx\), then \(L\le 2K+2N\log B\), so the exponent of the polynomial size bound grows at most linearly in \(\log B\).

## Fixed support and transfers from repeated roots

If the repeated bases lie in a fixed finite set \(R\), the contributions from repeated roots themselves have total log weight \(O_R(1+\log(1+L))\). For distinct fixed odd primes \(p,q\), a contributing root \(p^{e_p}\) has

\[
 v_q(p^{e_p}+1)=v_q(p^d+1)+v_q(e_p),\qquad d=\operatorname{ord}_q(p)/2.
\]

The first term depends only on \(p,q\), the second is at most \(\log e_p/\log q\), and there is no direct self-transfer. In (1), add this upper bound to \(F+\log(2N)\) at every cutoff, then iterate only over the \(s\) simple rows supplying a larger repeated prime power. This gives

\[
 L \ll_R 2^s\bigl(F+\log(2N)+1+\log(1+L)\bigr).
\]

To absorb the last term, use \(t=L/2^s\) and \(\log(1+L)\le s\log 2+\log(1+t)\). For a constant \(K_R\) in the preceding inequality, \(K_R\log(1+t)\le t/2+O_R(1)\). Hence

\[
 L\ll_R 2^s\bigl(F+\log(2N)+s+1\bigr).
\]

Thus only the simple rows sending to larger repeated prime powers require exponential accounting on fixed support. This controls the residual sizes as a function of the input and the ascending supply counts. A uniform bound on the binary exponent would still require controlling the binary input or ruling out the families that can sustain it.

The [exact replay](erdos1052-cycle-capacity.py) checks (1) at every physical row cutoff in two arithmetic cycles and in Wall's residual component. In the cycle on \(3^9,19^4\), three earlier suppliers to \(3^9\) contribute a factor of \(3^7\) at the cut \(X=3^9\). All three contributions have expired at \(X=19^4\), where the lower rows supply only \(19^2\).
