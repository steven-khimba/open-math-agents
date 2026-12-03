# Constraints on cycles of repeated odd primes

Let \(n\) be unitary perfect. Write \(R\) for the repeated odd prime bases and \(e_p\) for the exponent of \(p\in R\). For each repeated origin \(p\), start at the odd factors of \(p^{e_p}+1\). Continue through simple primes by factoring their successors, stopping at every repeated base. Repeated endpoints are counted with multiplicity. For different origins these simple forests are disjoint, since every simple prime receives exactly one copy in the unitary balance.

Let \(s_p\) be the number of copies of \(p\) returned by its own forest and put \(d_p=e_p-s_p\), the demand supplied from other origins, including the dyadic seed. The reduced repeat graph records deliveries from \(p\) to other repeated bases after simple paths have been collapsed. The results below distinguish direct deliveries from deliveries along such paths.

## Source components and narrow bands

Let \(Q\) be a source strongly connected component of the reduced repeat graph, \(F_Q\) the union of its simple forests, \(c_Q=\prod_{p\in Q}p^{e_p}\), and \(W_Q\) the product of repeated copies in \(Q\) supplied by the dyadic origin. Let \(D_Q\) be the product of endpoints supplied by \(Q\) to repeated bases outside \(Q\). Finally let \(b_Q\) count powers of two in the successors of the repeated components of \(Q\) and the simple primes in \(F_Q\).

Since no other repeat origin feeds \(Q\), cancellation of the simple factors and of the repeats met internally gives

\[
\rho^*(c_Q)\prod_{q\in F_Q}(1+1/q)
=\frac{2^{b_Q}D_Q}{W_Q}<2.
\]

In particular \(W_Q>2^{|Q|+|F_Q|-1}D_Q\). Every source component needs dyadic input.

For an individual origin \(p\), let \(U_p\) be the odd product exported to bases other than \(p\). If its simple forest is nonempty, its binary expenditure is at least two, so the same local abundance identity gives \(U_p<p^{d_p}/2\). If its simple forest is empty, the product is at most \((p^{d_p}+1)/2\), by the factorization of \(p^{e_p}+1\).

Now let all bases of a subgroup \(Q\) be at least \(P\), and assume

\[
p^{d_p}+1<2P^{d_p}\qquad(p\in Q).
\]

Then origin \(p\) delivers at most \(d_p-1\) copies internally to \(Q\). Otherwise \(U_p\) is at least \(P^{d_p}\), contrary to the preceding upper bounds. The subgroup therefore requires at least \(|Q|\) incoming copies from outside itself. If it is a source strongly connected component, all these copies come from the dyadic origin, and \(W_Q\ge P^{|Q|}\). At exponent two with \(d_p=2\), the exact band condition is \(p^2+1<2P^2\). The strict inequality leaves out the Pell endpoint.

## Direct cycles at exponent two

Suppose odd primes \(p<r\) satisfy \(r\mid p^2+1\) and \(p\mid r^2+1\). Then \(p^2+r^2+1=kpr\) for an integer \(k\). The equation \(x^2+y^2+1=kxy\) admits Vieta descent. If \(y>x\ge2\), the other root \(y'=(x^2+1)/y\) is a positive integer less than \(x\). The case \(x=y>1\) is impossible. At \(x=1\), the equation gives \(y\mid2\) and \(k=3\). Reversing the descent generates \(1,1,2,5,13,34,\ldots\). Thus the prime pair consists of consecutively indexed terms in the odd-index Fibonacci subsequence, for example \(5,13\) or \(89,233\).

Both deliveries in this mutual direct cycle have valuation one. The inequality \(r^2>p^2+1\) handles the upward delivery. The identity \(r^2+1=p(3r-p)\) shows that the downward delivery can exceed one only for \(p=3\), which is incompatible with a mutual cycle. After removing the two internal factors, the remaining odd outputs have product

\[
\frac{p^2+1}{2r}\frac{r^2+1}{2p}=\frac{pr+3}{4}.
\]

For the pair \((F_m,F_{m+2})\), Cassini's identity writes this as \((F_{m+1}/2)^2+1\).

There is a global maximum principle if every delivery from a repeat origin to another repeat is direct and every repeat exponent is two. A repeat \(r\) with no dyadic charge must receive two direct copies from other repeats. At most one smaller odd prime \(p<r\) can be a supplier, because the two roots of \(x^2=-1\bmod r\), if they exist, have representatives of opposite parity between \(1\) and \(r-1\). Such a supplier cannot give two copies because \(r^2>p^2+1\). There is therefore a larger supplier. Iterating reaches a dyadically charged repeat, so every repeated base is bounded by the largest dyadically charged base. This does not assert the same maximum principle for collapsed simple paths.

## An elementary self-return classification

Suppose a prime factor \(q\) of \(p^2+1\) has a simple path returning to odd \(p\). Reverse the path and write its vertices as \(x_0=p\), \(x_i=k_i x_{i-1}-1\), and \(x_j=q\), where each \(k_i\) is even and at least two. Then \(q=Ap-C\), with \(A=\prod k_i\) and \(0<C<A\). Put \(M=(p^2+1)/q\), which is even.

For \(p\ge5\), \(q>A(p-1)\) gives \(MA<(p^2+1)/(p-1)=p+1+2/(p-1)\), so \(MA\le p+1\). Also \(MC\equiv-1\pmod p\) and \(0<MC<MA\), hence \(MC=p-1\) and \(MA=p+1\). It follows that \(M=2\) and \(A-C=1\). If \(t_0=1\) and \(t_i=k_i t_{i-1}-1\), then \(t_i\) cannot decrease and \(t_j=A-C=1\). Thus every \(k_i=2\), and \(p=2^{j+1}-1\).

Set \(k=j+1\). All numbers \(1+2^i(2^{k-1}-1)\) for \(1\le i\le k\) would have to be prime. For \(k\ge11\) with \(10\nmid k-1\), one is divisible by \(11\), because \(2\) generates the units modulo \(11\), and every member is greater than \(11\). If \(10\mid k-1\), the member at \(i=k-1\) is \(\Phi_6(x^5)\) with \(x=2^{(k-1)/5}>1\). It is divisible by the proper factor \(\Phi_6(x)\), since \(x^5=x^{-1}\) modulo \(\Phi_6(x)\). The remaining prime Mersenne indices \(3,5,7\) have composite members \(25,121,253\), respectively. Thus no \(p\ge5\) returns to itself at exponent two. The sole case is \(3^2+1=2\cdot5\), followed by \(5+1=2\cdot3\).

## A collapsed cycle with a direct double delivery

Suppose \(p<r\) are odd primes, \(r^2+1=2p^2\), and the \(p\)-origin reaches \(r\) by a simple path. Write its initial prime divisor of \(p^2+1\) as \(q=Ar-C\), with \(0<C<A\), and put \(M=(p^2+1)/q\). Then

\[
r^2+3=2MA r-2MC.
\]

Here \(r\ge7\), since \(r=5\) does not give a square \(p^2\). The path bound gives \(2MA<(r^2+3)/(r-1)<r+2\), so \(0<2MC<2MA\le r+1\). Reducing modulo \(r\) yields \(2MC=r-3\) and then \(2MA=r+1\). The even integer \(M\) must be \(2\), since \(2M\) divides \(\gcd(r-3,r+1)\). Hence \(A-C=1\), forcing every path multiplier to be \(2\) as above, and \(r=2^k-1\) for \(k\ge3\).

The direct double-delivery equation now reads \(p^2=2^{2k-1}-2^k+1\). For \(k>3\), it puts \(p\) strictly between \(2^{k-1}+1\) and \(2^k-1\), but \(p^2\equiv1\bmod 2^k\). The four square roots of one modulo \(2^k\) are \(1,-1,2^{k-1}+1,2^{k-1}-1\), none in that interval. Thus \(k=3\), and the only pair is \(p=5,r=7\), with path \(5^2+1=2\cdot13\), then \(13+1=2\cdot7\). A direct upward delivery in this subcase would require \(r\mid r^2+3\), which is impossible for \(r\ge7\).
