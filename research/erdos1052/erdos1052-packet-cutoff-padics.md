# A large payment to one receiver forces more supplier rows

Let \(p^e\) be an odd repeated row of a unitary perfect number. Take its tree of simple descendants, stopping every edge that pays another repeated base or returns to \(p\). For each row \(x\) in the tree,
\[
x+1=m_x\prod_{y\text{ child of }x}y,\qquad
m_x=2^{c_x}\prod_{\ell\text{ repeated}}\ell^{v_\ell(x+1)}.
\]
Write \(C=\sum_x c_x\). Fix a repeated receiving prime \(q\), let \(L\) be the total log weight paid by the tree to repeated bases other than \(q\), and list the positive weights \(v_q(x+1)\log q\) as \(w_1\ge\cdots\ge w_s>0\). Set \(R_k=\sum_{i>k} w_i\) and \(D=C\log 3+L\), using natural logarithms.

There is an absolute effective constant \(K\) such that, for
\[
A=\begin{cases}
1 & (q=p),\\
Kq(1+\log p)(1+\log q+\log(e+1))^2 &(q\ne p),
\end{cases}
\qquad
w_k\le A(D+R_k)\quad(1\le k\le s).
\]
In particular, if \(Y=\sum_i w_i\), then
\[
Y\le ((1+A)^s-1)D,\qquad C\ge s\ge
\frac{\log(1+Y/D)}{\log(1+A)}.
\]
The suppliers can have shared ancestry, can pay other recipients, and can be internal vertices.

## Replace the largest suppliers by a residue

Of the first \(k\) supplier rows, retain only the ones with no chosen ancestor. Stop the tree at these selected rows and evaluate the same polynomial recurrence with each selected value replaced by \(-1\). If its new root value is \(F\) and \(h=w_k/\log q\), then \(p^e\equiv F\bmod q^h\). All substituted rows already equal \(-1\) modulo \(q^h\).

All new values are odd and nonzero, and \(|F|<p^e\). At a selected row the absolute value falls by at least two. At any ancestor the product of child absolute values falls by at least two, since all factors are positive odd integers. A sign change can increase the absolute value after subtracting one by at most two, and the product decrease is multiplied by \(m_x\ge2\). The root decrease is therefore strict.

At every unmarked row the absolute value is at most \((3/2)m_x\) times the product of its children's absolute values. Iteration, using absolute value one at selected rows, bounds \(\log|F|\le D+R_k\). Indeed, each retained unmarked row has \(c_x\ge1\) and uses at most \(c_x\log 3\) from its factor \(2^{c_x}\) and the extra \(3/2\). No multiplier of a retained unmarked row contains a packet from the chosen \(k\).

## Bound the congruence

For \(q=p\), receiving balance gives \(h\le e\), so \(p^h\mid F\) and \(h\log p\le\log|F|\).

For \(q\ne p\), we have \(q\nmid pF\). If \(|F|=p^b\) for \(0\le b<e\), then \(q^h\mid p^{2(e-b)}-1\). By the order of \(p\) modulo \(q\) and lifting, \(h\log q\le(q-1)\log p+\log(2e)\). This is covered by \(A(D+R_k)\).

Otherwise \(p,F\) are multiplicatively independent rational local units. Apply [Bugeaud–Laurent, Corollary 1](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4) to \(p^e-F\) with coefficients \(e,1\) and degree one. Take the logarithmic height parameters \(\max(1,\log p,\log q)\) and \(\max(1,\log|F|,\log q)\); their coefficient parameter is at most \(e+1\). After multiplying the valuation estimate by \(\log q\), the two height factors \(\log q\) are absorbed by the denominator \((\log q)^3\). Thus
\[
h\log q\ll q(1+\log p)(1+\log|F|)(1+\log q+\log(e+1))^2.
\]
Using \(D\ge\log 3\) proves the stated bound after enlarging \(K\). Iterate \(D+R_{k-1}\le(1+A)(D+R_k)\) down from \(R_s=0\). Each supplier row costs at least one dyadic unit.

## Consequence for large transfer cycles

Write \(H=e\log p\), \(a=v_2(n)\) and \(A_{\rm tree}=\prod_x(1+1/x)\). The full tree identity gives
\[
Y=H-C\log2+\log A_{\rm tree}-L.
\]
If \(H\) is superpolynomial in \(a\), \(p,q\le a^\theta\), and \(L\le H^{1-\varepsilon}\) for fixed \(\varepsilon>0\), then \(Y\sim H\) and the donor spends at least
\[
\Omega_{\theta,\varepsilon}\left(
\frac{\log H}{\log a+\log(2+\log H)}
\right)
\]
dyadic units on distinct supplier sites. For self-returns this improves to \(\Omega_\varepsilon(\log H)\) without a cap on \(p\). Costs from different donor trees add.

For any fixed \(0<\eta<1\), a donor of superpolynomial height either pays more than \(H^{1-\eta}\) to at least two distinct repeated bases or has exactly one such receiver. In the latter case the others together pay at most \((a+1)H^{1-\eta}\le H^{1-\eta/2}\) for large \(a\). Zero receivers above the threshold is impossible by the full tree identity. The result gives a supplier count in the single-receiver case. Multiple receivers can still share the large payments, and the resulting supplier counts have not been shown to exceed the available dyadic budget.

## A joint residue charge on overlapping paths

The same substitution works inside a simple subtree rooted at \(z\).
Keep the paths to an antichain of \(r\) selected rows \(x_i\), absorbing
omitted siblings and other odd factors into the even multipliers \(m_v\)
at the unmarked vertices. Suppose \(Q\) is odd and divides both \(z-1\)
and every \(x_i+1\). Put \(s_z=v_2(z-1)\) and let \(T\) be the least
root-to-mark cost, including the dyadic cost \(v_2(x_i+1)\) at the mark.
For the frozen value \(F_z\), reduction modulo \(Q\) and telescoping
the product of the child values give
\[
Q\,2^{\min(T,s_z)}\mid 1-F_z.
\]
At an unmarked vertex the actual-minus-frozen difference has dyadic
valuation at least its multiplier cost plus the least valuation of a
child difference. Thus shared ancestors are used once in this bound.

Write \(M=\prod_{v\text{ unmarked}}m_v\). By induction a subtree with
\(r_v\) marks and multiplier product \(M_v\) has
\(|F_v|\le 2^{r_v}M_v-1\). A marked leaf has equality. An unmarked
vertex multiplies its children's bounds, each one below its
corresponding positive cap \(2^{r_w}M_w\); the decrease of at least one
in the product, multiplied by \(m_v\ge2\), absorbs the subtraction
of one in the recurrence. If \(F_z\ne1\), it follows that
\[
\log_2 M\ge \min(T,s_z)+\log_2 Q-r.
\]

If \(F_z=1\), the recurrence forces \(m_z=2\) and every frozen child
value to lie in \(\{1,-1\}\), with an even number of negative children.
An unmarked row cannot have value \(-1\), since its multiplier and
child values are nonzero. Recursing characterises equality exactly:
all unmarked multipliers are two and every unmarked vertex has an even
number of direct marked children. This case is real locally. The row
\(z=109\) can be supplied by \(41^6\), and its two children \(5,11\)
both pay \(Q=3\). Replacing both by \(-1\) gives \(F_z=1\).
