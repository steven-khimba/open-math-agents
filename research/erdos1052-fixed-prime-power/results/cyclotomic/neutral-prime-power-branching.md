# Branching in a neutral prime-power packet

Let \(A\ge4\) be even, \(Y=2^A\), and \(\ell\ge5\) an odd prime. Suppose the cyclotomic packet

\[
 F=\frac{Y^\ell+1}{Y+1}=Y^{\ell-1}-Y^{\ell-2}+\cdots+1
\]

has zero charge. The normalized packet balance then forces

\[
 \rho=\frac{1+1/Y}{1+Y^{-\ell}},\qquad
 \sum_{p\text{ in packet}}v_2(p+1)=A(\ell-1).
\]

The bound \(\rho\le1+1/Y\) forces every ordinary prime to exceed \(Y\). In particular there is no ordinary 3. Every ordinary prime is therefore \(1\pmod3\), since otherwise it would need to supply ordinary 3 or spend a charge at core prime 3. Each leaf in a downward supplier tree is a Mersenne prime. The possible leaves are \(r=2^{A+d}-1\) with positive odd \(d\). They are distinct, and each is at least \(2Y-1\). The ordinary primes form a forest because each ordinary child has a unique upward supplier and each upward step increases the prime.

## A one-leaf subtree must reach a large vertex

A vertex with exactly one leaf below it is on a path of one-child steps. Write it as

\[
 p=2^D Y-C,\qquad 1\le C<2^D.
\]

The leaf has \(D=d\), \(C=1\), and each step of the form \(p+1=2^b p_{\mathrm{child}}\) adds \(b\) to \(D\) and replaces \(C\) by \(2^bC+1\). The inequality on \(C\) follows by induction. Put \(S=\sum 2^{-D}\) over all vertices with one-leaf subtrees. Their reciprocal sum is strictly larger than \(S/Y\) and at most \(S/(Y-1)\). The abundance bound gives \(S<1\).

For each leaf \(r\), follow its upward path to the first vertex with two or more children, if one exists. That vertex is at least \(2r(2Y-1)-1\) because an additional ordinary child is at least \(2Y-1\). The reciprocal sum from that first branching vertex upward is at most \(1/(r(2Y-1)-1)\), by the geometric growth bound for a supplier path. Counting shared ancestors more than once can only increase the upper bound. Summing over the possible leaf exponents gives

\[
 \sum_{p:\,p\text{ has at least two leaves below it}}\frac1p
 \le\frac{1}{2Y-2}\sum_{d\ge1,\ d\;\mathrm{odd}}\frac1{2^{A+d}-1}
 \le\frac{1}{2Y-2}\frac{2/3}{Y-1/2}
 <\frac1{2Y^2}.
\]

For a slightly sharper constant, the last upper bound is at most \(B/Y^2\), where

\[
 B=\frac{1/3}{(1-1/16)(1-1/32)}=\frac{512}{1395}.
\]

Put \(u=1/Y\). Using \(\log(1+x)\le x\) at each ordinary prime bounds \(\log\rho\) by \(S/(Y-1)+Bu^2\). The exact required gain gives

\[
 \log\rho=\log(1+u)-\log(1+u^\ell)\ge u-\frac{u^2}{2}-u^\ell.
\]

It follows that

\[
 S\ge(1-u)\bigl(1-(1/2+B)u-u^{\ell-1}\bigr),\qquad
 0<1-S<2/Y,
\]

where the last inequality uses \(3/2+B+16^{-3}<2\). If every \(D\le A-1\), the dyadic rational \(S<1\) would have deficit at least \(2/Y\). Thus some one-leaf vertex has \(D\ge A\), in particular \(p>Y(Y-1)\).

## At most \(\ell-3\) leaves

If there are \(L\) leaves, the dyadic balance gives \(L\le\ell-2\) since each leaf contributes at least \(A+1\). Suppose \(L=\ell-2\). The sum of the positive offsets \(d\) of all leaves and the exponents \(v_2(p+1)\) of all non-leaves is then exactly \(A\). For a one-leaf vertex, its exponent \(D\) counts only its own leaf offset and the exponents along its one-leaf path. At least two of the other positive leaf offsets are outside that path, since \(\ell\ge5\). Hence \(D\le A-2\) for every such vertex, a contradiction. Therefore \(L\le\ell-3\). There are at most \(L-1\) branching vertices, so a neutral packet with \(\ell=5\) has at most two leaves and at most one branching vertex.

## Cyclotomic restriction on a one-leaf terminal prime

If a one-leaf vertex \(p=2^D Y-C\) is itself a prime divisor of \(F\), substitute \(2^DY\equiv C\pmod p\) into the homogeneous form of \(F\). It follows that

\[
 p\;\bigg|\;2^{D(\ell-1)}F(C/2^D).
\]

The integer on the right is positive and is at most \(\ell\,2^{D(\ell-1)}\), since \(0<C/2^D<1\). Because \(p>2^D(Y-1)\), this yields

\[
 2^{D(\ell-2)}>\frac{Y-1}{\ell}.
\]

Thus any terminal prime reached by a one-leaf path requires a growing normalized exponent \(D\) when \(\ell\) is fixed and \(A\) grows. These bounds restrict the size and number of branches for all \(\ell\ge5\). For \(\ell=5\), the two-leaf bound leads to an exclusion below.


## No neutral packet for \(\ell=5\)

Here \(A=2^t5^{j-1}\) with \(j\ge1\). If \(t=1\), then \(A\equiv2\pmod4\) and \(Y\equiv-1\pmod5\). Lifting at 5 gives \(v_5((Y^5+1)/(Y+1))=1\). This charges a core of base 5. Otherwise it forces ordinary 5, whose shift supplies 3 and contradicts neutrality, including at the smallest \(Y=4\). If \(t=2\) and \(A=4\), the seed equals the prime 61681 and forces the shifts

\[
 61681\to30841\to2203\to29.
\]

Every intermediate prime is ordinary if the packet is neutral; any occurrence of the core prime already gives a charge. The last prime needs to supply 3, which neutrality forbids. Odd \(a\) was treated separately by the odd-\(A\) exclusion in [seed-packet-bounds.txt](seed-packet-bounds.txt).

We now assume \(t\ge2\), \(4\mid A\), and \(A>4\). There is at least one leaf and at most two. The linear positions of a leaf are the integers \(D\) on its one-leaf path, starting with its offset \(d\). Successive positions on that path differ by an odd number because uncharged pure shifts between primes \(1\pmod3\) have an odd exponent of 2. If there are two leaves, let \(D_1,D_2\) be the last linear positions on their paths. By the dyadic balance, \(D_1+D_2\le2A\): each leaf contributes its offset plus \(A\), and the rest of each last linear position counts disjoint ordinary exponents. A merge and its subsequent path, if present, only spend more of the dyadic budget. Their reciprocal sum is at most \(1/(p_1p_2-1)\), where \(p_i\) are the last linear primes, since the first merge is at least \(2p_1p_2-1\). In particular this is \(O(Y^{-3})\), using \(D_1+D_2\ge A+1\) from the large-vertex bound and the other positive leaf offset.

Every position \(1,\ldots,A-1\) is occupied by exactly one linear path. For a single leaf, any missing position \(k\le A-1\) would force a deficit \(1-S\ge2^{-k}\ge2/Y\). For two leaves, consider the first position \(k\) at which the number of paths occupying it differs from one. If both occupy it, the terms through that position already sum to \((1-2^{1-k})+2\cdot2^{-k}=1\), contradicting \(S<1\). If neither occupies it, the terms before \(k\) sum to \(1-2^{1-k}\). The maximum possible mass of the two infinite tails strictly after \(k\) is \(2\sum_{i>k}2^{-i}=2^{1-k}\). Thus the deficit \(1-S\) is exactly the sum of all absent bits in those tails. If \(k\le D_1,D_2\), it is at least \(2^{-D_1}+2^{-D_2}\ge2/Y\). If one last position is below \(k\) and \(k\le A-1\), its absent tail alone contributes \(2^{-k}\ge2/Y\). Both cases contradict the strict deficit bound. The same reasoning shows that the first uncovered position must be after one path has already ended, and no overlap is possible later.

Position 1 supplies the first leaf \(2Y-1\), so \(A+1\) is prime. Since \(A=2^t5^{j-1}\) is prime to 3, this forces \(A\equiv1\pmod3\). Together with \(4\mid A\) and \(A>4\), this gives \(A\equiv4\pmod{12}\) and \(A\ge16\). The second leaf must start at position 3. It cannot start at position 5 because \(A+5\) is divisible by 3. If there is no second leaf, or its offset is at least 7, positions 1 through 5 belong to the first path. The required prime at position 5 is then \(32Y-31\), divisible by 13 since \(Y\equiv3\pmod{13}\).

For both paths, the prime at a subsequent position after an odd gap \(b\) is congruent modulo 5 to \(2^b p-1\), where \(p\) is the preceding prime on that path. As \(Y\equiv1\pmod5\), the forced occupations and prime residues are as follows.

| Position | Path | Prime residue modulo 5 |
| ---: | --- | ---: |
| 1 | First leaf | 1 |
| 2 | First, gap 1 | 1 |
| 3 | Second leaf | 2 |
| 4 | Second, gap 1 | 3 |
| 5 | First, gap 3 | 2 |
| 6 | First, gap 1 | 3 |
| 7 | Second, gap 3 | 3 |

At each step the other choice has an even gap or would produce a multiple of 5. At position 8 the first path would have even gap 2 and the second would give residue \(2\cdot3-1=0\pmod5\). Since all primes exceed \(Y\), neither is possible. This contradicts exact occupation through \(A-1\).

Thus every \(\ell=5\) prime-power packet in the odd part \(m\) of an admissible exponent has positive charge, for even and odd \(a\). In particular \(v_5(m)\le e\), and one may use the remaining binary-side budget in place of \(e\) when other charges are known. The numerical and modular checks are replayed by `python3 neutral-prime-power-check.py`.
