# Test 4. Quadratic reciprocity on the whole successor graph

**Result.** Reciprocity gives a useful two-way edge filter. Once that filter and the sign of 2 hold, the Boolean row equations are equivalent to small congruences at 2. There is no further contradiction around longer cycles in this model. Even prescribing the full 2-parts of all pairwise multiplicative orders leaves an unbounded family of formal graphs. True successor divisibility requires additional information.

This is a mathematical argument and an executable finite audit. It has not been formalised in Lean.

## Definitions and the Boolean equations

Write a candidate as \(N=2^a\prod_{p\text{ odd}}p^{e_p}\) and set \(e_2=a\). The equation is \(\prod_p(p^{e_p}+1)=2N\). Let \(m_{pq}=v_q(p^{e_p}+1)\), so an arrow means \(m_{pq}>0\). Each odd column sums to \(e_q\). The column for 2 sums to \(a+1\).

Put \(h_p=1+v_2(e_p)\). For odd primes let

\[
 s_p=v_2(p-1),\quad \alpha_p=[p\equiv3\pmod4],\quad
 b_p=[p\equiv3,5\pmod8],\quad
 t_p=m_{p2}=\begin{cases}v_2(p+1)&e_p\text{ odd},\\1&e_p\text{ even}.\end{cases}
\]

The bit \(x_{pq}\) is 1 when \(p\) is a quadratic non-residue modulo the odd prime \(q\). Define \(r_{pq}=v_2(\operatorname{ord}_q p)\). By cyclicity, \(x_{pq}=[r_{pq}=s_q]\). An edge to odd \(q\) forces \(r_{pq}=h_p\), since \(p^{e_p}\) has order two modulo \(q\). Hence \(h_p\le s_q\) and \(x_{pq}=[h_p=s_q]\).

The complete sign system used here is

\[
 x_{2q}=b_q,\qquad x_{pq}+x_{qp}=\alpha_p\alpha_q,\qquad
 t_p b_p+\sum_{q\text{ odd},\ q\ne p} m_{pq}x_{qp}=0
 \quad\text{in }\mathbf F_2.
\]

The last two equations use odd \(p\) and the middle one uses distinct odd primes. The last equation takes the quadratic character modulo \(p\) of its own successor, which is 1 modulo \(p\). It counts multiplicities modulo two.

## Local consequences and exact rank

On any mutual odd pair one must have

\[
 [h_p=s_q]+[h_q=s_p]=\alpha_p\alpha_q\pmod2.
\]

In particular, an odd exponent at any \(p\equiv3\pmod4\) excludes **every** reverse odd edge into \(p\) from one of its successors. Indeed \(h_p=1\) and reciprocity makes \(x_{qp}=0\), so \(q\) has odd order modulo \(p\).

There is also a forced reverse edge test when the source prime is known. If \(p\to q\), \(x_{qp}=1\), \(h_q=s_p\) and \((p-1)/2^{s_p}\mid e_q\), then \(q\to p\). The odd part of the order divides the displayed odd part of \(p-1\), and the power \(q^{e_q}\) has order two modulo \(p\). This last test uses odd arithmetic beyond the sign system.

After the threshold, binary sign and mutual checks, the Boolean system is soluble **if and only if** every odd row satisfies

\[
 2^{t_p}\prod_{q\text{ odd}}q^{m_{pq}}
 \equiv p^{e_p}+1\pmod {2^{h_p+2}}.
\]

To prove this, every symbol occurring in the row is forced by its outgoing edge and reciprocity. For odd \(e_p\), the symbol \(x_{qp}=(1+\alpha_p)\alpha_q\) in \(\mathbf F_2\). If \(p\equiv3\pmod4\), then \(t_p b_p\) is even and the congruence modulo 8 holds automatically, since \(t_p\ge2\) and its value is exact. If \(p\equiv1\pmod4\), then \(t_p=1\). The equation counts primes \(q\equiv3\pmod4\) with multiplicity modulo two, precisely the sign of the odd product modulo 4. The right hand side divided by two is \((-1)^{b_p}\pmod4\).

For even \(e_p\), put \(d=v_2(e_p)\). All outgoing odd primes are 1 modulo \(2^{d+1}\), and \(t_p=1\). The row counts those with \(s_q=d+1\), with multiplicity modulo two. This is the bit at \(2^{d+1}\) of the odd product. By the elementary lifting formula,

\[
 v_2\big((p^{e_p}+1)/2-1\big)=v_2(p-1)+v_2(p+1)+d-2.
\]

This equals \(d+1\) exactly when \(b_p=1\), and is larger otherwise. This proves both directions. Each unordered odd pair with no arrow contributes one independent free bit. Every other pair is fixed. The resulting nullity equals the number of such uncovered pairs.

## The full 2-primary row test

Take a primitive generator at each odd \(p\) and write \(y_{up}\) for the discrete logarithm of \(u\) modulo \(p\), projected to \(\mathbf Z/2^{s_p}\). Its parity is \(x_{up}\), and its additive order is \(2^{r_{up}}\). Taking the full projected logarithm of each successor gives

\[
 t_p y_{2p}+\sum_{q\text{ odd},\ q\ne p}m_{pq}y_{qp}=0\pmod {2^{s_p}}.
\]

An incoming edge \(u\to p\) puts \(y_{up}\) in the coset \(2^{s_p-h_u}+2^{s_p-h_u+1}\mathbf Z\). Without that edge only the parity is specified. The latter coset is \(x_{up}+2\mathbf Z\). In this relaxation each term \(c y_{up}\), with coset \(b+d\mathbf Z\), contributes the coset \(cb+cd\mathbf Z\). Thus the row is soluble exactly when the sum of the representatives is divisible by the gcd of the steps \(cd\) and \(2^{s_p}\). Different rows have disjoint variables once the parity bits are set.

**Where can this help?** Beyond parity, only at a binary child \(p\equiv1\pmod8\) for which every one-way outgoing odd edge has even multiplicity. Indeed \(s_p=1\) leaves parity alone. When \(s_p\ge2\), \(t_p=1\) and a free parity coset for \(y_{2p}\) allows every lift of a parity solution. This happens if \(2\not\to p\) or if \(p\equiv5\pmod8\), since then \(b_p=1\) forces full order. A one-way outgoing odd edge of odd multiplicity gives the same freedom.

A useful special case has \(2\to p\), \(p\equiv1\pmod4\), \(p^{e_p}+1=2q^m\) and \(q\to p\). Then \(m y_{qp}=-y_{2p}\) has order \(2^{h_2}\), so \(h_q=h_2+v_2(m)\). Equivalently **\(v_2(e_q)=v_2(a m)\)**.

## Realising the simultaneous discrete logarithms

**Realisation lemma.** Fix finitely many abstract odd primes with prescribed odd classes modulo \(2^K\), where \(K\ge3\) and all \(s_q<K\) are determined by those classes. For every distinct ordered pair with odd target, including source 2, prescribe \(y_{pq}\in\mathbf Z/2^{s_q}\). These projected logarithms are simultaneously realised for some choice of generators by distinct actual primes, all arbitrarily large, exactly when their parities satisfy reciprocity and the supplementary law for 2. In particular the same holds for order valuations when their maximal-order bits satisfy these conditions.

*Proof.* Necessity follows from cyclicity and quadratic reciprocity. Construct the primes one at a time. Suppose the old odd primes are \(p_1,\ldots,p_m\) and the new one will be \(q\). Fix its residue modulo each \(p_i\) to have logarithm \(y_{q p_i}\) in the previously chosen generator, possible by cyclicity. Combine these residues with its prescribed dyadic class by CRT. This specifies an automorphism \(\tau\) of the abelian cyclotomic field \(B=\mathbf Q(\mu_{2^K\prod_i p_i})\). Write \(n=2^{s_q}\), so \(\tau\) fixes \(\mu_n\). Let \(D=\{2,p_1,\ldots,p_m\}\) and \(L=B(u^{1/n}:u\in D)\).

The field \(B\) contains \(\sqrt2\) and all \(\sqrt{p_i}\) by the quadratic cyclotomic subfield formula and the presence of \(i=\sqrt{-1}\). The classes of \(D\) in \(B^\times/B^{\times n}\) generate a direct product of cyclic groups of order \(n/2\). Indeed, if \(\prod_{u\in D}u^{c_u}\) is an \(n\)-th power in \(B\), its positive real \(n\)-th root is there too, since \(\mu_n\subset B\). If any exponent is not divisible by \(n/2\), divide all exponents by their largest common power of two. Raising the root to an appropriate power of two gives the positive fourth root of a rational \(C\) with \(v_u(C)\) odd for some \(u\in D\). This fourth root has degree four. Taking norms of its fourth power shows the degree is divisible by four. Its real field is not normal, since a conjugate is imaginary. Every subfield of the abelian field \(B\) is normal, a contradiction. The converse follows from the square roots already present.

By the [Kummer pairing in Milne, remark 5.30](https://jmilne.org/math/CourseNotes/FTe6.pdf#page=131), automorphisms over \(B\) adjust the multipliers of the radicals by arbitrary independent even powers of \(\zeta_n\). Extend \(\tau\) to \(L\), which is Galois over \(\mathbf Q\). If \(u^{1/n}\) has multiplier \(\zeta_n^{j_u}\), the parity of \(j_u\) is the action of \(\tau\) on \(\sqrt u\). By the quadratic cyclotomic formula, this is exactly the bit specified by reciprocity and the sign of 2. Adjust each multiplier independently to \(\zeta_n^{y_{u q}}\), possible with that parity.

By [Chebotarev, Milne theorem 8.31](https://www.jmilne.org/math/CourseNotes/ANT300.pdf#page=148), arbitrarily large rational primes \(q\) have the resulting conjugacy class. Choose a prime above \(q\) with the specified Frobenius representative. Restriction to \(B\) enforces the CRT conditions. Reduction of the radical multiplier gives \(u^{(q-1)/n}\) modulo that prime and preserves its order because \(q\) is odd. Choose the primitive generator modulo \(q\) whose \((q-1)/n\)-th power is the reduction of \(\zeta_n\). Such a generator exists by CRT because \((q-1)/n\) is odd and the reduction has order \(n\). This gives all the prescribed projected logarithms. Induction proves the lemma.

The lemma concerns only projected logarithms and congruence classes at 2. It does not impose an odd part of an order, divisibility by a fixed successor, exact valuations at odd primes, or a size constraint. For instance, a new prime can be larger than every previously fixed successor.

## An unbounded family in the relaxation

For each \(H\ge3\), take \(a=2^H\), \(k=a+1\) odd vertices, all of exponent \(E=a/2-1\). Prescribe every odd prime to be \(1+2^{H+2}\pmod{2^{H+3}}\). Give every odd vertex one edge into 2. On indices modulo \(k\), give each vertex \(i\) one edge into each \(i+d\) for \(1\le d\le E\), then replace the two edges starting at indices 0 and 1 of length \(E\) by two binary-source edges into \(E\) and \(E+1\). Here index 0 denotes an odd vertex. For the two binary targets take the stronger classes \(c=1+2^{H+2}\) and \((1+2^a)c^{-1}\) modulo \(2^{a+1}\). Both reduce to the required class modulo \(2^{H+3}\).

Every column total is correct and the graph is strongly connected. Every successor row holds modulo \(2^{H+1}\), and the binary row even holds modulo \(2^{a+1}\). Use the following projected logarithms modulo \(2^{H+2}\).

* Set \(y_{pq}=2^{H+1}\) for odd arrows and \(y_{2p}=2\) on binary arrows.
* At each binary target \(p\), let \(q\) be its next cyclic neighbour. Set \(y_{qp}=-2\). This pair has no arrow from \(q\) back to \(p\).
* Set every remaining logarithm to zero.

All projected rows vanish. At a binary target the terms 2 and \(-2\) cancel, and all other rows have zero summands. All edge orders are correct. Every non-edge has \(r_{pq}\ne h_p\). All signs are zero and the lemma realises the prescribed logarithms. Thus the number of vertices, the binary exponent, the common odd exponent and the depth of dyadic testing can grow together without contradiction.

**Negative control.** The whole family fails immediately modulo 3 with actual divisibility. The support omits 3 because of the dyadic classes. An odd vertex congruent to 2 modulo 3 would force 3 into its successor because \(E\) is odd. Thus every odd vertex would have to be 1 modulo 3, impossible for the binary successor \(2^a+1\equiv2\pmod3\). This illustrates exactly what is missing.

## Reproduction and coverage

Run `python3 -B ten/04_reciprocity.py` from the research root with SymPy installed. See [the complete log](04_reciprocity.log) and [code](04_reciprocity.py).

* All five known examples passed with full factored valuations. Their sign nullities were 0, 0, 0, 4 and 45.
* Enumerated 438,976 labelled graphs on three odd vertices. Each label is in the classes 3, 5, 7 or 9 modulo 16. Each exponent is 1, 2 or 3. Every odd column is split in all ways between the binary and the two other odd sources. The threshold passed 178,242, the binary sign left 121,938, and mutual checks left 73,036. The full Boolean solver and the odd row congruences agreed on all 73,036, accepting 14,927. Requiring the binary row modulo 8 left 2,262. The full projected logarithms left 2,238. All 24 extra rejections also failed a simple terminal check requiring any row without odd successors to have exponent 1 and base 3 modulo 4. With that check the counts before and after the full logarithms were both 1,422.
* On 24,300 ordered trials with distinct primes below 200, odd target and exponent 1 through 12, 7,872 passed the Legendre and threshold filters, 5,847 passed exact 2-primary order testing, and 905 were actual arrows. Of 10,668 reverse trials at true odd arrows, 139 reverses were forced by the sufficient criterion above and all occurred. There were 282 actual reverses.
* With old primes 5 and 17 and a new prime \(q\equiv9\pmod{16}\), all 273 allowed tuples \((r_{q5},r_{q,17},r_{5q},r_{17,q},r_{2q})\) occurred among 18,519 eligible primes up to two million. The last first occurrence was 1,299,209.
* Checked the unbounded family directly for \(H=3,4,5,6,7\). The proof above covers all larger \(H\).
* A second family tests the full projected rows without empty rows. Use the same \(a,k\) and congruence classes with binary targets \(p\) and \(u_1\). Give \(p,q,z\) exponents 2, 4 and 1. The other \(k-3\) vertices form a simple chain \(u_1\to\cdots\to u_{k-3}\to q\), all of exponent 1. Give each odd vertex one edge into 2. Add \(p\to q\), \(q\to p\), \(q\to z\), and \(z\to q\) with multiplicity two on the last arrow only. All columns and parity checks pass. The special case above kills row \(p\) since \(v_2(e_q)=2\ne H=v_2(a)\). The script checks \(H=3,\ldots,7\) and confirms that this is the only failing logarithm row. This tests independence from the stated sign and terminal checks, without assuming these examples satisfy other arithmetic tests.

The useful next filter couples the order's odd part to exact divisibility and column capacity. Raising the 2-power residue depth on free prime labels alone cannot prove a uniform exponent bound.
