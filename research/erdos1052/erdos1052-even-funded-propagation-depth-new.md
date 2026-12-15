# Even funded receivers force low export or deep dyadic cost

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect. Fix an odd prime \(q\) and constants
\(\kappa,K,\rho>0\). Suppose along a sequence with \(a\to\infty\) that

\[
 e:=e_q\text{ is even},
 \qquad \kappa a\le e\le Ka,                          \tag{1}
\]

and that the binary origin together with its simple binary forest supplies
\(T\) copies of \(q\), where

\[
 T\ge\rho e.                                          \tag{2}
\]

Fix \(0<\theta<1\) and put

\[
 X=a^{2-\theta}.
\]

Let \(H\) be the high forward closure of \(q^e\): it contains \(q^e\)
and every odd physical row above \(X\) reachable from it by a directed
path which stays above \(X\). Let \(J_1\) be the set of physical rows
above \(X\) supplied directly by \(q^e+1\), and put

\[
 D=H\setminus(\{q^e\}\cup J_1).
\]

Thus every row in \(D\) first appears at directed depth at least two.

For all sufficiently large \(a\), at least one of the following holds.

1. The high closure sends at least
   \[
   \frac{T\log_2q}{2}
   \]
   logarithmic mass into rows at most \(X\). Consequently at least
   \[
   \frac{T\log_2q}{2(2-\theta)\log_2a}
   =\Omega_{q,\kappa,\rho,\theta}\!\left(\frac a{\log a}\right)
                                                               \tag{3}
   \]
   distinct low physical rows receive directly from \(H\).
2. The depth-at-least-two rows carry linear total dyadic cost:
   \[
   \boxed{
   \sum_{x\in D}v_2(x+1)
   \ge c_0a,
   \qquad c_0=\frac{\rho\kappa\log_2q}{4}.
   }                                                    \tag{4}
   \]

In the second alternative, for every fixed \(0<\beta<1\), at least one
of the following more explicit conclusions holds:

\[
 \boxed{
 |D|\ge\frac{c_0}{2}a^{1-\beta}
 }
                                                               \tag{5}
\]

or some row \(p^f\in D\) has

\[
 \boxed{
 v_2(p^f+1)\ge a^\beta,
 \qquad f\text{ odd},
 \qquad p\ge2^{a^\beta}-1.
 }                                                     \tag{6}
\]

Thus the linear-cost escape in the high-closure cut cannot be hidden in
the abundance-negligible first generation. It must either cross back to
almost-linearly many low columns, proliferate into many deeper high rows,
or create a deeper row whose base is stretched exponential in \(a\).

## The exact high-closure cut

For sufficiently large \(a\), the row \(q^e\) itself exceeds \(X\).
The \(T\) funded copies of \(q\) enter \(H\) from outside. A factor from
\(2^a+1\) is exterior because the binary origin is not an odd physical
row. A simple binary supplier is also exterior: its unique incoming unit
is already supplied by its binary parent or by the origin, so it cannot
also be reached from \(q^e\).

Write \(C_H\) for the dyadic cost of \(H\) and
\(O_{H\to\mathrm{low}}\) for its odd output to its complement. Forward
closure above \(X\) means that every recipient of this output is a
physical row at most \(X\). The exact cut identity gives

\[
 C_H+\log_2O_{H\to\mathrm{low}}
 =\log_2I_H+\log_2A_H
 \ge T\log_2q.                                       \tag{7}
\]

The full global dyadic balance gives the sharp consequence

\[
 \log_2O_{H\to\mathrm{low}}
 \ge T\log_2q-(a+1).                                 \tag{7a}
\]

In particular, if \(\rho\kappa\log_2q>1\), there is unconditionally
linear low output:

\[
 \log_2O_{H\to\mathrm{low}}
 \ge(\rho\kappa\log_2q-1-o(1))a.
\]

This need not reach the first alternative's threshold
\(T\log_2q/2\). That threshold follows directly from (7a) only under
the stronger inequality \(T\log_2q\ge2(a+1)\).

The remaining argument is useful in the range where this coefficient
need not be positive.

If the output term in (7) is at least half the right side, each distinct
low recipient can absorb at most

\[
 \log_2X=(2-\theta)\log_2a
\]

units of log mass. This proves (3). Otherwise

\[
 C_H>\frac{T\log_2q}{2}
 \ge\frac{\rho\kappa\log_2q}{2}a.                   \tag{8}
\]

It remains to show that only \(o(a)\) of (8) can occur at the source and
its first high generation.

## The entire first high generation has sublinear cost

Since \(e\) is even,

\[
 v_2(q^e+1)=1.                                       \tag{9}
\]

Moreover every odd prime \(r\mid q^e+1\) satisfies
\(r\equiv1\pmod4\): the congruence
\((q^{e/2})^2\equiv-1\pmod r\) makes \(-1\) a quadratic residue.
Therefore, for the actual recipient exponent \(e_r\),

\[
 v_2(r^{e_r}+1)=1.                                   \tag{10}
\]

Thus the cost of \(\{q^e\}\cup J_1\) is exactly \(1+|J_1|\). We now
bound the number of distinct first-generation bases without counting
valuation multiplicity.

Put

\[
 Y=\sqrt X=a^{1-\theta/2}.
\]

There are at most \(Y\) possible bases \(r\le Y\). For bases \(r>Y\),
the product of the distinct primes is at most \(q^e+1\), and hence

\[
 \#\{r>Y:r\mid q^e+1\}\log_2Y
 \le\log_2(q^e+1).
\]

Using \(e\le Ka\),

\[
 |J_1|
 \le a^{1-\theta/2}
   +O_{q,K,\theta}\!\left(\frac a{\log a}\right)
 =o(a).                                               \tag{11}
\]

Equations (9)--(11) show

\[
 \sum_{x\in\{q^e\}\cup J_1}v_2(x+1)=o(a).           \tag{12}
\]

Subtracting (12) from (8) proves (4), with the displayed conservative
constant \(c_0\), for all sufficiently large members of the sequence.

This first-generation estimate is consistent with the stronger
[high-physical-recipient mass theorem](erdos1052-high-physical-recipient-mass-new.md):
nearly all of the logarithmic successor mass enters high physical rows,
but all direct recipients together still spend only sublinear dyadic
cost in the moderate-exponent range (1).

## Many deep rows or one enormous base

Assume (4) and fix \(0<\beta<1\). If (5) fails, then the average dyadic
cost of a row in \(D\) is greater than \(2a^\beta\). Hence some
\(p^f\in D\) has

\[
 c:=v_2(p^f+1)>2a^\beta>a^\beta.                     \tag{13}
\]

An even exponent \(f\) would give \(v_2(p^f+1)=1\), so \(f\) is odd.
Odd lifting then gives

\[
 c=v_2(p+1).
\]

Therefore \(2^c\mid p+1\), and

\[
 p\ge2^c-1\ge2^{a^\beta}-1.
\]

This proves (6).

## Scope and obstruction

The upper bound \(e=O(a)\) in (1) is used only in (11). Without it, the
first generation may contain \(O(e/\log a)\) distinct large bases and
need not have sublinear cost relative to \(a\). The parity assumption is
also essential: for odd \(e\), a direct recipient need not be
\(1\pmod4\), so the first generation can itself carry high dyadic cost.

The theorem is not a contradiction. Both outcomes in (4)--(6) remain
compatible with the global budget of \(a+1\) dyadic units: the constant
\(c_0\) can be below one, and one later row may spend a macroscopic part
of the budget. The reciprocal-sink constructions in
[`erdos1052-reciprocal-sink-capacity-new.md`](erdos1052-reciprocal-sink-capacity-new.md)
also show that short return circulation is locally possible. The result
only proves that, under fixed-ratio binary funding, such circulation
cannot keep the linear dyadic cost at the source or its first high
recipient generation.
