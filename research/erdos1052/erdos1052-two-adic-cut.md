# Odd successor ratios and 2-adic phase budgets

## A congruence for a residual cut

Suppose a prefix of odd prime-power components has been removed from the abundance equation. Write the target for the remaining components as \(2^hN/M\), with \(N,M\) odd. For each remaining component \(w\) put
\[
 c(w)=v_2(w+1),\qquad u(w)=\frac{(w+1)/2^{c(w)}}w .
\]
Then \(\sum_w c(w)=h\), and the exact identity \(\prod_w u(w)=N/M\) holds in the rationals. Since every denominator is odd it also holds modulo every power of two.

If \(c(w)=1\) and \(w\equiv1\bmod 2^{j+1}\), then \(u(w)\equiv1\bmod 2^j\). In particular an odd base with exponent divisible by \(2^{j-1}\) is neutral modulo \(2^j\) for \(j\ge2\), by the order of odd units modulo \(2^{j+1}\). If all remaining factors but one are either neutral or specified modulo \(2^j\), isolate the last factor as \(u(w)\equiv R\bmod 2^j\). When that component has cost one,
\[
 w\equiv (2R-1)^{-1}\pmod{2^{j+1}}.
\]
Indeed \(2u(w)-1=1/w\) for a cost-one component. The factor \(2\) accounts for the extra bit of precision in the congruence for \(w\).

### The prefix ending at 139021

At binary transfer \(q=65537\), removing \((3,5,7,13,109,157,139021)\) leaves target
\[
 T=\frac{304520495744}{304520488591}
  =2^7\frac{2379066373}{304520488591}.
\]
The prefix saturates \(3,5,7,13\), and the four compulsory bases are \(q,11,79,5347\). The powers at \(11,79,5347\) have even exponents since an odd exponent would supply \(3,5,7\), respectively. The exponent at \(q\) is a multiple of \(4\) by the same checks at \(3,5\). The number of remaining components is odd by reduction of the abundance equation modulo \(3\), since each remaining component is \(1\bmod 3\). A prime factor of the odd successor of \(q\) has order for base \(q\) divisible by \(8\). The known bases other than \(q\) have no such order, so at least one new base occurs. With five components, that sole new base would be \(1\bmod8\), giving all five components cost one and contradicting the residual cost of seven. Hence there are seven components of cost one, including three optional ones.

The whole odd target is \(3\bmod4\). The four compulsory powers have \(u(w)\equiv1\bmod4\), as does any optional recipient of the \(q\)-successor. Exactly one of the three optional components is therefore \(5\bmod8\). It has odd exponent and cannot receive the \(q\)-successor.

There is a stronger conditional check. Suppose the exponents at \(11,79,5347\) are multiples of \(16\), and the exponent at \(q\) has 2-adic valuation at least five. Any odd prime factor of its successor is \(1\bmod64\). Their powers occupy at most two optional slots, since the component \(5\bmod8\) cannot receive the successor of \(q\). Hence one such component exceeds \(q^{15}\), since \((q^{32}+1)/2>q^{30}\). This component and all four compulsory powers are neutral modulo \(32\). For the other optional components \(x,y\) the odd target gives
\[
 u(x)u(y)\equiv11\pmod{32}.
\]
For \(x=43652593\) one has \(u(x)\equiv9\bmod32\), forcing \(y\equiv45\bmod64\). To check the abundance interval, put \(A(v)=1+1/v\) and
\[
 B=A(q^{32})A(q^{15})A(11^{16})A(79^{16})A(5347^{16}),\qquad T_x=T/A(x).
\]
The interval \([\lceil1/(T_x-1)\rceil,\lfloor1/(T_x/B-1)\rfloor]\) is \([1720454738,1720454802]\). A remaining candidate must be \(1\bmod12\), from cost one and saturation of \(3\). Applying also \(\gcd(y(y+1),5\cdot7\cdot13)=1\) leaves \(1720454773,1720454797\), with residues \(53,13\bmod64\). The congruence excludes both. This computation covers the stated high-phase situation and specified \(x\).

## A weighted divisibility constraint on the raw graph

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(p,q\) range over its odd prime bases. Write \(e_p=v_p(n)\), \(t_p=v_2(e_p)\), \(s_q=v_2(q-1)\), and \(d_p=(p^{e_p}+1)/2^{v_2(p^{e_p}+1)}\). For an immediate edge \(p^{e_p}\to q\), the order of \(p\bmod q\) has 2-adic valuation \(t_p+1\), so \(t_p\le s_q-1\). The binary origin follows the same rule with \(t_0=v_2(a)\) and odd successor \(2^a+1\). Summing the incoming valuations at each \(q\) gives
\[
 (2^a+1)^{t_0}\prod_p d_p^{t_p}\ \mid\
 \prod_q q^{e_q(s_q-1)} .
\]
More generally, for \(j\ge1\) the binary successor if \(t_0\ge j\), together with all \(d_p\) with \(t_p\ge j\), divides \(\prod_{s_q>j}q^{e_q}\). In logarithmic form, let \(E_j=\sum_{t_p\ge j} e_p\log p\) and \(F_j=\sum_{s_q>j} e_q\log q\). Since \(t_p\ge j\) makes the successor cost one and \(e_p\log p\ge2^j\log3\),
\[
 F_j\ge \left(1-\frac{\log2}{2^j\log3}\right)E_j
       +\mathbf{1}_{t_0\ge j}\log(2^a+1).
\]

In particular, mark repeated vertices with \(t_p\ge s_p\). Every immediate edge between marked vertices increases \(s_p\) strictly. The induced raw graph is acyclic, and every raw cycle meets a simple vertex or an unmarked repeat. On this acyclic graph the sum of the log sizes at any antichain is at most the flux received from outside the marked subgraph, counting the binary origin, unmarked repeats and simple vertices. This follows by processing the strict ancestors of the antichain in topological order, since each odd vertex sends out an odd product smaller than its own size. Suppressing a simple vertex can create an edge across which \(s_p\) decreases, so the argument applies to the raw graph.

## A circulation that survives graph budgets

Compressed valuation balance and dissipation alone admit arbitrarily large repeated powers at fixed transfer. Take \(D=3\), two bases \(3,5\) with powers \(3^e,5^f\), and cost one at each. Give base \(3\) one unit from the binary origin, send \(5^f\) along \(3\to5\), and send \(3^{e-1}\) along \(5\to3\). Choose \(e,f\) with \(1/2<5^f/3^e<2/3\). The row abundances from the compressed identities are then \(2\cdot5^f/3^e\) and \(2\cdot3^{e-1}/5^f\), each in \((1,2)\) with product \(4/3\). An irrational rotation by \(\log_3 5\), restricted to arithmetic progressions for \(e,f\), gives arbitrarily large pairs satisfying the same inequality.

These pairs can satisfy the immediate support order tests \(e\equiv2\bmod4\), \(f\equiv1\bmod2\). For any fixed \(j\) they can also satisfy \(e\equiv2\bmod2^j\), \(f\equiv1\bmod2^j\). Then the odd successor identity modulo \(2^j\) agrees with that at \(3^2,5\), where it holds exactly. The normalized transition weights on the two directed edges have product \((e-1)/e\), so the spectral radius tends to one at fixed \(D\) and fixed graph size. Actual successor equalities exclude these growing pairs. Cost one leaves no simple descendants in either group, so the true local abundances tend to one. Any argument using a uniform gap for this normalized graph needs a constraint from the actual successors.
