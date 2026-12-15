# Phase rigidity and forced compensation in the repeated-five singleton

Keep the notation and the third case of
[the \(X=9\) stopped-complement classification](erdos1052-x9-stopped-complement-classification-new.md).
Thus the stopped complement is the singleton

\[
 R=\{3^2\},
\]

the physical row at base \(5\) is \(5^e\in G\), with \(e\ge2\), and
the sole boundary edge is \(3^2\to5^e\). The binary origin and rows of
\(G\) supply exactly two copies in the column at base \(3\).

This note gives two consequences. First, the parities and 3-adic parts
of \(a\) and \(e\) leave an exact, very small budget for every other
supplier of 3. Second, in the phase where both \(a\) and \(e\) are odd,
any prime \(2\bmod3\) in \(e\) forces distinct even-exponent recipient
rows and additional suppliers. This is genuine depth propagation, but
it is not by itself a contradiction: the forced recipients all have
dyadic cost one.

## The exact phase table

Put

\[
 b=v_3(2^a+1),\qquad t=v_3(5^e+1),
\]

and let \(s\) be the total 3-adic valuation supplied by all odd rows of
\(G\) other than \(5^e\). Direct binary input is included in \(b\), not
in \(s\). Exact capacity of the physical row \(3^2\) gives

\[
 \boxed{b+t+s=2.}                                    \tag{1}
\]

LTE gives

\[
 b=\begin{cases}
 0,&a\text{ even},\\
 1+v_3(a),&a\text{ odd},
 \end{cases}
 \qquad
 t=\begin{cases}
 0,&e\text{ even},\\
 1+v_3(e),&e\text{ odd}.
 \end{cases}                                        \tag{2}
\]

Consequently the four parity phases are exactly constrained as follows.

* If \(a,e\) are even, then \(s=2\).
* If \(a\) is odd and \(e\) is even, then \(v_3(a)\le1\) and
  \(s=1-v_3(a)\).
* If \(a\) is even and \(e\) is odd, then \(v_3(e)\le1\) and
  \(s=1-v_3(e)\).
* If \(a,e\) are both odd, then

  \[
   3\nmid ae,\qquad s=0.                             \tag{3}
  \]

The last line is the saturated odd phase. In that phase no other row
\(p^f\in G\) with \(p\equiv2\pmod3\) may have odd \(f\), because its
successor would supply an additional copy of 3.

## A prime \(2\bmod3\) in the exponent forces compensation rows

Assume now that \(a\) and \(e\) are both odd. If \(e\) has a prime
divisor congruent to \(2\bmod3\), let \(r\) be the largest such prime and
write

\[
 h=v_r(e)\ge1.
\]

Then there are \(h\) distinct primes \(q_1,\ldots,q_h\) such that, for
each \(1\le j\le h\),

\[
 \begin{aligned}
 &q_j\mid 5^e+1,\qquad
   q_j\equiv1\pmod{2r^j},\qquad q_j\equiv2\pmod3,\\
 &v_{q_j}(5^e+1)\text{ is odd},
   \qquad q_j\ge2r^j+1.                              \tag{4}
 \end{aligned}
\]

Moreover the physical row at \(q_j\) has even exponent, and it receives
an odd positive number of additional copies of \(q_j\) from suppliers
other than \(5^e\). In particular the \(h\) rows are distinct repeated
rows of dyadic cost one.

To prove this, consider

\[
 F_j=\Phi_{2r^j}(5)=\Phi_{r^j}(-5).
\]

Since \(-5\equiv1\pmod3\),

\[
 F_j\equiv\Phi_{r^j}(1)=r\equiv2\pmod3.              \tag{5}
\]

Also

\[
 F_j=\frac{5^{r^j}+1}{5^{r^{j-1}}+1}
\]

is odd: both numerator and denominator have 2-adic valuation one because
their exponents are odd. Thus some odd prime
\(q_j\equiv2\pmod3\) occurs to odd valuation in \(F_j\). Every prime
divisor of \(F_j\) has order \(2r^j\) for the base
5, apart from the standard possible imprimitive divisor \(r\). That
exception cannot occur here. If \(r=5\), then

\[
 F_j=\Phi_{5^j}(-5)\equiv\Phi_{5^j}(0)=1\pmod5,
\]

so \(r\nmid F_j\). If \(r\ne5\) and \(r\mid F_j\), the standard
imprimitive-divisor lemma would give
\(\operatorname{ord}_r(5)=2\). Hence \(5\equiv-1\pmod r\), so the odd
prime \(r\) would divide 6; this is impossible for
\(r\equiv2\pmod3\). Therefore

\[
 \operatorname{ord}_{q_j}(5)=2r^j.                  \tag{6}
\]

This proves the congruence and size in (4), and also makes the \(q_j\)
distinct as \(j\) varies. Since \(q_j>r\) and \(q_j\equiv2\pmod3\),
maximality of \(r\) shows that \(q_j\nmid e\). Writing
\(e=r^j m_j\) with \(m_j\) odd, LTE and (6) give

\[
 v_{q_j}(5^e+1)
 =v_{q_j}(5^{r^j}+1)+v_{q_j}(m_j)
 =v_{q_j}(F_j),                                      \tag{7}
\]

which is odd by construction.

If the physical exponent at \(q_j\) were odd, then
\(q_j^{e_{q_j}}+1\) would be divisible by 3. This contradicts the
saturation (3). Hence \(e_{q_j}\) is even. The row on 5 supplies an odd
number of its \(e_{q_j}\) incoming copies by (7), so all other suppliers
together must supply an odd positive number. The row \(3^2\) supplies
only base 5, so none of these compensating copies comes from the stopped
singleton. Finally an even exponent at an odd base has

\[
 v_2(q_j^{e_{q_j}}+1)=1,                             \tag{8}
\]

proving the cost-one assertion.

## Global consequences and limitation

The total dyadic cost of all odd rows is \(a+1\). In the saturated odd
phase the rows \(3^2\) and \(5^e\) each cost one, as do the \(h\) rows in
(4). Hence

\[
 \boxed{v_r(e)\le a-1}                               \tag{9}
\]

for the largest prime \(r\equiv2\pmod3\) dividing \(e\). More
geometrically, the \(j\)-th compulsory compensation row has physical
value at least

\[
 q_j^2\ge(2r^j+1)^2.                                 \tag{10}
\]

If no prime \(2\bmod3\) divides \(e\), then (3) says that every prime
divisor of \(e\) is \(1\bmod3\). Thus the general conclusion replaces
the familiar all-exponent-primes-are-\(1\bmod3\) statement from a
sole-repeated-base argument by an explicit alternative: every offending
largest prime power in \(e\) creates distinct repeated recipients and
requires new incoming support.

This does not close the repeated-five singleton. A single exterior row
can in principle provide compensating copies to several \(q_j\), and the
even-exponent recipients in (4) spend only one dyadic unit each and do not
themselves supply 3. Neither the exact \(X=9\) cut nor the global cost
budget presently bounds that support strongly enough to contradict (9).
The result should therefore be used as a propagation/branching condition,
not as an exclusion of the singleton case.
