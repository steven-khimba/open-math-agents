# Incidence bounds for short R1 root shapes

Fix an R1 core and a permitted prime label \(\ell\). Set \(D=\operatorname{ord}_{\ell}(2)\), and consider roots of \((2^{2\ell}+1)/5\) up to \(2^K\), where \(K\asymp\sqrt{\ell\log\ell}\). In a witness all these roots satisfy \(p\equiv1\pmod\ell\), and their ordinary subtrees are disjoint. A neutral leaf is a prime \(2^k-1\), so its exponent \(k\) is prime and distinct from all other leaf exponents of such subtrees. Each \(k\) is at most \(K+1\). The distinction between \(K\) and \(K+1\) is immaterial in the estimates.

There is an absolute \(c>0\) with the following conclusions, uniformly in \(D\):

- Among neutral components with exactly two leaves, the roots with **total nonleaf dyadic valuation** at most \(c\log_2\log\ell\) number \(o(K/\log K)\).
- Among neutral chains, the roots whose **total dyadic valuation outside the leaf and at most one unrestricted shift** is at most \(c\log_2\log\ell\) number \(o(K/\log K)\).

If \(D\ge\sqrt K\), both thresholds can be replaced by \(c\log_2 K\) with a possibly smaller absolute \(c\). These conclusions use only the primitive-root congruence, primality of the leaf exponents and disjointness. [The extremality result](r1-extremal-root-mass.md) therefore forces most two-leaf forks at the minimum logarithmic root scale to have more than logarithmic-in-\(\log\ell\) nonleaf valuation. It also forces most pure chains to spread their nonleaf valuation beyond any one shift by the same amount. This does not yet strengthen the leading scale constant.

## An exponent-pair incidence estimate

Write \(m=\min(\lfloor K\rfloor+1,D)\). We use two estimates for congruences in \(X=2^k,Y=2^j\), where \(1\le k,j\le K+1\). For a nonsingular Möbius map \(Y=T(X)\) with all four matrix entries nonzero modulo \(\ell\), the number of such distinct residue pairs \((X,Y)\) is \(O(m^{1-\eta})\) for some absolute \(\eta>0\). For an affine line \(aX+bY=c\) with \(abc\ne0\) modulo \(\ell\), the estimate holds with \(\eta=1/4\). Independent inversion of either coordinate or multiplication by a fixed nonzero constant gives the same estimates.

For the Möbius bound, choose a fixed scaling \(V:y\mapsto vy\) so that \(VT\) has square determinant. Let \(D_i:z\mapsto2^{2i}z\) for \(1\le i\le\lfloor m/4\rfloor\), and use the graphs of
\[
D_i (VT) D_j.
\]
Take projective representatives in \(\mathrm{SL}_2(\mathbf F_\ell)\). They are distinct even projectively. Indeed, any nonidentity diagonal transformation has exactly \(0,\infty\) as its fixed points, whereas \(VT\) sends both of these points to finite nonzero points. This rules out a nontrivial common element of the diagonal subgroup and its conjugate by \(VT\). We have \(\asymp m^2\) graphs.

For any single condition sending a prescribed point \(x\) to \(y\) in the projective line over the algebraic closure, at most \(O(m)\) of these maps satisfy the condition. If \(y\notin\{0,\infty\}\), at most one left multiplier works for each right multiplier. Otherwise \(VT(D_jx)=y\). If \(x\notin\{0,\infty\}\), at most one right multiplier works. If \(x\) lies in the diagonal fixed pair, none works. By the prime-field case of Dickson's classification, proper subgroups of \(\mathrm{PSL}_2(\mathbf F_\ell)\) fix a point, preserve an unordered pair of points over the algebraic closure, or have order at most 60. Each of their cosets therefore meets the chosen set in \(O(m)\). The image of a proper subgroup of \(\mathrm{SL}_2(\mathbf F_\ell)\) cannot be the whole projective group. Otherwise the subgroup would have index two, whereas \(\mathrm{SL}_2(\mathbf F_\ell)\) is perfect for \(\ell\ge5\). For the latter fact, its upper and lower elementary unipotents are commutators with diagonal matrices and generate the group.

For each original pair, the point \((D_j^{-1}X,D_i VY)\) lies on the new graph. The transformed coordinates lie in a common set \(A\) consisting of two multiplicatively scaled power-of-two progressions, each of length \(O(m)\). For \(D\le K+1\) use the whole cyclic group of order \(D\), and otherwise enlarge the original exponent interval by \(2\lfloor m/4\rfloor\) at both ends. Each original pair gives a separate incidence on each graph. Since \(|A|=O(m)\), \(m=O(\sqrt{\ell\log\ell})\), and each coset meets the graph set in \(O(m)\), [Bourgain's modular incidence theorem](https://www.numdam.org/item/10.1016/j.crma.2012.09.011.pdf) applies with a fixed small parameter, for example \(1/10\). It gives \(O(|A|^{1-\eta}m^2)\) incidences. Divide by the number of graphs.

For the line bound, choose independent multipliers \(u,v\) in power-of-two progressions of length \(\lfloor m/4\rfloor\). The lines \(aX'/u+bY'/v=c\) are distinct since \(abc\ne0\), and again each original pair gives an incidence on every line in a Cartesian product with each coordinate set of size \(O(m)\). The Cartesian incidence theorem of [Stevens and de Zeeuw](https://arxiv.org/abs/1609.06284) applies since \(m^3\ll\ell^2\). It bounds incidences by \(O(m^{11/4})\), proving the estimate. The same proof works with either power progression independently inverted or scaled.

For a fixed template and either congruence, there are at most \(O(m^{1-\eta})\) allowed residues for the selected Mersenne exponent. In the case \(D\le\sqrt K\), Brun–Titchmarsh bounds the number of prime exponents in each coprime progression modulo \(D\) by \(O(K/(\varphi(D)\log K))\). Noncoprime prime exponents divide \(D\) and contribute only \(O(\log D)\) candidates in total. So the number of selected leaves, each distinct among roots, is
\[
O\left(\frac{K}{\log K}\,D^{-\eta}\frac{D}{\varphi(D)}+\log D\right).
\]
Since \(D\ge\log_2(\ell+1)\) and \(D/\varphi(D)=O(\log\log(D+2))\), this saves a fixed power of \(\log\ell\) compared to \(K/\log K\). If \(D>\sqrt K\), count all integer exponents in each admissible progression to get \(O(Km^{-\eta})\). This saves a fixed power of \(K\) compared to the same scale.

## Two-leaf components

For fixed arm and stem shift lists and fork valuation, the [exact expansion](r1-extremal-root-mass.md) is
\[
p=2^{H+k_1+k_2}-A_1 2^{k_1}-A_2 2^{k_2}+A_0,
\]
where \(H=a_0+a_1+a_2+b\) is the total nonleaf dyadic valuation and the \(A_i\) are positive and smaller than \(2^{H+2}\). With \(c_0=2^H\) and \(d=A_0-1\), the congruence for \(p\equiv1\pmod\ell\) is
\[
 (c_0 X-A_2)Y=A_1 X-d.
\]
Its determinant is \(c_0d-A_1A_2=-2^H(2^{a_0}+d_0+1)\), where \(d_0\) is the stem subtraction. It is nonzero modulo \(\ell\) for all shift thresholds at issue. If \(d\ne0\), the four entries are all nonzero modulo \(\ell\) and the Möbius estimate applies. If \(d=0\), dividing by \(XY\) gives a line with both power variables inverted and three nonzero coefficients. Choose the lesser exponent as the leaf exponent counted for the template. Disjointness guarantees that no two roots use the same selected exponent.

## Chains with one unrestricted shift

Fix the two shift lists below and above the unrestricted upward shift \(n\). With total fixed valuation \(h\), the chain root has form
\[
p=2^{k+n+h}-A2^n-C,
\]
where \(A,C>0\) and \(A,C<2^{h+2}\). The lower list takes the leaf to \(2^{k+a}-d_1\), with \(1\le d_1\le2^{a+1}-1\). The free shift gives \(2^n(2^{k+a}-d_1)-1\), and the upper list of exponent \(b=h-a\) takes this to the stated expression with \(A=2^b d_1\) and \(C=2^b+d_0\), \(0\le d_0\le2^b-1\). Both \(k,n\le K+1\) by the total dyadic valuation bound. Then \(p\equiv1\pmod\ell\) gives the affine line
\[
 2^h X-(C+1)Y^{-1}=A,\qquad X=2^k,\quad Y=2^n,
\]
with its three coefficients nonzero modulo \(\ell\). A neutral chain with no shift has a Mersenne root which is 3 modulo 4 and therefore is not a primitive R1 root.

In either application the number of shift templates with valuation sum at most \(H_0\) is \(O((H_0+1)^4 2^{H_0})\), by counting compositions of each arm or stem valuation into positive integers. The uniform savings in the incidence estimates absorb this count for \(H_0\le c\log_2\log\ell\) and for \(H_0\le c\log_2K\) when \(D>\sqrt K\), using sufficiently small absolute \(c\). The boundary case \(D=\sqrt K\) also has the large-order estimate by directly counting integer exponents. This proves both conclusions.
