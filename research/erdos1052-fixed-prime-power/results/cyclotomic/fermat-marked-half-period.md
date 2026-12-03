# The marked 3 forces a break in the first Fermat descent

Fix a sole repeated odd prime \(q\ne3\). Suppose a pure Fermat
witness with binary exponent \(a=2^t\) has a prime binary seed
\(r=2^a+1\), and \(a\ge4\). The binary seed is \(2\pmod3\).
Its shift supplies the ordinary prime 3 exactly once. Every other
ordinary label except 3 is \(1\pmod3\), because a second label
\(2\pmod3\) would also supply 3. This includes all descendants of
every ordinary child \(x\ne3\) of \(r\).

## A bound depending only on the first side factors

For such an ordinary child put
\[
 V=\frac{2^{a-1}+1}{x}.
\]
Thus \(V\) includes 3, the other ordinary children, and the repeated
charge at \(r\). Set \(n_0=a-1\). There is a least \(h>0\) with
\(2^h\equiv-1\pmod V\), since \(2^{n_0}\equiv-1\pmod V\).
The order of 2 modulo \(V\) is \(2h\), and \(h\mid n_0\), so
\(h\) is odd. If \(n_0\ge 2h\) and \(2^{n_0-2h}>V\), then the
descent from \(x\) must reach a charge or an ordinary fork at a
prime of size at least
\[
  \frac{2^{a-1-2h}}{V}.
\]
The bound does not restrict the number, size, or charges of
subtrees below the first such vertex.

For the proof put \(u(n)=\lceil 2^n/V\rceil\). At the initial
position \(u(n_0)=x\). When its current label \(u(n)\) has
\(b=v_2(u(n)+1)\), the intermediate rounded states at
\(1\le j\le b\) are exactly \((u(n)+1)/2^j\), by the iterated
ceiling identity. All strict intermediate states are even and the
last is odd. If the step has no charge and only one ordinary
child, that child is the last rounded state. A leaf without
charge would give last state 1, which cannot occur at exponents
at least \(n_0-2h\) under the size hypothesis.

Since \(V>1\) is odd, the two nonintegral arguments of the
ceilings satisfy
\[
 u\(n+h\)+u\(n\)=2^n\(2^h+1\)/V+1.
\]
For \(n\ge1\) the right side is odd, so odd-state marks complement
under an \(h\)-shift. They have period \(2h\) on this range.
If \(n_0-2h=0\) the size hypothesis fails, so there is no
boundary case at zero. The endpoints at \(n_0,n_0-2h\) are
both odd and the interval contains exactly \(h\) even states.
Because \(h\) is odd, some intervening run of even states is of
odd length. The two successive odd states bracketing that run
have even spacing \(b\). On a neutral unary path two such
labels would satisfy \(p=2^b c-1\). They cannot both be
\(1\pmod3\) when \(b\) is even. A charge or fork must therefore
occur before traversing the interval, which proves the bound.

## If the only side factor is 3, a fork cannot repair the obstruction

When \(V=3\), the immediate child \(x=(2^{a-1}+1)/3\) has
\(v_2(x+1)=2\). All its ordinary children are \(1\pmod3\);
the ordinary 3 has already been supplied by \(r\). But
\(x+1\equiv2\pmod3\). Its odd multiplier must consequently
contain an odd positive power of \(q\equiv2\pmod3\). In
particular, this two-child top split is impossible for every
\(q\equiv1\pmod3\), even if the subtree at \(x\) can branch
arbitrarily. For any allowed \(q\), one has
\[
  q\mid 2^{a-3}+1,
  \qquad \operatorname{ord}_q\(2\)=2d\quad\(d\text{ odd}\),
  \qquad 2^t\equiv3\pmod d.
\]
Here \(x+1=4(2^{a-3}+1)/3\). Also \(a-1=2^t-1\) must be prime:
if it has a proper nontrivial divisor \(f\), then
\((2^f+1)/3\) is a proper factor of \(x\). For \(a\ge4\)
this forces \(t\) prime, and the ordinary 3 supply forces \(t\)
odd since \(v_3(2^{a-1}+1)=1+v_3(a-1)\).

## The forced charge test also applies to a composite binary seed

Let the binary exponent be \(a=2^t m\), with \(m\) odd and
\(t\ge2\), and suppose \(q\ne3\) does not divide \(2^a+1\).
The unique ordinary binary root \(r\equiv2\pmod3\) exists
because the seed is \(2\pmod3\), and two such roots would
supply 3 twice. The order of 2 modulo \(r\) has 2-valuation
\(t+1\), so \(r\equiv1\pmod8\). The quadratic character of 2
then places this order in half the multiplicative group and
gives \(r\equiv1\pmod{2^{t+2}}\). In particular
\(v_2(r+1)=1\).

For every ordinary child \(x\ne3\) of this marked root, set
\(V=(r+1)/(2x)\). The identity
\[
  x+1=\frac{\(r-1\)/2+\(V+1\)}{V}
\]
implies \(v_2(x+1)=v_2(V+1)\) whenever \(v_2(V+1)<t+1\).
If this common valuation is even, \(x\) spends an odd
positive charge of a repeated prime \(q\equiv2\pmod3\), by the
same residue argument. In particular with \(V=3\), this holds
for a marked root of *any* binary seed at those heights and
\(r\equiv-7\pmod q\).

There is also a test across all children at once. If the
repeated receipt \(q^{j_r}\equiv1\pmod8\) at \(r\) and none of
its ordinary children other than 3 spends a charge, those
other children have odd shift valuations. Their permitted
residues modulo 8 are \(1,5,7\). Their product is
\((r+1)/(6q^{j_r})\equiv3\pmod8\). In the multiplicative
group of units modulo 8 this requires odd counts of residue
5 and of residue 7. There must be a child of each kind, in
addition to 3. The first has shift valuation 1 and the second
has odd shift valuation at least 3. This test permits charges
further down the descendant trees.

## The two-child split leaves two independent markers in the limit

In a fixed-\(q^e\) sequence with \(t\to\infty\), assume the marked
root \(r\) has exactly the side factor 3 relative to its child \(x\)
along a subsequence. Both \(r\) and \(x=(r+1)/6\) tend to infinity.
The former is absent from the stabilized limit \(T\), as it
supplies isolated ordinary 3. The latter is also absent eventually:
each such \(x\) spends a positive \(q\)-charge, while \(T\) has
at most \(e\) charged ordinary labels in total. Thus \(J(T)\le e-1\).
At every sufficiently large synchronized numerical cut for an
individual finite witness, the reduced low-gain ratio
\(\rho(T_{\le Y})/\rho(S_{\le Y})\) has both
\(v_3=-1\) and \(v_q=J(T)-e\le-1\). These distinct odd factors
remain in its denominator regardless of other branches.

The forced existence statement is valid with a moving repeated
palette. Keep the assumptions that 3 is ordinary and \(r\) is
its unique supplier, with \(r\equiv1\pmod{16}\) and \(r+1=6x\).
Every ordinary child of \(x\) is \(1\pmod3\). The odd part of
\(x+1\) is \(2\pmod3\), so some repeated base \(q\equiv2\pmod3\)
enters that shift with odd valuation. That repeated component
must have even full exponent, since an odd full exponent would
make its shift a second supplier of 3.

The exact residue parametrization of the \(V=3\) case and the
forced odd charge for a sole repeated base are checked in
[MarkedThreeTopSplit.lean](MarkedThreeTopSplit.lean).
