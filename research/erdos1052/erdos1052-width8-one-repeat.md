# A fixed four-row group with one repeat cannot be a three-leaf star

Consider a closed downstream group consisting of the least repeated base $p$, its row $p^e$, and three distinct simple rows. Assume residual width eight in an unbounded-transfer family. The [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) gives $p\le10^{13}$ once the binary exponent is at least 14. We exclude the topology in which all three simple rows are direct children. We also exclude all four rows having dyadic cost one in any topology.

## The all-low case

If all four costs are one, cancelling the three simple recipients gives abundance $A=16/p^\delta$, where $\delta=e-\sum u_i$ subtracts the returns to $p$. Each simple row has its unique supplier inside this group. The four physical rows are distinct prime powers congruent to one modulo four and are at least $5,9,13,17$ in increasing order. Hence
$$
1<A\le(6/5)(10/9)(14/13)(18/17)<16/10.
$$
It follows that $10<p^\delta<16$, forcing $p=11$ or 13 and $\delta=1$. The row 5 cannot be present because its successor 6 would send a factor to the absent base 3. Thus the repeated row is at least 121 and the simple rows are at least $13,17,29$. This gives
$$
A\le(122/121)(14/13)(18/17)(30/29)<16/13,
$$
a contradiction. In a star with even $e$ every direct child divides a square plus one, hence is $1\pmod4$. The even repeated row also has cost one. This excludes every even-exponent star.

## An odd-exponent star admits no return

For odd $e\ge3$, the odd part of $p^e+1$ is the product of the three children with multiplicity one. If a leaf returns a factor to $p$, the [reciprocity lemma](erdos1052-k3-all-repeated-exclusion.md) forces cost one at both ends of this pair. Then $p\equiv1\pmod4$ and each returning leaf is $2p^u-1>p+1$. Each leaf without a return is a Mersenne prime. The nontrivial odd part $(p+1)/2$ consequently consists entirely of distinct nonreturning leaves. The remaining factors multiply to
$$
A_e(p)=(p^e+1)/(p+1)\equiv1-p\pmod{p^2}.
$$

With one returning leaf $s$, either both nonreturning leaves divide $p+1$, giving $A_e(p)=s\equiv-1\pmod p$, or exactly one remains, say $q$. Then $A_e(p)=qs$ implies $p\mid q+1$, impossible for a Mersenne prime $q$. With two returning leaves, their exponents must differ since their primes are distinct. Their product equals $A_e(p)$ and is either $1$ or $1-2p$ modulo $p^2$, contradicting the displayed congruence. Three returns leave no factors for $(p+1)/2$. Therefore all three children are terminal Mersenne primes.

## A uniform exponent bound for the terminal star

Since $p+1\mid p^e+1$ and both have the same dyadic valuation, $p+1$ is a power of two times a subset of the three children. The proper quotient $A_e(p)>1$ leaves $m\in\{1,2,3\}$ other children with indices $b_1<\dots<b_m$. We have
$$
p^e+1=(p+1)\prod_{j=1}^m(2^{b_j}-1).
$$
Set $F_i=(p+1)\prod_{j\le i}(2^{b_j}-1)$, $S_i=\sum_{j>i}b_j$, and $L=1+\log(50e)$. For $i<m$ put $x=2^{-b_{i+1}}\le1/4$. The positive form
$$
\Lambda_i=F_i 2^{S_i}p^{-e}-1
=(1+p^{-e})\prod_{j>i}(1-2^{-b_j})^{-1}-1
$$
satisfies $\Lambda_i<16x$, since $p^{-e}\le x$ and $(1+x)/(1-x)^3-1<16x$. Also $2^{S_0}<4p^e$ by the same product estimate, so $\max(S_i,e)<50e$.

Apply the real rational multiplicative form of [Matveev's theorem](https://www.mathnet.ru/eng/im314) with arguments $2,p,F_i$ and coefficients $S_i,-e,1$. Its degree-one, three-logarithm constant $1.4\cdot30^6 3^{4.5}$ is below $10^{13}$. Using logarithmic height bounds $1,31,1+\log F_i$ gives
$$
b_{i+1}\log 2<\log16+31\cdot10^{13}L(1+\log F_i).
$$
Thus $1+\log F_{i+1}<10^{15} L(1+\log F_i)$. Beginning with $1+\log(p+1)<32$ and using $F_m=p^e+1$, we obtain $e<32\cdot 10^{45}L^3$. The ratio $e/(1+\log(50e))^3$ increases for $e\ge3$, and at $e=2^{200}$ the displayed inequality fails. Consequently $e<2^{200}$.

## Finite certificate

Take $N=300$. The consumed indices are at most 43 by $p\le10^{13}$. Enumerate the possible $p+1$ by choosing their distinct Mersenne factors and the dyadic multiplier. For the other $m$ leaves, enumerate each subset of distinct indices below $N$. An index at least $N$ contributes $-1$ modulo $2^N$. When all indices are smaller, test the exact integer product for being a power of $p$. All primality filters below are necessary Fermat tests. Failing any test certifies compositeness, and retaining extra candidates is harmless.

For the other cases set $s=v_2(p^2-1)$. The value of $p^{1+2j}$ modulo $2^N$, when attainable, determines $j$ modulo $2^{N-s}$. This follows from $v_2((p^2)^{2^i}-1)=s+i$. The replay constructs the residue one bit at a time and checks that the period of the odd exponent exceeds its entire search range.

| Children in $p+1$ | Possible bases | All indices below 300 | Cases with a large index |
| ---: | ---: | ---: | ---: |
| 0 | 8 | 1,320 | 536 |
| 1 | 35 | 1,925 | 420 |
| 2 | 63 | 630 | 63 |

No all-small product works. The only possible exponent from a large-index lift is $p=3,e=3$ with one index equal to 3 and two indices at least 300. Already $3^3+1<4(2^{300}-1)$. This excludes the last star case. The finite certificate and the written argument have no Lean formalisation here.

Run the following Python 3 block without optimisation.

~~~python
from itertools import combinations
from math import prod

BITS = 300
BOUND = 1 << 200
BASE_LIMIT = 10**13


def possible_prime(n):
    return n >= 2 and all(
        n == a or pow(a, n - 1, n) == 1 for a in (2, 3, 5, 7, 11, 13, 17)
    )


def odd_residue(p, residue):
    modulus = 1 << BITS
    target = residue * pow(p, -1, modulus) % modulus
    s = ((p*p - 1) & -(p*p - 1)).bit_length() - 1
    if target % (1 << s) != 1:
        return None
    acc, step, j = 1, p*p % modulus, 0
    for bit in range(BITS - s):
        if (acc ^ target) & (1 << (s + bit)):
            acc = acc * step % modulus
            j += 1 << bit
        step = step * step % modulus
    assert pow(p, 2*j + 1, modulus) == residue % modulus
    assert 1 << (BITS - s + 1) > BOUND
    return 2*j + 1


indices = [b for b in range(2, BITS) if possible_prime(b) and possible_prime(2**b - 1)]
counts = []
exceptions = []
for k in range(3):
    bases = small = large = 0
    for consumed in combinations([b for b in indices if b <= 43], k):
        factor = prod(2**b - 1 for b in consumed)
        for a in range(1, 45):
            p = 2**a * factor - 1
            if p > BASE_LIMIT:
                break
            if not possible_prime(p) or any(p == 2**b - 1 for b in consumed):
                continue
            bases += 1
            m = 3 - k
            available = [b for b in indices if b not in consumed and 2**b - 1 != p]
            for h in range(m + 1):
                for low in combinations(available, h):
                    numerator = (p + 1) * prod(2**b - 1 for b in low)
                    if h == m:
                        small += 1
                        n, e = numerator - 1, 0
                        while n % p == 0:
                            n //= p
                            e += 1
                        assert n != 1 or e < 3 or e % 2 == 0
                    else:
                        large += 1
                        residue = (-1)**(m - h) * numerator - 1
                        e = odd_residue(p, residue)
                        if e is not None and 3 <= e < BOUND:
                            exceptions.append((p, e, consumed, low, m - h))
    counts.append((bases, small, large))

assert counts == [(8, 1320, 536), (35, 1925, 420), (63, 630, 63)]
assert exceptions == [(3, 3, (), (3,), 2)]
assert 3**3 + 1 < 4 * (2**BITS - 1)
print(counts, exceptions)
~~~

## A fork below a single child with two nonreturning leaves

Now suppose the tree is $p^e\to q$, then $q\to r,s$, with neither terminal leaf returning to $p$. Then $r=2^c-1$ and $s=2^d-1$, with $c<d$ after relabelling. This entire case is impossible, even if $q$ returns some copies of $p$.

When $e$ is odd, $p+1$ must be a power of two, since the nontrivial alternating quotient already needs the sole child $q$. Thus $q=(p^e+1)/(p+1)$ and $q\equiv1\pmod p$, so $q$ makes no return. When $e$ is even, $p^e+1=2q$ and $e=2^h$ by the plus factorisation. The cost of $q$ is one, and $p^e+3=4rs p^u$ where $u$ counts its returns. For $p=3$, valuation at three gives $u=1$, and $4rs=3^{e-1}+1$. At $e=2$ this gives $rs=1$. At $4\mid e$ the right side is $12\pmod{16}$ whereas $rs\equiv1\pmod4$. For $p>3$ we get $u=0$.

The two remaining equations both have the form
$$
p^e+K=F_0 2^b(2^c-1)(2^d-1).
$$
For odd $e$, use $K=p+2$, $F_0=p+1$, $b=v_2(q+1)\ge1$. For even $e$ and $p>3$, use $K=3$, $F_0=4$, $b=0$.

Here too $e<2^{200}$. To check the slight change to the preceding estimate, set $F_1=F_0(2^c-1)$ and $F_2=F_1(2^d-1)$. For $i=0,1$ use the same positive forms, including the additional exponent $b$ in $S_i$. We have $K/p^e\le2^{-d}$ since $K/F_0\le5/4$ and $p^e/F_0\ge3(2^d-1)-5/4$. Thus the same $16x$ upper bound holds, $b+c+d<50e$, and $1+\log F_2<32(10^{15}L)^2$. The final positive form $F_2 2^bp^{-e}-1=K/p^e$, with the same three rational arguments and height bounds as above, gives
$$
e\log p<\log K+31\cdot10^{13}L(1+\log F_2).
$$
In particular $e<10^{47}L^3$, which fails at and above $2^{200}$ by the same monotonicity check.

For odd $e$ the possible Mersenne bases $p$ form the same finite list. Split $b,c,d$ into their values below 300 and the single class at least 300. If $b\ge300$ the right side vanishes modulo $2^{300}$ independently of the leaves. Otherwise enumerate the small leaf indices and replace each large factor by $-1$. The existing odd-exponent lift gives at most one candidate below $2^{200}$. When all three indices are small, use the exact equation.

For even $e$ we have $3\nmid rs$ by reducing $4rs=p^e+3$ modulo three, so $c,d\ge3$. The valuation of $rs-1$ is exactly $c$. Applying the dyadic lifting formula to $p^{2^h}-1=4(rs-1)$ gives
$$
c=h+v_2(p^2-1)-3\le240,
$$
as $h\le199$ and $v_2(p^2-1)\le44$ for $p\le10^{13}$. If $d<300$, each pair of leaves gives one integer whose successive exact square roots cover every possible $p$. If $d\ge300$, we have $p^{2^h}\equiv1-2^{c+2}\pmod{2^{300}}$, requiring $h\le c$. Of $p$ and $-p$, one equals $1\pmod4$. Lift that root through modulus $2^{45}$, since adding $2^i$, $i\ge2$, to such a root flips the bit at $h+i$ of its $2^h$-th power without changing the lower bits. This follows by applying the dyadic lifting formula to the difference of the two powers. The two signs give every positive base below $10^{13}$. Recheck each candidate against the full congruence. This gives the following additional certificate, run after the first Python block.

~~~python
from math import isqrt

odd_exact = odd_lifts = small_exceptions = 0
for a in range(2, 44):
    p = 2**a - 1
    if not possible_prime(p):
        continue
    available = [j for j in indices if 2**j - 1 != p]
    for b in range(1, BITS + 1):
        for h in range(3 if b < BITS else 1):
            for low in combinations(available, h):
                factor = prod(2**j - 1 for j in low)
                n = (p + 1) * 2**b * (-1)**(2 - h) * factor - p - 2
                if b < BITS and h == 2:
                    odd_exact += 1
                    e = 0
                    while n % p == 0:
                        n //= p
                        e += 1
                    assert n != 1 or e < 3 or e % 2 == 0
                else:
                    odd_lifts += 1
                    e = odd_residue(p, n)
                    if e is not None and 3 <= e < BOUND:
                        assert e < 1000 and p**e + p + 2 < (p + 1) * (2**BITS - 1)
                        small_exceptions += 1
assert (odd_exact, odd_lifts, small_exceptions) == (131560, 28712, 1)

for c, d in combinations(indices, 2):
    if c == 2:
        continue
    n = 4 * (2**c - 1) * (2**d - 1) - 3
    x = n
    while (y := isqrt(x))**2 == x:
        x = y
        assert not (3 < x <= BASE_LIMIT and possible_prime(x) and possible_prime((n + 1)//2))

even_lifts = 0
for c in [i for i in indices if 3 <= i <= 240]:
    for h in range(1, min(c, 199) + 1):
        even_lifts += 1
        e = 1 << h
        target = 1 - (1 << (c + 2))
        u = 1
        for bit in range(2, 45):
            if (pow(u, e, 1 << (h + bit + 1)) ^ target) & (1 << (h + bit)):
                u += 1 << bit
        assert (pow(u, e, 1 << (h + 45)) - target) % (1 << (h + 45)) == 0
        for p in (u, (1 << 45) - u):
            if 3 < p <= BASE_LIMIT and possible_prime(p):
                assert (pow(p, e, 1 << BITS) - target) % (1 << BITS) != 0
assert even_lifts == 479
print(odd_exact, odd_lifts, small_exceptions, even_lifts)
~~~

## The odd-exponent stem and fork, with arbitrary terminal returns

For the same topology, allow both terminal rows to send factors back to $p$. When $e$ is odd, the sole direct child still forces $p=2^a-1$ and prime $e$, and $q$ still cannot return. Write $K=p+2$, $U=(p+1)2^b$, $b=v_2(q+1)$. The exact identity is
$$
p^e+K=U(2^c p^v-1)(2^d p^w-1).
$$
The capacity at $p$ gives $v+w\le e$. In fact it is strict, since cancelling the simple rows gives the group abundance $2^{a+b+c+d}/p^{e-v-w}<2$. This group is a proper part of the abundance product of the unitary perfect number.

The preceding Matveev estimate still gives $e<2^{200}$ and $b,c,d<50e$. Order the leaves by their sizes $X_1-1,X_2-1$, where $X_1,X_2$ are the respective successors $2^c p^v,2^d p^w$. For each of the first two logarithmic forms replace every remaining leaf by its successor. Absorb its power of $p$ into the coefficient of $\log p$, whose absolute value remains at most $e$. Its power of two goes into the coefficient of $\log2$, which is at most $b+c+d<50e$ by the same product estimate. The error bound is now $16/X_{i+1}$, since $K/p^e\le 1/X_2$ by $K/(p+1)\le5/4$ and $X_1-1\ge3$. Consequently the same two recurrences bound the logarithmic height of $(p+1)(X_1-1)(X_2-1)$. The final form and exponent bound are unchanged. If $b\ge300$, the odd-exponent lift with residue $-K$ rules out all eight bases as the replay verifies. Hence $1\le b<300$.

### A bound for both returns

Relabel so $v\le w$. Reducing the identity modulo $p^v$ gives $v\le t=v_p(U-K)$. If $w>v$, reducing modulo $p^w$ gives
$$
U 2^c p^v\equiv U-K\pmod{p^w}.
$$
Therefore $v=t$ and $U2^c\equiv T\pmod{p^{w-t}}$, where $T=(U-K)/p^t$. These conditions also hold when the smaller return is zero and the larger is positive.

At modulus $p$ the class of $c$ is unique modulo $a$ if it exists. Since $2^a=1+p$, the period modulo $p^j$ is $a p^{j-1}$. To lift one digit from $j$ to $j+1$, add a multiple of this period to $c$. The multiplier is uniquely determined by $(1+p)^{p^{j-1}}\equiv1+p^j\pmod{p^{j+1}}$. As soon as the residue class contains no positive $c\le50\cdot2^{200}$, all higher moduli are also excluded. This bounds $w$ for each pair $(p,b)$, including $w=v$.

### Exact elimination

For fixed $p$, let $V$ be the resulting uniform bound on either return. Make a list of possible leaves $2^c p^v-1$ with $c<300$ and $v\le V$, using only necessary prime tests. If $v>0$, then $\gcd(v,c)=1$ because otherwise the leaf is a composite difference of powers. If both dyadic exponents are small, $p^e<2^{944}p^{2V}$. As $p\ge2^{a-1}$, we directly test each possible prime exponent in this range. Dividing $q+1$ by its exact power of two leaves an integer that must be a product of two distinct listed leaves.

If either dyadic exponent is at least 300, that leaf is $-1$ modulo $2^{300}$. If the other leaf $R=2^c p^v-1$ is on the small list, lift the residue $-UR-K$. If both leaves are large, lift $U-K$. The same latter residue suffices if $a+b+c\ge300$ for the smaller dyadic exponent because $U2^c p^v$ then vanishes. The only possible exponent from these lifts gives an integer too small for a large leaf. This exhausts every return pattern for odd $e$.

| Mersenne index $a$ | Largest $t$ | Return bound $V$ | Small leaves listed | Small-exponent tests | Large-index lifts |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 6 | 140 | 755 | 199 | 142,566 |
| 3 | 3 | 76 | 315 | 113 | 31,737 |
| 5 | 2 | 44 | 234 | 65 | 12,839 |
| 7 | 1 | 31 | 106 | 46 | 5,812 |
| 13 | 1 | 17 | 65 | 29 | 3,963 |
| 17 | 1 | 13 | 80 | 22 | 3,778 |
| 19 | 1 | 12 | 42 | 20 | 3,275 |
| 31 | 1 | 8 | 28 | 14 | 2,916 |

For even $e$ and $p>3$, both leaves returning would give $3\equiv4\pmod p$ in $p^e+3=4rs$. Hence the remaining even case at $p>3$ has exactly one returning leaf. If its other leaf is $2^d-1$, then $p\mid 2^{d+2}-1$. At $p=3$ the nonterminal return is forced and cases with an additional terminal return remain open.

Run the following block after the first one. It verifies the whole odd case independently of the no-return replay.

~~~python
from math import gcd


def return_bound(p, a, b):
    U = (p + 1) * 2**b
    T = U - p - 2
    t = 0
    while T % p == 0:
        t += 1
        T //= p
    c = next((i for i in range(a) if (U * 2**i - T) % p == 0), None)
    if c is None:
        return t, t
    modulus, period, j = p, a, 1
    while c <= 50 * BOUND and (c or period <= 50 * BOUND):
        higher = modulus * p
        old = pow(2, c, higher)
        target = T * pow(U, -1, higher) % higher
        assert (target - old) % modulus == 0
        digit = ((target - old) // modulus) * pow(old, -1, p) % p
        c += digit * period
        period *= p
        modulus = higher
        j += 1
    return t, t + j - 1


def prime_screen(n):
    divisors = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
                59, 61, 67, 71, 73, 79, 83, 89, 97)
    return n >= 3 and all(n == z or n % z for z in divisors) and pow(2, n - 1, n) == 1


def check_large_lift(p, U, candidate, modulus):
    e = odd_residue(p, U * candidate - p - 2)
    if e is None or e < 3 or e >= BOUND:
        return 0
    assert e < 1000 and p**e + p + 2 < U * (modulus - 1)
    return 1


observed = []
small_by_size = 0
for a in [i for i in range(2, 44) if possible_prime(2**i - 1)]:
    p = 2**a - 1
    e = odd_residue(p, -p - 2)
    assert e is None or e < 3 or e >= BOUND or (
        e < 1000 and p**e + p + 2 < (p + 1) * (1 << BITS)
    )
    bounds = [return_bound(p, a, b) for b in range(1, BITS)]
    V = max(w for t, w in bounds)
    leaves = []
    for v in range(V + 1):
        for c in (indices if v == 0 else range(1, BITS)):
            if v and gcd(v, c) > 1:
                continue
            r = 2**c * p**v - 1
            if r != p and prime_screen(r):
                leaves.append((v, c, r))
    leaf_set = {r for v, c, r in leaves}
    exact = large = 0
    for e in range(3, 2 * V + 2 + 944 // (a - 1), 2):
        if not possible_prime(e):
            continue
        q = (p**e + 1) // (p + 1)
        b = ((q + 1) & -(q + 1)).bit_length() - 1
        if b >= BITS:
            continue
        W = (q + 1) >> b
        exact += 1
        for v, c, r in leaves:
            if r*r <= W and W % r == 0:
                s = W // r
                assert s == r or s not in leaf_set or not prime_screen(q)
    for b, (_, budget) in enumerate(bounds, start=1):
        U = (p + 1) << b
        small_by_size += check_large_lift(p, U, 1, 1 << BITS)
        large += 1
        for v, c, r in leaves:
            if v <= budget and a + b + c < BITS:
                small_by_size += check_large_lift(p, U, -r, 1 << BITS)
                large += 1
    observed.append((a, max(t for t, w in bounds), V, len(leaves), exact, large))

assert small_by_size == 1
assert observed == [
    (2, 6, 140, 755, 199, 142566), (3, 3, 76, 315, 113, 31737),
    (5, 2, 44, 234, 65, 12839), (7, 1, 31, 106, 46, 5812),
    (13, 1, 17, 65, 29, 3963), (17, 1, 13, 80, 22, 3778),
    (19, 1, 12, 42, 20, 3275), (31, 1, 8, 28, 14, 2916),
]
print(observed)
~~~
