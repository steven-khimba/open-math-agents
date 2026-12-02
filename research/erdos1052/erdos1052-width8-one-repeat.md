# Two excluded trees for a fixed four-row group with one repeat

Consider a closed downstream group consisting of the least repeated base $p$, its row $p^e$, and three distinct simple rows. Assume residual width eight in an unbounded-transfer family. The [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) gives $p\le10^{13}$ once the binary exponent is at least 14. We exclude both the three-leaf star and the tree in which one simple child of the origin supplies the other two simple primes. We also exclude all four rows having dyadic cost one in any topology.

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

For even $e$ and $p>3$, both leaves returning would give $3\equiv4\pmod p$ in $p^e+3=4rs$. Hence the remaining even case at $p>3$ has exactly one returning leaf. If its other leaf is $2^d-1$, then $p\mid 2^{d+2}-1$. At $p=3$ the nonterminal return is forced. The final section below treats the remaining even-exponent cases.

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

## The even-exponent stem and fork, with arbitrary terminal returns

Continue with $p^e\to q\to r,s$, where $e=2^h$ and $q=(p^e+1)/2$ is prime. All the screening below concerns the fixed four-row group and uses $p\le10^{13}$.

### The forced return at three

When $p=3$ the intermediate row returns exactly one three. Set $E=e-1$. The terminal successors give
$$
3^E+1=4(2^c3^v-1)(2^d3^w-1),\qquad v+w<E.
$$
The strict inequality follows from the same abundance cancellation. At $e=2$ the product of the two supposed primes is one. For $e\ge4$, the ordered-leaf logarithm estimate above applies with $p=3$, $F_0=4$, common shift zero, $K=1$ and exponent $E$. Hence $E<2^{200}$ and $c,d<50E$. In particular $h\le200$.

Take $v\le w$. Modulo $3^v$ the equality gives $3^v\mid 4-1$, so $v\le1$. If $w>v$, the higher congruence gives $v=1$ and $4\cdot2^c\equiv1\pmod{3^{w-1}}$. For $w\ge2$ the order of two modulo $3^{w-1}$ is $2\cdot3^{w-2}$. Since $c+2<50\cdot2^{200}+2$, we may use the common bound $v,w\le140$.

The small-leaf list at three is consequently the same 755-entry list tested in the odd stem/fork replay. If both dyadic exponents are below 300, then $3^E<2^{602}3^{280}$ and $E\le882$, giving only eight possible values of $h\ge2$. For a large leaf, test $3^{2^h-1}$ modulo $2^{300}$ against $4R-1$, with $R=1$ if both leaves are large and $R$ equal to the negative of a listed leaf otherwise. None survives.

### The nonreturning Mersenne index for $p>3$

The intermediate row makes no return. We have already excluded zero and two returning leaves. Write the returning leaf as $2^c p^v-1$ with $v>0$ and the other as $2^d-1$. Then
$$
p^{2^h}+3=4(2^cp^v-1)(2^d-1),\qquad v<2^h.
$$
Reduction modulo three shows $d\ne2$, so $d$ is odd. The same ordered-leaf logarithm estimate applies with $F_0=4$, $K=3$ and common shift zero, retaining the powers of $p$ when a leaf returns. Thus $1\le h\le199$ and $c,d<50\cdot2^h$. Since the terminal prime $2^d-1$ differs from $p$, rearrangement gives the exact return valuation
$$
v=v_p(2^{d+2}-1).
$$

For $d<300$, factor $2^{d+2}-1$ for each of the eleven possible Mersenne indices other than two. The certificate gives the complete factorisations. It checks every factor by trial division or the elementary Lucas primality criterion with a completely factored predecessor. For every candidate $p$ and $h$, $c\ge300$ would require $p^{2^h}\equiv1-2^{d+2}\pmod{2^{300}}$. If $c<300$, the bound $p^v\le2^{d+2}-1$ gives $p^{2^h}<2^{2d+303}$. The 31 base/index pairs give 6,167 large-shift tests and 251 exact small-shift tests. No candidate survives.

### A large terminal Mersenne index

Assume $d\ge300$ and put $N=300$. From
$$
p^{2^h}-1=4\big((2^cp^v-1)(2^d-1)-1\big)
$$
we obtain $\min(c,d)\le h+v_2(p^2-1)-3\le240$. Thus $c<d$ and the dyadic valuation on the right is exactly $c+2$. Consequently
$$
c=h+v_2(p^2-1)-3,\qquad h\le c\le h+41,\qquad p\ge 2^{c-h+2}-1.
$$
The last inequality uses that exactly one of $p-1,p+1$ has valuation one. The original equation modulo $2^N$ is
$$
F(p)\equiv0\pmod{2^N},\qquad F(X)=X^{2^h}+2^{c+2}X^v-1.
$$

To bound $v$, let $k$ be the order of two modulo $p$. As $k\mid d+2$ and $k\mid p-1$, lifting the exponent gives
$$
v=v_p(2^{p-1}-1)+v_p(d+2).
$$
Dorais and Klyve's exhaustive search proves that the only primes below $6.7\cdot10^{15}$ with $v_p(2^{p-1}-1)>1$ are 1093 and 3511. The certificate checks that their valuations are exactly two. This yields $p^{v-2}<2^{h+6}$ whenever $v>2$, since $d+2<50\cdot2^h+2<2^{h+6}$. The stronger $p^{v-1}<2^{h+6}$ applies at every other base when $v>1$. [F. G. Dorais and D. Klyve, *A Wieferich Prime Search up to $6.7\times10^{15}$* (2011)](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)

For each $(h,c,v)$ allowed by these bounds, there is at most one possible residue class of $p\pmod{2^{45}}$ in each of the signs $\pm1\pmod4$. Indeed, if two odd integers of the same sign class differ by $2^i$ times an odd integer with $i\ge2$, then their $2^h$-th powers differ with valuation $h+i$. The other term of $F$ changes by a multiple of $2^{c+2+i}$, hence the valuation of the full difference is exactly $h+i$. As $h+45<N$ and $2^{45}>10^{13}$, the two residue classes supply every possible integer $p$.

The replay finds these classes by Newton iteration on $G=F/2^h$ at odd arguments. The derivative $G'(x)$ is an odd integer. If the correction is a multiple of $2^i$, the second and higher Taylor terms are divisible by $2^{2i-1}$ for $i\ge2$. Indeed $v_2(2^{-h}\binom{2^h}{j})\ge-v_2(j)$ follows from $\binom{2^h}{j}/2^h=\binom{2^h-1}{j-1}/j$, and the second monomial of $G$ has integral coefficients. Each iteration therefore advances from precision $i$ to $2i-1$. The two initial values $1,-1$ solve $G(x)\equiv0\pmod4$. Finally test the original congruence modulo $2^{300}$. Of 105,480 signed lifts, 31,232 bases lie in the size range, and 542 pass the refined valuation and necessary primality screens. None satisfies the full congruence.

This excludes the even repeated origin for every return pattern, completing the single-child, two-grandchild topology. The following replay uses the previously defined constants, index list and prime screen.

~~~python
from functools import lru_cache

three_leaves = {
    2**c * 3**v - 1
    for v in range(141)
    for c in (indices if not v else range(1, BITS))
    if (not v or gcd(c, v) == 1) and 2**c * 3**v - 1 != 3
    and prime_screen(2**c * 3**v - 1)
}
assert len(three_leaves) == 755
assert 2 * 3**139 > 50 * BOUND + 2
for h in range(2, 201):
    E = (1 << h) - 1
    if E <= 882:
        W = (3**E + 1) // 4
        for r in three_leaves:
            if r*r <= W and W % r == 0:
                assert W//r == r or W//r not in three_leaves
    residue = pow(3, E, 1 << BITS)
    assert all((4*z-1-residue) % (1 << BITS) for z in {1} | {-r for r in three_leaves})

factors = {
    3: [31], 5: [127], 7: [7, 73], 13: [7, 31, 151], 17: [524287],
    19: [7, 7, 127, 337], 31: [7, 23, 89, 599479],
    61: [7, 7, 73, 127, 337, 92737, 649657],
    89: [127, 911, 8191, 112901153, 23140471537],
    107: [745988807, 870035986098720987332873],
    127: [7, 431, 9719, 2099863, 11053036065049294753459639],
}
predecessors = {
    870035986098720987332873: [2, 2, 2, 59, 109, 16910977804748891839],
    16910977804748891839: [2, 3, 3, 3, 3, 3, 13, 227, 11791342130483],
    11053036065049294753459639: [2, 3, 3, 7, 11, 43, 53, 97, 127, 337, 5419, 155542661],
}


@lru_cache(None)
def certified_prime(x):
    if x not in predecessors:
        return x == 2 or (x > 2 and x % 2 == 1 and all(x % k for k in range(3, isqrt(x)+1, 2)))
    fs = predecessors[x]
    assert prod(fs) == x-1 and all(certified_prime(q) for q in set(fs))
    return any(pow(a, x-1, x) == 1 and all(
        gcd(pow(a, (x-1)//q, x)-1, x) == 1 for q in set(fs)
    ) for a in range(2, 100))


assert set(factors) == set(indices) - {2}
counts = [0, 0, 0]
for d, fs in factors.items():
    N = 2**(d+2)-1
    M = 2**d-1
    assert prod(fs) == N and all(certified_prime(p) for p in set(fs))
    for p in set(fs):
        if not (3 < p <= BASE_LIMIT) or p == M:
            continue
        counts[0] += 1
        v = fs.count(p)
        for h in range(1, 200):
            e = 1 << h
            if e <= v:
                continue
            counts[1] += 1
            assert (pow(p, e, 1 << BITS)+N) % (1 << BITS)
            if e > 2*d+303:
                continue
            counts[2] += 1
            numerator, divisor = p**e+N, 4*M*p**v
            if numerator % divisor == 0:
                quotient = numerator // divisor
                assert quotient <= 1 or quotient.bit_count() != 1
assert counts == [31, 6167, 251]


def mixed_root(h, c, v, sign):
    x, precision = sign, 2
    e = 1 << h
    while precision < 45:
        new_precision = min(2*precision-1, 45)
        modulus = 1 << new_precision
        full = modulus << h
        main = pow(x, e, full)
        lower = pow(x, v, full)
        value = (main + (lower << (c+2))-1) % full
        inverse = pow(x, -1, modulus)
        derivative = (main*inverse + v*lower*inverse*(1 << (c+2-h))) % modulus
        assert value % (1 << (precision+h)) == 0
        x = (x - (value >> h) * pow(derivative, -1, modulus)) % modulus
        precision = new_precision
    return x


for p in (1093, 3511):
    assert pow(2, p-1, p*p) == 1 and pow(2, p-1, p**3) != 1
counts = [0, 0, 0]
for h in range(1, 200):
    e = 1 << h
    for c in range(h, min(240, h+41)+1):
        lower_bound = max(5, (1 << (c-h+2))-1)
        cap = 2
        while lower_bound**(cap-1) < 1 << (h+6):
            cap += 1
        for v in range(1, min(cap, e-1)+1):
            if gcd(c, v) > 1:
                continue
            for sign in (-1, 1):
                counts[0] += 1
                p = mixed_root(h, c, v, sign)
                if not (lower_bound <= p <= BASE_LIMIT):
                    continue
                counts[1] += 1
                initial = 2 if p in (1093, 3511) else 1
                if v > initial and p**(v-initial) >= 1 << (h+6):
                    continue
                if any(p != a and (p % a == 0 or pow(a, p-1, p) != 1) for a in (2, 3, 5)):
                    continue
                counts[2] += 1
                assert (pow(p, e, 1 << BITS) + (pow(p, v, 1 << BITS) << (c+2))-1) % (1 << BITS)
assert counts == [105480, 31232, 542]
print(counts)
~~~
