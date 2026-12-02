# A four-child star at the width-nine frontier

Consider a five-row fixed set with one repeated row $p^e$ and four simple children, all directly supplied by $p^e$. The [fixed-set reduction](erdos1052-width9-fixed-frontier.md) gives $p\le10^{13}$. Such a star requires $e\equiv1\pmod4$, exactly one returning child, and $p\in\{5,13,61,16381,1048573\}$.

## The return congruences

For even $e$, the four children divide an odd square plus one, hence are $1\bmod4$. Each has dyadic cost one and no simple recipient. Thus all four have the form $2p^{u_i}-1$ with $u_i\ge1$. The row $p^e$ also has cost one. Its equation reduced modulo $p$ gives $1\equiv 2(-1)^4=2\pmod p$, a contradiction.

Suppose $e$ is odd and there is a return. [Reciprocity](erdos1052-k3-all-repeated-exclusion.md) forces cost one at $p^e$ and at each returning child. Thus $p\equiv1\pmod4$, and each returning child is $2p^u-1>p+1$. The odd part of $p+1$ must be a nonempty product of nonreturning children. There is at least one child outside that product since the alternating quotient

\[
 Q_e(p)=\frac{p^e+1}{p+1}\equiv 1-p\pmod{p^2}
\]

is greater than one. The returning children are $1\bmod4$ and the nonreturning children are Mersenne, hence $3\bmod4$. The whole odd output $(p^e+1)/2$ is the product of those children. At this point $p\equiv1\pmod4$ makes $p$ either $1$ or $5\bmod8$. If $p\equiv1\pmod8$, the number of returns could be two or four. Four returns leave no factors for $p+1$. With two returns and one baseline factor $2^c-1$, we would have $p=2(2^c-1)-1\equiv5\pmod8$. With two baseline factors, the quotient consists of the two returns. Their product is either $1$ or $1-2p\bmod p^2$, since the exponents in distinct returns differ. Neither residue is $1-p$. Thus $p\equiv5\pmod8$, and reduction of $(p^e+1)/2$ modulo four forces an odd number of returning children.

With three returns, the baseline consumes the only nonreturning child. The three returns in $Q_e(p)$ then give $1\equiv-1\pmod p$. With one return and at most one nonreturning child in $Q_e(p)$, the same contradiction arises if the return is alone. Otherwise the nonreturning child $q$ satisfies $q\equiv-1\pmod p$, which forces it to return. Thus there is exactly one return and exactly one baseline child. Write $p=2(2^c-1)-1$. Of the possible Mersenne indices $c\le43$, the composite bases at $c=7,17,31$ are ruled out by the divisors $11,11,9241$ respectively. This leaves $c=2,3,5,13,19$ and the five stated bases. Each returning child is $1\bmod8$. For $c=2$, the baseline child is $3$ and the other two nonreturning children are $7\bmod8$. Thus $p^e+1\equiv6\pmod{16}$ and $p\equiv5\pmod{16}$. For $c>2$, all three nonreturning children are $7\bmod8$. Thus $p^e+1\equiv14\pmod{16}$ and $p\equiv13\pmod{16}$. Both give $e\equiv1\pmod4$.

## Excluding all four terminal children

With no return each child is Mersenne, since its successor has no odd factors. Let their indices appearing in $p+1$ be the consumed indices. Each such factor has multiplicity one, because the simple child receives one copy in the successor. Thus $p+1$ is a power of two times the product of those Mersenne primes. At most three children are consumed since $Q_e(p)>1$. Write the remaining indices as $b_1<\cdots<b_m$, with $1\le m\le4$. Then

\[
 p^e+1=(p+1)\prod_{i=1}^{m}(2^{b_i}-1).
\]

The [terminal-star argument](erdos1052-width8-one-repeat.md#a-uniform-exponent-bound-for-the-terminal-star) extends to $m\le4$ as follows. Put $F_i=(p+1)\prod_{j\le i}(2^{b_j}-1)$, $S_i=\sum_{j>i} b_j$, and $L=1+\log(50e)$. For $i<m$ put $x=2^{-b_{i+1}}\le1/4$. We have $p^{-e}\le x$ because $p^e+1\ge4(2^{b_{i+1}}-1)$. The positive form

\[
 \Lambda_i=F_i 2^{S_i}p^{-e}-1
 =(1+p^{-e})\prod_{j>i}(1-2^{-b_j})^{-1}-1
\]

is less than $32x$ by $(1-x)^4\ge1-4x$ and $(1-x)^4\ge(3/4)^4$. Also $2^{S_0}<4p^e$ since $(1+p^{-e})(1-1/4)^{-4}/(p+1)<4$. Hence $\max(S_i,e)<50e$. Apply the rational three-logarithm [Matveev estimate](https://www.mathnet.ru/eng/im314) with logarithmic height bounds $1,31,1+\log F_i$ for $2,p,F_i$, as in the three-child case. It gives

\[
 b_{i+1}\log 2 <\log 32+31\cdot10^{13}L(1+\log F_i).
\]

In particular $1+\log F_{i+1}<10^{15}L(1+\log F_i)$. Using $1+\log(p+1)<32$ and $F_m=p^e+1$ gives $e<32(10^{15}L)^4$. The ratio $e/(1+\log(50e))^4$ increases for $e\ge3$, and the displayed inequality fails at $e=2^{260}$. Therefore $e<2^{260}$.

## Exact exponent screen

All consumed indices are at most 43. If an unconsumed index is at least 350, its factor is $-1\bmod 2^{350}$. For an odd base $p$, the powers $p^{1+2j}$ at this modulus determine $j$ modulo $2^{350-v_2(p^2-1)}$ whenever attainable, by lifting at 2. This determines at most one exponent below $2^{260}$. If all indices are smaller, simply test the exact integer. The Fermat filters below retain every prime. Composite candidates passing the filters only enlarge the search.

```python
from itertools import combinations
from math import prod

bits, bound, base_limit = 350, 1 << 260, 10**13
modulus = 1 << bits

def could_be_prime(n):
    return n >= 2 and all(
        n == a or pow(a, n-1, n) == 1 for a in (2, 3, 5, 7, 11, 13, 17)
    )

def lift_odd_exponent(p, residue):
    target = residue * pow(p, -1, modulus) % modulus
    square_minus_one = p*p - 1
    s = (square_minus_one & -square_minus_one).bit_length() - 1
    if target % (1 << s) != 1:
        return None
    value, step, j = 1, p*p % modulus, 0
    for bit in range(bits - s):
        if (value ^ target) & (1 << (s + bit)):
            value = value * step % modulus
            j += 1 << bit
        step = step * step % modulus
    assert pow(p, 2*j + 1, modulus) == residue % modulus
    assert 1 << (bits - s + 1) > bound
    return 2*j + 1

indices = [b for b in range(2, bits) if could_be_prime(b) and could_be_prime(2**b - 1)]
assert [b for b in indices if b <= 43] == [2, 3, 5, 7, 13, 17, 19, 31]
assert all((2**(c+1)-3) % d == 0 for c, d in ((7, 11), (17, 11), (31, 9241)))
counts = []
for k in range(4):
    bases = exact = lifted = 0
    for consumed in combinations([b for b in indices if b <= 43], k):
        consumed_product = prod(2**b - 1 for b in consumed)
        for cost in range(1, 45):
            p = 2**cost * consumed_product - 1
            if p > base_limit:
                break
            if not could_be_prime(p) or any(p == 2**b - 1 for b in consumed):
                continue
            bases += 1
            m = 4 - k
            available = [b for b in indices if b not in consumed and 2**b - 1 != p]
            for h in range(m + 1):
                for low in combinations(available, h):
                    numerator = (p+1) * prod(2**b - 1 for b in low)
                    if h == m:
                        exact += 1
                        n, e = numerator - 1, 0
                        while n % p == 0:
                            n //= p
                            e += 1
                        assert n != 1 or e < 3 or e % 2 == 0
                    else:
                        lifted += 1
                        e = lift_odd_exponent(p, (-1)**(m-h) * numerator - 1)
                        assert e is None or e < 3 or e >= bound
    counts.append((bases, exact, lifted))

assert counts == [(8, 2640, 1856), (35, 5775, 2345), (63, 2835, 693), (61, 549, 61)]
print(counts)
```
