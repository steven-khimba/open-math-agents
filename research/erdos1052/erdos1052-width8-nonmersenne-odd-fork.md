# The non-Mersenne receiver in an odd width-eight fork

Take the [exactly-one-direct fork](erdos1052-width8-two-repeats.md#exactly-one-direct-edge-and-a-fork-at-the-receiving-origin) with one repeated origin $a^e$ supplying the other $b^f$, both exponents odd, and both simple rows children of $b$. The [Mersenne-receiver case](erdos1052-width8-two-repeats.md#fork-at-the-mersenne-receiver) is excluded there. The remaining receiver $b$ is non-Mersenne. This case is also impossible.

The sole recipient at $a$ gives $a=2^m-1$ and
\[
 b^h=\frac{a^e+1}{a+1},\qquad h\ge1,\qquad
 e\text{ prime},\qquad \operatorname{ord}_b(a)=2e .
\]
These follow from the primitive prime required at each odd divisor of $e$ greater than one. By [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037), $h$ is odd and $h\mid a-1$, since $a$ is prime and the negative argument $-a$ is Mersenne in absolute value. If $h>1$, that result also gives $a\ge10^4$. The case $h=1$ has the same divisibility.

Exactly one simple child $s$ divides the baseline $b+1$. There is at least one since $b$ is non-Mersenne, and each higher primitive layer needs a recipient outside the baseline. The distinct layers force $f$ prime. The equations are
\[
 b+1=2^n s,\quad t=\frac{b^f+1}{b+1},\quad
 s+1=2^c a^u,\quad t+1=2^d a^w,\quad u+w>0 .
\]
Indeed $s<b$ and $t\equiv1\pmod b$, so neither child supplies $b$. Both simple columns are already filled by the fork origin. Mutual reachability forces one of the children to supply $a$.

## The receiver is smaller than the donor

If $b<a$, then $s<b<a$, so $u=0$ and $s=2^c-1$ is Mersenne. We have $b=2^n(2^c-1)-1\le10^{13}$ by the least-base bound. The necessary prime tests in the replay give 35 values for $b$.

Set $R=(a+1)^{e-1}b^{-h}=(a+1)^e/(a^e+1)$. Then $0<\log R<e/a<1/2$ by $2e\mid b-1$. Thus $R-1<e2^{2-m}$. Its exponent parameter is at most $em$, since $h<em$. The two-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) on $2,b$ gives
\[
 m<2+\log_2e+3\cdot10^{11}(1+\log(em)).
\]
At $m=2^{60}$ this is impossible even with $e=2^{43}$, and the upper bound divided by $m$ decreases thereafter. Hence $m<2^{60}$ and $h<2^{103}$. For each of the 35 candidates, the replay verifies a reduced approximant to $\log_2 b$ of denominator $B$ between $2^{104}$ and $2^{128}$ and error below $1/B^2$. The same rational lower bound as in the [Mersenne receiver proof](erdos1052-width8-two-repeats.md#a-common-bound-on-the-mersenne-receiver) gives $\log_2 R>1/(2B)>2^{-129}$, whereas $\log_2R<2^{45-m}$. Thus $m<175$.

The [exact Mersenne scan](erdos1052-mersenne-order-scan.gp) gives the indices $m<175$. With $b<a$ we have $h\ge3$ since $h$ is odd and $(a^e+1)/(a+1)>a$. The primitive order therefore implies $a^{b-1}\equiv1\pmod{b^3}$. The replay finds no candidate pair with this congruence.

## The receiver is larger than the donor

If $a<b$, then $a\le10^{13}$, $m\le43$, and the odd divisor $h$ of $a-1$ satisfies $h<2^{42}$. Put $b_0=2^{n+c}a^u=b+2^n+1$. Since $s\ge3$, we have $b_0/b<1+2/s$. The positive logarithm
\[
 \Theta=\log(2^{m+h(n+c)}a^{hu-e})
       =\log(1+a^{-e})+h\log(b_0/b)
       <3h/s
\]
has exponent parameter at most $200e$. In fact $b_0<2b$, $b^h<a^e$, and $h\log_2 b<43e$. Thus each of $m+h(n+c)$ and $|hu-e|$ is at most $m+2h\log_2 b<200e$. When $s\ge6h$, use $0<\exp(\Theta)-1<6h/s$ in the two-argument Matveev estimate on $2,a$. The resulting bound also holds when $s<6h$:
\[
 \log_2 s<50+3\cdot10^{11}(1+\log(200e)).
\]

The identity $a^e+a+2=2^m(b^h+1)$ and oddness of $h$ give
\[
 n+m=\nu_2((-a)^e-(a+2)).
\]
The two odd rational units $-a,a+2$ are multiplicatively independent since $a$ is an odd prime. Corollary 1 of [Bugeaud and Laurent](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf) at 2 with logarithmic heights $m\log2,(m+1)\log2$ therefore gives
\[
 n+m<110m(m+1)(10+\log e)^2<210000(10+\log e)^2.
\]
Also $e<2+h\log_2 b<2+h(n+\log_2 s)$ by the source equation. Combining the displayed bounds gives $e<2^{100}$ by substitution at the threshold and decrease of the logarithmic upper bound divided by $e$ thereafter.

If $n\ge128$ then $a^e\equiv-a-2\pmod{2^{m+128}}$. For each possible $m\le43$, the replay lifts the unique odd exponent class and finds its least positive representative greater than $2^{100}$. So $n<128$. It also verifies a reduced approximant to $\log_2 a$ of denominator $2^{110}<B<2^{128}$, with error below $1/B^2$. Since the coefficients in $\Theta$ have absolute values at most $200e<2^{108}$, we obtain $\Theta/\log2>2^{-129}$. This holds also if the coefficient of $\log a$ vanishes, since the nonzero normalised form is then an integer. The upper bound $\Theta/\log2<5h/s<2^{45}/s$ gives $s<2^{174}$. We conclude that $b<2^{302}$.

If $h=1$, then $e<304$ and $b=(a^e+1)/(a+1)$. The exact check through this range, using the equations for $b+1$ and $s+1$, leaves only $(a,e,b,s,u)=(3,5,61,31,0)$. Here $61\equiv1\pmod3$, so the alternating quotient $t=(61^f+1)/62$ is $1\bmod3$. It cannot supply any copies of 3, contradicting $u+w>0$.

If $h\ge3$, then $a\ge10^4$ and the exact list for $m$ is $17,19,31$. Generate $s=2^c a^u-1<2^{174}$ and $b=2^n s-1$ with $1\le n<128$. Prime tests are used only as necessary conditions. The 97, 62 and 41 respective candidates all fail $a^{b-1}\equiv1\pmod{b^3}$.

## Exact replay

Run from the research directory. The lists of Mersenne indices are checked by the linked PARI order scan. The logarithm enclosure uses a geometric upper bound for the positive Taylor series tail. The primality filter uses necessary conditions.

~~~python
from fractions import Fraction
from math import gcd, isqrt
from runpy import run_path

could = run_path("erdos1052-pure-forest-gap.py")["could_be_prime"]
small = (2,3,5,7,13,17,19,31)

def v2(n):
    return (n & -n).bit_length()-1

def log_bounds(z):
    term, lower = z, Fraction(0)
    for k in range(165):
        lower += 2*term/(2*k+1)
        term *= z*z
    return lower, lower + 2*term/(331*(1-z*z))

lo2, hi2 = log_bounds(Fraction(1,3))

def approximation(x, bits):
    k = x.bit_length()-1
    lower, upper = log_bounds(Fraction(x-2**k,x+2**k))
    lo, hi = k+lower/hi2, k+upper/lo2
    value = lo
    pn, num, pd, den = 0,1,1,0
    while den <= 2**bits:
        q = value.numerator//value.denominator
        pn, num = num,q*num+pn
        pd, den = den,q*den+pd
        value = 1/(value-q)
    r = Fraction(num,den)
    assert 2**bits < den < 2**128 and gcd(num,den) == 1
    assert max(abs(lo-r),abs(hi-r)) < Fraction(1,den*den)

receivers = sorted({
    b for j in small for n in range(1,44)
    if 5 <= (b := (2**j-1)*2**n-1) <= 10**13 and could(b)
})
assert len(receivers) == 35
for b in receivers:
    approximation(b,104)
    for m in small+(61,89,107,127):
        a = 2**m-1
        if b < a:
            assert pow(a,b-1,b**3) != 1

for m in small:
    a = 2**m-1
    approximation(a,110)
    modulus = 1 << (m+128)
    target = (-a-2)*pow(a,-1,modulus) % modulus
    assert target % (1 << (m+1)) == 1
    residue = 0
    for bit in range(1,128):
        ring = 1 << (m+bit+1)
        if pow(a,residue,ring) != target % ring:
            residue += 1 << bit
        assert pow(a,residue,ring) == target % ring
    assert residue+1 > 2**100

pairs = []
for m in small:
    a = 2**m-1
    for e in range(3,304,2):
        if any(e % p == 0 for p in range(3,isqrt(e)+1,2)):
            continue
        b = (a**e+1)//(a+1)
        if b >= 2**302:
            break
        if not could(b):
            continue
        s = (b+1) >> v2(b+1)
        if s in (1,a) or not could(s):
            continue
        odd = (s+1) >> v2(s+1)
        u = 0
        while odd % a == 0:
            odd //= a
            u += 1
        if odd == 1 and u <= e:
            pairs.append((a,e,b,s,u))
assert pairs == [(3,5,61,31,0)]

for m, expected in ((17,97),(19,62),(31,41)):
    a = 2**m-1
    power = 1
    checked = 0
    while power < 2**174:
        for c in range(1,175):
            s = (power << c)-1
            if s >= 2**174:
                break
            if s == a or not could(s):
                continue
            for n in range(1,128):
                b = (s << n)-1
                if b <= a or not could(b):
                    continue
                checked += 1
                assert pow(a,b-1,b**3) != 1
        power *= a
    assert checked == expected
~~~
