# Two bounded Mersenne terminals in the last three-arm prime branches

Fix a prime binary transfer \(q>3\). In the
[two weighted-pair reductions](erdos1052-three-unary-prime-charges.md)
for three unary seed arms, let \(R=3\) for odd \(a\) and \(R=5\)
for even \(a\). Write
\[
 T_q=\frac{q}{2^{\lfloor\log_2q\rfloor}},\qquad
 A_R=\begin{cases}4/3 & R=3,\\8/5 & R=5.\end{cases}
\]
In any infinite family, after a subsequence, the two moving arms
end at distinct **fixed Mersenne terminals**. After deleting the
unique charged row and its ancestors, the two surviving pure arms
have growing endpoints, and their abundances approach a product of
\(T_q/A_R\) from below. Both individual abundance limits are
irrational. For each fixed \(q\) the possible terminal pairs are
effectively bounded.

## The charge can be deleted at vanishing abundance cost

The fixed arm headed by \(R\) is either the simple row 3 or the
two rows \(5\to3\). It spends no repeated transfer, so the sole
charge \(q\) is on one of the two growing arms. Apply the
[charged two-root restriction](erdos1052-charged-root-factorization.md#at-least-one-charge-stays-close-to-a-root)
to the pair with seed factor \(R\). In an infinite family the charge
occurs within a bounded reverse dyadic cost from one growing root
on a subsequence. The charged row and all its ancestors then grow.
Their combined abundance is at most \((w+1)/(w-1)\) if \(w\)
is the charged row, so deleting them loses abundance tending to
one. The charge is internal, so the remaining part of that arm
has a prime endpoint \(x\). Its size must grow as well, since the
charge multiplier and all costs from \(x\) to the original root
are bounded. The uncharged moving arm is kept in full.

The exact abundance before deletion is \(T_q/(1+2^{-a})\) for the
simple binary forest. Thus the product of the two retained pure
arm abundances is strictly below \(T_q/A_R\) and tends to it. In
particular \(T_q>A_R\), as the retained arms are nonempty. Both
originate at pure terminals, whose successors are powers of two.
Neither can use 3, which belongs to the fixed arm.

## Rational single-arm limits are excluded

A pure arm starting at its terminal \(t=2^\lambda-1\) and ending
at \(P\) has abundance \(2^{\lambda+S}/P\), where \(S\) is its
cost above \(t\). It is at most \((t+1)/(t-1)\). If both terminals
grow, both abundances tend to one, contradicting \(T_q>A_R\).
If just one grows, fix the other terminal on a subsequence. Its
arm abundance must tend to \(B=T_q/A_R\). The normalised endpoint
then tends to \(2^\lambda/B\), a nondyadic positive rational
because its reduced denominator is \(Rq\). This contradicts the
[classification of rational forward limits](erdos1052-fixed-anchor-forward-limits.md).
Thus both terminals are bounded.

For fixed terminals with exponents \(\lambda_1,\lambda_2\), take
a subsequence on which both normalised endpoints have limits
\(U_1,U_2\). They satisfy \(U_1U_2=2^{\lambda_1+\lambda_2}/B\),
whose numerator is a power of two and denominator is \(Rq\).
If either \(U_i\) is rational, the limit classification makes it
a dyadic rational with odd prime numerator. The other limit then
has odd denominator greater than one, again impossible. Thus
both retained paths converge forward to infinite prime paths.

The terminal bound can be made effective. Since both terminals
are at least the smaller one \(t\),
\(B\le((t+1)/(t-1))^2\), giving \(t\le1+8/(B-1)\).
For each fixed candidate smaller terminal \(t\), there is an
effective gap around \(B\) for the single pure arm from \(t\).
Indeed \(t-2^\lambda/B\) is the corresponding target for its
binary shift. If it lies outside \([0,1]\), use its distance to
that interval. Otherwise its eventually periodic binary digits
determine an impossible prime path, so an exact forward check
will find a composite vertex at finite depth. The binary cell at
that depth gives an explicit gap. The other terminal is bounded
because its arm's maximum \((t'+1)/(t'-1)\) tends to one as
\(t'\to\infty\), too small to bridge that fixed gap.

## An explicit upper bound in the odd branch

An arm from 7 has abundance at most \(64/51\). If the first step
is unit, it reaches 13, and the next step cannot be unit because
25 is composite. At vertices \(1\bmod3\) every pure step has odd
cost. Hence the next prime is at least 103, giving the bound
\((8/7)(14/13)(104/102)=64/51\) by telescoping the remaining tail.
If the first step costs at least three, its next prime is at
least 55 and the bound is smaller. An arm from 31 similarly has
abundance at most \(256/243\): its unit step reaches 61, another
unit step would be composite 121, and the next prime is at least
487. If it omits that first unit edge, its bound is smaller.

Every other Mersenne terminal at least 127 has maximum abundance
at most \(64/63<256/243\). Thus the maximum product for two
distinct allowed terminals is bounded by
\((64/51)(256/243)\). Including the fixed row 3 gives the necessary
mantissa window
\[
 \frac43<T_q<\frac{65536}{37179}.
\]
The upper endpoint is strict since it is not dyadic. This cuts the
odd-exponent branch uniformly in \(q\); it does not rely on testing
one prime transfer at a time.

In both parity branches there is also a gap for the ratio \(B=T_q/A_R\).
If neither terminal is 7, the two greatest allowed bounds are
\(256/243\) and \(64/63\), so \(B\le16384/15309\). If a terminal
is 7, that row alone makes \(B\ge8/7\). The two intervals are
disjoint. In particular every prime transfer in the corresponding
open mantissa interval admits only finitely many solutions in the
given parity branch, with arbitrary internal placement of the charge.

## The upper mantissa edge in the even branch

In the even branch \(B<5/4\). We claim the stronger upper bound
\(B\le8192/6561\). Without terminal 7 the earlier bound suffices.
If the arm from 7 omits the unit step to 13, its maximum abundance
is \(32/27\), and the other arm contributes at most \(256/243\).
Their product is \(8192/6561\). Suppose instead that the vertex
13 occurs. The other terminal cannot be 31, since those two arms
would contribute at least \((16/13)(32/31)=512/403>5/4\).

If the other terminal is 127, the unit continuation to 253 and
the cost-three continuation to 1015 are composite. A pure
continuation therefore starts at a prime at least 4063, giving
an arm bound \((128/127)(4064/4062)\). The arm from 7 cannot
contain 103 in this case: its first three rows would contribute
\(128/103\) and the terminal 127 alone raises the product above
\(5/4\). Without 103, the next allowed ancestor of 13 has cost
at least five, so its value is at least 415. These two bounds
give product at most \(524288/420417<8192/6561\).

Otherwise the second terminal is at least 8191, since \(2^{11}-1\)
is composite. The arm from 7 now contributes at most \(512/411\):
without 103 its preceding bound suffices; with 103 the unit
continuation to 205 is composite, so the first further prime is
at least 823. Together the two arms contribute at most
\((512/411)(8192/8190)=2097152/1683045<8192/6561\).
This proves the claim. It follows that **every fixed prime transfer
with \(T_q>65536/32805\)** is finite with at most three unary seed
arms, since the odd branch already has a smaller upper bound.
