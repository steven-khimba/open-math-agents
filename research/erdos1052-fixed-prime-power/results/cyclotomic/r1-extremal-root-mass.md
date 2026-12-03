# R1 roots at the minimum logarithmic scale

Fix one of the R1 cores \(q^e\) and consider an escaping sequence of permitted prime labels \(\ell\mid a/2\) in witnesses. Let \(E=2\ell\). The ordinary roots of the two first Aurifeuillean packets after stripping 5 have product \((2^E+1)/5\). Write
\[
K=\max_p\log_2(p+1),\qquad U=\sqrt{E/\log E},\qquad \alpha_0=\sqrt{2/3},
\]
where \(\log\) without a subscript is natural. Fix any \(Y\ge5\). Call a fork high when it has two ordinary children greater than \(Y\). Let \(R\) count all these roots and \(F\) count the components containing a high fork.

Suppose the sequence attains the [minimum known scale](r1-root-mass-leaves.md), in the sense that \(K\sim\alpha_0\sqrt{E\log E}\). Then:

1. \(R\sim E/K\sim U/\alpha_0\) and \(F/R\to1/3\). All but \(o(R)\) roots have \(\log_2 p=(1-o(1))K\).
2. All but \(o(R)\) components without a high fork are neutral chains whose Mersenne leaf exponent is 1 modulo 4. All but \(o(R)\) high-fork components are neutral and have exactly two Mersenne leaves, both with exponents 3 modulo 4. The leaf exponents used in each class exhaust all but \(o(R)\) of the primes in that class up to \(K\).
3. For all but \(o(R)\) high-fork components, the two leaf exponents satisfy \(k_1+k_2=K-o(K)\), with total dyadic charge at nonleaves \(o(K)\). Within that family, \(\min(k_1,k_2)/K\) has limiting distribution uniform on \([0,1/2]\).
4. The normalized deficits \(\log_2\Delta_p/K\) have limiting cumulative distribution
   \[
   G(x)=\begin{cases}
     0&x<0,\\
     2x/3&0\le x\le 1/2,\\
     4x/3-1/3&1/2\le x\le1,\\
     1&x>1.
   \end{cases}
   \]
   This holds whether roots are counted equally or weighted by \(\log_2 p\).

Statements that an asymptotic equality holds for all but \(o(R)\) objects mean convergence in proportion. Equivalently, one can choose an error tending to zero slowly enough and remove \(o(R)\) objects so the error bound holds uniformly on the rest.

## Proof

The [disjoint leaf bounds](r1-root-mass-leaves.md) give
\[
R+F\le\pi(K)+e,\qquad
R-F\le\pi(K;4,1)+O_{q,e,Y}(\sqrt E/\log E).
\]
The proof of the second bound removes \(O_{q,e,Y}(1)\) components that meet any small or charged vertex. Among the remaining components without a high fork, the ones with leaf exponent 3 modulo 4 have root \(2^{k+1}-3\) with \(k=O(\sqrt E)\) by the short-polynomial estimate. Their number is \(o(U)\).

At the posited scale the prime number theorem in arithmetic progressions gives \(\pi(K;4,1)\sim\pi(K;4,3)\sim\alpha_0U\). The logarithmic root mass is \(E-O(1)\), so \(R\ge(E-O(1))/K\). The sum of the two counting bounds gives \(R\le(3\alpha_0/2+o(1))U\), and \(3\alpha_0/2=1/\alpha_0\). Thus both counting bounds saturate to within \(o(U)\), yielding the claims about \(R\) and \(F/R\). Moreover
\[
\sum_p (K-\log_2 p)=KR-E+O(1)=o(E),
\]
which gives the claimed concentration of root logarithms. A subset of \(o(R)\) roots has logarithmic mass \(o(E)\), since each logarithm is at most \(K\).

The count \(R+F\) budgets one leaf for every component and one more for each high fork. Every additional leaf consumes an extra distinct exponent, except for at most \(e\) charged leaves. This first capacity bound saturates, so all but \(o(R)\) high-fork components have exactly two leaves. The good chains have distinct exponents 1 modulo 4, exhaust their class up to \(o(R)\), and leave only \(o(R)\) exponents in that class for high-fork components. In particular all but \(o(R)\) high-fork components have exactly two Mersenne leaves of class 3. Their exponents exhaust that class up to \(o(R)\) by the same saturation counts. Consequently the empirical normalized exponents in each class tend to the uniform law on \([0,1]\), directly by the prime number theorem in progressions.

The neutral subtree gain is \(\rho_p=2^{B_p}/p<2\), where \(B_p\) is the sum of the binary valuations of its ordinary shifts. The component has at least one internal vertex if it contains a fork, so \(k_1+k_2\le B_p-1<\log_2p\le K\). The empirical marginal of the class-3 leaves is uniform, and hence the average of \((k_1+k_2)/K\) tends to 1. Its upper bound 1 forces convergence in proportion to 1, and also forces \((B_p-k_1-k_2)/K\to0\) in proportion. To obtain the distribution of the minimum, fix \(0<x<1/2\). For all but \(o(R)\) pairs there is at most one exponent below \(xK\), since the pair sum is \(K-o(K)\). Counting exponents gives a proportion \(2x\) of pairs with minimum at most \(xK\). Every minimum is at most \(K/2\). This proves the claimed uniform law, including its endpoint by continuity.

For neutral components, the [least-leaf deficit inequality](primitive-root-deficit-mass.md) gives
\[
\log_2\Delta_p=\log_2p-k_{\min}+O(1).
\]
For good chains this converges in law after normalizing to the uniform law on \([0,1]\). For good forks the corresponding law is uniform on \([1/2,1]\). The weights are \(2/3\) and \(1/3\) respectively. The concentration of root logarithms makes replacing counting weights with \(\log_2p\) weights asymptotically immaterial.

## Exact shape of the typical two-leaf roots

An ordinary rooted tree with exactly two leaves has exactly one fork of degree two, and each arm and the stem are unary. In a fully neutral component every unary upward step is \(v\mapsto2^g v-1\). Let the effective unary exponents of the two arms and stem be \(a_1,a_2,a_0\), and let \(b\ge1\) be the fork valuation. Starting from the Mersenne leaves, the two arm values are \(u_i=2^{k_i+a_i}-d_i\) with \(1\le d_i\le 2^{a_i+1}-1\). This follows by composing the unary shifts, whose total subtraction is at most \(2^{a_i}-1\), and including the original minus one of the leaf. The stem maps a value \(v\) to \(2^{a_0}v-d_0\) with \(0\le d_0\le2^{a_0}-1\). Thus with \(H=a_0+a_1+a_2+b\) and \(B=k_1+k_2+H\),
\[
 p=2^B-A_1 2^{k_1}-A_2 2^{k_2}+A_0,
\]
where
\[
 A_1=2^{a_0+b+a_1}d_2,\quad A_2=2^{a_0+b+a_2}d_1,\quad
 A_0=2^{a_0+b}d_1d_2-2^{a_0}-d_0.
\]
All three integers are positive and smaller than \(2^{H+2}\). In particular \(H=o(K)\) in proportion in the two-leaf family at the extremal scale, so the three coefficients are subexponential in \(K\). For any fixed \(\varepsilon>0\), outside a proportion at most \(\varepsilon+o(1)\) of those families the two exponents differ by at least \(\varepsilon K\). In those cases the deficit has a single dominant term \(A_i2^{k_i}\) from the larger exponent, with a relative error tending exponentially to zero in \(K\). The stated exceptional proportion uses the limiting distribution of the minimum and the concentration of the pair sum.

## A modular restriction for each two-leaf shape

Fix the three shift lists and the fork valuation, and suppose \(2^{H+1}<\ell\). Set \(D=\operatorname{ord}_\ell(2)\). For a fixed integer \(S=k_1+k_2\), the necessary congruence \(p\equiv1\pmod\ell\) becomes
\[
 A_1 X^2-(2^{S+H}+A_0-1)X+A_2 2^S=0\pmod\ell,
 \qquad X=2^{k_1}.
\]
The leading coefficient is nonzero modulo \(\ell\) because \(d_2<2^{H+1}<\ell\). There are at most two admissible residues for \(k_1\) modulo \(D\), and at most \(2(1+K/D)\) choices with \(k_1\le K\). This bound uses every candidate choice of \(k_1\) before testing whether its leaves or root are prime and whether the root divides the seed. Thus for a fixed shift shape, leaf sums in an interval containing \(W\) integers give at most \(2W(1+K/D)\) roots. The concentration in part 3 alone allows a window wider than \(K/\log K\), so this restriction does not exclude the whole extremal regime.

## A conditional improvement from Mersenne prime counts

Let \(M_j(K)\) count prime exponents \(k\le K\), \(k\equiv j\pmod4\), for which \(2^k-1\) is prime. The same proof with actual leaf capacities yields
\[
2R\le2M_1(K)+M_3(K)+O_{q,e,Y}(\sqrt E/\log E).
\]
If eventually \(M_j(K)\le(\delta_j+o(1))\pi(K;4,j)\) for \(j=1,3\), then at a fixed scale \(K\sim\alpha\sqrt{E\log E}\) any witnesses must have \(1\le\alpha^2(\delta_1+\delta_3/2)\). The displayed unconditional conclusions at \(\alpha_0\) use only the ordinary prime capacities and do not assume any estimate of this kind.
