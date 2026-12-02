# Three residual rows: three repeated bases are impossible

Assume the usual [compressed residual closure](erdos1052-compressed-suppliers.md) for a unitary perfect number. If the residual group consists of exactly three odd prime powers with three distinct bases and exponents at least two, every odd successor factor is one of those bases. Draw an arrow from a row to each distinct odd base in its successor. Each row has an outgoing arrow, since \(p^e+1\) has an odd factor for odd \(p\) and \(e\ge2\). No arrow returns to its own base. Call the dyadic cost high if it is at least two and low if it equals one.

Two facts constrain the arrows.

- A high row has base \(3\bmod4\) and an odd exponent. A donor to that base also has an odd exponent and is a nonsquare modulo the recipient. Quadratic reciprocity prevents the high row returning to the donor. For a donor \(3\bmod4\), the high base is a square modulo it, where \(-1\) is a nonsquare. For a donor \(1\bmod4\), the high base is a nonsquare modulo it, where \(-1\) is a square, and the high exponent is odd.
- An odd exponent \(e\ge3\) with exactly one odd successor base \(q\) forces \(p+1\) to be a power of two. A primitive divisor of \(p^{2e}-1\) divides \(p^e+1\), equals \(q\), and has order \(2e\), so \(q\nmid p+1\). Bang–Zsigmondy has no relevant exception here since \(p\) is odd and \(2e\ge6\). A proper divisor \(t>1\) of \(e\) would give a nontrivial odd prime divisor of \(p^t+1\), necessarily \(q\) as \(e/t\) is odd. This would contradict its order, so \(e\) is prime. In particular a low row with odd exponent must have two distinct recipients.

## Three, two or zero high rows

With three high rows, every row has an arrow and no pair can have reciprocal arrows. Hence there is a directed three-cycle with precisely one recipient per row. All bases are therefore Mersenne. An arrow \(p^e\to q\), with \(p=2^d-1\) and \(q=2^c-1\), satisfies

\[
 q^h=(p^e+1)/(p+1),\qquad \operatorname{ord}_q(p)=2e.
\]

If \(c\le d\), the alternating quotient modulo \(2^c\) gives \(e\equiv(-1)^h\pmod{2^c}\). Since \(e>1\), either sign gives \(e\ge 2^c-1=q\). But the order requires \(2e\mid q-1\). So every edge would strictly raise the Mersenne index, which is impossible on a cycle.

With two high rows, a low row with even exponent cannot supply either high base. If the low exponent is odd, both high bases are its recipients. Neither high row can return to it, so they would have to supply one another, also impossible.

With zero high rows the total dyadic cost is three, so the binary transfer is 5 or 7. Transfer 5 would require residual abundance \(8/5\), greater than \((1+1/9)(1+1/25)(1+1/49)\), the upper bound from distinct repeated bases. Transfer 7 is excluded by the [unrestricted prime transfer certificate](erdos1052-prime-transfer-exact.md).

## Exactly one high row

Write the high row as \(p^e\). Both low exponents cannot be odd, since both would have an arrow to \(p\), leaving the high row without a recipient. If both low exponents are even, each low row must supply the other. Write their equations as

\[
 q^f+1=2r^h,\qquad r^g+1=2q^k,\qquad h\le g,\quad k\le f.
\]

Both inequalities being strict would imply both \(q^f<r^g\) and \(r^g<q^f\). By symmetry take \(h=g\). Substitution gives \(q^f=4q^k-3\), hence \(q^k\mid3\), and so \(r^g=5\), incompatible with \(g\ge2\).

It remains that \(q^f\) is low with odd \(f\), and \(r^g\) is low with even \(g\). The arrow facts force \(q\) to supply both, \(p\) to supply only \(r\), and \(r\) to supply only \(q\). In particular \(p=2^d-1\), \(r\ge2e+1\ge7\), and

\[
 p^e+1=(p+1)r^h,\qquad q^f+1=2p^\alpha r^\beta,\qquad r^g+1=2q^k,
 \qquad \alpha,\beta,h,k\ge1.                          \tag{1}
\]

If \(k=f\), the last two equations give \(r^g=4p^\alpha r^\beta-3\) and therefore \(r=3\), impossible. Hence \(q\mid D\), since the only residual supply to \(q^f\) comes from \(r^g\) and is less than full. The total dyadic cost is \(d+2\), so the residual abundance in \((1,2)\) gives

\[
2(p+1)<D<4(p+1).
\]

If \(r\mid q+1\), let \(j=v_r(q+1)\ge1\). In that event \(g>j\), because \(q\ge2r^j-1>r^j\) and \(r^g=2q^k-1>q^k\). Reducing the last equation of (1) modulo \(r^j\) gives \(1\equiv2(-1)^k\pmod{r^j}\), impossible for \(r\ge7\). Since \(q\equiv1\pmod4\), its successor has a nontrivial odd factor, which must now be \(p\). Thus \(q+1=2p^j\) for some \(j\ge1\). The bound \(q\le D<4(p+1)\) rules out \(j\ge2\) for every \(p\ge3\), so \(q=2p-1\). Since \(D>q\) and \(q\mid D\), oddness gives \(D\ge3q\). For \(p\ge7\), \(3(2p-1)>4(p+1)\). Thus \(p=3\), \(q=5\), and the only odd multiple of five in \((8,16)\) is 15. The [uncapped transfer-15 certificate](erdos1052-transfer15-exclusion.md) eliminates it.

This completes the three-repeated-base case. Together with the [one-repeated-base exclusion](erdos1052-k3-sole-repeated-exclusion.md), the remaining case at exactly three residual rows has two repeated bases and one simple row of dyadic cost one. The proofs use the stated arithmetic theorems and exact search certificates.

The strictly increasing Mersenne-index argument also applies at larger widths to any cycle whose rows are repeated with odd exponents and each have only one odd recipient. In particular every nonempty closed set of high repeated rows contains at least four rows and has a vertex with at least two odd recipients. For the size bound, one and two rows cannot contain a directed cycle because there are no self-loops or reciprocal arrows, and three rows would be the prohibited singleton cycle. For the branching bound, if every row had one recipient then any directed cycle in the finite closed set would be a singleton cycle.
