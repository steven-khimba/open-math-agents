# Simultaneous terminal cuts in escaping cyclotomic packets

Fix an odd prime \(q\), \(e\ge2\), and \(t\ge0\), and put \(x=2^{2^t}\). Consider a sequence of witnesses whose odd exponent parts contain an escaping prime \(\ell\). Fix a finite nonempty family \(\mathcal B\) of odd integers \(b\) dividing every such odd part. Discard finitely many witnesses so that \(\ell\nmid b\) for every \(b\in\mathcal B\). The packet labels \(b\ell\) exist even when \(\ell\) divides the odd exponent part to a higher power. We consider the distinct packets with label \(b\ell\) to the first power of \(\ell\).

Let \(F_a(z)=\Phi_{2a}(z)\) and \(U_a(z)=F_a(z)/z^{\varphi(a)}\). The exact abundance of a packet \(b\ell\) has the form \(K_b/U_{b\ell}(x)\) after passage to a common subsequence. Here \(K_b=2^{k_b}q^{J_b}\) with \(k_b\in\mathbb Z\) and \(0\le J_b\le e\), and the possible pairs \((k_b,J_b)\) belong to a fixed finite set by the bounds on \(U\) and the packet abundance. The cyclotomic identity
\[
F_{b\ell}(x)=\frac{F_b(x^\ell)}{F_b(x)}
\]
gives the exact gain and its limiting value
\[
G_{b,\ell}=\frac{R_b}{U_b(x^\ell)},\qquad R_b=K_b U_b(x)>1.
\]
The strict inequality follows because the limit is at least 1, while \(F_b(x)\) is odd and greater than 1. Its factors cannot be removed by multiplying by a power of 2 and a nonnegative power of \(q\). In particular \(R_b=N_b/D_b\) in lowest terms with \(D_b\) a power of 2.

Write \(s_b=b/\operatorname{rad}(b)\), with \(\operatorname{rad}(1)=1\), and let \(\delta_{b,\ell}=|G_{b,\ell}-R_b|\). The signed cyclotomic estimate in [the packet bounds](seed-packet-bounds.txt) gives
\[
0<\delta_{b,\ell}\le R_b x^{-s_b\ell}.
\]
Indeed, for \(z=x^\ell\), the quantity \(W\), equal to either \(U_b(z)\) or its reciprocal according to the parity of \(\omega(b)\), satisfies \(1<W\le1+z^{-s_b}\). Strict positivity is needed to define the following cuts.

## The first cuts near the limiting gains

Fix a real constant \(\eta>1\). In each finite packet take the shortest prefix of its ordinary primes in increasing order whose abundance \(A_b\) satisfies \(|A_b-R_b|\le\eta\delta_{b,\ell}\). It exists because the full packet is at distance \(\delta_{b,\ell}\). For sufficiently large \(\ell\) the prefix is nonempty since \(R_b>1\). Let \(B_b\) be the product of its terminal primes. A terminal prime here has no ordinary supplier inside the prefix, so it can have a larger ordinary supplier, or can be supplied by the packet seed.

Since an ordinary child is always smaller than its supplier, every prefix is downward closed. Cancellation of the internal ordinary suppliers gives \(A_b=2^u q^v/B_b\), in lowest terms because \(B_b\) is a product of distinct odd primes other than \(q\). The largest prefix prime always belongs to \(B_b\), so \(A_b\ne R_b\) by the odd denominator. Therefore
\[
 B_b\ge\frac{1}{\eta D_b\delta_{b,\ell}}\ge
 \frac{x^{s_b\ell}}{\eta D_b R_b}.
\]
At the same time every omitted prime \(p\) in the packet obeys
\[
1+\frac1p\le\frac{G_{b,\ell}}{A_b},\qquad
p\ge\frac{R_b-\eta\delta_{b,\ell}}{(\eta+1)\delta_{b,\ell}}
\ge \frac{x^{s_b\ell}}{2(\eta+1)}
\]
for sufficiently large \(\ell\). The second inequality uses \(G_{b,\ell}-A_b\le(\eta+1)\delta_{b,\ell}\). This argument applies on both sides of the target and requires neither a lower bound for \(\delta_{b,\ell}\) nor a bound for unobserved Mersenne leaves.

Let \(Y\) be the largest of the cut endpoints from all packets in \(\mathcal B\). Every prefix terminal has a downward path to some leaf. Different terminal paths cannot share a leaf, since upward ordinary suppliers are unique. The packet labels are disjoint, so the simultaneous terminal count is bounded by the total number of leaves below \(Y\) across the witness. At most \(e\) leaves have \(q\mid p+1\). The rest are Mersenne primes \(2^j-1\), with \(j\) prime and \(j\le\log_2(Y+1)\). Consequently
\[
 \bigl(\pi(\log_2(Y+1))+e\bigr)\log_2 Y
 \ge 2^t\ell\sum_{b\in\mathcal B}s_b -
 \sum_{b\in\mathcal B}\log_2(\eta D_bR_b).
\]
The shared leaf count uses each \(q\)-charge and each possible Mersenne leaf once. In particular \(\log Y\gg\sqrt{\ell\log\ell}\) from the upper bound \(\pi(u)=O(u/\log u)\). If the finite witnesses have at most \(L\) leaves across these packets, then \(\log_2 Y\ge (2^t\ell\sum_b s_b-O(1))/L\).

## Exact cut identity with the unspent core charge

Let \(v\) be the \(q\)-valuation supplied by the prefix shifts, let \(W=\sum_{p\text{ omitted}}v_2(p+1)\), and set \(J_0=2^t\varphi(b)\ell\). The quotient of full and prefix abundances is exactly \(2^W q^{J_b-v}B_b/F_{b\ell}(x)\), since both numerators come from their shift products and their denominators are the seed roots and prefix terminals, respectively. Using the cyclotomic identity gives
\[
 T=q^{J_b-v}B_bF_b(x),\qquad
 \frac{A_b}{R_b}=\frac{2^{J_0-W}}{T},\qquad
 \frac{G_{b,\ell}}{A_b}=\frac{2^WT}{F_b(x^\ell)}.
\]
For a near-target cut and large \(\ell\), \(A_b/R_b>1/2\) and \(T\ge F_b(x)\ge3\), so \(J_0-W>0\). The integer \(T\) is odd, and \(2^{J_0-W}\) is even. Thus the relative deficit has magnitude at least \(1/T\), giving the refined cut bound
\[
B_b\ge\frac{R_b}{\eta\delta_{b,\ell}F_b(x)q^{J_b-v}},\qquad
2^W\le\eta\,\big|F_b(x^\ell)-x^{\varphi(b)\ell}\big|\frac{G_{b,\ell}}{A_b}.
\]
The second bound limits the entire omitted 2-adic shift weight, including all merges. In particular, \(W\le 2^t(\varphi(b)-s_b)\ell+\log_2\eta+o(1)\), since the cyclotomic difference on the right is at most \(x^{(\varphi(b)-s_b)\ell}\) and \(G_{b,\ell}/A_b\to1\).

## The omitted portion has bounded width

Every ordinary parent of an omitted vertex lies higher in the same packet and is also omitted. The omitted subforest has roots among the factors of \(F_{b\ell}(x)\). At a vertex \(r\), the product of its ordinary omitted children is at most \((r+1)/2\le r\). Induction upward in this finite subforest then gives
\[
 \prod_{p\text{ an omitted-subforest leaf}}p
 \le \prod_{r\text{ an omitted-subforest root}}r
 \le F_{b\ell}(x)\ll_b x^{\varphi(b)\ell}.
\]
Every factor on the left is at least \(x^{s_b\ell}/(2(\eta+1))\), so for sufficiently large \(\ell\) there are at most \(\varphi(b)/s_b=\varphi(\operatorname{rad}(b))\) omitted leaves. This bounds the number of branches above the first near-target cut even if the whole packet has unboundedly many leaves.

For completeness, every prime \(r\) in \(F_{b\ell}(x)\) has \(\operatorname{ord}_r(x)=2b\ell\) when \(\ell\) is sufficiently large, and neither \(q\) nor any fixed prime can remain a seed divisor. The factor \(F_{b\ell}(x)\) divides \((x^{b\ell}+1)/(x^b+1)\). If a fixed prime \(r\ne\ell\) divides its numerator and \(\ell>r\), then \(\ell\) is coprime to \(\operatorname{ord}_r(x)\) and \(x^b\equiv-1\pmod r\). The valuation in the quotient is zero by lifting the exponent. If \(r=\ell\), reduction of the numerator modulo \(\ell\) shows that \(\ell\) divides the fixed integer \(x^b+1\), so this exception also eventually disappears. This excludes every divisor of \(2b\ell\) from the seed. For the other primes the roots of \(Z^{2b\ell}-1\) are simple modulo \(r\), so the cyclotomic factor detects exact order. Thus \(r\equiv1\pmod{2b\ell}\), or more strongly \(r\equiv1\pmod{2^{t+1}b\ell}\) using the order of 2 itself. Ordinary supplier uniqueness makes \(F_{b\ell}(x)\) squarefree once \(q\) has dropped out of the seed.

### The packet with label \(\ell\)

For \(b=1\) the omitted subforest is empty or consists of one chain. In the nonempty case its unique root is at least \(x^\ell/(2(\eta+1))\), while every other seed root would be at least \(2^{t+1}\ell+1\). The root product cannot exceed \(F_\ell(x)=(x^\ell+1)/(x+1)\), so eventually there can be no other root. Hence a nonempty omitted portion requires that the entire seed \(F_\ell(x)\) be prime. Its length is bounded in terms of \(x\) and \(\eta\), since \(W\le\log_2\eta+o(1)\) and each omitted vertex contributes at least one.

Write \(z=2^WT-x^\ell\). Since \(G=R x^\ell/(x^\ell+1)<R\) and \(A\le G\), the integer \(z\) is positive. Also \(z\equiv1\pmod{x+1}\), by \(\ell\) odd and \(x+1\mid T\). For a near-target cut, \(W<2^t\ell\), so \(v_2(z)=W\) and
\[
 \frac{R-A}{\delta}=\frac{z(x^\ell+1)}{x^\ell+z},\qquad
 \delta=\frac{R}{x^\ell+1}.
\]
Any proper prefix in this window has \(W\ge1\) and then \(z\ge x+2\). For every fixed \(1<\eta<x+2\), the first near-target prefix is therefore the whole packet for sufficiently large \(\ell\), even if the seed itself is prime.

For a wider fixed window, the possible omitted chains have finite templates. Order their vertices as \(r_0=F_\ell(x),r_1,\ldots,r_{h-1}\), with \(r_{j+1}\) a child of \(r_j\). The multipliers \(m_j=(r_j+1)/r_{j+1}\) are bounded even integers because all omitted vertices lie between fixed positive multiples of \(x^\ell\). Set \(M_j=\prod_{i<j}m_i\). The omitted gain telescopes to \(M_{h-1}(r_{h-1}+1)/r_0\) and gives the exact template value
\[
 z=1+(x+1)\sum_{j=0}^{h-1}M_j.
\]
If one such template recurs on a subsequence, each ordinary odd factor of an \(m_j\) is in the stabilized packet and has no ordinary supplier there. In the finite witnesses it is supplied by the corresponding omitted \(r_j\), which tends to infinity, and uniqueness rules out a fixed supplier.

An ordinary prime \(p\mid x+1\) belongs to the fixed packet with label 1, so no \(m_j\) is divisible by \(p\). The recurrence for the template gives
\[
 M_j r_j=F_\ell(x)+\sum_{i<j}M_i
 \equiv\ell+\sum_{i<j}M_i\pmod p,
\]
using \(F_\ell(x)=\sum_{i=0}^{\ell-1}(-x)^i\). At sufficiently high vertices neither \(r_j\) nor \(r_j+1\) is divisible by \(p\). The former would make \(r_j\) composite, and the latter would duplicate the supply of \(p\) from the fixed seed. Thus the template forces
\[
 \ell\not\equiv -\sum_{i<j}M_i,\ -\sum_{i\le j}M_i\pmod p
 \quad(0\le j<h).
\]
In particular, \(\ell\equiv-1\pmod p\) rules out a prime seed \(F_\ell(x)\), independent of the width of the near-target window.

If \(F_\ell(x)\) is composite, the first near-target prefix is the whole packet for all fixed \(\eta\) and large \(\ell\). Let \(r\) be the largest packet prime, which must be a seed root. Removing just \(r\) gives an exact deficit of
\[
 R-\frac{G r}{r+1}=\delta\left(1+\frac{x^\ell}{r+1}\right).
\]
Since \(r\le F_\ell(x)/(2^{t+1}\ell+1)\) in the composite case, the last proper prefix is farther from the limiting target than the full packet by a factor growing at least linearly in \(\ell\).
