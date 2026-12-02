# A single fixed receiving base in the four-row limit

In any hypothetical unbounded sequence of transfers at residual width four, one can take a subsequence with exactly one fixed repeated base \(a\). All four residual row values grow, and the limiting simple binary forest has abundance \(2\) and sends odd factors only to \(a\). Its support is nonempty. The finite tail estimate gives \(a\le4\cdot10^{12}\). [All residual rows grow](erdos1052-four-row-fixed-successor.md) · [Bounded binary supplier and compactness](erdos1052-four-row-fixed-successor.md#a-bounded-supplier-in-the-remaining-binary-forest)

## Two fixed repeated bases cannot persist

At least one repeated base is fixed on a subsequence by the bounded binary supplier. All repeated bases cannot be fixed, since each repeated group has at most three simple descendants at width four. The fixed-support S-unit argument would bound every repeated power. This leaves only two cases with at least two fixed bases. [Fixed support and bounded descendants](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants)

If there are four repeated rows and exactly two fixed bases, the two moving-base rows must supply one another. Otherwise one growing row has successor supported on a fixed set, contradicting fixed-primitive-support finiteness. Reciprocity forces the two moving costs to be one. The costs at fixed bases are bounded, so the total residual cost and transfer are bounded. If there are three fixed bases, the single moving repeated row already has fixed successor support. [Fixed primitive support](erdos1052-four-row-fixed-successor.md#two-general-bounds) · [Reciprocity obstruction](erdos1052-k3-all-repeated-exclusion.md)

The remaining case has fixed repeated bases \(a,b\), a moving repeated base \(p\) and a growing simple row \(r\). The repeated row \(p^e\) must supply \(r\) as a primitive prime at order \(2e\) for sufficiently large rows. If it did not, every primitive prime at that order would belong to \(\{a,b\}\), which would bound the row. The simple row \(r\) receives its only copy from \(p^e\), so neither fixed origin can supply it. Their successors and the two other successors have the forms

\[
a^m+1=A p^u,\qquad b^n+1=B p^v,\qquad p^e+1=C r,\qquad r+1=E p^k,
\]

where \(A,B,C,E\) are supported on \(\{2,a,b\}\), \(u,v\ge1\) and \(u+v\le e\). The dyadic cost at each fixed base is bounded. If \(b\mid a^m+1\), write \(d=\operatorname{ord}_b(a)/2\); then \(m/d\) is odd, and LTE gives \(v_b(a^m+1)=v_b(a^d+1)+v_b(m/d)\). Hence \(A=O_{a,b}(m)\). The same proof gives \(B=O_{a,b}(n)\).

If \(k>0\), mutual supply makes the two moving costs one. If \(e\) is even, the cost of \(p^e\) is one and \(r\equiv1\pmod4\) because it divides an even-power successor. Both cases bound the total cost. Thus \(k=0\) and \(e\) is odd. Since \(r\) is primitive at order \(2e\), the divisor \(p+1\) is supported on \(\{2,a,b\}\).

On a subsequence on which \(e\) is composite, each proper divisor \(d>1\) of \(e\) requires a primitive prime at order \(2d\) in \(\{a,b\}\). These primes are distinct for distinct \(d\). There are at most two such divisors, and every prime divisor of composite \(e\) is then bounded in terms of \(a,b\). Thus composite \(e\) is bounded. If \(e\) is an unbounded prime, then eventually \(e>\max(a,b)\). For either fixed prime dividing \(p^e+1\), the order of \(p\) is two because order \(2e\) is too large. Its valuation is exactly its valuation in \(p+1\), by odd LTE. Thus \(C=p+1\), since the dyadic valuations also agree. Substituting \(r+1=E\) gives

\[
p^e+p+2=(p+1)E.
\]

The positive form \(\log((p+1)E/p^e)\) is \(O(p^{1-e})\), uses \(p,2,a,b\), and has coefficients \(O(e\log p)\). Matveev gives \(e=O_{a,b}(1+\log\log p)\) by absorbing \(\log e\). The same bound trivially applies on the bounded-\(e\) subsequence.

The other positive form \(\log(A(p+1)^u/a^m)\) uses only fixed bases, has coefficients \(O_{a,b}(m)\), and is \(O(u/p)\). This follows from \(a^m+1=Ap^u\) and \(u\log p\le m\log a+O(1)\). Matveev gives \(\log p=O_{a,b}(1+\log m+\log u)=O_{a,b}(1+\log m)\) since \(u=O(m)\). In turn

\[
m\log a\le\log A+u\log p
 \ll_{a,b} (1+\log m)^2
\]

by \(A=O_{a,b}(m)\) and \(u\le e=O_{a,b}(1+\log\log p)\). This bounds \(m\), a contradiction. [Matveev](https://www.mathnet.ru/eng/im314) · [Bang–Zsigmondy](https://zenodo.org/records/2131326)

## The exponent of the fixed base

Write the fixed repeated row as \(a^m\) with \(m\to\infty\). If \(m\) is odd, \(a\) must be Mersenne. An odd prime factor of \(a+1\) would force a second fixed residual row or a second fixed repeated base. Each divisor \(d>1\) of \(m\) needs its own primitive recipient at order \(2d\). At most three recipients are available, so \(m\) is an odd prime, the square or cube of an odd prime, or the product of two distinct odd primes.

If \(m=2^t n\) is even with \(n\) odd, then \(t\to\infty\). For any fixed \(t\ge1\), an odd divisor of \(a^{2^t}+1\) would again give a second fixed row or base. At least one of the moving residual rows has dyadic cost greater than one, because the cost of the fixed base is bounded. Its base is \(3\bmod4\), so \(a^m\) cannot supply it. Therefore at most two recipients are available for the distinct primitive layers of \(a^m+1\), one of order \(2^{t+1}d\) for each divisor \(d\mid n\). It follows that \(n=1\) or an odd prime. With only one recipient, \(n=1\) and \(a^{2^t}+1=2q^h\). For \(t\ge2\) the Størmer–Ljunggren and Fermat quartic bounds give \(h=1\). This applies whether the recipient row is simple or repeated. [Bang–Zsigmondy](https://zenodo.org/records/2131326) · [Quartic reduction, Lemma 2.4](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

With fewer than four repeated rows the odd exponent \(m\) is an odd prime or a prime square. For two repeated rows, the moving repeated row must supply a simple row, since its only other recipient would be the fixed \(a\). This leaves at most two recipients for \(a^m+1\). For three repeated rows, the same count holds if a moving repeated row supplies the only simple row. If \(a^m\) supplies it instead, the two moving repeats must supply each other, since otherwise one has fixed successor support. They both have cost one. If \(a^m\) supplied both of their bases, neither could return to \(a\) by reciprocity with a high row, and neither can supply the already supplied simple row. The two low rows would then have exactly the mutual successor equations used below, again with both valuation bounds strict. This is impossible, so at most two recipients are available for the fixed origin even when it supplies the simple row.

## When all four rows are repeated

Each of the three moving-base rows must supply another moving base, by fixed-primitive-support finiteness. On these three vertices there is either a directed three-cycle with no reciprocal pair, or a reciprocal pair of low rows and one high row \(z^g\). If the high row has moving incoming supply, its incoming and outgoing arrows must meet different low rows by reciprocity. This is the reciprocal pair together with a directed path through \(z^g\) from one low row to the other.

In the reciprocal-pair case, put \(c_z=v_2(z+1)\) and let \(C=O_a(1)\) be the sum of the three other costs. The residual abundance identity implies \(2^{c_z+C}/D\to1\), since all four row values grow. If \(D=Mz\), write \(z+1=2^{c_z}T\) with \(M,T\) odd. On a subsequence with \(C\) fixed, \(MT=2^C(1+1/z)/(2^{c_z+C}/D)\to2^C\), impossible because \(C\ge1\) and \(MT\) is odd. Thus \(z\nmid D\) eventually. If the high row has no moving incoming supply, the fixed origin must supply its entire exponent \(g\ge3\). Then \(m\) is odd and \(a\) is Mersenne.

Write \(d=\operatorname{ord}_z(a)/2>1\), since \(z\) cannot divide the fixed power of two \(a+1\). If \(z\mid m\), the exponent shapes above and \(d\mid(z-1)/2\) force \(m=z\ell\) for a distinct odd prime \(\ell\) and \(d=\ell\). The three distinct primitive orders at \(\ell,z,z\ell\) show that \(a^m\) supplies all three moving bases. Since \(a^m\) is high, reciprocity forbids the low pair returning to \(a\). Neither low row supplies \(z\) in this branch, so their equations are \(q^f+1=2r^j\) and \(r^h+1=2q^k\). The fixed origin supplies both low rows, making \(j<h\) and \(k<f\), independent of any additional supply from \(z^g\). Each row is then strictly smaller than the other, a contradiction.

Thus \(z\nmid m\). Since the high row receives all copies of \(z\) from \(a^m\), LTE gives the necessary condition

\[
v_z(a^d+1)=v_z(a^m+1)=g\ge3.
\]

In particular this branch requires a genuine higher primitive valuation at the moving high base. This excludes primitive valuations one and two even with no bound on the fixed exponent.

## Exact probes of the limiting forest

The [replay](erdos1052-width4-limit-forest-probes.py) uses the [uncapped terminal tail](erdos1052-uncapped-terminal-tail.md) with one receiving base, arbitrary charge, and no restriction on the number of simple rows, forks or terminals. It verifies the gap \([2-2^{-100},2)\) for the following fixed bases. An infinite forest of abundance \(2\) would have finite prefixes in the gap, so none of these can be the sole fixed base of an unbounded four-row family.

| Fixed base | Exact states |
| ---: | ---: |
| 8,191 | 37,893 |
| 65,537 | 6,489 |
| 131,071 | 223 |
| 524,287 | 444 |
| 6,700,417 | 679 |
| 167,772,161 | 494 |
| 2,147,483,647 | 458 |

For four small bases the same replay verifies explicit finite forests with abundance in \((2-2^{-160},2)\). It proves primality with PARI/GP, checks each exact successor and the uniqueness of its simple suppliers, and multiplies the abundance with rational arithmetic.

| Fixed base | Simple rows | Terminals |
| ---: | ---: | ---: |
| 3 | 46 | 20 |
| 5 | 56 | 20 |
| 7 | 50 | 15 |
| 11 | 56 | 16 |

These are forests with the specified repeated receiving base. An infinite limit at \(2\) remains open for those bases. The examples rule out using a gap of width \(2^{-160}\) at these supports without further conditions from the seed or residual supply graph.
