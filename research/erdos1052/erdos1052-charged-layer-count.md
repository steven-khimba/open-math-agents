# Counting layers with bounded odd multipliers and arbitrary anchors

Fix a finite list of positive odd anchors and a bound on the product
of odd multipliers on each path. The path steps are \(x\mapsto2^u m x-1\)
with \(u\ge1\), odd \(m\ge1\), and every vertex after the anchor prime.
For fixed odd \(D\) and \(k\) such paths with prime endpoints \(P_i\),
all but finitely many solutions of
\[
D\prod_{i=1}^{k}P_i=2^a+1,\qquad a=bw,\quad b=2^{v_2(a)},
\]
satisfy \(\Omega(w)\le\lfloor k/2\rfloor\). This extends the
[pure-path layer count](erdos1052-three-moving-pure-roots.md#factoring-the-exponent)
to bounded odd multipliers and includes anchor 1.

## A single root cannot absorb a growing layer

Fix an odd \(E\ge1\) and one anchor \(x\). There is no sequence of
endpoints on these paths satisfying either
\[
 EP=2^B+1 \qquad\text{or}\qquad
 EP=\frac{2^{BM}+1}{2^B+1},\quad M\ge3\text{ odd},
\]
with \(B\to\infty\). Write \(J_0\) for the total odd step product,
fixed on a subsequence, and \(S\) for the path cost. The right sides
above are asymptotic to \(2^j\), for \(j=B\) and \(j=B(M-1)\),
respectively. The [single-root estimates](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
give \(1/2\le P/2^S\le xJ_0\). After taking a subsequence, \(j-S\)
is fixed, so the normalised endpoints have the rational limit
\(L=2^{j-S}/E\).

At a fixed prefix of cost \(C\), endpoint \(y\) and remaining odd
product \(J\), an unbounded next cost would make the normalised
endpoint tend to \(2^{-C}Jy\). This follows by expanding the subsequent
subtractions, whose total after multiplying by \(2^C\) is bounded by
\(J2^{1-u}\) for first remaining cost \(u\). Equality with \(L\) forces
the odd integer \(EJy\) to be one. If every fixed prefix instead has
bounded next cost, choose successive fixed extensions by subsequences.
The resulting infinite prime word has only finitely many nonunit odd
multipliers. Beyond the last such multiplier, the remaining normalised
value is a fixed odd multiple of an anchor minus its binary marker sum.
Its rational limit makes that word eventually periodic, which is
impossible for a prime path. This is the same diagonal argument as in
the single-root estimates. Thus the only escape from this argument is
\(E=J_0=x=1\) with the very first cost unbounded. Here the path is pure,
\(P/2^S\to1\), and \(j=S\). In particular \(P<2^j\), so the first
type of factor is impossible.

For the second type, write \(M=2r+1\). The exact reverse shift is
\[
 2^{2rB}-P=(2^B-1)\sum_{i=0}^{r-1}2^{2Bi}.
\]
Read in forward order through all \(S=2rB\) places, the marker word
is \(r\) copies of \(B\) zeros followed by \(B\) ones. The path
therefore begins at the prime \(p=2^{B+1}-1\), reached from 1 at
cost \(B+1\), and then takes \(B-1\) unit steps. For \(B\ge30\)
all these vertices exceed 29. Since 2 has full order 28 modulo 29,
any unit run of length at least 28 from a residue other than one
would hit zero: the shifted residue after \(t\) unit steps is
\(2^t(p-1)\). Thus \(p\equiv1\pmod{29}\), giving \(28\mid B\).

Now take \(A=2^{B/7}\). The vertex after \(B/7-1\) unit steps from
\(p\) is \(A^8-A+1\). Modulo \(A^2-A+1\), one has \(A^3=-1\)
and \(A^8=A^2=A-1\), so this vertex is composite. This contradicts
primality and excludes the remaining escape at anchor 1.

## Consequences for two and three layers

Choose \(s=\lfloor k/2\rfloor+1\). From any infinite family with
\(\Omega(w)\ge s\), take a chain \(d_1\mid\cdots\mid d_s=w\) as in
the pure-path count, with \(d_1\ge w^{1/s}\) and each consecutive
ratio odd and at least three. Split \(2^a+1\) into \(2^{bd_1}+1\)
and the successive quotients along that chain. The base exponents
\(bd_i\) all grow, so each factor exceeds \(D\) and takes at least
one of the \(k\) endpoint copies. Since \(2s>k\), one takes exactly
one copy. Fix its endpoint index and divisor \(E\mid D\) along a
subsequence. The single-root layer obstruction now applies.

For \(k=3\) and odd part above one, this leaves \(a=b\ell\) with
\(\ell\) prime and \(b\) bounded: if \(b\) grew, the two factors
\(2^b+1\) and its quotient would again force one to use just one
endpoint. For fixed \(b\) and growing \(\ell\), the order argument
then shows that \(D\) times the product of bounded roots equals
\(2^b+1\). In detail, the endpoints dividing \(2^b+1\) range over a
finite set; the others have order \(2b\ell\), are \(1\bmod\ell\),
and are unbounded. Reduction modulo \(\ell\) gives the equality
eventually. At most one root can be bounded, by the charged one-root
result.

If \(D\) and all odd step multipliers are coprime to 3, the
remaining case \(a=b\to\infty\) with \(D=1\) is also impossible.
The seed is \(2\bmod3\) and one root is \(2\bmod3\). It is
\(1\bmod4\) by its order, so its last step is \(2mp-1\) with
\(3\nmid m\). Its predecessor is therefore the bounded prime 3
or a fixed initial anchor, making the root bounded. Its order
\(2b\) would then be bounded as well. If \(D>1\), a prime divisor
of \(D\) already fixes \(b\) in the case \(a=b\).

For a genuine three-arm unary binary forest at fixed transfer
\(T=5^r\), \(r\ge1\), this gives two possible infinite branches.
If the direct part \(D>1\), the Fermat value must be divisible
by 5 and hence equals 5, by the order of 2 modulo 5. Thus the direct
part is 5 and all three roots grow. If \(D=1\) and \(a\) is odd,
the simple seed root 3 is fixed and its successor has no odd part.
The other two arms satisfy \(3PQ=2^\ell+1\) for growing prime
\(\ell\), with the odd step budget \(5^r\).

There is no infinite even-exponent branch with \(D=1\). A root of
residue two modulo 3 must be bounded of the form \(6\cdot5^j-1\),
using anchor 1 and the unit last cost. It cannot be the simple prime
5 because 5 receives repeated transfer. If \(j>0\) and this root is
\(2^b+1\), then
\(2^{b-1}\equiv-1\pmod5\), which contradicts the power-of-two shape
of \(b\).
