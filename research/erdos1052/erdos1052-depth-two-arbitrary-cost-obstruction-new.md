# Arbitrary dyadic cost can first appear at depth two

The
[even funded propagation theorem](erdos1052-even-funded-propagation-depth-new.md)
forces linear dyadic cost beyond the first generation unless a funded high
closure exports linearly back to low rows. One remaining escape is a
single depth-at-least-two row of very large dyadic cost. This note shows
that this escape is locally genuine: parity, exact order, simple receiving
capacity, and two-step successor arithmetic do not exclude it.

Fix an even integer \(E\ge2\), an integer \(c\ge2\), and a real cutoff
\(B\ge1\). There exist odd primes \(q,r,p>B\) such that

\[
 v_r(q^E+1)=1,
 \qquad \operatorname{ord}_r(q)=2E,
 \qquad v_p(r+1)=1,
 \qquad p\nmid q^E+1,                                \tag{1}
\]

and

\[
 v_2(q^E+1)=1,
 \qquad v_2(r+1)=1,
 \qquad v_2(p+1)=c.                                  \tag{2}
\]

Consequently the selected chain

\[
 q^E\longrightarrow r\longrightarrow p             \tag{3}
\]

has an even repeated donor of cost one, a simple first-generation row of
cost one, exact valuation-one inputs at both simple columns, and arbitrary
prescribed dyadic cost \(c\) first appearing at depth two. All three
physical row values can exceed any prescribed cutoff.

This is a finite partial ledger, not a unitary-perfect number. It does not
assert that \(q\) can be held fixed while \(E,c\) grow.

## Choosing the depth-two prime

Choose a prime \(p>B\) in the progression

\[
 p\equiv2^c-1\pmod {2^{c+1}}.                        \tag{4}
\]

The residue is coprime to the modulus, so Dirichlet's theorem supplies
arbitrarily large choices. Equation (4) gives exactly

\[
 v_2(p+1)=c.                                         \tag{5}
\]

Enlarge \(p\) if necessary so that \(p\nmid E\).

## Choosing its cost-one parent

Use the Chinese remainder theorem to impose

\[
 r\equiv1\pmod {2E},
 \qquad
 r\equiv p-1\pmod {p^2}.                             \tag{6}
\]

The moduli are coprime because \(p\nmid2E\), and the combined residue is
coprime to their product. Dirichlet's theorem therefore supplies a prime
\(r>\max\{B,p\}\) in this progression. Since \(E\) is even, (6) gives
\(r\equiv1\pmod4\), and hence

\[
 v_2(r+1)=1.                                         \tag{7}
\]

The second congruence in (6) says

\[
 r+1\equiv p\pmod {p^2},
\]

so

\[
 v_p(r+1)=1.                                         \tag{8}
\]

Thus \(r\) can be a simple cost-one first-generation row supplying the
simple column at \(p\) exactly once.

## Choosing the even donor

Because \(2E\mid r-1\), the cyclic group
\((\mathbb Z/r\mathbb Z)^\times\) contains an element \(u\) of exact
order \(2E\). In particular

\[
 u^E\equiv-1\pmod r.                                 \tag{9}
\]

Among the \(r\) residue classes modulo \(r^2\) which reduce to \(u\)
modulo \(r\), exactly one satisfies

\[
 z^E\equiv-1\pmod {r^2}.                             \tag{10}
\]

Indeed, writing \(z=u+kr\), the quotient
\((z^E+1)/r\) is affine in \(k\) modulo \(r\), with nonzero coefficient
\(Eu^{E-1}\), because \(r\nmid Eu\). Choose any other lift \(z\). Then

\[
 v_r(z^E+1)=1.                                       \tag{11}
\]

Use the Chinese remainder theorem to impose simultaneously

\[
 q\equiv z\pmod {r^2},
 \qquad q\equiv1\pmod p,
 \qquad q\equiv1\pmod2.                               \tag{12}
\]

The moduli are pairwise coprime, and the combined residue is coprime to
\(2pr^2\). Dirichlet's theorem gives an arbitrarily large prime
\(q>\max\{B,p,r\}\) in this progression. The added condition modulo
\(p\) ensures

\[
 q^E+1\equiv2\pmod p,                                \tag{13}
\]

so the high-cost row \(p\) is not also a direct first-generation
recipient. Equations (9)--(11) give

\[
 \operatorname{ord}_r(q)=2E,
 \qquad
 v_r(q^E+1)=1.                                       \tag{14}
\]

Finally, since \(E\) is even and \(q\) is odd,

\[
 v_2(q^E+1)=1.                                       \tag{15}
\]

This completes the construction.

## An exact numerical instance

For

\[
 E=2,
 \qquad c=5,
 \qquad p=31,
 \qquad r=10\,601,
 \qquad q=80\,127\,806\,389,
\]

direct calculation gives

\[
 \operatorname{ord}_{10601}(q)=4,
 \qquad v_{10601}(q^2+1)=1,
 \qquad v_{31}(10601+1)=1,                            \tag{16}
\]

and the three dyadic costs are respectively \(1,1,5\). The relevant
factorisations are

\[
\begin{aligned}
 q^2+1
 &=2\cdot53\cdot10\,601\cdot5\,713\,652\,286\,908\,737,\\
 10\,601+1
 &=2\cdot3^2\cdot19\cdot31.
\end{aligned}                                        \tag{17}
\]

Here \(q\equiv1\pmod {31}\), so \(q^2+1\equiv2\pmod {31}\) and \(31\)
is not a direct recipient of the source.

The instance checks the local pattern only; its value \(p=31\) is not
intended as a large-cutoff example. The construction above makes all
three primes arbitrarily large.

## Exact limitation exposed by the construction

The construction validates the giant-cost alternative in the depth
theorem as a local arithmetic possibility. It survives all of the
following requirements simultaneously:

* the source exponent is even;
* the first recipient is primitive, simple, and has dyadic cost one;
* the second recipient is simple and receives exactly one valuation copy;
* the large dyadic cost first occurs at directed depth two, not also at
  depth one; and
* every selected row can lie above the almost-quadratic physical cutoff.

It does **not** provide binary funding, balance the other factors in
(17), close the successor of \(p\), or satisfy the global abundance and
column identities. Most importantly, \(q\) varies with the construction.
Therefore a successful next theorem must use information absent here:
fixed-source cyclotomic arithmetic, global completion of the unselected
successors, or a global packing obstruction for many such high-cost
rows. A purely local parity/order argument at two generations cannot
eliminate the remaining branch.

The congruence, primality, order, valuation, and factorisation claims in
the numerical instance were independently replayed in PARI/GP.
