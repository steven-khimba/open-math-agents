# Prime-power layers force an increase or a non-Mersenne recipient

Let \(p=2^d-1\) be a Mersenne prime and let \(e\ge3\) be odd. For each prime power \(\ell^j\mid e\), with \(j\ge1\), the odd part of \(p^e+1\) supplies a prime \(q\) that is either greater than \(p\) or is a non-Mersenne prime. The primes so supplied can be chosen distinct for the \(\Omega(e)\) prime-power divisors of \(e\), where \(\Omega\) counts with multiplicity.

## Proof

Write \(m=\ell^j\) and \(s=\ell^{j-1}\), and take the layer

\[
 L=\frac{p^m+1}{p^s+1}.
\]

This odd integer exceeds one and divides \(p^e+1\). If a prime \(q\mid L\) also divided \(p^s+1\), the lifting-the-exponent identity would give \(q=\ell\). In that event \(\operatorname{ord}_{\ell}(p)\) divides both \(2\ell^{j-1}\) and \(\ell-1\) and does not divide \(\ell^{j-1}\), so it equals two. This would give \(\ell\mid p+1\), impossible. The order at each \(q\mid L\) is \(2\ell^i\) for some \(i\le j\). A smaller \(i\) would put \(q\) in the denominator, so the order is \(2\ell^j\). Different layers have different orders and disjoint prime supports.

Suppose all factors of \(L\) are Mersenne primes and let \(q_0=2^k-1\) be the smallest. If \(q_0\le p\), then \(p^s\equiv-1\pmod{2^k}\). The alternating quotient defining \(L\) is therefore \(\ell\pmod{2^k}\). Every prime factor of \(L\) is \(-1\pmod{2^k}\), so \(\ell\equiv\pm1\pmod{2^k}\). Since \(\ell>1\), this implies \(\ell\ge q_0\), while the exact order implies \(2\ell^j\mid q_0-1\). This proves the claimed alternative.

The same proof gives a stronger restriction on a descending Mersenne arrow. If a layer contains a Mersenne prime at most \(p\), let \(q_0=2^k-1\) be its smallest Mersenne prime. Then the layer also has a non-Mersenne prime \(r\) with \(v_2(r+1)<k\). Otherwise all its factors would again be \(-1\pmod{2^k}\), yielding the same contradiction. When \(e\) is prime, this applies to every descending Mersenne arrow from \(p^e\), because \(p+1\) has no odd part.

There is also a full-row version for arbitrary odd \(e\). Choose the smallest Mersenne prime \(q_0=2^k-1\) dividing \(p^e+1\), assuming \(q_0\le p\). Its order for base \(p\) is \(2t\) for an odd \(t\mid e\), and \(t>1\) since \(p+1\) is a power of two. The quotient \((p^t+1)/(p+1)\) divides \(p^e+1\), contains \(q_0\), and is \(t\pmod{2^k}\). If every factor of this quotient had cost at least \(k\), then \(t\equiv\pm1\pmod{2^k}\), yielding \(t\ge q_0\) against \(2t\mid q_0-1\). Thus a non-Mersenne recipient of cost below \(k\) is necessary. In particular, if all recipients are Mersenne, every one is larger than \(p\).

The descending arrow can actually occur. For example, \(31^3+1=32\cdot7^2\cdot19\), and the Mersenne recipient 7 has cost three while the non-Mersenne recipient 19 has cost two. The [PARI sample replay](erdos1052-mersenne-prime-power-layers.gp) checks primality and exact orders in thirteen layers, including this example.

## Consequences at any width

Call a set of odd rows closed if it contains every odd prime base in the successor of each of its rows.

- A nonempty finite closed set of repeated rows cannot consist entirely of Mersenne bases. An even-exponent row needs an odd successor factor and cannot supply a prime \(3\bmod4\), so all exponents in such a set would be odd. The largest base would then need a larger Mersenne or a non-Mersenne recipient.
- If a finite closed set consists of Mersenne bases with some simple rows, any even repeated exponent is still impossible. If there is a repeated row, the largest repeated base \(p\) must supply at least \(\Omega(e)\) distinct larger simple rows. These simple Mersenne rows are terminal, since their successors are powers of two.
- In a finite closed set of repeated rows, every sink strongly connected component contains a non-Mersenne base. A sink component has no outgoing arrow leaving it, so it is itself closed.

## Four high repeated rows

Suppose a closed set consists of four repeated rows, each of dyadic cost at least two. The [reciprocity argument](erdos1052-k3-all-repeated-exclusion.md) forbids reciprocal arrows. Each row has at least one recipient, and each non-Mersenne row has at least two. Indeed its base plus one supplies an odd prime, whereas Bang–Zsigmondy also provides a primitive prime at order \(2e\). Four vertices have at most six arrows. Hence there are at most two non-Mersenne rows, and the preceding result forces at least one. The [primitive divisor order property](https://doi.org/10.1017/S1446788715000269) applies without exception here since the base is odd and \(2e\ge6\).

If there are two non-Mersenne rows \(X,Y\), there are six arrows. Write the Mersenne bases as \(A<B\). Each is a singleton supplier, so their mutual edge is \(A\to B\). Relabel the two other bases so \(B\to X\). Then \(X\to A,Y\) and \(Y\to A,B\) are forced by the complete orientation and the recipient counts.

If there is just one non-Mersenne row \(X\), let \(A<B<M\) be the Mersenne bases. The layer lemma forces \(M\to X\) and forces the exponent at \(M\) to be prime, because there is only one possible witness. Thus \(X\) supplies \(A,B\) and does not supply \(M\). There is at most one other row with two recipients. The possibilities for the three Mersenne suppliers are as follows.

| Recipients of \(A\) | Recipients of \(B\) | Recipients of \(M\) |
| --- | --- | --- |
| \(M\) | \(M\) | \(X\) |
| \(B\) | \(M\) | \(X\) |
| \(B,M\) | \(M\) | \(X\) |
| \(B\) | \(M\) | \(A,X\) |

For this list, a singleton Mersenne edge must go to a larger Mersenne unless its target is \(X\). A branching \(B\) would have targets \(A,M\). A prime exponent could not supply smaller Mersenne \(A\) with all factors Mersenne. An odd composite exponent has at least two prime-power layers, which would require two larger or non-Mersenne recipients, whereas only \(M\) is available. If \(M\) is the second branch, the only possible Mersenne recipient is \(A\), since otherwise \(B\) has no legal target. In this last line the descending-arrow restriction gives \(v_2(X+1)<v_2(A+1)\). Also \(A\ne3\) because any Mersenne prime \(M>3\) is \(1\bmod3\). Both odd recipient bases of \(X\) are then \(1\bmod3\), which makes the dyadic cost of \(X\) odd by reducing \(X+1\) modulo 3. Consequently \(A\ge31\).

These are necessary conditions. Other four-row shapes, including those with a simple row or a low-cost repeated row, lie outside this argument.

## No base 3 and an exact finite exclusion

The square case of the Nagell–Ljunggren equation, as recalled in [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037), excludes a square value of \((x^n-1)/(x-1)\) with negative \(x<-1\) and odd \(n>1\). Thus a singleton arrow from a Mersenne source \(P\) satisfies

\[
 \frac{P^e+1}{P+1}=Q^h,\qquad h\text{ odd}.
\]

If \(P>3\), then \(P\equiv1\pmod3\) and the displayed quotient is \(1\pmod3\), so \(Q\equiv1\pmod3\). In particular an odd-exponent row at \(Q\) cannot supply 3.

This excludes base 3 from every one of the four-row shapes above. With two non-Mersenne rows, \(A=3\) would require both \(B\to X\) singleton and \(X\to3\). With one non-Mersenne row, the first three lines would require both \(M\to X\) singleton and \(X\to3\). In the last line the direct \(M\to A=3\) arrow is itself impossible.

In fact all four bases are \(7\bmod24\). The Mersenne bases are \(1\bmod3\) and \(7\bmod8\) now that 3 is excluded. In the one-non-Mersenne case the odd part of \(X+1\) consists of Mersenne factors, so \(X\equiv1\pmod3\) and \(v_2(X+1)\) is odd. In the two-non-Mersenne case \(X\equiv1\pmod3\) by the singleton \(B\to X\), and the odd support of \(Y+1\) is contained in \(\{A,B\}\). This gives \(Y\equiv1\pmod3\), then the odd part of \(X+1\) is supported on \(\{A,Y\}\). Thus both non-Mersenne costs are odd, and being at least two are at least three. Every singleton exponent is therefore \(7\bmod8\), by evaluating its odd-power quotient at a base \(-1\bmod8\).

Every shape includes an increasing singleton Mersenne-to-Mersenne arrow. In such an arrow \(P\to Q\) the exponent \(e\) is prime and \(\operatorname{ord}_Q(P)=2e\). The [exact order scan](erdos1052-mersenne-order-scan.gp) proves primality of all Mersenne primes through index 521, factors their group orders with proven prime factors, and checks all increasing pairs. Only \((P,Q,e)=(3,7,3)\) has an eligible order. This excludes every closed four-row shape considered here whose Mersenne indices are at most 521. The scan does not constrain still larger indices.

## Faster growth along singleton chains

The same odd-power restriction gives a quantitative result independent of the four-row cap. Take a singleton arrow from a repeated odd exponent at \(P=2^d-1\) to \(Q=2^c-1\). We have \(c>d\) and \(e\equiv-1\pmod{2^d}\), the latter by reducing the displayed quotient modulo \(2^d\). Also \(e\mid 2^{c-1}-1\), because its order at \(Q\) is \(2e\). Put \(J=(2^{c-1}-1)/e\). As \(c-1\ge d\), the numerator and denominator are both \(-1\pmod{2^d}\), so \(J\equiv1\pmod{2^d}\). If \(c\ge5\), then \(2^{c-1}-1\) is composite by the difference of two squares, whereas \(e\) is prime. Therefore \(J\ge2^d+1\) and \(e\ge2^d-1\), giving

\[
 Q=2eJ+1\ge2^{2d+1}-1,\qquad c\ge2d+1.
\]

The only exception is \(3^3\to7\), with indices 2 and 3. Thus a chain of \(m\) such singleton rows spends at least \(2^m-1+m\) units of dyadic cost. Indeed its \(i\)-th index is at least \(2^{i-1}+1\), including the possible exceptional first step.

For an application, let \(C\) be a strongly connected component of the direct supply graph with at least two rows. Let \(s>0\) of its rows be high-cost repeated rows with one odd recipient in the full graph, let \(c_s\) be their total cost, and let \(K\) be the number of internal edges leaving other rows. A cycle entirely of singleton rows would violate strict increase, so each singleton lies on a path starting at one of the \(K\) edges. Following each path until it meets another kind of row or a previously assigned singleton partitions the \(s\) rows into at most \(K\) chains. This covers all of them by strong connectivity. For lengths \(m_1,\ldots,m_K\) padded by zeros, convexity gives

\[
 c_s\ge\sum_{i=1}^{K}(2^{m_i}-1+m_i)\ge K(2^{s/K}-1)+s.
\]

This bounds the ratio of singleton rows to edges from other rows in terms of the dyadic cost. The number of those other edges is still an independent quantity.
