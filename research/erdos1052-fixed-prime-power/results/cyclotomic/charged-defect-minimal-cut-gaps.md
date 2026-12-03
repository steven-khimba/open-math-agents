# Separation of one-bit tails in a dyadic 3-charge lane

Let an infinite ordinary supplier forest for the repeated prime 3
have gain \(R=3^J/2^D\) and total charge \(W<J\). Each ordinary
prime occurs once and has at most one supplier. A vertex is charged
when its shift \(p+1\) is divisible by 3. Put \(c=J-W\ge1\).
Take downward-closed finite cuts after all charged vertices and all
their existing immediate suppliers have been included. This is a
finite requirement because the total charge is finite.

For a cut \(F\), let \(S\) be its dyadic valuation sum and \(P_F\) its
terminal prime product. Call the cut minimal if its tail gain is
\(1+2^{-s}\) for an integer \(s\). The cut identity gives the tail
as \(3^cP_F/2^{S+D}\), with odd numerator. Thus minimality is
equivalent to
\[
  s=S+D,\qquad 3^cP_F=2^s+1.
\]
Every such \(s\) is odd, and \(v_3(s)=c-1\), by lifting the exponent
and using \(3\nmid P_F\).

Consider nested minimal cuts \(F\subsetneq F'\) with exponents
\(s<s'\). Write \(\Delta=s'-s\) and \(g=\gcd(s,s')\).

- If \(c\ge2\), then \(s'\ge2s\).
- If \(c=1\) and \(s'<2s\), then
  \[
    s'=\ell^m,\quad g=\ell^{m-1},\quad
    m\ge2,\quad \ell\equiv1\bmod3
  \]
  for an odd prime \(\ell\). The new vertices form a single upward
  path, with at least one original terminal attached strictly after
  its first vertex.
- In the \(c=1\) case two successive short transitions are impossible.
  In particular, three increasingly nested late minimal cuts cannot
  all have exponents in \([s,2s)\).

The statements allow arbitrarily many ordinary leaves and arbitrary
branching at either cut. They concern tails of the exact one-bit form.

## One spine between close cuts

The gain of all newly included vertices equals
\((1+2^{-s})/(1+2^{-s'})\), which is strictly below \(1+2^{-s}\).
As all individual gains exceed one, every newly included prime
\(p\) exceeds \(2^s\).

Call a new vertex bottommost if none of its ordinary children is
new. All its ordinary children are roots of the old cut. Different
bottommost vertices have disjoint ordinary child sets, because
suppliers are unique. If there are \(k\) bottommost new vertices
and they have dyadic valuations \(b_1,\ldots,b_k\), their shifts
therefore satisfy
\[
 2^{ks}<\prod_{\text{bottommost }p}(p+1)
      \le 2^{b_1+\cdots+b_k}P_F
      \le 2^\Delta(2^s+1)/3^c.
\]
For \(s'<2s\), the right side is below \(2^{2s}\), so there is only
one bottommost vertex. Every new vertex can be reached upward from
one of the bottommost vertices by following suppliers. Supplier
uniqueness now makes the new vertices a single upward path.

## The prime quotient

An old terminal is still terminal in \(F'\) exactly when its prime
occurs in both products \(P_F,P_{F'}\). A previously used supplier
cannot be undone. Their common terminal product is consequently
\[
 \gcd(P_F,P_{F'})=(2^g+1)/3^c.
\]
Here \(s,s'\) are odd, so the standard gcd identity for \(2^n+1\)
gives the equality. The strip of \(3^c\) is exact at both cuts.

The sole new terminal prime must therefore be
\[
 r'=\frac{2^{s'}+1}{2^g+1}
    =\prod_{\substack{d\mid s'\\d\nmid g}}\Phi_{2d}(2).
\]
Every factor on the right exceeds one. For example, each conjugate
\(2-\zeta\) in the cyclotomic product has absolute value greater than
one, since a primitive root of even order is distinct from 1.
Primality of \(r'\) forces just one missing divisor. If \(s'\) had
two or more distinct prime factors, any proper divisor \(g\) would
miss some prime-power divisor besides \(s'\) itself. Thus
\(s'=\ell^m\) and \(g=\ell^{m-1}\).

If \(c\ge2\), the condition \(v_3(s')=c-1\) forces
\(\ell=3\) and \(s'=3^{c-1}\). But then
\(s\ge3^{c-1}\), contrary to \(s<s'\).

If \(c=1\), then \(\ell\ne3\). Reducing the alternating quotient
\((2^{g\ell}+1)/(2^g+1)\) modulo 3 gives \(\ell\), since \(g\)
is odd. The new terminal is neutral and must be 1 modulo 3,
so \(\ell\equiv1\bmod3\). Also, every new vertex has odd dyadic
valuation: it and its ordinary children are neutral, so reducing
the shift equation modulo 3 gives \(2^b\equiv2\pmod3\).
If \(g=1\), the last vertex is \(r'=(2^{s'}+1)/3\) and
\[
 r'+1=4(2^{s'-2}+1)/3
\]
has dyadic valuation 2. This contradiction proves \(g>1\) and
\(m\ge2\). Two successive short transitions would therefore end
at powers of the same prime, since the two endpoint exponents
must share a nontrivial divisor. A strict increase between powers
of that prime has ratio at least \(\ell\ge7\), a contradiction.

## A delayed old-root attachment

Order the new path from bottom to top. If its local valuations
are \(b_i\) with sums \(B_i=\sum_{j\le i}b_j\), write \(Y_i\) for
the product of the old terminals still unused after step \(i\).
The terminal product at step \(i\) is the old product multiplied
by \(2^{b_i}\), then decreased by \(Y_i\). Iterating gives the exact
identity
\[
 \frac{2^\Delta-1}{3^c}
     =\sum_{i=1}^{n}2^{\Delta-B_i}Y_i .
\]
If all old terminals destined to attach were consumed in the first
step, every \(Y_i\) would equal the persistent terminal product
\((2^g+1)/3^c\). This would give
\[
 \sum_i2^{\Delta-B_i}
   =\frac{2^\Delta-1}{2^g+1}
   =(2^g-1)\sum_{j=0}^{\Delta/(2g)-1}2^{2gj}.
\]
The right side has its highest bit at position \(\Delta-g-1\),
so \(b_1=B_1=g+1\) is even. This is impossible for a new vertex.
At least one old terminal must instead be grafted after the first
step. Its prime label is at most \(Y_1<2^{b_1}/3^c\).
Consequently bounded-gap pairs are eventually impossible even
without the prime-power restriction: the finitely many old primes
below any fixed size with future suppliers have all been absorbed
once the cuts are sufficiently late in an exhaustion.

## Application to escaping pure Fermat packets

For a fixed core and \(2^t\) tending to infinity, suppose the pure
Fermat packet has prescribed lane \(3^J/2^D\). Its gain tends to
that value. The packet compactness and tail bound give a limiting
forest with this exact gain. In every finite packet at least one
terminal is 2 modulo 3, since its Fermat seed is 2 modulo 3.
That terminal spends a charge and exceeds \(2^{t+1}\) by the
order of 2. Hence at most \(J-1\) units of charge can remain
visible in the limiting forest, so \(c\ge1\) applies here.
[Packetwise compactness](packetwise-limit.md)

These constraints do not assert that a limiting forest has minimal
cuts. They restrict how minimal cuts could recur if present.
