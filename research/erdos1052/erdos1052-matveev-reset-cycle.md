# A logarithmic-form bound for saturated reset cycles

Consider a directed cycle of \(z\) distinct cost-one odd rows of a unitary perfect number. Number the rows cyclically and write
\[
x_i=p_i^{e_i},\qquad
x_i+1=2D_i p_{i+1}^{u_{i+1}},\qquad
1\le u_i\le e_i.
\]
The selected edge can use part or all of the actual payment to its selected receiver. Nothing is assumed about the support of the other odd payments \(D_i\). Put
\[
D=\prod_i D_i,\quad B=\log_2D,\quad d_i=e_i-u_i,\quad
J=\prod_i p_i^{d_i}.
\]
Call an index with \(d_i>0\) unsaturated, and an index with \(D_i>1\) a branch. Let \(k,r\) be their respective numbers. Write \(H=\max_{d_i>0}\log_2p_i\) and \(N=8(1+z+B)\).

**Claim.** With an absolute effective implied constant,
\[
\log(z+2)\ \ll\
(r+k+1)\big[\log(2+B)+\log(2+H)+\log\log(N+2)\big]
+k\log(k+2).
\tag{1}
\]
In particular, for a family at binary exponent \(a\), if \(B,H\) are polynomial in \(\log a\), and
\[
r+k=o\!\left(\frac{\log a}{\log\log a}\right),
\]
then \(z=a^{o(1)}\). If all cycle bases are \(1\bmod 2Q\), then \(r\le B/\log_2(Q+1)\), even if omitted payments go to low bases. For \(Q\asymp a\), fixed \(k\), and externally fed bases at most \(\exp((\log a)^C)\), a cycle of length at least $a^\delta$ for fixed $\delta>0$ therefore cannot have \(B=o((\log a)^2/\log\log a)\). No restriction on positions, sign, or size of the phase drops is needed.

## Product balance and uniform exponent cap

Multiplying the equations for \(x_i+1\) yields
\[
2^zD=J\prod_i(1+1/x_i)>J.
\tag{2}
\]
There is at least one unsaturated index. Indeed, if all \(e_i=u_i\), then
\[
\prod_i\frac{p_i^{e_i}-1}{p_i^{u_i}-1}=1,
\]
while \(x_i-1=2D_i(p_{i+1}^{u_{i+1}}-1)+2(D_i-1)\) makes that product at least \(2^zD>1\).

Write \(\Lambda=z+B\). The gap in (2) is a positive integer, so
\[
1\le 2^\Lambda-J
< 2^\Lambda\log\prod_i(1+1/x_i)
\le 2^\Lambda z/\min_i x_i.
\]
Every selected edge gives \(x_{i+1}>(x_i)/(2D_i)\). Following a directed path from a largest row to a smallest row therefore gives
\[
\max_i x_i<z\,2^{2\Lambda}.
\tag{3}
\]
In particular every \(e_i,u_i,d_i\), and every path length at most \(z\), is bounded by \(N\). This estimate uses only the integer gap, so no additional congruence restrictions on \(Q\) are needed.

## The first small incoming power

Dividing the \(x_i-1\) equations by the selected receiving powers less one, and multiplying, gives
\[
G:=\prod_i\frac{p_i^{e_i}-1}{p_i^{u_i}-1}
=2^zD\prod_i\left(1+\frac{D_i-1}{D_i(p_{i+1}^{u_{i+1}}-1)}\right)
\ge 2^zD.
\]
Consequently the homogeneous linear form
\[
0<z\log 2+\log D-\sum_{d_i>0}d_i\log p_i
\le \log(G/J)
\le \sum_{d_i>0}-\log(1-p_i^{-u_i})
\le 2k\,2^{-U},
\tag{4}
\]
where \(U=\min_{d_i>0}u_i\log_2p_i\). The first strict inequality follows from (2), even if \(D=1\) and \(G=2^zD\).

Use [Matveev's rational linear-form theorem](https://www.mathnet.ru/eng/im314) in the following coarse form. A nonzero real form in \(s\) logarithms of positive rational integers, with integer coefficients of absolute value at most \(N\), satisfies
\[
-\log |\mathcal L|\ll
\exp(O(s\log(s+2)))\,\log(N+2)
\prod_{\nu=1}^s(1+\log \alpha_\nu).
\]
Omit any logarithm of 1, any zero coefficient, and combine repeated bases. This bound does not require independence of the listed logarithms beyond nonvanishing of the form. All coefficient and height parameters here are controlled by (3), \(B\), and \(H\). Applied to (4), it gives
\[
\log(U+2)\ll
k\log(k+2)+k\log(2+H)+\log(2+B)+\log\log(N+2).
\tag{5}
\]
We have thus found one incoming selected power \(q^u\) at an unsaturated row with logarithmic height \(U\) satisfying (5).

## Peeling the reset tails

Split the cycle at its unsaturated rows. Within each resulting directed arc the intermediate receiving powers are saturated, and the final selected target is \(q^u\) at the next unsaturated row. Traverse the arc backwards from a known terminal power. Use \(W\ge2\) for the value less one at the current backwards frontier, starting with \(q^u-1\). Along the remaining head of the arc, from its original unsaturated source \(p^e\) to \(W+1\), let \(n\) be the number of unprocessed edges, with omitted factors \(D_0,\ldots,D_{n-1}\), and let \(D_*= \prod_{j<n}D_j\). Write \(h\) for the length of the pure suffix of this remaining head, that is, the number of consecutive final factors \(D_j=1\). Thus \(h=n\) if the head is wholly pure. The exact affine recurrence is
\[
p^e-1=2^nD_*W+E,\qquad
E=\sum_{j=0}^{n-1}2^{j+1}\left(\prod_{\ell<j}D_\ell\right)(D_j-1).
\tag{6}
\]
This follows by composing \(W\mapsto 2D_jW+2(D_j-1)\); the last edge uses the selected \(q^u-1\) even though \(q\) is unsaturated.

If \(E>0\), its last nonzero summand occurs at \(j=n-h-1\). Dividing by \(2^nD_*\) and bounding each coefficient at most one gives the geometric majorant
\[
0\le \frac{E}{2^nD_*}
=\sum_{j<n}2^{j+1-n}
       \frac{D_j-1}{D_jD_{j+1}\cdots D_{n-1}}
<2^{1-h}.
\]
If \(E=0\), this holds trivially. Since \(1/(2^nD_*)\le2^{-h}\), equation (6) proves
\[
0<\frac{p^e}{2^nD_* W}-1
=\frac{E+1}{2^nD_* W}
<\frac{3}{2^hW}.
\tag{7}
\]
In particular the form
\(e\log p-n\log2-\log D_*-\log W\)
is strictly positive even on a wholly pure terminal segment, where \(E=0\). It is bounded above by the right side of (7), using \(\log(1+x)\le x\). If \(D_*=1\), the logarithm of that factor is simply omitted. The head source \(p\) is always an externally fed base, so its logarithmic height is at most \(H\). Equations (3), (7) and the four-log instance of Matveev therefore imply
\[
h+\log_2 W\ll (1+B)(1+H)(1+\log_2 W)\log(N+2).
\tag{8}
\]

Set \(F=C_0(1+B)(1+H)\log(N+2)\) with a large enough absolute constant. If there is a branch immediately before the pure suffix, remove that branch and the suffix from the remaining head. The updated frontier is
\[
W_{\mathrm{new}}=2D_b2^hW+2(D_b-1).
\]
Thus \(1+\log_2 W_{\mathrm{new}}\le 2F(1+\log_2W)\), by (8). When the entire remaining head is pure, remove it in one step governed by (8); in this case \(W_{\mathrm{new}}=2^hW\) has the same height bound. If a branch step removes the whole head, there is no final pure step.

At the end of one arc the frontier is \(p^e-1\). To start the preceding arc, use \(p^{u_p}-1\le p^e-1\), so the height cannot increase at an arc boundary. Going backwards around the cycle therefore costs exactly one step per branch and at most one additional pure step per arc, hence at most \(r+k\) steps. No upper bound on the sizes of intermediate saturated primes is used in the Matveev applications: only the externally fed head base \(p\) and the previously bounded frontier value enter.

Each step removes at most \(h+1\ll F(1+\log_2W)\) edges. Starting from the bound in (5), the frontier bit height increases by a factor at most \(2F\) per step. Summing the lengths of those blocks proves (1).

Finally, under \(p_i\equiv1\bmod 2Q\), the identity
\(D_i=(x_i+1)/(2p_{i+1}^{u_{i+1}})\)
gives \(D_i\equiv1\bmod Q\), so each branch contributes at least \(\log_2(Q+1)\) to \(B\). This proves the claimed growing-complexity consequence. The estimate does not bound cycles with both very many branches and very many externally fed bases, or cycles whose external receiving base heights are exponential on the natural parameter scale.

## Components supplied by binary transfer

Remove the binary row and the simple odd rows reachable from it through simple rows. Every remaining edge from the removed set pays a repeated prime and is counted in the actual binary transfer \(D_{\mathrm{bin}}\). In a source strongly connected component of the residual graph, these are the only payments from outside the component.

Suppose such a component consists of high bases \(1\bmod 2Q\) and its selected edges form a cycle cover. Let \(B_{\mathrm{tot}}\) be the total omitted log mass over the whole cover, and let \(s\) be the number of primes in the component paid by \(D_{\mathrm{bin}}\). Any unsaturated receiver not among those \(s\) primes must receive a unit from an omitted edge in the component. Each such unit costs at least \(\log_2(2Q+1)\). Therefore the total number of unsaturated receivers satisfies
\[
 \sum_{\mathrm{cycles}} k\ \le\ s+\frac{B_{\mathrm{tot}}}{\log_2(2Q+1)}.
\]
Every cycle has an unsaturated receiver, so this also bounds the number of cycles. Any such receiver's base either belongs to the binary transfer support or divides the total omitted product. Its logarithmic height is at most the maximum of \(B_{\mathrm{tot}}\) and the largest log base among the \(s\) primes.

If \(Q\asymp a\), the binary-funded bases have polylogarithmic log height, \(s=o(\log a/\log\log a)\), and \(B_{\mathrm{tot}}=o(\log^2 a/\log\log a)\), equation (1) now bounds each cycle's length by \(a^{o(1)}\) uniformly. The cycle count bound yields \(a^{o(1)}\) rows in the whole component. This conclusion needs a cycle cover by the selected edges. When selected edges carry transient paths into cycles, those paths can introduce additional incoming valuations outside the displayed budget.
