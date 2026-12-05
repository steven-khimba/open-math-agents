# Summing charged-path and side-subtree costs

Consider an odd repeated origin \(p^e\) with a singleton simple root \(z\), and write \(C=(p^e+1)/z\) and \(E=e\log p\). The primitive singleton in the high phase has \(C=2\), and the low-phase singleton has \(C=p^h+1\). Use natural logarithms. Let \(P\ge p\) bound the repeated recipient bases under consideration. The previous physical path argument is in erdos1052-singleton-primitive-descendant-cost.

For a simple path \(x_1=z,\ldots,x_n\), write \(x_i+1=m_i x_{i+1}\), with \(x_{n+1}=1\), retaining every side child and every payment in \(m_i\). Put \(M_i=\prod_{j\le i}m_j\), \(M_0=1\), and \(T_i=1+C\sum_{j<i}M_j\). With the summation interpreted as \(j=0,\ldots,i-1\), the exact path identity is
\[
 p^e+T_i=CM_{i-1}(x_i+1),\qquad T_i<3CM_{i-1}.
\]
Thus a physical packet \(q^v\mid x_i+1\) with \(q\ne p\) implies \(q\nmid pT_i\) and \(v\le v_q(p^e+T_i)\). Its own-return component has log weight at most \(\log T_i\), since \(v_p(x_i+1)\le e\).

## Summing the local bounds over receiving primes

Yu's Theorem 1 gives
\[
 v_q(p^e+T_i)\ll
 \frac{q}{(\log q)^2}\max(\log p,\log q)
                 \max(\log T_i,\log q)\log(e+3)
 \quad(q\ne p).
\]
Use the rational field when \(q\equiv3\bmod4\) and the split place of \(\mathbf Q(i)\) when \(q\equiv1\bmod4\), so that the local residue degree and ramification index are both one. The form \(p^e/(-T_i)-1\) is nonzero and both arguments are units at \(q\). If the two-power is also to be estimated, the same argument over \(\mathbf Q(\zeta_3)\) has bounded local parameters at 2; it can also simply be reserved in the dyadic budget. The paper is [Yu 1999, equations (1.1), (1.2), (1.8)–(1.10)](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii).

By the prime-count upper bound and dyadic summation,
\[
 \sum_{\substack{q\le P\\q\ {\rm prime}}}\frac q{\log q}
 \ll \frac{P^2}{\log^2(3P)}.
\]
Indeed the primes in \((X/2,X]\) contribute \(O(X^2/\log^2(3X))\), and these terms sum geometrically over the upper dyadic half of the scales; the remaining scales contribute \(O(P)\). Consequently the total log of the \(P\)-smooth part of \(x_i+1\) is
\[
 \ll P^2\log(e+3)\left(1+\frac{\log T_i}{\log(3P)}\right).
\]
The two-prime contribution and the exact self-bound fit this estimate. At the root \(T_1=1+C\). In the high phase \(C=2\), so in the linear-height near-ceiling regime the smooth part is \(o(E)\) under \(P^2\log(a+3)=o(a)\). In the low phase the analogous sufficient condition is \(P^3\log(a+3)=o(a)\) if \(h\le P\), since \(\log C\ll P\log P\). These root tests need no upper bound on \(e\): \(\log(e+3)/e\) decreases beyond a fixed threshold and \(E\gg a\).

## The asymmetric coefficient bound and physical incidences

There is a stronger path iteration from Yu's Theorem 2, page 339, equations (1.13)–(1.14). Use \(\alpha_1=p,\alpha_2=-T_i\) and \(b_1=e,b_2=-1\). The second coefficient is a unit, so (1.13) holds. Let \(h_1,h_2\) be the height parameters in (1.5), and choose \(B=\max(e,3)\), \(B_2=1\), and
\[
 \delta=(h_1/2)\min(1,h_2/e).
\]
This is within the allowed range because \(d\,\log q\ge1\) for odd \(q\), and \(\delta B=O(h_1h_2)\). In (1.14) the quantity \(\Psi\) is \(O(q)\) since \(n=2\), \(d\le2\), and the local residue degree is one. The resulting bound is
\[
 v_q(p^e+T_i)\ll
 \frac q{(\log q)^2}h_1h_2
   \left[\log(2q)+\log(1+h_1)+\log^+(e/h_2)\right].
\]
The field and sign checks are unchanged.

Set \(\ell=\log(3P)\) and reserve all dyadic and off-path simple-child masses in
\[
 Z_0=1+\ell+\log(3C)+K\log2+W.
\]
Here \(K\) is the dyadic cost of the selected path and \(W\) is the sum of log heights of its side children, including all children of the endpoint if it has no selected continuation. If the path stops before such children are included, reserve the log height of the one stopped continuation instead. Let \(Z_i\) be \(Z_0\) plus the repeated packet log weights previously encountered on the path, so \(Z_i\ge h_2\). The function \(u(\ell+\log^+(E/u))\) is increasing, and \(E\ge e\). If \(s_i\) is the number of distinct cross receivers used at row \(i\), then its total repeated packet weight is at most
\[
 C_1 P\min(1+s_i,\; C_2 P/\ell)\,
      Z_i\bigl[\ell+\log^+(E/Z_i)\bigr].
\]
Here \(\sum_{q\text{ used}}q/\log q\) is bounded both by \(s_iP/\log P\) and by the all-prime sum. The exact own-return part is absorbed into the same bound.

Let \(m\) be the number of charged path rows and \(\bar s\) their average cross-recipient count. If \(E>Z_0\), put \(x=\log(E/Z_0)\). The full path leading product gives \(E<Z_{\rm final}\). Iterating the last inequality and using concavity of \(\log\) in the row receiving count gives
\[
 x\le m\log\left(C_3 P\min(1+\bar s,C_2P/\ell)(\ell+x)\right).
\]
Only charged physical rows contribute a factor. For example the unrestricted bound implies
\[
 E\le Z_0\left[C_4 P^2(m+1)
             \left(1+\frac{\log(m+1)}{\ell}\right)\right]^m .
\]
To solve the implicit inequality when \(m>0\), first divide by \(m\), use \(1+my/\ell\le(m+1)(1+y)\), and \(\log(1+y)\le y/2+\log2\), to bound \(x/m\le2\log(C_5 P^2(m+1))\). Substitute this in the original inequality. For \(m=0\) the leading product gives \(E\le Z_0\). This removes the unknown source exponent from the growth factor and retains a gain when the actual packet-recipient incidences are sparse.

## Summing the charges across origins

Let \(G\) be any set of \(n\) singleton origins and choose its largest-child paths. Their side-child subtrees are pairwise disjoint within each origin and across origins. For each \(p\in G\) write \(E_p=e_p\log p\), \(W_p\) for the actual side-child log mass, \(Z_p\) for the above starting budget excluding \(W_p\), and \(m_p\) for the number of charged rows on its spine. Use any common valid per-charged-row growth cap \(F\), for example the first Yu bound with the actual largest \(E_p\). If \(B_{\rm sim}\) is the available simple dyadic cost, then \(\sum m_p\le B_{\rm sim}\), and
\[
 \sum_{p\in G}W_p
 \ge \sum_{p\in G}E_pF^{-m_p}-\sum_{p\in G}Z_p
 \ge n\left(\prod_{p\in G}E_p\right)^{1/n}F^{-B_{\rm sim}/n}
      -\sum_{p\in G}Z_p .
\]
The last step is the arithmetic-geometric mean inequality. The right side counts genuine side-root heights, not overlapping path cofactors.

For a side root \(w\), its actual simple descendant forest has exact identity \(w A_w=2^{C_w}D_w\). Its log payment into its own repeated SCC is at least \(\log w-C_w\log2\) minus its log payment outside that SCC. The side forests are disjoint, so their combined internal return is at least
\[
 \sum_p W_p-B_{\rm sim}\log2-\sum_Q\log O_Q,
\]
where the sum is over their occupied SCCs and \(O_Q\) is the exact repeated outflow. Each \(\log O_Q\le\log I_Q\le\log D\); if the SCCs are an antichain, their exterior input budget improves the last sum to \(\log D\).

A discrete version uses a threshold \(H_p\) at each origin. If its largest-child path has no fork with two children of log-height above \(H_p\), apply the growth bound with \(W_p\le(a+1)H_p\) to charge its required number of actual spine rows. Otherwise choose such a fork. Both of its child subtrees need log return to their own SCC at least \(H_p-C_w\log2-\log I_Q\). In particular when \(H_p\gg a+1\), both have distinct physical charged rows bringing in genuine internal packets. Each packet can be chosen to have log weight at least that subtree's return divided by \((a+1)|Q|\), since this bounds the number of its row-and-receiver pairs. Counting these two sites and the fork row costs at least three simple physical rows per forked origin. The charges are disjoint from the rows used to witness the long-path alternatives on all other origins.


## A budget depending on the average number of charged rows

The asymmetric estimate gives a sharper aggregate for a height-thresholded cohort. Let
\[
 f(t)=t\log\left[C P^2(t+1)\left(1+\frac{\log(t+1)}{\ell}\right)\right],
 \qquad t\ge0,\quad\ell=\log(3P),
\]
with a sufficiently large absolute \(C\). Then \(W_p+Z_p\ge E_p e^{-f(m_p)}\). The function \(e^{-f(t)}\) is decreasing and convex. Indeed, writing \(f(t)=t[\log(CP^2)+g(t)]\), the function \(g(t)=\log(t+1)+\log(1+\log(t+1)/\ell)\) is increasing and concave, with \(g'(t)\le2/(t+1)\). Hence \(f'\ge\log(CP^2)\), \(f''\le4\), and \((f')^2-f''>0\). For a cohort with \(E_p\ge E_0\) throughout, Jensen's inequality gives
\[
 \sum_p W_p\ge n E_0 e^{-f(B_{\rm sim}/n)}-\sum_p Z_p .
\]
Thus the collective side branch lower bound uses the average charged-row allocation \(B_{\rm sim}/n\) rather than the largest available per-origin allocation. The same disjoint-subtree calculation converts it into internal repeated return weight.

For an explicit fork count, suppose the selected origins all have \(E_p\ge E_0\), use a common threshold \(H\gg a+1\), and assume \(Z_p\le Z_*\) for all of them. Let \(m_*\) be the smallest nonnegative integer for which \((Z_*+(a+1)H)e^{f(m_*)}\ge E_0\). Every origin in the long-path alternative spends at least \(m_*\) simple rows. Every remaining origin spends at least three, its fork and two disjoint charged descendants. In particular if \(m_*>3\) and there are \(n\) selected origins, at least \((m_*n-B_{\rm sim})/(m_*-3)\) of them must exhibit the two-large-child fork, whenever this lower bound is positive.

## Charging the average path length

The asymmetric estimate gives the more precise growth
factor \(e^{f(m)}\), where
\[
 f(m)=m\log\left(C_4 P^2(m+1)
                  \left[1+\frac{\log(m+1)}{\ell}\right]\right).
\]
For a sufficiently large absolute \(C_4\), \(e^{-f(m)}\)
is decreasing and convex for \(m\ge0\). In fact
\(f'\ge\log(C_4P^2)\) and \(f''\le4\), by differentiating
the two concave increasing logarithmic terms. The second
derivative of \(e^{-f}\) is therefore nonnegative.
For a cohort of \(n\) singleton origins with \(E_p\ge E_0\),
Jensen gives the collective return bound
\[
 \sum_p W_p\ge n E_0 e^{-f(B_{\rm sim}/n)}-\sum_p Z_p .
\]
The starting budgets satisfy \(\sum_p Z_p=O(a+P^2)\):
path costs sum to at most \(a+1\), and the singleton
baselines satisfy
\(\sum_p\log C_p\le n\log2+(P/2)\sum_{p\le P}\log p=O(P^2)\),
with the latter sum over primes.

If the occupied strongly connected components have
longest chain length \(d\) in the condensation graph,
rank them by the longest occupied chain ending there.
Each rank is an antichain, so their total external loss
is at most \(d\log D\) by the antichain input budget.
Thus the same lower bound, less \(B_{\rm sim}\log2+d\log D\),
applies to actual return into those components.
