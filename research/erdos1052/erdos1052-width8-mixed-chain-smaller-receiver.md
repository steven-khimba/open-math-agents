# The mixed-parity width-eight chain with a smaller receiver

Take the [remaining chain at width eight](erdos1052-width8-two-repeats.md#the-remaining-chain-has-an-odd-donor-and-an-even-receiver) with one direct edge $a\to b$, odd exponent $e$ at the donor $a=2^m-1$, even exponent $f$ at the receiver $b$, and simple rows $b^f\to s\to t$. The larger receiver was [excluded separately](erdos1052-width8-mixed-chain-larger-receiver.md). Here assume $b<a$.

The upstream equations are
\[
 a^e+1=2^m b^h,\qquad b^f+1=2s,\qquad
 b^f+3=4a^\alpha t,\qquad t+1=2^d a^\gamma b^\delta.
\]
We have $\alpha>0$, $h$ odd, $h\ge3$, $f=2^k\ge h$ and hence $k\ge2$. The primitive order gives $2e\mid b-1$. The source is a negative-base Nagell–Ljunggren quotient with exponent $h>1$, so $a\ge10^4$ and $e\ge5$ by [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). The least repeated base satisfies $b\le10^{13}$ here. We have $b\ge7$ because $e\ge5$ and $2e\mid b-1$.

## The terminal dyadic cost exceeds the Mersenne index

Let $P=e-\alpha-\gamma\ge0$ and $Q=f-h-\delta\ge0$. Eliminating the terminal row from its two equations gives
\[
 b^f+3+4a^\alpha=2^{d+2}a^{\alpha+\gamma}b^\delta.
\]
Multiply by $a^P$ and substitute $a^e=(a+1)b^h-1$. The resulting integer $K$ satisfies
\[
 K=2^{d+2}(a+1)-a^P b^Q
  =\frac{2^{d+2}}{b^h}
   +\frac{3a^P+4a^{e-\gamma}}{b^{h+\delta}}.
\]
It is positive and odd.

Suppose $d\le m$. The first summand is below $5/a^3$ since $b^h=(a^e+1)/(a+1)$ and $e\ge5$. The second is bounded above by $(4+3/a)(a+1)/(a^\gamma b^\delta)$. If $\gamma\ge2$ then $0<K<5/a+5/a^3<1$. If $\gamma=1$ and $\delta>0$ then $0<K<5/b+5/a^3<1$. If $\gamma=1$ and $\delta=0$, the term $4a^{e-1}/b^h=4+4(1-b^{-h})/a$ gives $K>4$, and the upper bounds give $K<4+8/a+5/a^3<5$. Therefore $\gamma=0$.

With $\gamma=0$ and $\delta>0$, we have $\alpha<e$: otherwise $4a^\alpha+3\equiv-1\pmod b$ since $a^e\equiv-1\pmod b$, whereas the terminal equation forces this sum to be zero modulo $b$. Thus $P>0$. The estimates give $K<(4a+8)/b+5/a^3<a$. Since $K\equiv2^{d+2}\pmod a$, the integer $K$ is a power $2^j$ with $0\le j<m$, as the order of 2 modulo $a$ is $m$. Its oddness forces $K=1$. Then $d+2=m$ and the definition of $K$ gives $a^P b^Q=(a+1)^2-1=a(a+2)$. The right side is divisible by 3 since $m$ is odd, whereas neither repeated base is 3.

With $\gamma=\delta=0$, the source equation instead gives
\[
 K-4(a+1)=\frac{3a^{e-\alpha}+2^{d+2}-4}{b^h}.
\]
This positive integer is below $4/a+5/a^3<1$ if $\alpha\ge2$. If $\alpha=1$ its first term is $3a^{e-1}/b^h=3+3(1-b^{-h})/a$ and its second lies in $(0,5/a^3)$, placing the integer strictly between three and four. These contradictions prove $d>m$.

## Bounding and checking the donor index

The dyadic cost $d+2$ is the valuation of
\[
 (b^f-1)+4(a^\alpha+1).
\]
Since $k\ge2$, the first summand has valuation $\nu_2(b^2-1)+k-1\ge4$. For even $\alpha$ the second has valuation three, giving $d=1$ and a contradiction. So $\alpha$ is odd and the second summand has valuation $m+2$. As the total valuation exceeds $m+2$, the individual valuations must coincide. Thus
\[
 k+\nu_2(b^2-1)=m+3.
\]
The two consecutive even integers $b-1,b+1$ have one valuation one and the other at most 43, since $b\le10^{13}$. Also $\nu_2(b^2-1)\ge3$. Consequently $2^{m-43}\le f\le2^m$.

The positive multiplicative form
\[
 2^{d+2} a^{\alpha+\gamma} b^{\delta-f}-1=(3+4a^\alpha)b^{-f}
\]
has exponent parameter at most $2f\log_2 b$, since $4a^\alpha=(b^f+3)/t$ with $t\ge3$ and hence $b^f+3+4a^\alpha<2b^f$. The degree-one three-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) gives
\[
 f<\frac{\log(3+4a^\alpha)}{\log b}
   +1.5\cdot10^{11}(\log2)(\log a)
     (1+\log(2f\log_2 b))
 <2^{43}m+1.5\cdot10^{11}m(m+6).
\]
Here $\alpha\le e\le(b-1)/2<5\cdot10^{12}$, $a<2^m$, $f\le2^m$, and $\log_2 b<44$. At $m=100$ the last upper bound is below $2^{m-43}$. Its ratio to $2^{m-43}$ decreases thereafter, so $m<100$. By the [exact Mersenne order scan](erdos1052-mersenne-order-scan.gp) and $a\ge10^4$ we have $m\in\{17,19,31,61,89\}$.

The congruence $b^h\equiv1\pmod a$ puts $b$ in the odd-order subgroup of size $g=(a-1)/2$, since $h$ is odd and $a\equiv3\pmod4$. Also $b^f\equiv-3\pmod a$ because $\alpha>0$. Exponentiation by $f=2^k$ is invertible on this subgroup. Hence for each $k$ the least positive representative of $(-3)^{f^{-1}\bmod g}$ modulo $a$ is the only possible $b<a$. The following check admits $k=1$ too and applies only the size, oddness and necessary valuation tests. It excludes all possibilities.

~~~python
def v2(n):
    return (n & -n).bit_length()-1

for m, expected in ((17,9),(19,10),(31,18),(61,4),(89,4)):
    a = (1 << m)-1
    group = (a-1)//2
    assert group % 2 == 1
    seen = 0
    for k in range(1,m+1):
        f = 1 << k
        b = pow(-3,pow(f,-1,group),a)
        if b < 7 or b > 10**13 or b % 2 == 0:
            continue
        seen += 1
        assert k+v2(b*b-1) != m+3
    assert seen == expected
~~~

Together with the larger receiver case, this closes the remaining mixed-parity chain. All fixed width-eight sets with exactly two repeated rows are now excluded by the linked graph reductions.
