# The mixed-parity width-eight chain with a larger receiver

Consider the [remaining mixed-parity chain](erdos1052-width8-two-repeats.md) with one direct edge $a\to b$, donor $a=2^m-1$ of odd exponent $e$, even exponent $f$ at $b$, and simple rows $b^f\to s\to t$. Assume $a<b$. The equations and upstream restrictions are
\[
a^e+1=2^m b^h,\quad b^f+1=2s,\quad
s+1=2a^\alpha t,\quad t+1=2^d a^\gamma b^\delta,
\]
where $f$ is a power of two, $e$ is prime, $\operatorname{ord}_b(a)=2e$, $h$ is odd, $\alpha>0$, and $h+\delta\le f$. The linked reduction excludes $\alpha=0$. In particular $h\ge3$, because $h=1$ gives $b\equiv1\pmod a$ in $b^f+3=4a^\alpha t$, incompatible with $\alpha>0$.

By [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037), the negative-base quotient $(a^e+1)/(a+1)=b^h$ gives $h\mid a-1$ and $a\ge10^4$. Since $a$ is the least repeated base, $a\le10^{13}$. The [exact Mersenne scan](erdos1052-mersenne-order-scan.gp) leaves $m=17,19,31$.

## The exact return to the donor

Reducing the source quotient modulo $a$ shows $b^h\equiv1\pmod a$. Also $b^f\equiv-3\pmod a$ by $\alpha>0$, so $\operatorname{ord}_a(-3)\mid h\mid (a-1)/2$. The exact orders and possible $h$ are
\[
\begin{array}{c|r|l}
m&\operatorname{ord}_a(-3)&h\\\hline
17&65535&65535\\
19&262143&262143\\
31&357913941&357913941,\ 1073741823.
\end{array}
\]
If $\alpha\ge2$ then $b^f\equiv-3\pmod{a^2}$, whereas $b^h\equiv1-a\pmod{a^2}$ by the source quotient. Raising the two congruences to $h$ and $f$ respectively gives
\[
 f\equiv\frac{1-(-3)^h}{a}\pmod a.
\]
Division here means taking the integer representative of $1-(-3)^h$ modulo $a^2$, which is a multiple of $a$. The four necessary residues are $108896,223765,1604452313,518389645$. None is a power of two modulo its corresponding Mersenne prime. Thus $\alpha=1$.

If $\delta>0$ then $b\mid4a+3$, by substituting $t+1$ into $b^f+3=4at$. The numbers $4a+3$ are $524287$, $7^2\cdot127\cdot337$, and $7\cdot23\cdot89\cdot599479$, respectively. The last two products have all displayed factors below $a$. The only first-case possibility is $b=524287$, which is prime by the Mersenne scan. It fails the necessary $a^{b-1}\equiv1\pmod{b^3}$ from $h\ge3$ and $2e\mid b-1$. Thus $\delta=0$.

## Comparing the two large powers

Put $C=4a+3$ and $L=\log_2 b$. We have
\[
  b^f+C=2^{d+2}a^{\gamma+1}.
\]
In the positive multiplicative form $2^{d+2}a^{\gamma+1}b^{-f}-1=C b^{-f}$ all coefficients have absolute values at most $2 fL$, since $C<b^2<b^f$. The three-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) with logarithmic heights $\log2,\log a,\log b$ and constant $1.5\cdot10^{11}$ before the heights gives
\[
 f<4+4.5\cdot10^{12}(1+\log(2fL)).
\]

Combine this equation with the source equation to form
\[
 \Theta=\log(2^{h(d+2)+mf} a^{h(\gamma+1)-ef})
        = f\log(1+a^{-e})+h\log(1+C/b^f)
        <(f+hC)b^{-h}.
\]
Here $a^e>b^h$ and $f\ge h$. The coefficient parameter is at most $4hfL$, since $m<2L$ and $e<2+hL$. If the last upper bound is at most $1/2$, the two-argument Matveev estimate on $2,a$ and $\exp(\Theta)-1<2(f+hC)b^{-h}$ give
\[
 hL<\log_2(2(f+hC))+3\cdot10^{11}(1+\log(4hfL)).
\]
If the upper bound exceeds $1/2$, the inequality follows directly without the logarithmic estimate.

For $L\ge2^{60}$, the bound for $f$ gives $f<L$ by testing at $f=L$ and using decrease of the logarithmic upper bound divided by $f$. Then $f+hC<L+2^{88}<2^{29}L$, since $h<2^{42}$ and $C<2^{46}$. Also $4hfL<2^{44}L^2$. The displayed bound for $hL$ is therefore smaller than $L$ at $L=2^{60}$ and its ratio to $L$ decreases thereafter. This gives $L<2^{60}$, then the bound for $f$ gives $f<2^{60}$ by the same comparison. The coefficient parameter is now less than $2^{164}$.

The exact replay gives an approximant to $\log_2 a$ with reduced denominator $2^{166}<B<2^{192}$ and error below $1/B^2$. A nonzero normalised form has magnitude greater than $1/(2B)>2^{-193}$ because its coefficient of $\log_2 a$ has absolute value below $B/2$. If that coefficient vanishes, the positive form is an integer. In contrast,
\[
 0<\Theta/\log2<2^{90-hL},
\]
using $f<2^{60}$ and $hC<2^{88}$. This contradicts the rational lower bound since $h\ge65535$ and $L>16$.

Thus the mixed-parity chain with odd donor and even receiver cannot have $a<b$.

## Exact replay

The replay checks the orders and necessary residues at $a$, the three divisibility tests for $4a+3$, and the rational logarithm bounds. The Mersenne primes are checked by the linked PARI scan. The small divisors of the displayed orders can be proved prime by trial division.

~~~python
from fractions import Fraction
from math import gcd, isqrt, prod

def log_bounds(z):
    term, lower = z, Fraction(0)
    for k in range(165):
        lower += 2*term/(2*k+1)
        term *= z*z
    return lower, lower + 2*term/(331*(1-z*z))

lo2, hi2 = log_bounds(Fraction(1,3))
data = (
    (17, (3,5,17,257), (108896,)),
    (19, (3,3,3,7,19,73), (223765,)),
    (31, (3,7,11,31,151,331), (1604452313,518389645)),
)
for m, factors, expected in data:
    a = 2**m-1
    assert all(all(p % j for j in range(2,isqrt(p)+1)) for p in factors)
    order = prod(factors)
    assert pow(-3,order,a) == 1
    assert all(pow(-3,order//p,a) != 1 for p in set(factors))
    hs = [k*order for k in range(1,(a-1)//(2*order)+1)
          if (a-1) % (2*k*order) == 0]
    residues = []
    for h in hs:
        r = (1-pow(-3,h,a*a)) % (a*a)
        assert r % a == 0
        residues.append(r//a)
    assert tuple(residues) == expected
    assert not any(v in {1 << k for k in range(m)} for v in residues)

    k = m-1
    low, high = log_bounds(Fraction(a-2**k,a+2**k))
    lo, hi = k+low/hi2, k+high/lo2
    value = lo
    pn, num, pd, den = 0,1,1,0
    while den <= 2**166:
        q = value.numerator//value.denominator
        pn, num = num,q*num+pn
        pd, den = den,q*den+pd
        value = 1/(value-q)
    r = Fraction(num,den)
    assert 2**166 < den < 2**192 and gcd(num,den) == 1
    assert max(abs(lo-r),abs(hi-r)) < Fraction(1,den*den)

assert 4*524287+3 == 7**2*127*337
assert 4*(2**31-1)+3 == 7*23*89*599479
assert 4*131071+3 == 524287
assert pow(131071,524286,524287**3) != 1
~~~
