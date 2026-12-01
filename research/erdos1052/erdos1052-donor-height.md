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
