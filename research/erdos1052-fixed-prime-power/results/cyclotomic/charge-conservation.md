# Logarithmic mass and charge over the exponent-side packets

Fix an odd prime \(q\) and a witness with a single repeated odd component \(q^e\). Write \(S_A\) and \(S_Z\) for the ordinary forests rooted in \(2^a+1\) and \(q^e+1\), respectively. Let \(w\) be the number of factors of \(q\) supplied by the binary seed and its shifts. The exponent-side forest supplies the other \(e-w\) factors. Every ordinary shift has the exact form \(p+1=2^{b_p}q^{j_p}D_p\), with \(D_p\) the product of its ordinary children.

## Aggregate mass at bounded children

For even \(e\), any odd root \(p\mid q^e+1\) has an order of \(q\) with 2-adic valuation \(v_2(e)+1\). Hence \(p\equiv1\pmod4\) and \(b_p=1\). If \(D_p=1\), then \(2\equiv q^{-j_p}\pmod p\); each such root divides both \(q^{2e}-1\) and \(2^{2e}-1\). Their product also divides the gcd, since the ordinary roots are distinct. Its logarithm is \(o(e)\) by the Bugeaud–Corvaja–Zannier bound. This uses all exponent-side divisor blocks simultaneously.

Fix a cutoff \(Y\). For roots with \(D_p>1\) and all their children at most \(Y\), the child sets are nonempty and disjoint, so there are at most \(\pi(Y)\) such roots in the whole forest. The [elementary order estimate](primitive-root-gcd.md) gives individual \(\log p=O_{q,Y}(\sqrt e)\), because \(\operatorname{ord}_p(q)\le2e\) and the multiplier \(2D_p\) is bounded. Thus **all exponent-side roots with bounded children together have logarithmic mass \(o(e)\)** as \(e\to\infty\). Their total charge is also \(o(e)\), since \(j_p\log q\le\log(p+1)\). The total root logarithm, by comparison, is \(\log((q^e+1)/2)=e\log q-O(1)\).

On the binary side with even \(a\), every root also satisfies \(b_p=1\). Thus at any fixed cutoff \(Y\), summing
\[
\log p\le j_p\log q+\log(2D_p)
\]
over the roots with all children at most \(Y\) gives at most \(w\log q+o(a)\). Here \(\log(2D_p)\) is bounded in terms of \(Y\) and the distinct binary roots are \(o(a)\) in number. For the latter, their product is at most \(2^a+1\), while the product of \(k\) distinct primes is at least \(k!\). Accordingly a fixed positive fraction of binary seed log mass at bounded children would force \(w\gg a\). Equivalently, if \(w=o(a)\), asymptotically all the binary seed's logarithmic mass must pass through roots with an ordinary child exceeding every fixed cutoff. This implication does not assume that those children are terminal leaves.

## A quantitative exponent bound in terms of \(w\)

Put \(u=v_2(q^e+1)\) and \(B=\sum_{p\in S_Z}b_p\). By the exact forest balance and its normalized gain strictly between 1 and 2,
\[
 u+B=\lfloor w\log_2q\rfloor+1.
\]
In particular \(|S_Z|\le B\le \lfloor w\log_2q\rfloor\). The normalized gain is indeed less than 2 since its disjoint binary-side gain is greater than 1.

The rooted recursion \(p=2^{b_p}q^{j_p}\prod_c c-1\) expresses the product \(P\) of all exponent-side roots as an integer obtained from the monomials \(q^{j_p}\). For a positive integer \(\lambda\le e\), replace by 0 the monomial at each vertex with \(j_p\ge\lambda\) and evaluate again, yielding an integer \(T\). Then \(T\equiv P\pmod{q^\lambda}\) and
\[
 q^\lambda\mid 2^uT-1,
\]
since \(2^uP=q^e+1\). The integer on the right is nonzero because \(u\ge1\). At a retained vertex the absolute value of the recursive expression, with a lower cap of 1, is at most \(2^{b_p+1}q^{j_p}\) times the product of the corresponding bounds on its children. At a replaced vertex the expression is \(-1\). Thus, writing \(k_0=|S_Z|\) and \(S_{<\lambda}=\sum_{j_p<\lambda}j_p\), one obtains
\[
 |2^u T-1|\le 2^{u+B+k_0}q^{S_{<\lambda}}+1.
\]
Since \(q\ge3\), \(u+B=\lfloor w\log_2 q\rfloor+1\), and \(k_0\le \lfloor w\log_2q\rfloor\), this implies
\[
 \lambda\le S_{<\lambda}+2w+2.
\]

Sort the positive charges as \(j_1\le\cdots\le j_k\), so \(k\le\lfloor w\log_2q\rfloor\), and let \(S_i=\sum_{h\le i}j_h\). Apply the threshold inequality at \(\lambda=j_i\); ties only decrease the contribution \(S_{<\lambda}\). Then \(S_i\le2S_{i-1}+2w+2\). In particular
\[
 \boxed{\ e\le w+(2w+2)(q^w-1)\ } .
\]
This elementary estimate gives \(w\ge \log_q e-O_q(\log\log e)\). Hargrave's finiteness of the exponent side for fixed \(w\) follows from a finite gain search. The truncation gives an explicit exponential bound without that search. [Hargrave, exponent-side finiteness, Theorem 2](https://doi.org/10.5281/zenodo.24709184)

### Improvement when the charge lies on few branches

Replace \(q\) by a formal variable \(X\) in the rooted recursion for the exponent-side root product. Its expansion is indexed by antichains of forest vertices. Choosing the constant \(-1\) at a vertex discards all the factors in its descendant subtree. Thus an antichain \(\mathcal A\) contributes one monomial of degree
\[
J-\sum_{v\in\mathcal A}J(v),\qquad
J=e-w,\qquad J(v)=\sum_{p\text{ in the subtree of }v}j_p.
\]
Its coefficient has sign \((-1)^{|\mathcal A|}\) and magnitude at most \(2^B\).

Let \(T\) be the number of possible degrees before cancellation. They include 0 and \(J\), since one can choose all roots or no vertices. Append \(e\) to the ordered degree list. If consecutive entries are \(d<\lambda\), truncating to monomials of degree below \(\lambda\) gives an integer \(P_{<\lambda}\) such that
\[
 q^\lambda\mid 2^uP_{<\lambda}-1,qquad
 0<|2^uP_{<\lambda}-1|\le 2^{u+B+k_0}q^d+1.
\]
The bound counts at most \(2^{k_0}\) antichains, with \(k_0=|S_Z|\). Therefore each of the \(T\) gaps is at most \(2w+2\), giving \(e\le(2w+2)T\).

Discarding vertices with \(J(v)=0\) leaves a downward-rooted forest whose leaves are the bottommost charged vertices, those with no strictly lower charge source. Let their number be \(L_c\). Each antichain in this forest can be encoded by assigning each of its vertices a distinct descendant leaf. Thus the number of antichains, and hence \(T\), is at most \((k_0+1)^{L_c}\), giving
\[
 e\le (2w+2)\bigl(1+\lfloor w\log_2q\rfloor\bigr)^{L_c}.
\]
One charged path gives \(e=O_q(w^2)\). More generally, a fixed number of charged branches gives a polynomial bound on \(e\) in terms of \(w\). Conversely, charge profiles with \(\log e\) of order \(w\) require on the order of at least \(w/\log w\) bottommost charge sources.

## A lower bound from the number of exponent packets

Suppose \(v_2(a)=1\), \(q\ge7\), and \(e=2^s m\) is even with \(m\) odd. Put \(A=2^s\). The binary forest contains ordinary \(\{3,5\}\), with gain \(8/5\), so the total ordinary exponent-side gain satisfies \(\rho_Z\le5/4\).

Split \(q^e+1\) into the packets \(F_d=\Phi_{2^{s+1}d}(q)\) for \(d\mid m\). Let \(r_d=A\varphi(d)\), \(J_d\) be the charge spent inside the packet, and \(w_d=r_d-J_d\). Then
\[
 \sum_{d\mid m}w_d=w,\qquad
 P_d=2^{B_d}/q^{w_d}=U_d\rho_d,\qquad
 U_d=F_d/q^{r_d}.
\]
The normalized bound \(|\log U_d|\le q^{-A}\) follows from the signed cyclotomic estimate, also at \(d=1\) since \(U_1=1+q^{-A}\). Every packet is nonempty because the seed factor has an odd divisor other than \(q\), so \(B_d\ge1\). As \(P_d\le(1+q^{-A})(5/4)<2\), each \(w_d\ge1\). In particular \(w\ge\tau(m)\). The first packet alone is an exponent-side configuration at exponent \(A\) and residual charge \(w_1\), with normalized gain \(P_1\in(1,2)\). The exponential bound above applies to it, giving the additional restriction \(A\le w_1+(2w_1+2)(q^{w_1}-1)\), with \(w\ge w_1+\tau(m)-1\).

If \(P_d>1\), its dyadic numerator gives \(\log P_d\ge q^{-w_d}/2\). If \(P_d<1\), then \(1-P_d\ge q^{-w_d}\), while \(P_d\ge U_d\ge1/(1+q^{-A})>1-q^{-A}\), forcing \(w_d>A\). Therefore in both cases
\[
 \log\rho_d\ge\tfrac12 q^{-w_d}-q^{-A}.
\]
Equality \(P_d=1\) is impossible since \(w_d>0\). Put \(N=\tau(m)\) and sum over the disjoint packets. Jensen's inequality for the convex decreasing function \(x\mapsto q^{-x}\) gives
\[
 \frac{N}{2}q^{-w/N}-Nq^{-A}\le\log(5/4),\qquad
 w\ge N\log_q\!\left(\frac{N}{2\log(5/4)+2Nq^{-A}}\right).
\]
This grows at least as \(N\min(\log_q N,A)-O_q(N)\). It counts the gains of distinct packets simultaneously rather than budgeting the same gain separately at each divisor.

A fixed-base linear form in two logarithms gives constants \(c_q>0\), \(\kappa_q>0\) with \(|\log P_d|\ge c_q(1+w_d)^{-\kappa_q}\), since \(B_d=O_q(1+w_d)\). If \(P_d<1\), this lower bound is at most \(q^{-A}\) and the next inequality is trivial. On either side of 1 one gets \(\log\rho_d\ge c_q(1+w_d)^{-\kappa_q}-q^{-A}\). A second application of Jensen gives
\[
 w\ge N\left[\left(\frac{c_qN}{\log(5/4)+Nq^{-A}}\right)^{1/\kappa_q}-1\right].
\]
This supplies a superlinear cost for the number of divisor packets until the normalization error dominates. The estimates give lower bounds on \(w\) and constrain the location of large mass. They leave the upper bound on \(w\) open. [Baker and Wüstholz, *Logarithmic Forms and Diophantine Geometry*, quantitative estimates](https://doi.org/10.1017/CBO9780511542862.008)
