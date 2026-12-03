# Offset depth cuts in prime-index binary packets

Let an ordinary supplier packet have seed \(S\) dividing
\(2^A+1\), with complementary factor
\[
                        M=(2^A+1)/S>1 .
\]
The entire odd-prime contribution of the repeated core is
bounded by \(q^e\). Each ordinary seed prime is used with
multiplicity one, as required by the unitary balance.
The prime-index packets at fixed dyadic height have this
form with fixed \(M=2^{2^t}+1\) and \(A=2^t\ell\).

## The same cut works without a charged seed root

Use the [positive/negative depth cuts](fermat-positive-depth-cuts.md)
on this packet's ordinary forest. Let \(B\) be its span,
\(b_v\) the individual shift valuations, \(D_v\) the
ordinary cumulative depths, \(H_v\) the effective
prefix maxima, \(a_-(h)\) the negative frontier count,
and \(W(h)=\sum_{H_v<h} b_v\). No vertex has to be
protected from either sign of mark.
Multiplying the root proxy by \(M\) gives an integer
congruent to 1 modulo \(2^h\) for \(h\le A\).
It cannot equal 1 because \(M>1\).
The negative-path norm bound therefore gives
\[
 W(h)\ge h-\log_2 M-a_-(h)-e\log_2q-1.
\]
The negative frontier sum is still at most \(B\).

For variable \(M\), put \(m_0=\lceil\log_2M\rceil\) and
\(A'=A-m_0>0\). Sum only the thresholds \(m_0<h\le A\).
If \(g_i\) are the gaps between the distinct values of
\(\min(A',\max(0,H_v-m_0))\) and the endpoints, the
same band summation gives
\[
 A'B-\sum_v b_v\min(A',\max(0,H_v-m_0))
 \ \ge\ \frac{(A')^2+\sum_i g_i^2}{2}
        -B-(e\log_2q+1)A'.
\]
For fixed \(M\), the clipping and displacement cost
only \(O_{q,e,M}(A)\) in the weighted sum.
Ordinary cancellation gives \(B=A+O_{q,e,M}(1)\).
Therefore the full minus-one moment holds at leading
order, including the squared unit-run terms, for the
prime-index packet just as for a Fermat packet.
This argument permits arbitrary numbers of roots,
leaves, branches, and nonunit unary steps.

## Exact high-valuation exclusions in the \(t=2\) prime packet

Let \(\ell\ge5\) be odd. In the packet with
seed \(S=(16^\ell+1)/17\), put \(A=4\ell\).
Assume 17 is ordinary and already supplied by the
other seed factor, as it is for the \(3^{19}\) core.
Then every ordinary vertex \(v\) in the prime packet
satisfies
\[
 v_2(v-1)\le2\ell-2,\qquad v_2(v+1)\le2\ell-3 .
\]

For \(k=v_2(v-1)\), use the positive affine transport
with the complementary factor \(P\) including 17.
It gives \(2^A+1=A_0 2^k+T\), with \(A_0\ge T>1\).
As in the [positive half-span bound](fermat-positive-depth-cuts.md),
\(k< A/2\). For \(k=A/2-1\), the carry \(m\)
satisfies \(1\le m<4\) and \(P\mid m^2+4\).
None of these values is divisible by 17.

For \(b=v_2(v+1)\), the negative affine transport
gives \(2^A+1=A_0 2^b-T\), with \(0<T<2A_0\)
and \(P\mid A_0,T\).
It gives \(b\le A/2\); at equality the odd part
\(K=(v+1)/2^b\) is 1, impossible because \(A/2\)
is even and greater than 2. For the next cases
write \(X=2^b,\ d=A-2b\). Then
\[
  A_0=2^dX+m,\quad T=mX-1,\quad
  m(X-2)\le2^{d+1}X,\quad P\mid m^2+2^d .
\]
Also \(K<2A_0/T\) by the affine slope and intercept
bounds.

If \(b=A/2-1\), then \(d=2,\ X\ge512\), and
\(m\le8\). The congruence \(m^2\equiv-4\bmod17\)
forces \(m=8\). Thus \(P=17\) and \(K=1\).
For \(r\) the root of the marked component, write
\(r=Cv-D\). Then \(C=A_0/17\), \(D=T/17-C\), so
\(C-D=1\). This forces every upward multiplier to
be 2, by the positive affine argument starting
from 1. Hence \(C\) is a power of 2. But
\(C=8(2^{b-1}+1)/17\), whose odd factor can be 1
only at \(b=5\), outside this range.

If \(b=A/2-2\), then \(d=4,\ X\ge256,\ m\le32\).
The congruence modulo 17 forces \(m\in\{1,16,18\}\).
For \(m=16,18\), the bound \(K<2A_0/T\) gives
\(K=1\), impossible at even \(b\ge8\). For \(m=1\)
it gives \(K<33\), and \(K\mid A_0=2^{b+4}+1\).
Since \(17\mid T=X-1\), we have \(8\mid b\). Each
prime factor of \(A_0\) then has order for 2 with
dyadic valuation 3, and hence is \(1\bmod8\).
The only possibilities for \(K<33\) are 1 and 17.
The first makes the label a composite Mersenne
number, and the second demands ordinary 17 again.
This excludes the final case.

## Nonconcentration for fixed-height prime-index packets

Fix \(t\ge2\) and let the odd prime \(\ell\) grow, so
\(A=2^t\ell\) and \(M=2^{2^t}+1\) is fixed.
Select any union of root components of \(S=(2^A+1)/M\)
carrying logarithmic mass at least \(\epsilon A\).
For each fixed number of marks, the unmarked shift
span is \(\gg A\), even if each mark may be a whole
neutral unit run. For a proper selection the marks
can also be repetitions of unary words whose
single-period spans are \(o(A)\).

Use the [moving polynomial argument](fermat-dyadic-mass-spread.md)
with \(A\) in place of \(E\). If the marked spans
leave \(o(A)\) unmarked, the root product is a
bounded-degree polynomial in the marked powers
of two, with coefficients of height \(o(A)\).
Choose rationally independent limiting normalized
exponents and use the same common-denominator
coordinate change. After passing to a subsequence
with \(r=A\bmod d\) fixed, the numerator seed
becomes \(1+2^r Z^d\), where \(d\) is the
fixed denominator in the coordinate construction.

This binomial is irreducible over \(\mathbb Q\).
For each odd prime \(p\mid d\), eventually \(p\nmid A\)
since \(\ell\) is a growing prime and \(t\) is fixed.
Thus \(p\nmid r\), and \(-2^{-r}\) is not a \(p\)-th
power. Its sign rules out a square. If \(4\mid d\),
then \(4\mid r\) since \(t\ge2\), so its valuation
at 2 rules out \(-4\) times a fourth power.
These are exactly the cases in
[Capelli's binomial criterion](primitive-seed-binomial-irreducibility.md).

The new coordinate heights have no nonzero fixed
character of height \(o(A)\). The moving gcd theorem
therefore forces the irreducible numerator polynomial
to divide the selected root polynomial on any escaping
sequence. Evaluation yields divisibility of the
selected root product by \(S\), giving a contradiction
for a proper selection. For the repeat-word extension,
the extra period denominators \(2^G-1\) are coprime
to \(S\): each prime of \(S\) has order \(2A\) for 2
for large \(\ell\), whereas \(G=o(A)\). Indeed the
order for the base \(2^{2^t}\) is \(2\ell\); roots
with smaller order are removed by the fixed factor
\(M\), and the index prime itself does not divide
the numerator for large \(\ell\).

For the whole packet with single shifts and unit
runs, discard sublinear marks and set the surviving
marked variables to zero as in the Fermat proof.
Multiply the resulting integer proxy by \(M\).
It is \(1\bmod2^{\Omega(A)}\) and has magnitude
\(2^{o(A)}\), forcing equality to 1. This is
impossible since \(M>1\).
