# Summing return bounds across arbitrary split layers

Let \(n\) be unitary perfect. Put \(a=v_2(n)\) and let \(D\) denote the exact transfer from the binary row and its simple descendants to repeated odd bases. For each repeated odd prime \(p\), write \(e_p\) for its exponent and form the group consisting of \(p^{e_p}\) and all of its simple descendants up to the first later repeated row. These groups together with the binary group partition all rows. Indeed, each simple prime has one incoming odd valuation, and a cycle through only simple primes is impossible because an odd prime dividing a simple row successor \(x+1\) is at most \((x+1)/2<x\).

Write \(H_p\) for the total valuation returned to \(p\) inside its group and \(b_p=e_p-H_p\) for the valuation received from outside that group. Put \(B_p=b_p\log_2p\). Let \(D_p^0,D_p^1\) be the odd products transferred to other repeated rows directly from \(p^{e_p}\), and through its simple descendants, respectively. Set \(d_p=\log_2(D_p^0D_p^1)\). Let \(K_p\ge1\) be the total dyadic successor cost in the group and let \(\mathcal A_p\) be its abundance. Exact cancellation gives
\[
  \mathcal A_p=\frac{2^{K_p}D_p^0D_p^1}{p^{b_p}},
  \qquad
  B_p-d_p=K_p-\log_2\mathcal A_p>0 .
\]
The strict inequality follows from \(1<\mathcal A_p<2\), since the group contains an odd row and omits the binary row. In particular \(d_p<B_p\). The exact binary budget gives
\[
  \sum_p K_p=1+\lfloor\log_2D\rfloor.
\]
The total dyadic cost is \(a+1\), and the binary simple cost is \(a-\lfloor\log_2D\rfloor\). Every repeated odd group is included, even when it receives no transfer directly from the binary group.

## The full simple forest retains both kinds of outgoing payment

Apply [ordered truncation](erdos1052-ordered-return-truncation.md) to all simple descendants of \(p^{e_p}\), including branches that make no return to \(p\). The argument allows unmarked leaves: their recursions remain valid and the majorant and congruence use only the subset of marked vertices. If \(H_p>0\), the retained forest is nonempty. Use \(m\) positive self-return marks, \(N\) simple vertices, and the even multiplier product \(A\). Since all simple roots are retained, the only factors of the donor successor outside their product are its dyadic cost and its direct repeated payments. Precisely,
\[
 W=2^{v_2(p^{e_p}+1)-1} D_p^0,\qquad
 A=2^{K_{\mathrm{simple}}}D_p^1.
\]
Thus for the ordered truncation parameter \(F=(N-m)+(\log_2A-N)+\log_2W\),
\[
 F=K_p-1-m+d_p\ge d_p,
\]
because the total simple cost is at least \(N\ge m\) and the repeated row costs at least one. Also \(B_p>m+F\) as in the local argument.

Set \(\kappa=\log_2 3\). The ordered truncation bound
\[
 H_p\log_2p < 2^{B_p-F}(\kappa F+2\kappa)
\]
and the decreasing function \((\kappa x+2\kappa)2^{-x}\) give
\[
 H_p\log_2p
  <2^{B_p-d_p}(\kappa d_p+2\kappa)
  =\frac{2^{K_p}}{\mathcal A_p}\,\kappa(d_p+2).
\]
In this expression ALL outgoing payments to other repeated primes are removed simultaneously. This does not depend on allocation of binary seed primes or on whether cross-payments use simple intermediary vertices. Keeping the exact \(F\) also gives the stronger per-group bound
\[
 H_p\log_2p < 2^m\big[\kappa(N-m)+K_p-1-N+d_p+2\kappa\big].
\]

The exact ratios themselves multiply to \(D\):
\[
 \prod_p \frac{2^{K_p}}{\mathcal A_p}=D.
\]
Indeed, each inter-group odd payment appears once on each side of the global incoming and outgoing ledger, leaving only the binary transfer. Since each individual ratio is greater than one, the preceding local bound gives the exact aggregate
\[
 \prod_{p\ \mathrm{repeated}}
 \max\!\left(1,\frac{(e_p-b_p)\log_2 p}{\kappa(d_p+2)}\right)
 \le D.
\]
The weaker denominator \(\kappa(B_p+2)\) may replace \(\kappa(d_p+2)\), giving an incoming-only version.

In particular \(2^{K_p}>H_p\log_2p/[\kappa(B_p+2)]\) if \(H_p>0\), and this inequality holds trivially for \(H_p=0\). As \(2^{K_p}\ge2\), it follows that
\[
 \prod_{p\ \mathrm{repeated}}
 \left(1+\frac{(e_p-b_p)\log_2p}
 {2\kappa(b_p\log_2p+2)}\right)
 \le 2^{1+\lfloor\log_2D\rfloor}\le 2D.
\]
An integer budget variant sets \(t_p=H_p\log_2p/[\kappa(d_p+2)]\). For \(H_p>0\) the exact abundance gives \(K_p>\log_2(t_p\mathcal A_p)\). Thus every prescribed repeated row has at least one budget unit and also the integer rounding lower bound from this inequality. One can sum these prices over any collection of distinct repeated primes detected in split cyclotomic layers and use one unit for all remaining repeated primes. Distinct primitive direct recipients in different layer orders genuinely are distinct primes. Contributions from general simple-layer chains can merge at a single repeated recipient, so must be added by valuation before making this charge.

## Charging one dyadic unit to each repeated donor

Let \(r\) be the number of repeated odd donors. For a self-returning group, let \(k_p\) count the inversion ranks in the ordered truncation lemma, let \(u_p=N_p-m_p\), and let \(v_p=K_p-1-N_p\ge0\). Put
\[
  J_p=u_p+v_p=K_p-1-m_p,\qquad
  c_p=\kappa u_p+v_p+d_p+2\kappa.
\]
Using the inversion factor in the ordered truncation proof gives
\[
  H_p\log_2p < 2^{m_p}c_p(7/8)^{\lceil k_p/2\rceil}.
\]
Define \(T_p=0\) when \(H_p=0\), and otherwise set
\[
 T_p=\frac{H_p\log_2p}{c_p}\,
       2^{J_p}(8/7)^{\lceil k_p/2\rceil}.
\]
Since \(m_p+J_p=K_p-1\), we have \(T_p<2^{K_p-1}\), hence
\[
 \prod_p\max(1,T_p)\le 2^{1+\lfloor\log_2D\rfloor-r}.
\]
For \(r\ge1\) this is at most \(D\). It strengthens the preceding exact aggregate pointwise since \(c_p\le\kappa(d_p+J_p+2)\) and \(2^{J_p}\ge1+J_p/(d_p+2)\). The right hand side explicitly charges one unavoidable dyadic cost unit to each donor, including donors without simple return. If distinct primitive direct recipients in different layer orders give a lower bound \(s\) on the support, the right hand side is at most \(2^{1+\lfloor\log_2D\rfloor-s}\).

There is also a variant that avoids computing individual \(K_p\). At fixed \(u_p,d_p\), the factor \(2^{u_p+v_p}/(\kappa u_p+v_p+d_p+2\kappa)\) increases in \(v_p\ge0\), since the denominator exceeds \(1/\log 2\). Thus replace \(v_p\) by zero, or by the lower bound
\[
 \max(0,\log_2p-\kappa u_p-d_p-\kappa)
\]
from the first ordered cut. The first variant lets one replace \(d_p\) with the larger \(B_p\) as well.

## The price of each repeated-donor cut

For any nonempty subset \(S\) of repeated groups, let \(I_S\) be the odd input from the binary group and from repeated groups outside \(S\), and let \(O_S\) be the odd output from \(S\) to repeated groups outside \(S\). Exact cancellation inside \(S\) gives
\[
  \prod_{p\in S}\frac{2^{K_p}}{\mathcal A_p}=\frac{I_S}{O_S}.
\]
The product of the abundances on \(S\) is strictly between one and two, so the integer \(\sum_{p\in S}K_p\) equals \(\lceil\log_2(I_S/O_S)\rceil\). In particular \(\log_2(I_S/O_S)\) is nonintegral. The local topology prices therefore give
\[
 \prod_{p\in S}\max(1,T_p)
 \le 2^{\lceil\log_2(I_S/O_S)\rceil-|S|}
 <2^{1-|S|}\frac{I_S}{O_S}.
\]
If \(S\) is a source strongly connected component of the repeated-donor graph, all its outside receipts are binary. The binary input can then be computed as the product of the factors or valuation units in the split-layer ledger that are assigned to repeated primes in \(S\). This allows separate charges per source component even when a layer splits across components, or different layers pay the same repeated prime.

A cofactor-free factor comes from the [ranked return bound](erdos1052-minimum-return-multiplicity.md#ranked-consequence). Set
\[
 R_p=
 \begin{cases}
 1,&H_p=0,\\
 2,&(p,e_p,b_p)=(3,2,1),\\
 (e_p-1)/(b_p-1),&\text{otherwise}.
 \end{cases}
\]
For \(H_p>0\) the phase-free rank bound gives \(R_p\le2^{m_p}\) outside its sole exception, and that exception has one mark and \(R_p=2\). The rank theorem may be applied to the pruned forest of selected marks and their ancestors, because it uses only the return amounts and \(b_p\), neither of which changes when unmarked terminal branches are pruned. Consequently
\[
 \prod_{p\in S}\max(2^{J_p}R_p,T_p)
 \le 2^{\lceil\log_2(I_S/O_S)\rceil-|S|}.
\]
Here \(J_p=K_p-1-m_p\) can be used also for \(H_p=0\). Dropping this factor and the ordered price gives the simpler \(\prod_{p\in S}R_p\le 2^{\lceil\log_2(I_S/O_S)\rceil-|S|}\), with no cofactor in the individual ratios.

## Exact example of repeated recipients shared by layers

The number \(146361946186458562560000\) has factorisation
\[
 2^{18}3\,5^4\,7\,11\,13\,19\,37\,79\,109\,157\,313.
\]
Its unitary perfect identity is verified by multiplying the row successors. At \(a=18=2\cdot3^2\), the binary seed layers are \(5,13,37\cdot109\). The initial layer contributes one copy of 5 directly, the middle layer is pure through \(13\to7\), and the top layer contributes two copies of the same repeated 5 via \(37\to19\to5\) and \(109\to5\). A fourth copy of 5 returns from the repeated row through \(313\to157\to79\to5\). Thus \(D=5^3\), \(b_5=3,H_5=1,K_5=7\). The binary simple cost is 12, the residual abundance is \(128/125\), and \(2^{K_5}/\mathcal A_5=125\). The example rules out assigning distinct repeated primes to distinct charged layers without a primitive direct-seed hypothesis.
