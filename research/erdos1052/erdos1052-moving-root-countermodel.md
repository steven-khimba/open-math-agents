# Exact moving roots can lose most of their limiting paths

Two disjoint finite paths of odd integers with steps \(x\mapsto 2^u x-1\), \(u\ge1\), can have fixed starting values and endpoints \(P_n,Q_n\) satisfying
\[
 65537P_nQ_n=2^{a_n}+1,\qquad a_n\equiv16\pmod{32}.
\]
Their cumulative exponents \(S_n,T_n\) both tend to infinity, and \(a_n-S_n-T_n\) is fixed. Each binary path word converges on every fixed prefix. Yet the finite words agree with their respective limits on at most \(O(\sqrt{a_n})\) initial bits, while \(S_n,T_n\) are both \(\Theta(a_n)\). The endpoints in the construction are composite for large \(n\). It leaves open whether primality of the rows forces closer alignment.

## Exact products and limits

Fix an integer \(k\ge1\) and set \(D=2^k+1\), \(a_n=k3^n\) and \(d_j=2k3^{j-1}\). The example above uses \(k=16\). Write
\[
 G_j=2^{d_j}-2^{d_j/2}+1,\qquad
 y_j=2^{-k3^{j-1}},\qquad g_j=2^{-d_j}G_j=1-y_j+y_j^2.
\]
Factoring \(X^3+1=(X+1)(X^2-X+1)\) successively gives
\[
 D\prod_{j=1}^n G_j=2^{a_n}+1,\qquad
 \sum_{j=1}^n d_j=a_n-k,\qquad
 \prod_{j=1}^n g_j=\frac{2^k}{D}(1+2^{-a_n}).
\]
Let \(A_n\) and \(B_n\) be the products of \(g_j\) over odd and even indices \(j\le n\), respectively. They decrease to positive limits \(A,B\), since \(0<1-g_j\le y_j\) and \(y_{j+1}=y_j^3\le y_j/4\). Their product is \(2^k/D\). If the last included index of a given parity is \(m\), the difference from the corresponding infinite product is positive and at most
\[
 \sum_{\substack{j>m\\j\equiv m\pmod2}}y_j
 \le \frac43\,2^{-k3^{m+1}}.
\]
The partial product has a dyadic denominator at most \(2^{k3^m-k}\). Were its limit rational with denominator \(b\), the strictly positive difference would be at least \(1/(b\,2^{k3^m-k})\), contradicting the upper bound as \(m\) increases. This proves that \(A\) and \(B\) are irrational.

Their ratio is also distinct from every power of two. Both belong to \((2^k/D,1)\), so only the power \(1\) is possible. But \(A\le g_1\le 1-y_1/2\), whereas
\[
 B\ge 1-\sum_{j\ge2}y_j\ge 1-y_1/3 .
\]

## Moving one factor

For \(n\ge8\), take the odd index \(j_n=2\lfloor n/4\rfloor-1\). Place \(G_{j_n}\) in the even part, keeping all other assignments as before. Let \(P_n,Q_n\) be the two resulting products of the \(G_j\), and let \(E_n,F_n\) be the respective sums of \(d_j\). Then
\[
 DP_nQ_n=2^{a_n}+1,\quad E_n+F_n=a_n-k,\quad
 2^{-E_n}P_n=A_n/g_{j_n},\quad 2^{-F_n}Q_n=B_n g_{j_n}.
\]
The last two indices still belong to separate parts, so each of \(E_n,F_n\) is at least \(2k3^{n-2}\). Both parts eventually contain several \(G_j>1\).

The errors \(A_n-A\) and \(B_n-B\) are \(O(2^{-a_n})\), by bounding the omitted factors by \(\sum_{j>n}y_j\). For all sufficiently large \(n\),
\[
 A_n/g_{j_n}-A\asymp y_{j_n},\qquad B-B_n g_{j_n}\asymp y_{j_n}.
\]
Indeed \(1-g_{j_n}=y_{j_n}(1-y_{j_n})\asymp y_{j_n}\), and \(2^{-a_n}=o(y_{j_n})\). Thus the separate errors have opposite signs even though the product exceeds its limit by exactly \(2^{k-a_n}/D\).

## Fixed starting values and prefix lengths

Choose fixed integers \(c_A,c_B\ge0\) so that \(\alpha=2^{c_A}A\), \(\beta=2^{c_B}B\) belong to intervals \((p_0-1,p_0)\), \((q_0-1,q_0)\) for odd integers \(p_0,q_0\ge3\). For an irrational \(A\), the binary expansion has infinitely many zeros. Choose a sufficiently late zero at position \(c_A\), making \(\lfloor 2^{c_A}A\rfloor\) even. The same choice works for \(B\).

Set \(S_n=E_n-c_A\), \(T_n=F_n-c_B\). For large \(n\) the scaled finite endpoints \(X_n=P_n/2^{S_n}\), \(Y_n=Q_n/2^{T_n}\) lie in the same intervals as their respective limits. Their exact product gives
\[
 a_n-S_n-T_n=k+c_A+c_B,\qquad
 X_nY_n-\alpha\beta=\frac{2^{-S_n-T_n}}{D}.
\]
The finite word for the first path has the \(S_n\) bits of the terminating binary expansion of \(p_0-X_n\). Its final bit is \(1\), since \(P_n\) is odd. At each position \(s\) where the bit \(b_s=1\), take the integer vertex
\[
 2^s\left(p_0-\sum_{i\le s} b_i2^{-i}\right).
\]
Starting from \(p_0\) at position zero, the successive vertices satisfy \(x'=2^{s'-s}x-1\). The final vertex is \(P_n\). The second path is identical in form, with \(q_0,Y_n,T_n\) in place of \(p_0,X_n,S_n\).

Replace \(X_n,Y_n\) by \(\alpha,\beta\) to define the infinite words. Irrationality ensures that each fixed binary prefix lies in the interior of its dyadic interval, so the finite words eventually agree with it. If the first \(L\) bits agree, the respective normalized endpoints differ by at most \(2^{-L}\). The two opposite error lower bounds show that either agreement length is at most
\[
 k3^{j_n-1}+O(1)=O(\sqrt{a_n}).
\]
This bound counts binary positions, including unmarked positions between vertices.

## Disjointness

Since \(\alpha/\beta=2^{c_A-c_B}A/B\) is distinct from every power of two, there is a uniform \(\delta>0\) such that \(\lvert 2^d X_n/Y_n-1\rvert\ge\delta\) for all integers \(d\) and all sufficiently large \(n\). Large positive and negative \(d\) follow from \(X_n/Y_n\) being bounded above and away from zero. The remaining finite set follows by convergence. Then
\[
 |2^sX_n-2^tY_n|\ge \delta\,2^tY_n .
\]
At each marked position the path vertex is the ceiling of the scaled endpoint, since the omitted tail contributes less than one. The two ceilings differ whenever \(t\) exceeds a fixed threshold. The same separation holds for the limiting paths by taking limits in the inequality.

Discard a fixed initial segment of the second path up to a marked position \(t_0\) beyond that threshold, taking its vertex as the new starting value. All sufficiently late finite paths have this vertex by prefix convergence. This makes the two paths disjoint in each pair. The new normalization replaces \(T_n\) by \(T_n-t_0\) and multiplies both \(Y_n\) and \(\beta\) by \(2^{t_0}\). This changes the fixed offset and agreement bound by constants only.

## A condition that gives full alignment

Suppose instead that two moving normalized endpoints \(X_n=P_n/2^{S_n}\), \(Y_n=Q_n/2^{T_n}\) satisfy the same exact product defect \(2^{-S_n-T_n}/D\) with positive limits \(\alpha,\beta\), and that \(X_n\ge\alpha\), \(Y_n\ge\beta\) eventually. Then
\[
 0\le X_n-\alpha\le\frac{2^{-S_n-T_n}}{D\beta},\qquad
 0\le Y_n-\beta\le\frac{2^{-S_n-T_n}}{D\alpha}.
\]
When both depths tend to infinity, the respective upper bounds are strictly smaller than \(2^{-S_n}\) and \(2^{-T_n}\). Thus \(P_n=\lceil2^{S_n}\alpha\rceil\) and \(Q_n=\lceil2^{T_n}\beta\rceil\) eventually. For the fixed starting values and the binary encoding above, the finite words are then precisely the truncations of the limiting words. The counterexample shows why the sign hypothesis matters when applying conclusions about [endpoints of fixed paths](erdos1052-root-transcendence.md) to moving roots.
