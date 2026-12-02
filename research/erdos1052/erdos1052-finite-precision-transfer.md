# Fixed valuation precision in a two-prime transfer model

For any integers $N,t\ge1$, the following relaxation of the [determinant calculation](erdos1052-terminal-component-determinant.md) admits two reduced denominators at least $7^t$. It uses the actual binary input $2^6+1=5\cdot13$, checks both repeated successors modulo the receiving prime to precision $N$, and imposes all column balances and group abundance windows. The five spare units of dyadic group cost are a budget. A realisation by simple rows would require additional successor and abundance equations.

Take exponents $k,l$ at $5,13$, respectively. Give each prime one external copy from the binary row and use the proposed counts $l-1$ from the group at 5 to 13 and $k-1$ from the group at 13 to 5. Take no self-returns. In the source-by-recipient convention this gives

$$
 M=\begin{pmatrix}k&-(l-1)\\-(k-1)&l\end{pmatrix},\qquad c=(3,4)^T.
$$

Choose $k,l\equiv2\pmod4$ with $k\equiv1$, $l\equiv0\pmod{7^t}$ and $13^{N-1}\mid k$, $5^{N-1}\mid l$. The Chinese remainder theorem gives a progression for each exponent. Within them choose arbitrarily large exponents with

$$5<\alpha=5^k/13^{l-1}<7.$$

Indeed, if the progressions have steps $K,L$, then $L\log_5(13)/K$ is irrational by unique factorisation. The residues of $(l-1)\log_5(13)$ modulo $K$ are dense along the progression for $l$, so $k-(l-1)\log_5(13)$ visits the required open interval $(1,\log_5 7)$ infinitely often. Both exponents can exceed $N+1$.

The prescribed group abundances $8/\alpha$ and $16\alpha/65$ are strictly between one and two. Their product, times the binary abundance $65/64$, equals two. The column sums of $M$ are both one. The two repeated rows each have dyadic cost one. The determinant is $\Delta=k+l-1$, and the entries of $\operatorname{adj}(M)c$ are $7l-4$ and $7k-3$. Hence $7^t\mid\Delta$ while both numerators are coprime to 7, so both reduced denominators are multiples of $7^t$.

Since $5^2+1=2\cdot13$ and $13^2+1=2\cdot5\cdot17$, lifting the exponent at the odd primes gives

$$v_{13}(5^k+1)=1+v_{13}(k/2),\qquad v_5(13^l+1)=1+v_5(l/2).$$

Both valuations are at least $N$. Thus even the valuations truncated to $N$ match the proposed counts truncated to $N$. As an exact integer check for $N=2,t=1$, take $(k,l)=(284362,178430)$. The strict bounds on $\alpha$ hold by integer comparison, the two reduced denominators both equal $462791$, and the residues of the two powers modulo $169,25$ are $168,24$ respectively.

## Exact direct transfers

If the original repeated rows must supply all the indicated cross counts directly, one needs $l-1\le 1+v_{13}(k/2)$ and $k-1\le1+v_5(l/2)$. Put $B=\max(k,l)$. If $B>2$, either inequality at the larger receiving exponent gives $B-2\le\log_5(B/2)<B-2$, a contradiction. Thus $k=l=2$ is the only possible exponent pair. Even this pair fails with exactly these repeated odd bases. The successor $13^2+1=170$ forces 17, which must be simple, and then $17+1=18$ supplies two copies of 3. This contradicts the assumed repeated support $\{5,13\}$.

The same order calculation applies if direct transfers are required at arbitrary positive exponents: any positive transfer at either arrow forces its donating exponent to be twice an odd integer, since the base has order four modulo the receiver. The argument leaves open large transfers arriving through simple descendants. Establishing analogous bounds on their total contribution is the relevant general-transfer obstruction.

## A bound for any fixed pair with bounded outside supply

Let $p,q$ be distinct odd primes with exponents $e,f\ge2$. Suppose each repeated row supplies the other directly, and all other rows combined supply at most $B$ copies of **each** base. Thus

$$0\le f-v_q(p^e+1)\le B,\qquad 0\le e-v_p(q^f+1)\le B.$$

Write $h=\operatorname{ord}_q(p)$ and $j=\operatorname{ord}_p(q)$. Both orders are even. The quotient $e/(h/2)$ is an odd integer, as is $f/(j/2)$. Put $C=\max(v_q(p^{h/2}+1),v_p(q^{j/2}+1))$. Lifting the exponent gives $v_q(p^e+1)\le C+\log_3 e$ and $v_p(q^f+1)\le C+\log_3 f$. Consequently $E=\max(e,f)$ satisfies $E\le B+C+\log_3 E$. Since $\log_3 E\le E/2$ for every positive integer $E$ (check 1, 2 and 3, then use $\sqrt3>4/3$), we obtain the explicit bound

$$\max(e,f)\le 2(B+C).$$

Here $C$ depends only on the two primes. The bound also permits indirect supply up to $B$ at each receiver. It does not impose a bound on indirect transfers in an unrestricted component.

### Exact pair survey

Take $B=2$ and odd primes $p<q\le1000$. As a further filter require that some binary successor $2^a+1$ can supply both bases. This holds precisely when $v_2(\operatorname{ord}_p(2))=v_2(\operatorname{ord}_q(2))>0$: the exponent must be an odd multiple of each half-order, and their least common multiple then works. Of the 5,931 pairs with both cross orders even, 1,082 pass this binary filter. Only $(p,q,e,f)=(5,13,2,2)$ satisfies the two direct-supply inequalities, with one outside copy per base. If these are the only repeated bases, the forced simple row 17 excludes this last case by the preceding argument. This is a finite exclusion under the stated direct and binary hypotheses.

```python
from itertools import combinations
from math import isqrt


def order(a, p):
    residue = a % p
    exponent = 1
    while residue != 1:
        residue = residue * a % p
        exponent += 1
    return exponent


def valuation(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


primes = [p for p in range(3, 1001, 2)
          if all(p % d for d in range(2, isqrt(p) + 1))]
mutual = binary = 0
survivors = []
for p, q in combinations(primes, 2):
    h, j = order(p, q), order(q, p)
    if h % 2 or j % 2:
        continue
    mutual += 1
    if not (valuation(order(2, p), 2) == valuation(order(2, q), 2) > 0):
        continue
    binary += 1
    c = max(valuation(p**(h // 2) + 1, q), valuation(q**(j // 2) + 1, p))
    exponents = range(2, 2 * (2 + c) + 1)
    for e in exponents:
        for f in exponents:
            into_q = valuation(p**e + 1, q)
            into_p = valuation(q**f + 1, p)
            if into_p and into_q and 0 <= e - into_p <= 2 and 0 <= f - into_q <= 2:
                survivors.append((p, q, e, f, e - into_p, f - into_q))
assert (mutual, binary) == (5931, 1082)
assert survivors == [(5, 13, 2, 2, 1, 1)]
```

## Moving primes and at most two outside copies at the larger base

Allow the primes to vary with $3\le p<q$. Write $a=e-v_p(q^f+1)$ and $b=f-v_q(p^e+1)$, both nonnegative. Assume positive direct supply in both directions. The integer cofactors

$$L=(p^e+1)/q^{f-b},\qquad T=(q^f+1)/p^{e-a}$$

satisfy $LT-p^a q^b=p^aq^b(p^{-e}+q^{-f}+p^{-e}q^{-f})\ge1$. Consequently $\min(p^e,q^f)\le3p^aq^b$. If $q^f$ is the minimum, this implies $f\le a+b$ since $3<q$. Otherwise $q^{f-b}\le p^e+1\le3p^aq^b+1<q^{a+b+1}$, so

$$f\le a+2b.$$

This upper bound on the exponent of the larger prime is independent of both prime values and their lift valuations. When $a,b\le2$, the smaller prime's exponent also satisfies $e\le26$. More generally the following proof bounds $e$ in terms of $a$ if $b\le2$.

Put $d=f-b\ge1$ and $s=p^{e-a}$. If $q^f$ is the minimum, then $q^d\le3p^a\le p^{a+1}$ and $f/d\le b+1$. Thus $s\le q^f+1\le p^{(a+1)(b+1)}+1$, giving $e\le a+(a+1)(b+1)$.

Suppose next that $p^e$ is the minimum. We have $Lq^d\equiv1\pmod s$ and $q^f\equiv-1\pmod s$. Raising the first congruence to $f$ yields $L^f\equiv(-1)^d\pmod s$. The positive even integer $L$ is at least two, so $s\le L^f+1$. If $f\ge2b$, then $d\ge b$ and the minimum bound gives $L\le(3p^aq^b+1)/q^d\le4p^a\le p^{a+2}$. Hence $e\le a+(a+2)f$, and $f\le a+2b$ as above.

When $b\le2$ and $f<2b$, positive direct supply forces $b=2$, $f=3$ and $d=1$. Now $qL=p^e+1$ and $q^3\equiv L^3\equiv-1\pmod s$. If $p\mid q+1$, lifting the exponent gives $s\mid3(q+1)$. If $p\nmid q+1$, factor $q^3+1$ to get $s\mid q^2-q+1$. Since $qL\equiv1\pmod s$, this gives $s\mid q+L-1$. The positive sum then satisfies $q+L\ge s+1$. In either case $\max(q,L)\ge s/3-1$. For $s\ge9$ this is at least $2s/9$, so $\min(q,L)\le9(sp^a+1)/(2s)\le5p^a$. Both cubes are $-1$ modulo $s$, giving $s\le (5p^a)^3+1\le p^{3(a+2)}+1$. Thus $e\le a+3(a+2)$, also true when $s<9$.

For $a,b\le2$, the three bounds give $e\le11,26,14$ in their respective cases and $f\le6$ in all of them. These bounds apply regardless of the binary exponent or the number of other suppliers, subject to the stated outside-copy limits. The prime bases themselves can still vary. For larger $b$ the range $b<f<2b$ can have additional cyclotomic factors, and the cubic argument only covers $f=3$.
