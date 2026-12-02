# Cost bounds by ordering physical transfer sites

Let \(w_0=p^e\) be an origin in the
[compressed supplier decomposition](erdos1052-compressed-suppliers.md),
including the binary origin \(p=2\). Its group contains the origin and
the simple rows supplied by it or by its simple descendants. Write \(C\)
for the group dyadic cost and \(T=\log(p^e)\). At \(r\) distinct
physical rows, select one odd transfer factor \(D_i>1\) from the
successor, supported on a set \(S\) of \(s\) primes. Let \(W\) be the
product of all other odd transfers from the group into repeated
columns. At a selected row its unselected factors contribute to \(W\).
Put
\[
 b=C+1+\log W,\qquad
 \Pi=\prod_{q\in \{p\}\cup S}\max(1,\log q).
\]

For \(r\ge1\), there is an effective constant \(K_s\) depending only on
\(s\) such that
\[
 T\le b\,[K_s\Pi(r+1)\log(2+\Pi(r+1))]^r.
 \tag{1}
\]
For \(r=0\), \(T\le C\log2+\log W\). In (1) the transfer primes,
the source prime and the number of unselected sites can all vary.

For fixed \(p,S\), a group with \(b\le T^{1-\delta}\) for fixed
\(\delta>0\) must have \(r\gg_{p,S,\delta}\log T/\log\log T\).
With bounded \(r,s\), fixed \(p\) and \(b\le T^{1-\delta}\), a
selected receiving prime must satisfy
\(\log q\ge T^{\delta/(rs)-o(1)}\). In particular, if the whole binary
transfer is supported on fixed primes and its group has cost at most
\(a^{1-\delta}\), there must be \(\gg_{S,\delta}\log a/\log\log a\)
physical transfer sites. The proof uses one comparison per selected
site. The expansion method in the
[earlier fixed-support estimate](erdos1052-smooth-binary-cost.md#keeping-the-height-in-the-coefficient-bound)
can use one comparison per distinct monomial, whose number can be
exponential in the site count.

If the whole group transfer has fixed support, select all sites and
take \(W=1\). Using \(r\le C+1\) in (1) gives a lower bound on the
group cost without a site or branching cap,
\[
 C+1\gg_{p,S}\frac{\log(2+T)}{\log\log(3+T)}.
\]
For the binary group this is of order \(\log a/\log\log a\), improving
the \(\log\log a\) scale from the unrestricted monomial count.

## Freezing the smallest transfers

Write each physical row \(w_v\) in the group as
\[
 w_v=2^{c_v} U_v\prod_{u\text{ simple child of }v}w_u-1,
\]
where \(U_v\) is the entire odd transfer from that row into repeated
columns, possibly one. Mark a chosen factor \(D_i\) at each selected
row as a formal terminal leaf, and leave the other factors fixed.
Every odd physical row has \(c_v\ge1\). Only the binary origin has
\(c_v=0\). The total odd transfer is \(D=W\prod_i D_i\). Multiplying
the actual successors cancels every simple row against its unique
supplier, so the group abundance is \(2^C D/w_0\), between one and
two inclusive, strictly below two when a transfer is selected. Consequently
\(\log D\le T+\log2\) and
\(T\le C\log2+\log D\).

Reorder the selected heights so \(h_i=\log D_i\) are nondecreasing.
Freeze the first \(j<r\) at their values and put
\[
 S_j=\sum_{i\le j}h_i,\qquad b_j=b+S_j,\qquad
 P_j=\prod_{i>j}D_i.
\]
Call a physical node active if its subtree contains an unfrozen leaf.
Keep the exact values of inactive subtrees. In active nodes omit the
subtracted ones, recursively, to form their leading values \(L_v\).
The root leading value is \(A_jP_j\) for a positive integer \(A_j\).
It is strictly larger than \(w_0\). Every inactive subtree value is
at most the product of its dyadic multipliers and all its transfer
factors, by the recurrence. Thus
\[
 \log A_j\le C\log2+\log W+S_j\le b_j.
 \tag{2}
\]

The relative error at an active physical node is at most the sum of
the relative errors of its active children plus \(1/L_v\), by
\(1-\prod x_i\le\sum(1-x_i)\) for \(0\le x_i\le1\). Assign each
active physical node to any active terminal leaf below it. The nodes
assigned to one leaf lie on its ancestor path. Every odd parent
leading value is at least twice any child's leading value. If there
are \(k\) odd ancestors of leaf \(i\), their full reciprocal sum is
at most \((1-2^{-k})/D_i\). The possible binary root contributes at
most \(2^{-k}/D_i\) to its own assigned leaf. This yields the uniform
relative bound
\[
 0<1-\frac{w_0}{A_jP_j}\le\sum_{i>j}D_i^{-1}.
 \tag{3}
\]
No factor exponential in the branching is needed in (3).

For example, the local origin \(109^3\) has simple roots
\(5,11,61,193\), with \(61\to31\) and \(193\to97\). The odd
returns are \(3\) at each of \(5,11\) and \(7^2\) at \(97\).
Select \(3,3,7\) and leave one copy of 7 in \(W\). After freezing
both copies of 3 the leading value is \(1{,}315{,}160=187{,}880\cdot7\),
and the exact relative error is \(20{,}131/1{,}315{,}160<1/7\).
This verifies the fold in a branching example with an unselected
factor. The local example has unresolved incoming valuations.

## A logarithmic comparison at each site

Let \(\Lambda_j=\log(A_jP_j/p^e)>0\). If the right side of (3) is
at most \(1/2\), then \(-\log(1-x)\le2x\) at the relative error \(x\)
and the ordering of the \(h_i\) give
\(\Lambda_j\le2(r-j)\exp(-h_{j+1})\). Otherwise
\(h_{j+1}\le\log(2r)\). Apply
[Matveev's Corollary 2.3](https://www.mathnet.ru/links/11696330cc866d273c92c771a63da235/im314_eng.pdf#page=3)
with the weighted parameter (1.3). The logarithms of the primes in
\(\{p\}\cup S\) have height parameters \(\max(1,\log q)\). Their
coefficients multiplied by those heights are \(O(T+1)\) because
\(\log P_j\le\log D\le T+\log2\) and \(e\log p=T\). Place \(\log A_j\)
last, with coefficient one and height parameter \(b_j\) from (2).
Thus the weighted coefficient parameter is at most
\(O(1+(T+1)/b_j)\), and the height product is at most \(\Pi b_j\).
This gives
\[
 -\log\Lambda_j\ll_s \Pi b_j\left(1+\log^+\frac{T+1}{b_j}\right).
\]
If \(A_j=1\), omit its logarithm and use the fixed-prime form, whose
bound \(O_s(\Pi(1+\log(T+1)))\) is no larger in order because
\(x(1+\log^+((T+1)/x))\) is nondecreasing for \(x\ge1\).
Combining with (3) proves the estimate below, using \(r\le C+1\)
because every selected nonbinary row costs at least one unit.
\[
 h_{j+1}\ll_s \Pi b_j\left(1+\log^+\frac{T+1}{b_j}\right).
 \tag{4}
\]

Finally, \(T+1\le C\log2+1+\log W+S_r\le b+S_r\). Iterating (4) gives
\(E\le[K_s\Pi(1+\log^+ E)]^r\) for \(E=(T+1)/b\), after increasing
\(K_s\) to absorb fixed factors. With \(x=\log E\ge0\), use
\(\log(1+x)\le x/(2r)+\log(2r)\) to get
\(x\le2r\log(2rK_s\Pi)\). Substitute this in the iterated inequality
to obtain (1). When \(p,S\) are fixed this is effective dependence
\(\exp(O_{p,S}(r\log(r+1)))\). The asserted lower bounds for the site
count and the largest receiving prime follow by taking logarithms.

## Grouping similar transfer heights

If the selected heights form \(\ell\) consecutive nonempty blocks,
with largest height at most \(\kappa\) times the smallest within each
block, the exponent \(r\) in (1) can be replaced by \(\ell\) after
increasing \(K_s\) by a factor depending on \(\kappa\). In particular,
\(\ell\) can be the number of distinct selected factors with
\(\kappa=1\).

Freeze a block of \(m_i\) sites in one step. Inequality (4) applied at
its first site bounds the sum added to \(b_j\) by \(m_i\kappa\) times
its right side. The product of the resulting growth factors gives
\[
 E\le [K_s\kappa\Pi(1+\log^+ E)]^\ell
              \prod_{i=1}^{\ell}(1+m_i)
 \le [K_s\kappa\Pi(1+r/\ell)(1+\log^+ E)]^\ell.
\]
The same logarithmic inequality with \(\ell\) in place of \(r\) gives
the claim. In particular it applies when a large number of sites
send the same prime power. Only one logarithmic comparison is needed
for that whole block.

For fixed \(p,S,\ell,\kappa\) and \(W=1\), put \(y=C+1\). Since
\(r\le y\), the block bound before solving for \(E\) gives
\(T+1\ll y^{\ell+1}(1+\log(T+1))^\ell\). Thus
\[
 y\gg\frac{(T+1)^{1/(\ell+1)}}
              {(1+\log(T+1))^{\ell/(\ell+1)}}.
\]
For one block this gives a square-root lower bound up to the
logarithmic factor, even with arbitrarily many sites. If the blocks
are exact ties and their sites have no simple children, a stronger
bound holds. At a site with tied transfer \(D\) the whole row value
is \(2^cD-1\). Distinct rows with the same \(D\) therefore have distinct
costs \(c\). Allowing cost zero gives the uniform bound
\(C\ge\sum_i m_i(m_i-1)/2\). In this case
\(r/\ell=O(1+\sqrt{C/\ell})\), so the block bound gives
\[
 y\gg\frac{(T+1)^{2/(\ell+2)}}
              {(1+\log(T+1))^{2\ell/(\ell+2)}}.
\]
This last improvement uses the full transfer at each tied site
and its lack of simple children.

One can select only the \(r\) largest transfers supported on \(S\),
putting the rest in \(W\). Then (1) is also a lower bound on the
transfer left outside those sites. A family with fixed \(p,S,r\)
cannot have both \(C=o(T)\) and \(\log W=o(T)\).

## Concentrated return within a component

Let \(\mathcal C\) be a strongly connected component of repeated
origins and \(H=\sum_{p\in\mathcal C}e_p\log p\) its total log size.
Write \(B\) for the combined dyadic cost of its origin groups.
Fix a nonempty subset \(S\subseteq\mathcal C\), and let \(U\) be the
total log weight sent from \(\mathcal C\) to bases outside \(S\),
including exits from the component. Put
\(H_S=\sum_{q\in S}e_q\log q\). The outgoing log weight from the
component's groups is at least \(H-B\log2\) by the group identities.
The part into \(S\) is at most \(H_S\) by valuation balance. Hence
\[
 H\le H_S+B\log2+U.
\]

For each origin in \(S\), select all its physical return sites into
\(S\), taking the whole \(S\)-supported factor at each site. Let \(R\)
be the largest such site count over these origins. Summing (1)
over these groups gives, for \(G_S(R)=K_{|S|}\Pi_S(R+1)
\log(2+\Pi_S(R+1))\) and \(\Pi_S=\prod_{q\in S}\max(1,\log q)\),
\[
 H\le B\log2+U+(B+|S|+U)G_S(R)^R.
\]
Thus if \(S\) is fixed and \(B+|S|+U\le H^{1-\delta}\), a single
origin in \(S\) must have \(\gg_{S,\delta}\log H/\log\log H\) sites
returning to \(S\). This holds with no restriction on the number or
size of the other repeated origins. Small outside transfer forces
the receiving rows in \(S\) to carry the component's height, and the
ordered bound then localises the required transfer sites to an origin
in that fixed set.
