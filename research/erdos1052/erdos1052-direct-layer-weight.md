# Weighted transfer bounds when all binary transfer is direct

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md). Let \(a=v_2(n)=km\), where \(k\) is a power of two and \(m\) is odd. Write \(X=2^k\) and \(F_d=\Phi_{2d}(X)\) for \(d\mid m\). Let \(D\) be the entire transfer from the binary group to repeated odd bases. Assume \(D\mid X^m+1\).

For every sufficiently large \(k\), with an effective threshold independent of \(m\) and \(D\), put \(V_d\) equal to the full repeated part of \(F_d\). For any set \(\mathcal S\) of indices with \(V_d>1\), one has
\[
 D \ \ge\ \prod_{d\in\mathcal S}(4kd+1)^{1/(1+v_{P^+(d)}(d))},
 \tag{1}
\]
where the denominator at \(d=1\) is interpreted as \(1\). One may take \(\mathcal S\) to include every positive layer \((\mu(\operatorname{rad}(d))=+1)\) and every negative layer with \(315\nmid d/\operatorname{rad}(d)\).

In particular, put \(B=\{\ell\mid m:\ell\text{ is prime and }\ell\mid X+1\}\) and \(V_1=\gcd(D,X+1)\). Then
\[
 D\ \ge\
 V_1 \prod_{\ell\in B}\ell^{v_\ell(m)}
 \prod_{\substack{\ell\mid m\text{ prime}\\\ell\notin B}}
       \prod_{i=1}^{v_\ell(m)}(4k\ell^i+1)
 \ \ge\ (4k)^{\omega(m)}m.
 \tag{2}
\]
Also \(D\ge V_1\ge4k+1\), including \(m=1\). These inequalities allow arbitrary numbers of simple roots, branches and repeated receiving bases.

## Exact allocation without moving prime copies

Each repeated prime in the seed contributes its entire seed valuation to \(D\). The divisibility hypothesis forces this contribution to exhaust its valuation in \(D\). All simple binary trees are therefore closed under odd successors, with no transfer to a repeated base. Define \(V_d\) by retaining the valuation of every repeated prime in \(F_d\), and put \(U_d=F_d/V_d\).

Each simple seed prime occurs exactly once overall, so it remains in its unique raw cyclotomic factor without any correction. Any seed prime shared by two factors is repeated and all of its copies are counted in their original \(V_d\). Thus \(\prod_d V_d=D\) and \(\prod_d U_d=(X^m+1)/D\). The simple roots dividing \(U_d\) have disjoint closed descendant trees, an immediate consequence of the uniqueness of the supplier of every simple prime. Write \(C_d\) for the dyadic cost of their union and \(A_d\) for its abundance. Cancellation gives \(A_d=2^{C_d}/U_d\), with \(A_d=1\) exactly when \(U_d=1\). The layer forests are mutually disjoint and \(\prod_d A_d<2\).

## The layers that must pay

Put \(n_d=\varphi(d)\) and \(f_d=F_d/X^{n_d}\). Möbius inversion gives
\[
 \log f_d=\sum_{h\mid d}\mu(d/h)\log(1+X^{-h}),
 \qquad |\log f_d|<1/(X-1).
\]
The term of least exponent is at \(h=d/\operatorname{rad}(d)\), with coefficient \(\mu(\operatorname{rad}(d))\). Its sign determines that of the whole sum for \(X\ge4\), since the remaining terms have absolute sum at most \(X^{-h}/(X-1)\) and its magnitude is greater than \(X^{-h}/2\). In particular a positive layer has \(1<f_d<\exp(1/(X-1))\). This estimate is uniform over all indices.

If a positive layer pays nothing, \(U_d=F_d\). Its unique abundance in \((1,2)\) is \(2/f_d\), which approaches 2 uniformly as \(k\) grows. Every such forest is a closed squarefree configuration, so the uniform gap below 2 of [Hargrave, Theorem A](https://zenodo.org/records/24734755) excludes it. The [full-primary negative-layer residue screen](erdos1052-split-transfer-layers.md#the-large-scale-residue-screen-for-full-primaries) applies to an uncharged raw negative layer once \(k\) exceeds its common effective threshold. It requires \(315\mid d/\operatorname{rad}(d)\), giving the asserted negative exclusions. In particular every prime-power index \(\ell^i\), \(1\le i\le v_\ell(m)\), is charged since \(315\nmid\ell^{i-1}\), and every squarefree index is charged.

## Order and valuations

If \(r\mid F_d\), write \(h=\operatorname{ord}_r(2)/(2k)\). The base-2 order of a seed prime has dyadic part \(2k\), hence \(h\) is odd, divides \(m\), and is prime to \(r\). Lifting, or the [raw-layer valuation formula](erdos1052-split-transfer-layers.md#paying-each-full-primary-from-its-assigned-layer), gives \(d=hr^j\), \(j\ge0\), with \(j=0\) the primitive copy. Since \(k\ge4\), \(r\equiv1\bmod8\). The quadratic character of 2 yields \(2^{(r-1)/2}\equiv1\bmod r\), so \(4kh\mid r-1\). Consequently
\[
 r^{j+1}\ge (4kh+1)r^j\ge4kd+1.
\]
If \(j>0\), then \(h\mid r-1\), making \(r\) the largest prime divisor of \(d\) and \(j=v_r(d)\). For \(j=0\) the inequality already has weight 1. Select one prime in each \(V_d\) for \(d\in\mathcal S\). The selections are paid by different seed valuations, even when the same prime supplies several layers. Their product divides \(D\), proving (1).

At a prime-power index \(\ell^i\), the only possible imprimitive prime is \(\ell\), with primitive index 1. If \(\ell\in B\), it supplies one copy in each such layer and a separate primitive share in \(V_1\). If \(\ell\notin B\), each layer has a primitive repeated prime \(r_{\ell,i}\ge 4k\ell^i+1\). Distinct pairs \((\ell,i)\) have distinct primitive orders and hence different selected primes. No such selected prime is in \(V_1\) or among the primes in \(B\), because the latter primes have primitive index 1. This proves the first inequality of (2). The charges at indices in \(B\) can be combined with a copy of each \(\ell\) in \(V_1\), giving \(\ell^{v_\ell(m)+1}\ge(4k+1)\ell^{v_\ell(m)}\). For \(\ell\notin B\), the top factor \(4k\ell^{v_\ell(m)}+1\) exceeds \(4k\ell^{v_\ell(m)}\). This proves the simpler last bound in (2).

An additional independent factor comes from each mixed squarefree layer. These indices are distinct from the initial and prime-power indices already used in (2), so they contribute new valuations even if an individual charged prime has already appeared. Each adds at least \(4k+1\), giving
\[
 D\ge m(4k)^{w}(4k+1)^{2^w-w-1},\qquad w=\omega(m).
\]
In particular \(D\ge m(4k+1)^w\): if \(w\ge2\), the additional exponent \(2^w-w-1\ge w-1\) covers the ratio \((1+1/(4k))^w\). If \(w=1\) and its prime is in \(B\), the pooled overlap bound \(\ell^{v_\ell(m)+1}\) already gives the claim. If \(w=1\) and its prime is not in \(B\), the initial factor \(V_1\ge4k+1\) is spare and is sufficient after counting the top primitive prime. The case \(w=0\) is immediate.

### Fixed support with unbounded exponents

If \(D>1\) has support in a fixed finite set \(S\) of odd primes, the condition \(D\mid X^m+1\) bounds \(a\) even if the exponents in \(D\) vary. Indeed some \(r\in S\) divides the seed, so \(2k\mid\operatorname{ord}_r(2)\) and \(k\) is bounded. For each of the finitely many \(k\), use the [all-phase pure prime-power restrictions](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent). Every prime-power layer is charged, except possibly \(k=2,d=3\). A prime-power index \(d=\ell^i\) above the primitive indices for all seed primes in \(S\) must then have \(V_d=\ell\), with \(\ell\in S\) and primitive index 1. This is the only possible imprimitive factor and has valuation one in that layer. For \(X^{\ell^{i-1}}>4\max S\), its negative ratio \(f_d\) yields
\[
 1<M(\ell)<A_d=M(\ell)/f_d<2,\qquad
 M(\ell)=\ell/2^{\lfloor\log_2\ell\rfloor}.
\]
The cost branch is forced because the middle ratio is in \((1,2)\). The upper bound follows from \(M(\ell)\le2-1/\ell\) and \(f_d>1-X^{-\ell^{i-1}}\). Each such index spends at least the fixed positive log abundance \(\log M(\ell)\), so only boundedly many may occur for any \(\ell\in S\). The excluded finite range of \(X^{\ell^{i-1}}\) allows only bounded \(i\) once \(\ell\in S\), and any prime \(\ell\notin S\) must have its top index at most the maximum of the primitive indices and 3. Thus there are finitely many \(m\).

## Restrictions on a proper positive cofactor

For any positive layer with \(1<V_d<F_d\), put \(b_d=\lfloor\log_2 V_d\rfloor\) and \(M(V_d)=V_d/2^{b_d}\). Let \(\Delta>0\) be the uniform gap below 2 for closed squarefree configurations. If \(k\) is large enough that \(2\exp(-1/(X-1))>2-\Delta\), then
\[
 C_d=kn_d-b_d,\qquad
 f_d<M(V_d)\le(2-\Delta)f_d.
 \tag{3}
\]
Indeed \(A_d\) is a power-of-two multiple of \(M(V_d)/f_d\). This ratio is less than 2. Halving it is impossible because the forest is nonempty. Doubling it or multiplying it by any larger power of two would give abundance at least \(2/f_d>2-\Delta\), which is forbidden. Formula (3) follows. In particular, for a proper retained initial layer \(U_1=(X+1)/V_1>1\),
\[
 A_1=M(V_1)/(1+X^{-1}),\qquad C_1=k-\lfloor\log_2 V_1\rfloor .
\]

An independent integer restriction at every positive proper layer is
\[
 V_d-2^{b_d}\ \ge\ 4k+1.
 \tag{4}
\]
Every prime divisor of \(V_d\) is \(1\bmod4k\), so \(V_d\equiv1\bmod4k\) and \(b_d\ge\log_2(4k)\). The positive difference in (4) is therefore \(1\bmod4k\). If it were 1, all prime factors of \(V_d=2^{b_d}+1\) would have base-2 order of dyadic part \(2k\), forcing \(v_2(b_d)=v_2(k)\). Hence \(b_d/k\) would be odd, so \(X+1\mid V_d\). At \(d=1\) this contradicts properness. At \(d>1\) it also fails: a factor of \(X+1\) can occur at a different layer only at a prime-power index, and a positive \(d>1\) has at least two distinct prime factors.

As one consequence, select any \(L\ge1\) positive proper layers with \(V_d\le kX/2\). For \(X\ge16\), the uniform estimate gives \(f_d-1\le2/X\). Combining (3) and (4),
\[
 A_d-1
 =\frac{M(V_d)-1-(f_d-1)}{f_d}
 \ge k/V_d .
\]
Indeed \(M(V_d)-1\ge(4k+1)/V_d\), \(2/X\le k/V_d\) under the displayed cutoff, and \(f_d<2\). Since \(1<A_d<2\), we have \(\log A_d\ge(A_d-1)/2\). Summing over the selected layers gives \(\sum 1/V_d<2\log 2/k\); applying the arithmetic–geometric mean inequality to the reciprocals yields
\[
 D\ \ge\ \prod_{\text{selected }d} V_d
 \ >\ \left(\frac{kL}{2\log 2}\right)^L.
 \tag{5}
\]
Layers outside the cutoff each already cost more than \(kX/2\). This estimate gives a separate abundance constraint when many positive layers have a proper retained cofactor.

All order weights above use the assumption that the selected charge is itself a seed factor. Without the direct-transfer hypothesis, a charged tree can pay a prime whose base-2 order has no relation to the root index. Moreover, a repeated rather than genuinely split target may come wholly from one origin, and the two decompositions should not be interchanged.

## Abundance costs with indirect payments present

Drop \(D\mid X^m+1\), while keeping the decomposition by repeated bases and simple trees. A simple seed root still has exactly one valuation and belongs to a unique raw layer. Denote the direct share by \(V_d\), indirect share by \(I_d\), and total share by \(T_d=V_d I_d\). Then
\[
 D=\prod_d T_d,\qquad A_d=2^{C_d-kn_d}T_d/f_d,\qquad
 \prod_d A_d<2.
\]
Layers with no simple forest have \(A_d=1\), and the rest have \(A_d>1\).

For every charged index with \(T_d\le X/8\), set \(b=\lfloor\log_2 T_d\rfloor\) and \(M=T_d/2^b\). As \(T_d\) is odd and above one,
\[
 1+1/T_d\le M\le 2-1/T_d .
\]
For \(X\ge16\), the estimate \(|f_d-1|\le2/X\) therefore gives \(1<M/f_d<2\), for either sign of the cyclotomic factor. It follows that \(A_d=M/f_d\). Also
\[
 A_d-1\ge\frac{1/T_d-2/X}{1+2/X}\ge\frac1{4T_d},
 \qquad \log A_d\ge\frac1{8T_d}.
\]
Thus every set of \(L\ge1\) charged indices satisfies
\[
 \sum_d \frac1{T_d}<8\log 2+\frac{8L}{X},\qquad
 D\ge\left(\frac{L}{8\log 2+8L/X}\right)^L .
 \tag{6}
\]
The sum and product bounds follow by charging each small-transfer layer to its abundance, bounding \(1/T_d\) by \(8/X\) in each other layer, and applying arithmetic–geometric mean. This gives a stronger than exponential cost in \(L\) when \(L\lesssim X\).

The proper-positive mantissa argument also has a limited indirect extension. Suppose \(d\) is positive, \(U_d>1\), \(V_d>1\), and \(1<I_d<4k\). Then \(T_d\equiv I_d\bmod4k\), and \(2^b\) is divisible by \(4k\) for \(b=\lfloor\log_2T_d\rfloor\). The positive difference \(T_d-2^b\) cannot be \(I_d\), since that would imply \(I_d\mid2^b\). Thus \(T_d-2^b\ge4k+I_d\). If \(T_d\le kX/2\), this implies \(1<(T_d/2^b)/f_d<2\) by positivity of the layer and the same lower estimate as in (5). Such a layer has \(\log A_d\ge k/(2T_d)\), without relying on the Hargrave cap for an open forest. If \(I_d=1\) then (3)–(5) apply as before. If \(I_d\ge4k\), it already pays at least \(4k\) indirectly. The argument for the stronger proper-positive lower bound does not cover \(V_d=1\).

### Fixed receiving support

Suppose the total transfers of \(L\) selected charged layers are supported on a fixed finite set \(S\) of odd primes. Receiving exponents are unrestricted, and each transfer may have both direct and indirect shares. There are effectively computable \(c_S,K_S>0\) such that
\[
 \log D\ \ge\
 L\left[\left(\frac{c_S L}{2(\log 2+L/(X-1))}\right)^{1/K_S}-1\right].
 \tag{7}
\]
Indeed, for \(T=T_d>1\) supported on \(S\) and \(b=\lfloor\log_2 T\rfloor\), both
\(\log T-b\log 2\) and \((b+1)\log 2-\log T\) are nonzero linear forms in the fixed set of logarithms \(\{\log 2\}\cup\{\log p:p\in S\}\). The coefficients are \(O(1+\log T)\). [Matveev's lower bound](https://doi.org/10.1070/IM2000v064n06ABEH000314) bounds their minimum \(\eta_T\) below by \(c_S(1+\log T)^{-K_S}\).
If \(\eta_T>2/(X-1)\), the perturbation \(-\log f_d\) of size at most \(1/(X-1)\) keeps the first form in \((0,\log 2)\). The cost identity then gives
\[
 \log A_d=\log(T/2^b)-\log f_d
 \ge \tfrac12 c_S(1+\log T)^{-K_S}.
\]
In the other case, \((1+\log T)^{-K_S}\le2/[c_S(X-1)]\). Summing both cases and using \(\sum\log A_d<\log 2\) yields
\[
 \sum_d(1+\log T_d)^{-K_S}
 \le (2/c_S)(\log 2+L/(X-1)).
\]
The function \(u\mapsto(1+u)^{-K_S}\) is decreasing and convex for \(u\ge0\). Jensen's inequality, together with \(\log D\ge\sum_d\log T_d\), gives (7). When \(L\lesssim X\) and \(S\) is fixed, this forces \(\log D\gg_S L^{1+1/K_S}\) for large \(L\). The bound alone does not give a uniform bound on the binary exponent when the transfer and its receiving support can grow.

### A stronger count from distinct terminal rows

Write \(H=1+\log D\) and again suppose each selected \(T_d>1\) is supported on fixed \(S\). Call an index selected here if the slightly stronger local condition
\[
 |\log f_d|<\tfrac12 c_S H^{-K_S}
 \tag{8}
\]
holds. Then the number of these indices is
\[
 L\ll_S (1+\log H)^{|S|+1}.
 \tag{9}
\]
One sufficient condition for (8) is \(X^{d/\operatorname{rad}(d)}\gg_S H^{K_S}\), with a sufficiently large constant, since \(|\log f_d|\le X^{-d/\operatorname{rad}(d)}/(1-X^{-1})\). For all prime-power indices \(\ell^i\), one has more directly \(|\log f_{\ell^i}|<X^{-\ell^{i-1}}\). These individual errors also allow an improvement to (7), with \(L/(X-1)\) replaced by \(\sum_d|\log f_d|\). The sum over all prime-power indices is at most \(\omega(m)/X+X^{-3}/(1-X^{-1})\), since the integers \(\ell^{i-1}\), \(i\ge2\), are distinct.

For (9), the logarithmic gap argument shows that every layer satisfying (8) has \(\log A_d>\tfrac12c_S H^{-K_S}\). In particular its forest is nonempty. Every terminal row \(q\) has successor \(q+1\) supported on \(\{2\}\cup S\), because a terminal has no simple children. Assign each row of this forest to any one of its terminal descendants. Rows assigned to one terminal lie on its upward path, and along that path the successive values are at least \(2q-1\) and at least twice the previous value minus one. The standard path telescoping puts its log abundance below
\[
 \log\frac{q+1}{q-1}\le\frac4{q+1}.
\]
Distinct terminals and disjoint layer forests allow the same possible successor \(q+1\) to be used only once.

Let \(s=|S|+1\). There are \(O_S((1+\log B)^s)\) integers up to \(B\) supported on \(\{2\}\cup S\), by bounding each prime exponent separately. The sum of their reciprocals above \(B\) is \(O_S((1+\log B)^s/B)\), by summing on dyadic intervals above \(B\). Choose \(B=C H^{K_S+1}\) with a sufficiently large constant \(C\) depending on \(S\). Then four times the entire reciprocal tail above \(B\) is less than \((c_S/2)H^{-K_S}\). To see the uniform choice, bound \((1+\log B)^s/H\) by a constant depending on \(K_S,s\) times \((1+\log C)^s\), and then choose \(C\) so \((1+\log C)^s/C\) is sufficiently small. A layer satisfying (8) must therefore have a terminal whose successor is at most \(B\). Those witnesses are distinct between layers, proving (9).

If \(X\) is sufficiently large relative to \(H^{K_S}\), (9) holds for every charged layer supported on \(S\). If \(k\) is fixed, it still holds for all charged prime-power layers \(\ell^i\) with \(k\ell^{i-1}\) above a fixed multiple of \(1+\log H\). This estimate uses no bound on tree shapes or the number of receiving valuations. It depends on fixed receiving support and does not address unbounded support.


### Consequences for the binary exponent at fixed support

Suppose \(S\) supports the full repeated transfer. In the high
phase where \(k\) exceeds the uniform pure-configuration gap
threshold and \(2^k\) exceeds a sufficiently large
\(S\)-dependent constant times \((1+a)^{K_S}\), every positive
squarefree index must charge and satisfies (8). Indeed an
uncharged raw factor is a closed squarefree configuration,
and its abundance at a positive index is too near 2. At
least \(2^{\omega(m)-1}\) indices are positive squarefree
when \(m>1\). Since \(D\le2^a+1\), (9) now gives
\[
  \omega(m)\le (|S|+1)\log_2(1+\log(a+1))+O_S(1).
\]
This particular bound allows indirect transfer. It is a count
on distinct exponent primes, rather than a bound on \(a\).

If the transfer is entirely direct, fixed \(S\) also bounds
\(a\), without a high-phase assumption. When repeated odd
rows exist, the exact group balances imply \(D>1\), so some
\(r\in S\) divides the seed and \(2k\) divides its order
modulo \(r\). Thus \(k\) has only finitely many possibilities.
The [prime-power layer exclusions](erdos1052-charged-layer-determination.md#a-uniform-multiplicity-budget-in-the-odd-binary-exponent)
force all sufficiently large prime-power indices \(\ell^i\)
to charge. A charged direct index beyond the primitive
indices of \(S\) can be paid only by its imprimitive prime
\(\ell\), with valuation one. In particular \(\ell\in S\) and
the primitive index of \(\ell\) is 1. At all such sufficiently
large indices, \(f_{\ell^i}<1\) and \(M(\ell)/f_{\ell^i}<2\).
The closed forest at that index therefore has abundance
\(M(\ell)/f_{\ell^i}\ge M(\ell)>1\). The minimum of the
positive numbers \(\log M(\ell)\) over the finite set of
eligible \(\ell\) bounds how many of these indices can occur,
because the log abundances sum to less than \(\log 2\).
The remaining indices are bounded and \(m\) follows. When there
are no repeated odd rows, Graham's squarefree classification
already bounds \(a\).
