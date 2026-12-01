# An elementary exclusion at binary transfer three

The only unitary perfect number with binary odd transfer \(3\) is
\(90\). This gives an elementary proof of the transfer-three case
of the [small-transfer enumeration](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest),
and excludes two unary seed arms at that transfer even with an
internal supplier of the repeated prime.

Use the [binary group and residual decomposition](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).
The binary group consists of \(2^a\) and its simple odd forest.
The residual odd components include a repeated power \(3^e\),
\(e\ge2\), because the binary group transfers one copy of \(3\)
to a repeated base. Let \(S\) be the sum of the 2-adic costs of
the simple rows in the binary forest. The product of their odd
successors cancels against the product of the simple rows, with
net odd transfer \(3\) from the group including \(2^a\). Hence its
abundance is \(3\cdot2^{S-a}\). It is greater than one and less
than two, because the residual group is nonempty and has abundance
greater than one. This forces \(S=a-1\). The binary simple forest
therefore has abundance
\[
A=\frac{3/2}{1+2^{-a}},
\]
and the residual group has abundance \(4/3\).

For every residual odd prime power the input is odd and its
successor is even. The 2-adic valuation of the residual product
of abundances is exactly two, so there are at most two residual
components. A single repeated \(3^e\) contributes at most \(10/9\).
If there are two components, their product is at most
\((10/9)(6/5)=4/3\), with equality only at \(3^2\) and \(5\).
Thus the residual components are exactly \(9,5\), and neither
\(3\) nor \(5\) can be a simple prime in the binary forest.

## If all binary terminals are pure

This includes direct transfer from \(2^a+1\) and transfer from an
internal row. A pure terminal \(t\) has \(t+1=2^u\); since \(t\)
is prime and \(3\) is unavailable, the exponent \(u\) is an odd
prime at least three. Assign each simple vertex to one of its
terminal descendants. The vertices assigned to a fixed terminal
\(t\) lie on a single ancestor chain, since every simple prime has
at most one parent. Enumerate these assigned primes upwards from
\(t\). Even if some intermediate vertices are skipped, the prime
at index \(j\) is at least \(2^j(t-1)+1\). Multiplying these upper
bounds on the abundance factors telescopes and gives an abundance
cap \((t+1)/(t-1)\) for the assigned chain.

The forest abundance is therefore bounded above by the product of
these caps over all possible odd exponents \(u\ge3\), even allowing
composite exponents. The first three factors have product
\((4/3)(16/15)(64/63)\). For the rest,
\[
\prod_{\substack{u\ge9\\u\text{ odd}}}
 (1-2^{1-u})^{-1}
\le \left(1-\sum_{\substack{u\ge9\\u\text{ odd}}}2^{1-u}\right)^{-1}
=\frac{192}{191}.
\]
Thus
\[
A\le\frac{786432}{541485}<\frac{16}{11}.
\]
The exact target is at least \(16/11\) for \(a\ge5\).
Hence \(a\le4\).

If \(a\) is odd, \(3\mid2^a+1\), so the unique transfer of \(3\)
is direct. At \(a=1\) the seed is \(3\) and there are no simple
roots, giving \(2\cdot9\cdot5=90\). At \(a=3\) the seed is \(9\)
and supplies two copies of \(3\), which is impossible. If \(a=2\)
the seed is \(5\), forbidden in the binary forest. If \(a=4\)
the seed is the simple root \(17\), whose successor \(18\)
supplies two copies of \(3\), again impossible.

## If the binary transfer is spent at a terminal

In this case \(3\) does not divide the seed \(2^a+1\), so \(a\)
is even and the seed is \(2\bmod3\). All its prime factors are
simple in the binary forest. At least one seed root \(R\) is
\(2\bmod3\). Its row supplies \(3\), and therefore it is the
unique charged terminal. So \(R+1=3\cdot2^u\).
Every prime divisor of \(2^a+1\) for even \(a\) is \(1\bmod4\):
the order of \(2\) has 2-part \(2^{v_2(a)+1}\), which is divisible
by four. Consequently \(u=1\) and \(R=5\), contradicting that
\(5\) belongs to the residual group.

These cases yield only \(90\), and its unitary divisor sum is
\((2+1)(9+1)(5+1)=180\).
