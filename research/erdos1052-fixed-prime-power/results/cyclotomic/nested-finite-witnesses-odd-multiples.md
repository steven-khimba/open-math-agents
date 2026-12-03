# Odd-multiple exclusion for fixed-core witnesses

Fix an odd prime power \(q^e\) in the H2 balance. **Two distinct
witness exponents cannot have an odd integral quotient.** Hence
at each fixed \(v_2(a)\), the odd parts of the witness exponents
form a primitive set, meaning none divides another. Throughout
this proof a witness can be any finite balance at \(a\ge5\). In
particular the argument uses no lower bound on the number of
ordinary vertices. It first reduces a hypothetical pair to a
prime multiplier and then excludes that multiplier at each binary
height.

## The larger forest contains the smaller forest

Every ordinary prime appears once on the right of the balance,
so it has a unique supplier among the two seed shifts and the
ordinary shifts. The roots are exactly the ordinary prime divisors of
\((2^a+1)(q^e+1)\). Their supplier subtrees are determined by
factoring each root's shift, ignoring 2 and the fixed core prime
\(q\), and repeating at each smaller ordinary child.

Since \(2^a+1\mid 2^b+1\), every ordinary root at \(a\) is a root
at \(b\). Their unchanged subtrees form whole components of the
larger forest. Write \(w_a=v_q(2^a+1)\) and \(w_b=v_q(2^b+1)\).
The first seed divisibility gives \(w_a\le w_b\). The ordinary
subtrees at exponent \(i\) supply exactly \(e-w_i\) copies of
\(q\), so containment gives the reverse inequality. Hence
\(w_a=w_b\) and the additional forest is charge-free.
Also \(\gcd(m,2^a+1)=1\). Any prime common to \(m\) and
\(2^a+1\) would have a higher valuation in \(2^b+1\) by
lifting the exponent. For \(q\) this contradicts \(w_a=w_b\),
and for any other odd prime it contradicts the unique ordinary
supplies. In particular \(a\equiv2\pmod4\) excludes \(b=5a\).

Put \(X=2^a\). The additional forest's exact root product and
gain are
\[
 Q=\frac{X^m+1}{X+1},\qquad
 G=\frac{1+X^{-1}}{1+X^{-m}}.
\]
The sum of its dyadic shift valuations is \(B=b-a\), by
subtracting the dyadic identities of the two witnesses.

## A forced new Mersenne leaf

Each new label \(p\) has gain greater than one and hence
\(1+1/p\le G<1+X^{-1}\), so \(p>X\). All leaves of the
additional forest are Mersenne primes \(2^k-1\) with distinct
odd prime exponents \(k\). Along an upward path from \(p\), the
next label is at least \(2p-1\). Telescoping along this slowest
path bounds the gain by \((p+1)/(p-1)\). Covering the forest
by the paths from all its leaves, allowing overlaps, gives
\[
   \log G\le\sum_k\frac{2}{2^k-2}.
\]
If the leaf with exponent \(a+1\) is absent, every exponent is
at least \(a+2\). Summing over the odd exponents gives at most
\((2/3)X^{-1}/(1-2^{-a-1})\), below \((31/32)X^{-1}\) for
\(a\ge5\). In contrast
\[
  \log G\ge X^{-1}-\tfrac12 X^{-2}-X^{-3}>(31/32)X^{-1}.
\]
Thus \(2^{a+1}-1\) is a new leaf, forcing \(a\) even.

## The first new supplier is forced

All new leaves are 1 modulo 3. Every new parent has its children
among new vertices, and its shift has no charge. Inductively its
dyadic shift exponent must be odd, since an even exponent would
make the parent divisible by 3. It too is 1 modulo 3. Therefore
the first parent of the required leaf \(p=2X-1\), if present and
different from \(2p-1\), is at least \(8p-1\). Indeed any side
child is also larger than \(X\). The logarithmic gain along the
path from \(p\) is then at most \(1/(2X-1)+2/(16X-10)\).
The other leaves have exponents at least \(a+3\), so all their
paths contribute at most \(X^{-1}/[3(1-1/(4X))]\). Together the
bounds are below \((31/32)X^{-1}\) at \(X\ge64\), since the
coefficient of \(X^{-1}\) is decreasing in \(X\).
Thus \(2^{a+2}-3\) must be prime. Its divisor 11 when
\(a\equiv6\pmod {10}\) excludes that progression.

If \(3\mid a\), exponent \(a+3\) is also unavailable. If the
second parent on the path from \(p\) is missing or is nonunit,
the path contributes at most
\(1/(2X-1)+1/(4X-3)+2/(32X-26)\). The other leaves contribute
at most \(X^{-1}/[12(1-1/(16X))]\) by starting at exponent
\(a+5\). This total is also below \((31/32)X^{-1}\) at
\(X\ge64\). The second parent must therefore be \(4p-3\).
At \(a\equiv6\pmod {12}\), the leaf \(p\) is 2 modulo 5,
and the two unit steps lead to 3 and then 0 modulo 5.
Thus this progression is also excluded.

## One new leaf is impossible

With a single leaf the additional forest would be a unary path.
Its leaf would be \(p_0=2^{a+1}-1\). Let \(b_1,\ldots,b_h\)
be the shift exponents along the path from the leaf, so each
step has the form \(p\mapsto2^{b_i}p-1\). Put
\(S=B-(a+1)\), the sum of those exponents. The deficit of the
terminal label below \(2^B\) is
\[
 \Delta=2^S+\sum_{i=1}^{h}2^{b_{i+1}+\cdots+b_h}.
\]
All powers here have distinct exponents. On the other hand,
the exact quotient \(Q\) and odd \(m\) give
\[
 \Delta=2^B-Q=\frac{X^{m-1}-1}{X+1}
  =(X-1)(1+X^2+\cdots+X^{m-3}).
\]
Its highest block consists of \(a\) consecutive ones, starting
at bit \(S\) and running down to bit \(S-a+1\). Consequently
the first \(a-1\) gaps in the path all have exponent one.
Their labels are \(p_j=1+2^{j+1}(2^a-1)\) for \(0\le j\le a-1\).

If \(a\) is not a power of 2, put \(d=2^{v_2(a)}\), so that
\(a\ge3d\). Modulo \(2^d+1\), the label \(p_j\) is
\(1-2^{j+2}\). Thus \(p_{2d-2}\) is divisible by \(2^d+1\)
and is strictly larger. If \(a=2^t\) and \(t\) is odd, then
\(a+1\) is divisible by 3, making \(p_0\) composite. If \(a=2^t\)
and \(t\) is even, then \(a\ge16\) and \(a\equiv4\pmod {12}\).
It follows that \(p_4\equiv1+32(16-1)\equiv0\pmod {13}\),
again a proper divisor. This excludes every one-leaf case.
[Lean check of the unary path exclusion](NestedWitnessRungs.lean)

Finally, two distinct new leaves cost at least \((a+1)+(a+3)\)
dyadic bits. At \(b=3a\), the entire additional forest has only
\(2a\) bits, which is impossible.

## The second new Mersenne leaf is close

In any surviving odd-multiple pair, let \(j_*\) be the index of
a composite unit rung exhibited above. For \(a\) even and not a
power of 2, take \(j_*=2\cdot2^{v_2(a)}-2\). For a surviving
power of 2, its exponent has to be even, and \(j_*=4\) works.
In both cases \(j_*\le a-3\). Then some additional leaf has
Mersenne exponent \(k<a+j_*+3\), besides the required leaf
with exponent \(a+1\). In particular when \(v_2(a)=1\), or
when \(a\) is a power of 2, both \(2^{a+1}-1\) and
\(2^{a+3}-1\) must be prime. For a surviving power of 2 the
other possibility \(a+5\) is divisible by 3.

For \(v_2(a)=1\), the primality of both exponents forces
\(a\equiv10\pmod {12}\). If \(a=2^t\), primality of \(a+1\)
forces \(t=2^s\). For odd \(s\), the second exponent \(a+3\)
is divisible by 7 since \(t\equiv2\pmod3\). Hence in this case
\(t\) must be a power of 4.

To prove the bound, suppose every other leaf exponent is at
least \(a+j_*+3\). After \(j<j_*\) initial unit steps, the
path has reached \(p_j=1+2^{j+1}(X-1)\). Its gain up to that
point is \(X(1-1/p_j)/(X-1)\) by telescoping. If the next
step is absent or nonunit, any next label is at least
\(8p_j-1\), as the charge-free shifts have odd dyadic valuation.
The rest of the path contributes logarithmic gain at most
\(2/(8p_j-2)\). Its entire path therefore contributes at most
\[
   \log\frac{X}{X-1}-\frac{2}{3p_j}
  \le \log\frac{X}{X-1}-\frac{2^{-j}}{3X}.
\]
The other leaf paths start at exponents at least \(a+j+4\).
Summing the odd exponents bounds their total logarithmic gain
by \(2^{-j}/(5X)\), using \(X\ge64\). Altogether the loss
from \(\log(X/(X-1))\) is at least \(2\cdot2^{-j}/(15X)\).
Since \(a-j\ge4\), this exceeds \(2/X^2\). But the required
gain satisfies
\[
 \log\frac{X}{X-1}-\log G
   =-\log(1-X^{-2})+\log(1+X^{-m})<2X^{-2}.
\]
The next step must therefore be unit. Iterating reaches the
composite rung \(p_{j_*}\), a contradiction.

## Prime-power restriction for nested exponents

Every odd prime dividing \(a\) also divides \(m\). To prove this,
write \(a=da'\) for an odd divisor \(d>1\) of \(a\) coprime to \(m\),
put \(Y=2^{a'}\), and define
\(g(Z)=(Z^m+1)/(Z+1)\). Each complex root of \(g\) has an even
order dividing \(2m\) and greater than 2. Raising to the \(d\)-th
power preserves that order. Since \(g\) is monic with simple roots,
\(g(Z)\mid g(Z^d)\) in \(\mathbb Z[Z]\). Thus \(g(Y)>1\) divides
the additional root product \(Q=g(X)\).

Any divisor \(D>1\) of \(Q\) picks out whole components of the
additional forest, because its roots are distinct primes. Those
components have gain \(2^k/D\) for an integer \(k\), by cancellation
of every ordinary nonroot and the absence of charge. Their gain
lies between 1 and \(G<2\), so \(2^k\) is the smallest power of 2
greater than \(D\). For \(D=g(Y)\) that power is \(Y^{m-1}\), since
\(Y^{m-1}/2<g(Y)<Y^{m-1}\). Consequently their gain equals
\((1+Y^{-1})/(1+Y^{-m})\). This exceeds \(1+1/(2Y)\) for \(Y\ge2\)
and \(m\ge3\), and \(1+1/(2Y)>1+X^{-1}\) since \(X=Y^d\) and
\(d\ge3\). This exceeds the gain of the entire additional forest.

There is a witness at every intermediate exponent \(ar\) with
\(r\mid m\). Indeed, the divisor \(D=(X^r+1)/(X+1)\) of \(Q\) for
\(r>1\) again picks out whole components. Since the smallest power
of 2 above \(D\) is \(X^{r-1}\), their shifts supply exactly
\(a(r-1)\) binary factors and no charge. Adjoining those components
to the smaller witness multiplies its binary seed by \(D\), so the
same supply identities give the balance at \(ar\). In particular
\(3\nmid m\) by the tripling exclusion, and hence \(3\nmid a\).
If two distinct primes \(\ell,p\) divided \(m\), the intermediate
exponents \(a\ell\) and \(a\ell p\) would both be witnesses. The
prime-support result applied to that pair would require \(\ell\mid p\).
It follows that \(m\) is a power of one prime \(\ell\ge5\), and the
same result at \(a,am\) gives \(a=2^t\ell^j\).

There is a bound on the number of intermediate steps. For each
\(0\le i<k\), the next witness forces \(a\ell^i+1\) to be prime.
If \(\ell\ne a+1\), let \(h\) be the multiplicative order of \(\ell\)
modulo the prime \(a+1\). Then \(a\ell^h+1\) is a proper multiple
of \(a+1\), so \(k\le h\le a\). If \(\ell=a+1\) and \(k\ge2\),
use the prime \(a\ell+1\) and start at the first intermediate
exponent instead. Its order bound gives \(k\le 1+a\ell\). In
particular, the witnesses for any fixed core have no infinite
ascending chain in which every quotient is odd. A witness exponent
with a nontrivial odd part has at most \(a\) proper odd multiples
that are witnesses, since all such multiples must use the same prime.

The number \(L\) of new leaves satisfies \(2\le L\le m-3\).
The dyadic budget already gives \(L\le m-2\), since each leaf
consumes at least \(a+1\) bits and the entire forest consumes
\((m-1)a\). To exclude equality, write every leaf as the value
of \(2^s T-1\) at \(T=X\), with \(s\ge1\). Build a polynomial
for each parent by multiplying its child polynomials by its
dyadic shift factor and subtracting one. The product \(P(T)\)
of the root polynomials has degree \(L\) and leading coefficient
\(2^{(m-1-L)a}\). Its constant term is odd and has sign
\((-1)^L\). To see the sign, the parent multiplier is at least
2, and subtracting 1 preserves the sign of the preceding
nonzero product. For every subtree the absolute constant term
is strictly smaller than the leading coefficient. In a subtree
containing a fixed leaf with \(s\ge3\), the absolute constant
term is at most half the leading coefficient minus one. This
holds at that leaf and propagates through a parent, since the
other children have absolute constant term at most their leading
coefficient and the parent multiplier is at least 2. Such a leaf
exists because there are two distinct leaf exponents. The bound
therefore applies to \(P\) as well.

If \(L=m-2\), then \(L\) is odd and the leading coefficient is
\(X\). Thus \(-X/2<P(0)<0\). But \(P(X)=Q\equiv1\pmod X\),
so \(P(0)\equiv1\pmod X\), a contradiction.

For a pair at \(a,5a\), these restrictions force exactly two new
leaves and \(a=2^t5^j\), where \(t\ge2\) and \(j\ge0\). The
restriction \(t\ge2\) follows from the no-ramification condition above.

## Excluding all prime multipliers

By intermediate witness reconstruction, it suffices to exclude a
pair at \(a,a\ell\) for an odd prime \(\ell\). The previous
arguments reduce this to \(\ell\ge5\) and \(a=2^t\ell^j\),
\(t\ge1\). Its added forest is precisely a neutral prime-power
packet, with root product \((X^\ell+1)/(X+1)\) and parameter \(A=a\).

If \(t\ge2\), the analytic packet bounds exclude \(\ell=5\) by
the two-leaf argument, and exclude every \(\ell\ne3,5\) by the
linear mass bound for \(\gcd(A,15)=1\). Independently, the finite
residue check modulo 120 forces \(120\mid A\) for any such neutral
packet with \(4\mid A\), contradicting that \(a\) has at most one
odd prime divisor. The small exponents are included in that check.
[Two-leaf argument](neutral-prime-power-branching.md#no-neutral-packet-for-ell5) ·
[Coprime packet argument](neutral-coprime-fifteen.md) ·
[Residue check](neutral-packet-residue-check.py)

If \(t=1\), write \(a=2n\) with \(n\ge3\) odd. Define
\(L_\sigma(n)=2^n+1+\sigma 2^{(n+1)/2}\) for \(\sigma=\pm1\).
Their product is \(4^n+1\). Let \(s=1\) for \(\ell\equiv1,7\pmod8\)
and \(s=-1\) for \(\ell\equiv3,5\pmod8\). Modulo \(L_\sigma(n)\),
put \(z=2^n\), so \(z^2=-1\) and \(2^{(n+1)/2}=-\sigma(z+1)\).
The identity \(z^\ell+1=s(z+1)z^{(\ell-1)/2}\) follows by testing
the four odd residue classes modulo 8. Therefore
\(L_\sigma(n)\mid L_{\sigma s}(n\ell)\). In particular the quotient
\(D=L_{-s}(n\ell)/L_-(n)\) divides the new root product, since the
two integral quotients multiply to \((4^{n\ell}+1)/(4^n+1)\).

Put \(Y=2^{(n-1)/2}\), \(Y'=2^{(n\ell-1)/2}\), and define
\(c_\sigma(V)=1+\sigma/V+1/(2V^2)\). Then
\[
  \frac{D}{2^{n(\ell-1)}}=\frac{c_{-s}(Y')}{c_-(Y)}\in (1,109/64].
\]
The lower bound holds because \(c_-(V)\) increases for \(V>1\)
and \(Y'>Y\). For the upper bound \(Y\ge2\), \(Y'\ge16\) give
\(c_-(Y)\ge5/8\) and \(c_{-s}(Y')\le545/512\).
The entire added forest has gain less than \(1+X^{-1}\le65/64\).
Yet the components picked out by \(D\) have gain equal to the smallest
power of two above \(D\), divided by \(D\). The normalization above
makes this gain at least \(128/109>65/64\), a contradiction.

To replay only the residue check used here, run
`python3 neutral-packet-residue-check.py --mod120-only`.

## Contracting one witness at an odd divisor

Suppose there is a witness at \(b\) and \(a\ge5\) properly divides
\(b\) with odd quotient. Keep the root components supplied by \(q^e+1\)
and the roots dividing \(2^a+1\). If the discarded components
supply no \(q\), and \(v_q(2^a+1)=v_q(2^b+1)\), then their root
product is \(D=(2^b+1)/(2^a+1)\). Their gain is strictly between
1 and 2, because the whole ordinary forest has gain less than 2.
Hence their gain is \(2^{b-a}/D\), since \(2^{b-a}\) is the smallest
power of two above \(D\). Removing these components takes away
exactly \(b-a\) binary factors and no charge, giving a balance at
\(a\), which the exclusion forbids. As a result at least one unit
of effective charge must lie outside the retained components and
the retained binary seed valuation. This has a formulation in terms
of the multiplicative orders of the charged roots.
[Charged root order formula](charged-seed-order-lcm.md)

## A uniform sparsity consequence

For any fixed odd prime-power core, let \(\mathcal A\) be its set
of H2 witness exponents. The sum
\[
       \sum_{a\in\mathcal A}\frac1{a\log a}
\]
has an absolute upper bound independent of the core. The exponents
that are powers of 2 give a convergent sum. For the other exponents,
fix \(t=v_2(a)\). The odd parts \(a/2^t>1\) form a primitive set by
the exclusion just proved. The primitive-set bound therefore controls
this part by an absolute constant times \(2^{-t}\). Summing over
\(t\) proves the claim.
[Erdős's primitive-set bound and Lichtman's refinement](https://arxiv.org/abs/2202.02384)
