# Aggregate bounds for short pure self-return paths

Fix an odd repeated origin \(p^e\) in a unitary perfect number. Write \(e=2^t m\) with \(m\) odd, and set
\[
 \nu=v_2(p^2-1)-1,\qquad L=t+1-\nu.
\]
Take any collection of pure returning paths beginning at distinct simple roots \(z_i\mid p^e+1\). Each runs down a unary chain to a simple terminal \(x_i\) with \(x_i+1=2^{c_i}p^{h_i}\), \(h_i\ge1\). Pure unary means that above the terminal each successor has just the preceding simple child as its odd part. Write \(C_i\) for the total dyadic cost of the path, including the terminal and excluding the repeated origin. Distinct simple roots give disjoint paths by uniqueness of the incoming column of a simple prime.

For an integer \(b\) with \(1\le b\le L\), put \(u_b=2^{L-b}\) and let \(H_{\le b}\) be the total returned exponent over the selected paths of cost at most \(b\). Then
\[
 \frac{H_{\le b}}{e}
 \le \min\left(1,\frac{4b}{u_b\log_2 p}\right).
 \tag{1}
\]
This is independent of the number of paths and of the odd part \(m\). The roots may be primitive, but their exact odd order is not needed.

## A common integer for all roots of one cost

Each simple root of \(p^e+1\) satisfies \(z_i\equiv1\pmod{2^{t+1}}\). The order of \(p\) modulo \(z_i\) divides \(2e\) and does not divide \(e\), so the 2-adic valuation of that order is \(t+1\). The [short-path congruence](erdos1052-primitive-relays.md#a-pure-unary-path-above-the-terminal) then applies for \(C_i\le t+1\): its terminal and all the unary steps have cost one, and
\[
 z_i=2^{C_i}p^{h_i}-(2^{C_i}-1),\qquad
 2^{\max(0,L-C_i)}\mid h_i.
\]
To see the constraint directly, compose the steps above \(x_i\) as \(z_i=2^{C_i-c_i}x_i-V_i\) with \(0\le V_i\le2^{C_i-c_i}-1\). The required congruence modulo \(2^{C_i}\) forces \(2^{C_i-c_i}+V_i=2^{C_i}-1\). This requires \(c_i=1\) and maximal \(V_i\), obtained only when every step is a doubling minus one. Now \(v_2(p^{h_i}-1)\ge t+1-C_i\), and lifting the exponent gives the stated divisor of \(h_i\).

Fix one cost \(C\le b\). Write
\[
 u_C=2^{L-C},\qquad E_C=e/u_C,\qquad Z_C=p^{u_C}.
\]
For every root of cost \(C\), we have \(Z_C^{E_C}\equiv-1\pmod{z_i}\) and \(2^C Z_C^{h_i/u_C}\equiv2^C-1\pmod{z_i}\). Raising the latter congruence to \(2E_C\) shows that every such root divides the same positive integer
\[
 N_C=2^{2CE_C}-(2^C-1)^{2E_C}.
\]
Since the roots are distinct primes, their product divides \(N_C\). Also \(z_i\ge p^{h_i}\), so, writing \(H_C\) for the total returned exponent from this cost,
\[
 H_C\log_2 p\le\log_2 N_C<2CE_C.
\]
Use this for the occupied costs only, or sum over all \(C\le b\). Since \(E_C=2^{C-b}e/u_b\) and \(\sum_{C=1}^b C2^{C-b}<2b\), the sum proves (1). The bound \(H_{\le b}\le e\) comes from full incoming balance at \(p\).

The terminal exponents at costs at most \(b\) are distinct, since their primes are \(x_i=2p^{h_i}-1\), and all are positive multiples of \(u_b\). Thus if there are \(k_b\) such paths, (1) also gives the count restriction
\[
 \frac{k_b(k_b+1)}2 u_b\le H_{\le b}
       \le\frac{4be}{u_b\log_2 p}.
\]
The proof of (1) itself does not rely on this distinct-exponent bound.

## Cost and transfer consequences

Suppose the selected paths return a total of at least \(\eta e\), where \(0<\eta\le1\). If \(L\ge1\), some selected path has cost at least
\[
 L-\max\!\left(0,\log_2\frac{4(t+1)}{\eta\log_2 p}\right).
 \tag{2}
\]
If the largest selected cost is above \(L\), this is immediate. Otherwise take \(b\) equal to that largest cost in (1). Thus a substantial self return requires a cost near the full dyadic phase \(t\) whenever \(\nu\) and the displayed logarithmic correction are small relative to \(t\). This applies even when the return is split over arbitrarily many paths.
There is a stronger conclusion at fixed \(p\). Put
\(d=\operatorname{ord}_p(2)\). The [unit length bound](erdos1052-primitive-relays.md#several-paths-and-the-source-phase)
shows that a path of cost at most \(t+1\) actually has cost at
most \(d-1\). Whenever \(t+1-\nu\ge d-1\), apply (1) with
\(b=d-1\). The combined return from all paths costing at most
\(t+1\) has relative size at most
\[
 \frac{4(d-1)}{2^{t+2-\nu-d}\log_2 p}.
\]
Thus for fixed \(p\), any fixed positive fraction of the return
must use paths of cost at least \(t+2\) once \(t\) is large enough. In
fact a single path of cost \(C\le d-1\) requires \(u_C\le h_i\)
and \(h_i\log_2p<2CE_C\). Combining these and using \(e=2^tm\)
gives
\[
 2^t<\frac{2C\,2^{2(\nu+C-1)}}{\log_2p}\,m.
\]
At a fixed prime, if \(m=o(2^t)\), there are no pure self-return
paths of cost at most \(t+1\) once \(t\) is large.

More quantitatively, if \(1\le b\le L\) and \(b\le L-\log_2(8(t+1)/(\eta\log_2p))\), the paths of cost at most \(b\) supply at most \(\eta e/2\), so at least that much of a selected return of size \(\eta e\) must come through longer paths.

Let \(H_{\rm all}\) be the total self-return exponent of the origin group, allowing other kinds of paths as well, and let \(c_w\) be its dyadic cost. The [group abundance identity](erdos1052-compressed-suppliers.md#each-repeated-origin-strictly-loses-size) gives \(c_w<1+(e-H_{\rm all})\log_2p\), since its transfer has a factor \(p^{H_{\rm all}}\) and the group abundance is below two. The cost in (2) is at most \(c_w-1\), since the repeated origin costs at least one unit. Consequently whenever the selected pure paths give substantial return, the valuation supplied from outside the group must pay at least the resulting dyadic path cost in log units. In particular for \(t\) much larger than \(\nu+\log_2(t+1)+\log_2(1/\eta)\), this forces \(e-H_{\rm all}\gg t/\log_2p\).

This controls the self edges of a compressed tall-exponent cut when the selected paths are short and pure. The common integer argument uses \(Z_C^{E_C}\equiv-1\) at the root, with the same base \(p\) as in the terminal transfer. For a transfer to a different prime, that congruence need not hold for its receiving base. Paths with additional odd successor factors also do not share the coefficient \(2^C-1\) used here.

## Short paths without a phase restriction

A complementary bound applies as the base \(p\) grows, even if its
phase stays small. For \(p>13\), any collection of the same kind
of pure self-return paths satisfies, for every integer \(b\ge1\),
\[
 \frac{H_{\le b}}{e}
 \ll \min\left(1,\frac{b(100/81)^b}{\log_2 p}\right),
\]
now without requiring \(b\le L\). Here is a proof using the
[finite covering bound for pure paths](erdos1052-one-terminal-chain.md#a-covering-bound-for-the-pure-tails).

Write \(z=2^C p^h-A\) for the root of a path of total cost \(C\)
and terminal \(2^c p^h-1\). Its ordered list of costs, including
\(c\), specifies the odd integer \(A\) with \(0<A<2^C\).
At a fixed pair \((C,A)\), all these distinct roots divide
\[
 2^{2Ce}-A^{2e}.
\]
Indeed \(2^C p^h\equiv A\bmod z\) and \(p^{2e}\equiv1\bmod z\).
The product of the roots divides this positive integer, so
their combined returned exponent is at most \(2Ce/\log_2 p\).

It remains to count the possible cost words. Every vertex
exceeds \(13\) since the terminal exceeds \(p\). Its successor
has one odd base exceeding \(13\), so the vertex avoids
\(0,-1\) modulo each of \(7,11,13\). The covering matrix bounds
the summed weight \((81/100)^S\), for edge cost \(S\), over all
admissible words whose costs are in one class \(1\) or \(3\bmod4\).
The bound is uniform over the finitely many starting residues
modulo \(1001\). An unrestricted prime path can have at most
one initial even cost before its residue modulo three becomes
one. Afterward the transitions modulo five show that it has
at most two stretches in fixed classes \(1,3\bmod4\), with at
most two intervening edges: residue \(1\) can leave for \(2\),
then move to \(3\), where it stays. Residue \(4\) cannot occur
since the only odd factor of each successor exceeds five.
The exceptional costs and the initial terminal cost \(c\)
each have a finite total geometric weight. Multiplying the
bounds for the stretches and exceptional costs shows that
the weighted sum over all possible lists is finite, uniformly
in \(p\). Thus there are \(O((100/81)^b)\) possible lists of
total cost at most \(b\), and at most that many \((C,A)\).
Summing the common-integer bound proves the assertion.

In particular, at growing bases an appreciable pure self return
cannot consist solely of paths with maximum cost
\(b\le(1-\epsilon)\log_{100/81}\log_2 p\) for any fixed
\(0<\epsilon<1\). This estimate and (1) apply in different
ranges of \(p,t,b\).

## A resultant bound for a branching subtree

A separate argument allows branching and other odd receiving primes.
It bounds the return from one entire simple subtree rooted at a prime
\(z\mid p^e+1\). Take all simple descendants of \(z\), with total
dyadic cost \(C\), and assume their combined odd transfer into the
repeated columns is \(p^H D\), where \(p\nmid D\). Let \(u\mid e\)
be any integer dividing the valuation returned to \(p\) at each
individual row of the subtree, including zero valuations. Then
\[
 H\log p\ \le\ \frac{e}{u}\,C\log3
                    +\left(\frac{e}{u}-1\right)\log D .
 \tag{3}
\]
In particular, when \(D=1\), an entire branching subtree returning
at least \(\eta e\) to \(p\) has cost \(C\ge\eta u\log_3 p\).
The estimate with \(u=1\) requires no phase or congruence assumption.

For a simple vertex \(v\), let \(c_v\) be its dyadic cost and write
\(D_v p^{u h_v}\) for its repeated-prime transfer. Using the simple
children \(w\) of each vertex, recursively form the integer polynomial
\[
 F_v(X)=2^{c_v}D_v X^{h_v}\prod_w F_w(X)-1.
\]
At \(X=p^u\) it gives the value of the vertex. If \(F\) denotes the
root polynomial, its resultant with \(X^{e/u}+1\) is a nonzero
integer divisible by \(z\). For completeness, this resultant is the
determinant of multiplication by \(F\) on
\(\mathbb Z[X]/(X^{e/u}+1)\). Modulo \(z\), evaluation at \(p^u\)
is defined and sends \(F\) to zero. The multiplication map therefore
has a proper image modulo \(z\), so its determinant is divisible
by \(z\). Over the complex numbers the determinant is the product
of \(F(\omega)\) over the roots \(\omega^{e/u}=-1\).
Each \(F(\omega)\) is \(-1\) plus twice an algebraic integer, so
cannot be zero.

For every such \(\omega\), use \(|\omega|=1\) and
\[
 |F_v(\omega)|
 \le (2^{c_v}+1)D_v\prod_w M_w
 \quad\text{if } M_w\ge\max(1,|F_w(\omega)|).
\]
Since \(2^{c_v}+1\le3^{c_v}\), induction gives
\(|F(\omega)|\le 3^C D\). Thus
\(\log z\le(e/u)(C\log3+\log D)\).
On the other hand, cancellation within the subtree gives
\[
 z\prod_{v}\left(1+\frac1v\right)=2^C p^H D .
\]
The product of abundances is less than two since it uses only odd
simple rows of the whole solution. Also \(C\ge1\). Hence
\(z\ge p^H D\), proving (3).

If several distinct simple roots have the same polynomial \(F\) and
the same \(u\), the same determinant is divisible by their product.
This gives (3) for a single rooted subtree and an aggregate bound
for sets that share the polynomial. It leaves open how to combine
arbitrarily many branching subtrees with different polynomials.

For a further aggregate variant, take \(D=1\) for every selected
branching subtree and assume a common divisor \(u\mid e\) of
the returned valuations at every row. Put \(E=e/u\). If the
dyadic cost of each selected subtree is at most \(b\), then
\[
 \frac{\sum H}{e}\ \le\
 \min\left(1,\frac{2b(1+8E)^b\log 3}{u\log p}\right).
\]
In fact the polynomial class modulo \(X^E+1\) is specified
by the rooted tree, its positive dyadic costs \(c_v\), and
the labels \(h_v\bmod2E\), since \(X^{2E}\equiv1\) in that
quotient. For \(N\) vertices and total cost \(C\), there are
at most \(4^{N-1}\) rooted ordered trees, by encoding their
contours as words of length \(2(N-1)\) with two symbols.
There are \(\binom{C-1}{N-1}\) cost assignments and at most
\((2E)^N\) label assignments. Summing over \(N\) gives the
bound \(2E(1+8E)^{C-1}\le(1+8E)^C\) for the number of
classes. At a fixed class, the determinant used in (3) is
common to all distinct roots and their total \(H\log p\)
is at most \(EC\log3\). Summing this bound through \(C=b\)
proves the inequality. A common \(u\) is essential for this
estimate to be small when the number of subtree shapes grows.
