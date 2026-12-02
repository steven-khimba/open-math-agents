# The only two-row Mersenne anchor is 27, 7

The [bounded two-row analysis](erdos1052-bounded-denominator-finiteness.md#classifying-the-bounded-two-row-part) reduces a downstream pair with one simple row and no return to the equations
$$
p=2^c-1,\qquad q=2^d-1,\qquad p^e+1=(p+1)q,
$$
where $p,q$ are prime and $e\ge3$ is odd. The unique pair is $(p^e,q)=(27,7)$. Together with the return case and the reciprocal repeated-row exclusion, this leaves $(9,5)$ and $(27,7)$ as the only possible closed downstream pairs containing a repeated row. This classifies an isolated pair of successor equations. It does not assert that a full unitary perfect number realises each pair.

## Congruence sieve

Here $q>p$, so $d>c$. The odd integer $(p^e+1)/(p+1)$ is congruent to $e$ modulo $p+1$. Thus $e\equiv-1\pmod{2^c}$ and $e\ge p$. Reducing the same alternating sum modulo $p$ gives $q\equiv1$, so $2^{d-1}\equiv1\pmod{2^c-1}$, forcing $c\mid d-1$. Modulo $2^{c-1}-1$ the base $p$ is 1. The alternating sum is then 1 again, so $(c-1)\mid d-1$. The order of 2 modulo $2^a-1$ is exactly $a$ for $a\ge2$ by size, and the divisibility with $a=1$ is automatic. In particular $c(c-1)\mid d-1$.

Assume $c>2$. As the exponent of a Mersenne prime, $c$ is itself prime, hence odd. Inductively suppose $c\equiv1\pmod{2^j}$, starting at $j=1$. Take the prime modulus $\ell$ in row $j$ of the table. The order of 2 modulo $\ell$ is $2^{j+1}$ because $2^{2^j}\equiv-1$. Write $\ell-1=2^h u$ with $u$ odd. Here $h\le 2^j+1\le c$, so $2^h\mid e+1$. Also $p$ is nonzero modulo $\ell$, since $p$ is prime and $p\equiv3\pmod4$ while $\ell\equiv1\pmod4$. Consequently
$$
\left(p\big((p+1)2^d-p-2\big)\right)^u=(p^{e+1})^u\equiv1\pmod\ell .
$$

Suppose $c\not\equiv1\pmod{2^{j+1}}$. Then $c\equiv1+2^j$ and $p\equiv-3\pmod\ell$. Since $2^j\mid d-1$, either $2^d\equiv2$ or $2^d\equiv-2$. The base in the last displayed congruence is then 9 or $-15$, respectively. Both fail the necessary congruence in every row of the table.

| $j$ | Prime $\ell$ | $h$ | $9^u\bmod\ell$ | $(-15)^u\bmod\ell$ |
| --- | --- | --- | --- | --- |
| 1 | 5 | 2 | 4 | 0 |
| 2 | 17 | 4 | 9 | 2 |
| 3 | 257 | 8 | 9 | 242 |
| 4 | 65537 | 16 | 9 | 65522 |
| 5 | 641 | 7 | 77 | 210 |
| 6 | 274177 | 8 | 1071 | 110468 |

This forces $c\equiv1\pmod{128}$ and $c\ge129$. The finite residue method was suggested by the [Mersenne reduction's modular certificates](https://github.com/lefttosolve2/open-math-agents/blob/3958d588074ea91064cb314f64795b307270a0b2/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean). The modulus data can be verified without a precomputed factor table.

## Excluding all remaining large primes

Set $B=\max(e,c+d)$. The exact identity
$$2^{c+d}=p^e+p+2$$
gives $B\le1+e\log_2 p\le2e^2$, using $e\ge p$. The positive form $\Lambda=2^{c+d}p^{-e}-1=(p+2)/p^e$ satisfies $\log\Lambda<-(e-2)\log p$. For the two rational bases 2 and $p$, the [real multiplicative form of Matveev's estimate](https://www.mathnet.ru/eng/im314) gives
$$
-\log\Lambda< 10^{10}(1+\log(2B))\log p.
$$
For example, the constant $1.4\cdot30^5\cdot 2^{4.5}\log 2$ is smaller than $10^{10}$, using field degree 1 and heights $\log2,\log p$. Together these imply $e-2<10^{10}(1+\log(4e^2))$. For $e\ge4$ the right side is at most $10^{10}(1+3\log e)$. The ratio $(e-2)/(1+3\log e)$ increases for $e\ge4$ and exceeds $10^{10}$ already at $e=2^{128}$. This contradicts $e\ge p=2^c-1>2^{128}$.

It remains that $c=2$ and $p=3$. The identity is $2^{d+2}=3^e+5$. Reduction modulo 9 gives $d+2\equiv5\pmod6$. Since $d$ is prime, $d=3$. Substitution gives $e=3$ and $q=7$. The two row identities are $27+1=4\cdot7$ and $7+1=8$.

## Exact arithmetic replay

```python
from math import isqrt

for j, ell in enumerate([5, 17, 257, 65537, 641, 274177], 1):
    assert ell % 4 == 1
    assert all(ell % d for d in range(2, isqrt(ell) + 1))
    assert pow(2, 2**j, ell) == ell - 1
    even_part = (ell - 1) & (1 - ell)
    assert even_part <= 2**(2**j + 1)
    odd_part = (ell - 1) // even_part
    assert pow(9, odd_part, ell) != 1
    assert pow(-15, odd_part, ell) != 1
assert 3**3 + 5 == 2**(3 + 2)
```
