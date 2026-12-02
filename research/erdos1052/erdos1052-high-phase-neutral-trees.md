# High dyadic phases and cost-one branches

At a simple seed root \(r\), a cut can be placed according to the **sum** of dyadic costs from the root, rather than the largest individual cost. This gives a dichotomy for arbitrary branching. If the truncated root is not one, the retained rows must pay a quantitative cost. If the truncated root is one, its retained rows are uncharged, have cost one, and have even numbers of cut children. For forests of this second type with Mersenne terminals and no unary internal vertices, a separate estimate forces the complementary seed factor to be cubic in the smallest terminal scale.

## Cutting at accumulated dyadic cost

The row equation is \(p_v=2^{c_v}m_v\prod_w p_w-1\), with \(m_v\) the odd repeated output. For a threshold \(h>0\), cut before the first vertex on each path whose accumulated cost, including its own, is at least \(h\). Give every cut vertex value \(-1\). A change at a cut vertex is divisible by \(2^{c_v}\); propagation to the root supplies the factors \(2^{c_u}\) of its retained ancestors. Thus the truncated root \(r_h\) satisfies \(r_h\equiv r\bmod2^h\). This holds for simultaneous cuts by replacing the subtrees one at a time.

If the root is retained, \(r_h=1\) precisely when all retained vertices have cost one, all their \(m_v\) equal one, and each has an even number of cut children. Indeed an evaluated retained row is odd and cannot equal \(-1\). It equals \(1\) only if its cost is one, its multiplier is one, and its evaluated children have product one. Each child then has absolute value one, and the negative children are exactly the cut ones. Induction gives the converse.

If \(h\le v_2(r-1)\) and \(r_h\ne1\), let \(N\) and \(C\) be the number and total cost of retained vertices. Applying \(|2^{c_v}m_v\prod_w p_w-1|\le 2^{c_v+1}m_v\prod_w|p_w|\) to the substituted values gives
\[
 2^h\le |r_h-1|\le (D+1)2^{C+N},
 \qquad h\le C+N+\lfloor\log_2(D+1)\rfloor.
\]
Here \(D\) bounds the product of multipliers, by the binary transfer identity. If the root itself is cut, this calculation has no retained rows and \(r_h=-1\).

When \(r_h=1\), write \(z_w=p_w+1\) at the cut vertices. For a nonempty cut subset \(J\), let \(U(J)\) be the union of the retained vertices lying strictly above those cut vertices. Expanding the row equations gives the exact polynomial
\[
 r=1+\sum_{\varnothing\ne J}(-1)^{|J|}2^{|U(J)|}\prod_{w\in J}z_w.
\]
At a vertex the cut factors are \(-1+z_w=-(1-z_w)\), with an even number of minus signs by the criterion above. The coefficient therefore receives one factor two per retained ancestor in the union, even if several marked terms share that ancestor. In particular a singleton at depth \(d_w\) has term \(-2^{d_w}z_w\). If one cut vertex uniquely minimizes \(c_w+d_w\), the root has exactly that phase: every nonlinear term contains a singleton's ancestry and at least one additional positive cost.

## A bound for the complementary seed factor

Choose a nonempty collection of pure binary components, each with a nonterminal root. Assume every internal vertex has cost one and at least two children, and each has an even number of terminal children. The terminal primes are distinct Mersenne primes \(2^{c_i}-1\), with odd exponents \(c_i\). Write
\[
 \tau=\min_i c_i\ge5,\qquad
 P=\prod_{\text{chosen roots}}r,\qquad C=\sum_{\text{chosen rows}}c_v,
 \qquad Q=(2^a+1)/P,\qquad b=a-C.
\]
No restriction is imposed on the components contributing to \(Q\). Then
\[
 b\ge3\tau-1.
\]
If every chosen component is a star, with its terminals immediately below the root, the bound is \(b\ge3\tau+3\). In both cases \(Q>2^b\).

### Abundance to second order

Set \(\epsilon=2^{-\tau}\), \(u_i=2^{-c_i}\), \(x=\sum_i u_i\) and \(A=2^C/P\). Distinct odd exponents give \(x\le4\epsilon/3\) and \(\sum_i u_i^2\le16\epsilon^2/15\). We use
\[
 A=1+x+E,\qquad \epsilon^2+\epsilon^3\le E<\tfrac74\epsilon^2.
\tag{1}
\]
To see this, for an internal vertex \(v\) let \(C_v\) be its subtree cost and \(y_v=2^{-C_v}\). Normalize each subtree root by its own cost. The normalized value satisfies \(w_v=\prod_{w\text{ child}}w_w-y_v\), and the terminal value is \(1-u_i\). Pick two leaves from different child subtrees at each internal vertex. Their lowest common ancestor identifies that vertex, so these unordered pairs are distinct. As \(y_v\le u_i u_j/2\) for the chosen pair,
\[
 Y=\sum_v y_v\le\tfrac12\sum_{i<j}u_i u_j\le\tfrac8{45}\epsilon^2.
\]
The last inequality uses the full geometric sequence \(\epsilon,\epsilon/4,\ldots\), which maximizes the pair sum. By induction the product of normalized values below any internal vertex is at least \(1-x-Y\). Hence, writing \(B=\prod_i(1-u_i)^{-1}\), we have \(A=B\prod_v(1-z_v)^{-1}\) with \(z_v=y_v/\prod_{w\text{ child}}w_w\) and \(\sum z_v\le(21/20)Y\). Since \(B\le24/23\), it follows that \(A-B<\epsilon^2/5\).

In the expansion of \(B\), the quadratic term is \((x^2+\sum u_i^2)/2\le64\epsilon^2/45\). The terms of degree at least three sum to at most \(x^3/(1-x)<\epsilon^2/12\). The factor at the smallest exponent contributes \(\epsilon^2+\epsilon^3\) by itself. These bounds prove (1).

### Reconciling the two expansions

Setting all terminal values to \(-1\) gives one at every internal vertex. The cut expansion with those terminals gives \(P\equiv1\bmod 2^{\tau+1}\). Since \(C\ge2\tau+3\) and \(Q=2^b A(1+2^{-a})\), we have \(b\ge0\) and \(Q\equiv1\bmod2^{\tau+1}\). For the first assertion use \(a\ge1\), \(A<4/3\) and \(Q\ge1\). The second follows by inverting \(P\) modulo \(2^{\tau+1}\).

The difference \(Q-2^b\) is strictly between \(2^{b-\tau}\) and \((3/2)2^{b-\tau}\), by (1) and \(a\ge b+2\tau+3\). If \(b\le\tau\), this puts \(Q\) strictly between 1 and \(2^{\tau+1}+1\). If \(\tau+1\le b\le2\tau\), it puts \(Q-2^b\) strictly between 1 and \(2^{\tau+1}\). Both conclusions contradict the residue, so \(b\ge2\tau+1\).

Write \(s_j=1\) if \(\tau+2j\) occurs as a terminal exponent and zero otherwise. The integer \(X=(Q-2^b-1)/2^{\tau+1}\) has the form
\[
 X=L+\eta,\qquad L=2^{b-2\tau-1}\sum_{j\ge0}s_j4^{-j},
\qquad
 2^{b-3\tau-1}(1+\epsilon)-\epsilon/2\le\eta<\tfrac{11}6\,2^{b-3\tau-1}.
\tag{2}
\]
This follows from (1), with the seed correction \(A2^{-a}\) absorbed by increasing \(7/4\) to \(11/6\). The fractional part of \(L\) is at most \(2/3\), since its base-four digits are zero or one before multiplication by the power of two. For \(b\le3\tau-2\), (2) gives \(0<\eta<1/3\), so \(X\) is strictly between successive integers. This proves the bound for arbitrary depth.

The polynomial expansion also gives \(Q\equiv1+\sum_i 2^{c_i+d_i}\bmod2^{2\tau+2}\), where \(d_i\) is the leaf depth in its component. Every term with two leaf exponents has valuation at least \(2\tau+3\), since the exponents are distinct and odd. The square of the linear term also vanishes at this precision when we invert \(P\).

For stars, every \(d_i=1\), so this gives the stronger digit restriction
\[
 X\equiv\sum_{2j<\tau+1}s_j4^j\pmod{2^{\tau+1}}.
\tag{3}
\]
In each of the cases below \(b\ge2\tau+2\), so the subtracted power \(2^b\) does not affect (3).

- At \(b=3\tau-1\) and \(b=3\tau+1\), the integer part of \(L\) uses only odd bit positions, and its leading bit lies below the modulus in (3). The excess of \(X\) over that integer part is positive and less than \(5/2\). Since \(X\) is odd, the excess must be one. Adding one to the even integer part leaves its odd-position leading bit intact, contrary to (3).
- At \(b=3\tau\), put \(k=(\tau-1)/2\). Then \(\lfloor L\rfloor=\sum_{j=0}^k s_j4^{k-j}\), and (2) makes \(X=\lfloor L\rfloor+1\). The units digit in (3) forces \(s_k=0\), while the leading digit forces \(s_k=s_0=1\).
- At \(b=3\tau+2\), (2) puts the excess over \(\lfloor L\rfloor\) strictly between two and four, using the fractional bound \(1/3\) for this even shift. Adding three to a units digit zero or one cannot yield the units digit one in (3).

This gives \(b\ge3\tau+3\) for stars.

## Application to growing powers of two

For \(t=v_2(a)\ge4\), every seed prime is \(1\bmod2^{t+2}\), by the dyadic part of its order and the quadratic character of 2. A pure star therefore has an even number of terminals: each Mersenne prime is \(-1\bmod4\), while \((r+1)/2\equiv1\bmod4\). Its smallest terminal exponent gives the unique least singleton phase, so it is at least \(t+1\); in particular the star cannot contain 3. For any nonempty collection of such stars the complementary seed factor exceeds \(64\cdot2^{3t}\), independently of the size and shape of that complement. When \(a=2^t\) this is \(64a^3\).

If the direct repeated seed part is one, there is just one charged root, and all other seed roots lie in pure stars, take all those stars as the selected collection. The charged root \(q\) is the complementary factor and has exact phase \(v_2(q-1)=\tau+1\), since the star containing the smallest terminal has that phase uniquely. It must also supply 3 at its root, since the seed product is \(2\bmod3\) and no pure star supplies 3. The [low-cost prefix bound](erdos1052-high-phase-low-cost-prefix.md) then applies with threshold \(\tau\), using \((q+1)/2\equiv1\bmod2^\tau\).

In this configuration at \(a=2^t\), the simple abundance of the charged component lies strictly between \(W-2/a\) and \(W\), where \(W\) is the dyadic mantissa of the binary transfer. Indeed the full simple abundance is \(W/(1+2^{-a})\), and the star abundance exceeds one by less than \(3/(4a)\). Any fixed-width gap immediately below \(W\) for a single charged tree would now give a bound for this branch. The current estimate leaves arbitrarily large charged trees.

If 3 is simple, delete only \(q\) and its terminal child 3, keeping the other branches and the stars. Their abundance is \(C_3/((1+2^{-a})(1+1/q))\), where \(C_3=3W/4\). Thus an independently certified gap \([C_3-\delta,C_3)\) for forests omitting 3 and allowing the given transfer forces \(C_3(2^{-a}+1/(64a^3))>\delta\). In this shape the exponent bound from such a gap grows at most as \(\delta^{-1/3}\).

## Proth divisors exclude a single charged root with pure stars

For a prime \(p=1+k2^N\), with \(k\) odd and \(N=v_2(p-1)\), the Proth condition is \(k<2^N\), so \(p<1+2^{2N}\). In a pure star at high phase, \(N=\tau+1\) and the two smallest terminals have exponents at least \(\tau,\tau+2\). Hence
\[
 p\ge2(2^\tau-1)(2^{\tau+2}-1)-1>1+2^{2N}.
\]
A pure star root cannot be Proth. This uses only the local shape and the high-phase condition on the root.

If the seed is composite, the direct repeated seed part is one, and there is a single charged root with all other roots in pure stars, then there is at least one star. At the charged root the exact phase is again \(N=\tau+1\), now using the minimum terminal exponent of all the stars. The cubic bound gives \(q>2^{3N}\), so the charged root cannot be Proth either. Consequently a proper Proth prime divisor of \(2^{2^t}+1\) excludes this configuration at \(a=2^t\). The direct-seed hypothesis is automatic at fixed \(D\) once \(2^{t+2}>D-1\), since the direct part divides \(D\) and is \(1\bmod2^{t+2}\). More generally, if all uncharged roots are pure stars, the number of such divisors is a lower bound for the number of charged roots whenever there is no direct repeated seed factor.

For example, the replay verifies \(5\cdot2^{75}+1\) as a proper Proth divisor of \(2^{2^{73}}+1\), so it excludes the single charged root with pure stars at \(a=2^{73}\) under the direct-seed hypothesis. The [Fermat certificate](erdos1052-fermat-transfer-support.gp) verifies a proper Proth divisor at 113 stages, including distinct triples at stages 12 and 287 and distinct pairs at stages 30, 36, 52, 251 and 284.

The same obstruction applies to the cost-one branching trees of the complement theorem when their least weighted terminal costs are unique. In a tree of height \(L\), let \(N\) be the root phase. It satisfies \(N\le\tau+L\) by the unique least term, using this tree's smallest exponent \(\tau\). A path of length \(L\) forces at least \(L+1\) distinct terminals and \(L\) internal costs, so the tree cost is at least \((L+1)\tau+L(L+2)\ge2N+1\). Its abundance is below \(4/3\), giving a root greater than \(1+2^{2N}\).

For a selected collection with maximum height \(L\), suppose the least weighted terminal cost is also unique across the collection. Then the complementary factor has exact phase \(N\le\tau+L\) with the collection's smallest exponent \(\tau\). This follows by inverting the root product modulo \(2^{N+1}\), since \(a\ge C>N\). If \(\tau\ge2L+2\), then \(b\ge3\tau-1\ge2N+1\), so a prime complement cannot be Proth. At heights at most two, all weighted costs are distinct automatically, because the terminal exponents are distinct odd integers and depths differ by at most one. For \(a=2^t\) with \(t\ge6\), the root phase bound then gives \(\tau\ge t\), so the Proth obstruction applies also to this deeper collection.

The [exact replay](erdos1052-high-phase-pure-root-replay.py) checks the abundance and complement calculations on seeded forests of both shapes, including nested branches.
