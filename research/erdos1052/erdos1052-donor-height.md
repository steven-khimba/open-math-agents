# A logarithmic improvement to the column height cutoff

For an odd prime \(p\) in a unitary perfect number \(n\), let
\[
 V_p=v_p(n)-v_p(2^a+1)=\sum_{w\text{ odd component}}v_p(w+1),
 \qquad a=v_2(n).
\]
Here an odd component is a full prime power \(q^{v_q(n)}\).
Subtracting the binary seed is important when bounding supply from
odd components. All logarithms below are natural.

## Valuation from bounded donors

Uniformly for odd primes \(p\) and real \(Y\ge4\), the sum over all
odd prime powers, and therefore over the actual donors, satisfies
\[
 \sum_{\substack{w\le Y\\w\text{ odd prime power}}}v_p(w+1)
 \le \frac{9Y}{p\log Y}+60\sqrt Y.                 \tag{1}
\]
For prime donors, sum the congruence \(w\equiv-1\pmod {p^j}\) over
\(j\ge1\). For \(p^j\le\sqrt Y\), the
[Montgomery–Vaughan Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708)
gives at most \(4Y/(\varphi(p^j)\log Y)\) prime donors. Summing over
\(j\) gives at most \(9Y/(p\log Y)\), since
\(\sum_{j\ge1}1/\varphi(p^j)=p/(p-1)^2\le9/(4p)\).
For \(p^j>\sqrt Y\), count all integers in each progression by
\(Y/p^j+1\). The geometric sum and the number of exponents with
\(p^j\le Y+1\) give at most \((3/2)\sqrt Y+\log(Y+1)/\log 3\),
which is at most \((5/2)\sqrt Y\).

For repeated prime powers and \(Y\ge16\), there are at most
\(8\sqrt Y/\log Y\) odd prime squares, by Brun–Titchmarsh with
modulus 2 through \(\sqrt Y\). The number of powers of exponent
at least 3 is at most \(Y^{1/3}\log Y\), by counting all bases
up to \(Y^{1/3}\) for each exponent. Every such donor contributes
at most \(\log(Y+1)/\log p\le2\log Y\). This gives at most
\((16+40)\sqrt Y\) for repeated powers, since
\((\log Y)^2Y^{-1/6}\le144/e^2<20\). At \(4\le Y<16\) the only
possible odd repeated donor is 9, which fits the same error.
These estimates prove (1).

Suppose \(V_p\ge2\) and \(V_p\ge4096p\log V_p\). Set
\[
 Y_p=\frac{p V_p\log V_p}{144}.
\]
This is at least \(\sqrt{V_p}\ge4\). Indeed \(\log 2>2/3\)
and \(p\ge3\) give \(V_p\ge8192\) and
\(p\sqrt{V_p}\log V_p>144\). The first term of (1) is at most
\(V_p/8\), and the second is at most \(5V_p/64\) by the
dominance assumption. Consequently more than \(3V_p/4\) units of
valuation come from donors \(w>Y_p\). This improves the
elementary linear cutoff in \(pV_p\) by a logarithmic factor.

## Uniform small-column consequence

Fix \(r>2\) and \(0<\eta<1\). Among prime rows \(x\), consider those
with an odd divisor \(p\mid x+1\) such that
\(p\le(x+1)^{1/r}\), but with at most \(3V_p/4\) supply from
odd donors above
\[
 (x+1)(\log(x+1))^\eta .
\]
The total charge \(\sum_{x>H}1/(x+1)\) of these rows tends to zero
as \(H\to\infty\), uniformly in \(n\). The statement permits
an existential choice of the deficient column at each row.

To verify this, choose \(0<\delta<1-\eta\), and write
\(\mu(p)=1/[p(1+\log p)^\delta]\). Its sum over odd primes is finite:
the usual prime-counting upper bound gives a contribution
\(O(j^{-1-\delta})\) from \([2^j,2^{j+1})\).
For any \(c>0\), the rows with some \(p\mid x+1\) and
\(V_p\le c\mu(p)(x+1)\) have total charge at most
\(c\sum_p\mu(p)\). In fact each such row is counted in a column
with \(1/(x+1)\le c\mu(p)/V_p\), and there are at most \(V_p\)
rows in that column by the ledger. A selected column always has
\(V_p>0\).

For every other row, put \(X=x+1\). A small column
\(p\le X^{1/r}\) satisfies
\[
 V_p>W:=\frac{cX}{p(1+\log p)^\delta}.
\]
Take \(c\le1\). As \(X\to\infty\), uniformly for these columns,
\(\log W\gg_r\log X\) and
\[
 \frac{W}{p\log W}\gg_{c,\delta}
 \frac{X^{1-2/r}}{(1+\log X)^{1+\delta}}\longrightarrow\infty .
\]
Since \(u/\log u\) increases for \(u>e\), the dominance assumption
for \(V_p\) holds beyond a uniform cutoff. The improved threshold
then satisfies \(Y_p\gg_{c,r,\delta}X(\log X)^{1-\delta}\),
which eventually exceeds \(X(\log X)^\eta\). Thus only the
rows of total charge at most \(c\sum_p\mu(p)\) can fail the
conclusion once \(H\) is sufficiently large. Taking \(c\) small
proves the uniform claim.

In particular, when a row has many distinct odd factors of
\(x+1\), at least one lies in a fixed small-column range
\(p\le(x+1)^{1/r}\). Outside arbitrarily small charge, its column
must receive most of its odd supply from heights a logarithmic
factor above that row. This is a restriction on where the other
valuation comes from. It does not bound the charge of the original
height-gap rows, since their far supplies can come from repeated
powers with negligible individual charge.

## A cut by donor base and its exponent contribution

For odd primes \(p,r\), define
\(b_p(r)=v_p(r^{p-1}-1)\). If \(p\mid r^{e_r}+1\), put
\(d=\operatorname{ord}_p(r)/2\). Then \(e_r/d\) is odd,
\(2d\mid p-1\), and lifting the exponent twice gives
\[
 v_p(r^{e_r}+1)=v_p(r^d+1)+v_p(e_r)=b_p(r)+v_p(e_r).
\]
Indeed \(p\nmid d\), \(p\nmid r^d-1\) and
\(p\nmid(p-1)/(2d)\). The first term depends only on the
donor base. The sum of both terms is also an upper bound
when \(p\nmid r^{e_r}+1\).

For all sufficiently large \(B\), uniformly for odd primes
\(p\le B^{1/4}\),
\[
 \sum_{\substack{r\le B\\r\text{ odd prime}}} b_p(r)
 \le 7B/\log B.
\tag{2}
\]
There are \(p-1\) solutions of \(u^{p-1}\equiv1\pmod{p^j}\),
all units. Each of the \(p-1\) solutions modulo \(p\) lifts
uniquely, since the derivative is nonzero modulo \(p\).
For \(p^j\le\sqrt B\), Brun–Titchmarsh applied to these
classes gives a total over \(j\) bounded by
\(4B\sum_{j\ge1}p^{1-j}/\log B\le6B/\log B\).
For \(p^j>\sqrt B\) use the bound \(B/p^j+1\) per class,
and only \(j\le(p-1)\log B/\log p\) can contribute. The
remaining sum is at most
\(\tfrac32p\sqrt B+p^2\log B/\log p=o(B/\log B)\),
uniformly for \(p\le B^{1/4}\). This proves (2).

For a set of odd receiving primes \(P\subset[W,B^{1/4}]\)
with \(W\ge3\), define
\[
 D(P,B)=\sum_{p\in P}(V_p-7B/\log B)_+\log p,
 \qquad
 J(P,B)=\sum_{\substack{r>B\\r\text{ odd base of }n}}
               \sum_{\substack{p\in P\\ p\mid r^{e_r}+1}} b_p(r)\log p.
\]
Using the exact odd ledger and (2) at each \(p\) gives
\[
 D(P,B)\le J(P,B)+
 \sum_{r\text{ odd base of }n}\sum_{p\in P}v_p(e_r)\log p,
 \qquad e_r=v_r(n).
\tag{3}
\]
The final term in (3) is at most
\(\sum_{r:e_r\ge W}\log e_r\). If \(e_r\le F(a)\) for all
odd bases and \(a=v_2(n)\), the dyadic row budget bounds this
by \((a+1)\log F(a)\). It is zero when \(F(a)<W\).
An unconditional bound for the same term is
\((\log W)/(W\log3)\cdot\log n\), since \((\log u)/u\)
decreases for \(u\ge W\) and \(e_r\log3\le e_r\log r\).
Either upper bound can be used in (3).

In the [high-valuation bands](erdos1052-receiving-columns.md#a-stronger-condition-from-the-full-incoming-ledger),
write \(Y=Y(2Z+1)\), take \(B=Z/Y\), and let \(P\) be any
of the high receiving primes in \([W,Y]\), where \(W\ge3\).
Then \(Y\le B^{1/4}\) for sufficiently large \(Z\). Each
such prime has \(V_p>tZ/[p(1+\log p)^\delta]\), so
\(7B/\log B=o(V_p)\) uniformly for fixed \(t>0\) and
\(0<\delta<1\). Consequently (3) bounds the total demanded
weight \((1-o(1))\sum_{p\in P}V_p\log p\) by two terms.
The base term uses only donor bases above \(Z/Y\), and
a contribution through the exponent term uses donors with
exponents at least \(W\). If the exponent term accounts
for at least half the demand, then
\(\log n\gg (W/\log W)\sum_{p\in P}V_p\log p\).
The estimate permits large contributions to \(J(P,B)\)
from very large bases, even when the number of rows is bounded
by the dyadic budget.
