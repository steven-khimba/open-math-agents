# A fixed shared seed in an infinite witness family

Fix a repeated core \(q^e\) and suppose infinitely many
distinct binary exponents are witnesses. There is an
infinite subsequence with a fixed pairwise common binary
seed. Delete its ordinary forest and the fixed core forest.
Then the remaining forests have positive ordinary
\(q\)-charge, and their actual terminal labels all tend
uniformly to infinity. Their gains converge to the same
rational number, which is exactly the gain of a
stabilized limiting ordinary forest.

## Fixing the shared seed

Write each exponent as \(a_i=2^{t_i}m_i\) with \(m_i\) odd.
If infinitely many distinct \(t_i\) occur, take them
in increasing order. The binary seeds are pairwise
coprime, because an odd prime dividing a binary seed
has multiplicative order of 2 with 2-adic valuation
exactly \(t_i+1\). The shared seed in this case is 1.

Otherwise restrict to one fixed height \(t\).
The known bounds make \(\Omega(m_i)\) uniformly
bounded for fixed core. For \(t=0\) and \(t=1\),
use items 2 and 6 respectively of the cyclotomic
bounds. For \(t\ge2\), every prime-power packet
charges, so \(\Omega(m_i)\le e\).
[Odd and height-one bounds](seed-packet-bounds.txt) · [Higher heights](neutral-packet-residue-bounds.md)

Pass to an infinite delta system of prime supports.
For completeness, whenever one prime occurs in
infinitely many supports, restrict to those supports
and remove that prime from the residual supports.
Since the sizes are bounded, this procedure stops
with a fixed common set of primes. Fix their
exponents by taking an infinite subsequence.
Every remaining prime occurs in only finitely many
residual supports. Greedily choose infinitely many
of them pairwise disjoint, discarding the finitely
many supports that meet those already chosen.
There are infinitely many distinct supports
before this procedure because both the sizes and
the individual prime exponents are bounded.
The residual supports can be made nonempty.

Write the resulting odd parts as \(m_i=m_0 r_i\),
where the \(r_i>1\) are pairwise coprime and are
coprime to \(m_0\). Then
\[
 \gcd(a_i,a_j)=d=2^t m_0,qquad
 \gcd(2^{a_i}+1,2^{a_j}+1)=2^d+1
 \quad(i\ne j).
\]
The second equality is the gcd identity for odd
quotients of a common exponent. In particular
\(2^d+1\) and every ordinary descendant of any
of its ordinary root primes occur in the same
fixed shared binary forest. The fixed core forest
is likewise shared, with disjoint ordinary support.

Put \(s=v_q(2^d+1)\) in the constant-height case;
put \(s=0\) when the heights grow. At most one
member can have seed valuation greater than \(s\),
because otherwise \(q^{s+1}\) would divide the
pairwise gcd. Drop that member. Equivalently, if
\(q\mid2^d+1\), lifting the exponent gives
\(v_q(2^{a_i}+1)=s+v_q(r_i)\), and at most one
\(r_i\) is divisible by \(q\). The gcd proof also
covers \(q\nmid2^d+1\), where lifting does not apply.

## The remaining forest

In the constant-height case, every remaining
binary terminal \(p\) has an order of the form
\(2^{t+1}u_p\), where \(u_p\mid m_i\) but
\(u_p\nmid m_0\). Therefore \(u_p\) contains at least
one prime of \(r_i\). If \(P_i\) is the smallest
prime of \(r_i\), then all these terminal labels are
at least \(1+2^{t+1}P_i\). The \(P_i\) tend to infinity
because the supports are pairwise disjoint. In the
increasing-height case every binary terminal is
at least \(1+2^{t_i+1}\) directly.

At constant height, the positive-charge contraction
theorem shows that the discarded shared forest
does not exhaust the effective binary charge,
even if \(d<5\). The seed valuation has already
been paid in the shared seed. Therefore each
remaining forest has positive charge from ordinary
shifts, regardless of which terms stabilize. At
increasing height there is no shared binary seed
and no seed charge beyond the at-most-one excluded
member. The binary forest has positive effective
charge by its normalization, so it too has
positive ordinary shift charge.
[Charged seed compression](charged-seed-order-lcm.md)

Let \(C\) be the gain of the fixed core and the
fixed shared binary ordinary forest combined.
For every remaining private forest the exact gain is
\[
 \frac{R}{1+2^{-a_i}},qquad
 R=\frac{2}{C(1+q^{-e})}.
\]
The limit \(R\) is in fact a dyadic rational greater
than one. To see the denominator, let \(B\) and \(J_0\)
be the combined dyadic span and ordinary shift charge
of the fixed forests. Their root product is
\[
  \frac{q^e+1}{2^{v_2(q^e+1)}}\frac{2^d+1}{q^s},
\]
with the last factor replaced by 1 when heights grow.
Their gain \(C\) is \(2^Bq^{J_0}\) divided by this root
product. Hence in the constant-height case
\[
  R=2^{1-v_2(q^e+1)-B}\,q^{J}(2^d+1),
  \qquad J=e-J_0-s>0.
\]
At increasing height omit \(2^d+1\) and use \(s=0\).
Thus \(J\) is also the fixed positive ordinary shift
charge of all the finite private forests.

Stabilize membership at every ordinary prime by taking a
diagonal subsequence. Closure and unique suppliers
survive at fixed labels. The uniform gain tail is
\(O((e+\log Y)/Y)\) at cutoff \(Y\), so the limiting
forest has gain exactly \(R\). An actual terminal
of a finite private forest cannot stabilize, although
a fixed vertex can have its supplier escape and
become a terminal in the limiting forest. The
positive finite shift charge need not survive
stabilization.
[Uniform gain and packetwise limits](packetwise-limit.md)

The limiting forest is infinite: its gain exceeds one, and
a finite nonempty prime set has its largest prime in the
denominator of its gain. A dyadic rational has no odd
prime in its denominator. [Largest-prime obstruction](PacketDenominator.lean)
