# Effective exclusion at widths \(2^s q\) with \(q\) an odd prime

For every fixed integer \(s\ge1\), there is an effectively
computable upper bound on the odd primes \(q\) for which an
A402459 counterexample can have total ternary width \(N=2^s q\)
and prime primitive repunit part \(P_N\). For \(s=1,2,3,4\)
the finite audit below excludes every such width without an
upper bound on \(q\) or on the trailing-zero exponent.

## The finite set of factor allocations

Put \(S=3^{2^{s-1}}\), \(T=S^q\), \(A=S+1\), and \(H=A/2\).
The cyclotomic identity is \(\Phi_N(3)=(T+1)/A\). By the
primitive-part formula in the [repunit factorisation note](repunit-primitive-part.md),
\(P_N=(T+1)/A\) unless \(q\mid A\), in which case it is
\((T+1)/(qA)\). Indeed, for an odd prime \(q\), the condition
\(q\mid S+1\) is equivalent to \(\operatorname{ord}_q(3)=2^s\):
the order divides \(2^s\), and cannot divide \(2^{s-1}\).
The latter exception involves just the finitely many odd prime
divisors of \(A\).

For ordinary \(q\) with prime \(P_N\), its complementary part
is \(I=H(T-1)\). Any factor pair of \(R_N\) then consists of
\(P_N k\) and \(I/k\) in one order, with \(k\mid I\). Put
\(r=P_N/I\). The ratios of the larger to smaller factor are
\(rk^2\) and \(1/(rk^2)\), according to which contains \(P_N\).
Here
\[
 r_0=\frac{2}{A^2}<r=r_0\frac{T+1}{T-1}
 \le r_1=r_0\frac{S^3+1}{S^3-1}.
\]
The strict ratio window \((4,6)\) forces \(k^2\) into one of
\((4/r_1,6/r_0)\) or \((1/(6r_1),1/(4r_0))\), so \(k<2A\).
Since \(3\nmid I\), only \(3\nmid k\) matters. For each such
\(k\), set \(k'=k/\gcd(k,H)\). The condition \(k\mid I\) is
equivalent to \(S^q\equiv1\pmod{k'}\). Thus for order one,
including \(k'=1\), every ordinary prime can occur. For any
other order, only the order itself can be \(q\), and only if
it is an odd prime. This selects at most one exceptional \(q\)
for each \(k\) whose order exceeds one.

## The digit obstruction when the order is one

Independently of the order of the two factors, the normalised
real value of the original square \(B^2\) satisfies
\[
 \frac{B^2}{T^2}=(\lambda+\mu/T)^2,\qquad
 \lambda=\frac{k/A-A/(2k)}{2},\qquad
 \mu=\frac{k/A+A/(2k)}{2}.
\]
Since \(T^2=3^N\), a square with only ternary digits 0 and 1
has \(B^2/T^2\) in the closed real set \(E\) of ternary
fractions with those digits. The rational numbers \(k/A\) and
\(A/(2k)\) are 3-adic units with product \(1/2\equiv2\pmod3\).
Their residues are therefore distinct, and \(\lambda^2\) is
a rational 3-adic unit square.

Every rational in \((0,1/2]\) that is a 3-adic unit has a
nonterminating, purely periodic real ternary expansion, since
its reduced denominator is coprime to 3. If all its digits
were 0 and 1, writing it as \(V/(3^j-1)\) for one period
would make its residue modulo 3 equal to zero or two, by the
last digit of \(V\). This rules out a rational 3-adic unit
square. A rational unit square above \(1/2\) is already
outside \(E\). Thus \(\lambda^2\) lies in an explicit open
interval disjoint from \(E\): use the first forbidden digit
and its ternary cylinder, or the interval above \(1/2\).
In the cylinder case, neither endpoint equals the given
rational because its denominator is coprime to 3.

With \(\rho>0\) the distance from \(\lambda^2\) to the
closest boundary of that interval, it suffices that
\[
 S^q\rho>2|\lambda|\mu+\mu^2,
\]
since the difference between \(B^2/T^2\) and \(\lambda^2\)
is bounded by the right-hand side divided by \(T\).
This gives an effective cutoff for each of the finitely many
\(k\). The proof of finiteness also works without enumerating
orders, but the order test reduces the finite audit.

A uniform elementary cutoff for fixed \(s\) follows from
\(\lambda=(2k^2-A^2)/(4Ak)\). The reduced denominator \(D\)
of \(\lambda^2\) is at most \(64A^4\), and for a rational
below \(1/2\) a forbidden digit occurs within a period of
length at most \(D\). The distance to each cylinder endpoint
is at least \(1/(D3^D)\). Above \(1/2\) the gap is at least
\(1/(2D)\). Since \(|\lambda|\le\mu\le1+A/4\le A/2\), a
counterexample in the ordinary prime case would require
\[
 2^{s-1}q\le64A^4+\log_3(64A^6).
\]

## Exact audits

The [dyadic-width audit](../audit/oeis402459-dyadic-prime-width-audit.py)
with arguments `1 2 3 4` enumerates
both strict intervals for \(k\), tests the exact modular
orders, and computes the rational digit cutoffs. For each
remaining possible \(q\) it checks both exact factor intervals,
parity, and the digits of the resulting square. It uses no
primality assumption in the finite computation apart from the
conditional allocation of the entire primitive part to one
factor. Therefore a finite case is screened even when its
primitive part happens to be composite.

For \(s=1,2,3\) no order-one \(k\) survives the loose ratio
intervals. For \(s=4\) the order-one possibilities are
\(k=11152\) in the larger factor or \(k=1930\) in the smaller
factor. Their rational intervals exclude every \(q\ge3\).
The separate finite lists give zero surviving squares for all
four values of \(s\). [Exact audit output](../audit/data/oeis402459-dyadic-prime-width-1-4.jsonl)
An independent replay scans prime exponents through \(2A\)
with modular powers instead of computing the order for each
candidate. It also computes the square digits from the most
significant end. It agrees on every tested case, and places
the two stable values for \(s=4\) in the disallowed cylinders
\((119/3^5,120/3^5)\) for \(k=11152\) and
\((9725/3^9,9726/3^9)\) for \(k=1930\), uniformly for \(q\ge3\).

For \(s=2\) a short direct argument works for \(q\ne5\). The
larger-factor allocation allows only \(k=15,16,17\). The
complementary part \(5(3^{2q}-1)\) is not divisible by 3, by
16 since \(q\) is odd, or by 17 since the order of 3 modulo
17 is 16. The smaller-factor allocation allows only \(k=3\).
The exceptional \(q=5\) is covered by the exact finite check.

## A related extension to fixed multipliers

Fix any \(m\ge1\) and consider \(N=mq\) for a varying odd
prime \(q\). Suppose that the primitive parts at every width
\(dq\), for \(d\mid m\), are prime. Discard the finitely many
\(q\le m\) and \(q\) dividing any \(3^d-1\) with \(d\mid m\).
Then the cyclotomic identities give
\[
 P_{dq}=\frac{\Phi_d(3^q)}{\Phi_d(3)},\qquad
 R_{mq}=R_m\prod_{d\mid m}P_{dq}.
\]
These primes have different orders, and none divides \(R_m\).
Write \(T=3^q\). Each allocation of the primes to the two
factors, together with a divisor of \(R_m\), represents both
factors by fixed rational polynomials in \(T\). The degree of
the factor containing the subset \(J\) is
\(\sum_{j\in J}\varphi(j)\). The ratio window gives an
effective upper bound on \(q\) for any pattern in which the
degrees differ. If the degrees agree they are both \(m/2\).
Their leading coefficients \(u,v\) are rational 3-adic units
with \(uv=1/2\), because the product is \((T^m-1)/2\).
Then \(B^2/3^{mq}\) is within a computable multiple of
\(1/T\) of the rational 3-adic unit square \(((u-v)/2)^2\).
The same forbidden-interval argument supplies an effective
bound for each of the finitely many equal-degree patterns.
If \(m\) is odd there are no equal-degree patterns.
