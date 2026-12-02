# Fixed four-row groups with one repeated origin

Consider a closed downstream group consisting of the least repeated base $p$, its row $p^e$, and three distinct simple rows. Assume residual width eight in an unbounded-transfer family. The [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) gives $p\le10^{13}$ once the binary exponent is at least 14. We exclude all three branching trees. The chain has exactly three local ledgers, and the forest interval certificates below exclude all three. Thus the fixed closed four-row group cannot have exactly one repeated row. We also exclude all four rows having dyadic cost one in any topology.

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

## The chain of three simple descendants

Let the edges be $p^e\to q\to r\to s$. The three rows may return factors to $p$, subject to its incoming capacity. Exactly three local ledgers survive the following complete enumeration.

| $p^e$ | $q,r,s$ | Total dyadic cost | Deficit at $p$ | Limiting forest abundance |
| ---: | --- | ---: | ---: | ---: |
| $5^4$ | $313,157,79$ | 7 | $125$ | $125/64$ |
| $3^7$ | $547,137,23$ | 8 | $243$ | $243/128$ |
| $7^3$ | $43,11,3$ | 9 | $343$ | $343/256$ |

### Even exponent

We have $p^e+1=2q$ with $e=2^h$ and $q\equiv1\pmod4$. Thus $p^e+3=4p^u r$, where $u=1$ for $p=3$ and $u=0$ otherwise. The valuation at $p$ of $p^e+3+4p^u$ is $u+w$, where $w$ counts returns from $r$. It follows that $w=1$ for $p=7$ and $w=0$ otherwise.

If $p=3$, $e=2$ would give $r=1$, and $e=4$ gives $r=7$ and an empty next odd part. At $e\ge8$, the identity $3^{e-1}+5=2^A s$ has $A=4$ by reduction modulo 32. Hence $3^{e-1}+21=2^{d+4}3^v$ at the terminal. The valuation forces $v=1$, giving $3^{e-2}+7=2^{d+4}$. The square root $3^{(e-2)/2}\ge27$ is absent from the complete list $1,3,5,11,181$ of possible roots. [T. Nagell, *The Diophantine Equation $x^2+7=2^n$*](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf)

If $p=7$, $7^{e-1}+1=8s$ because $e-1$ is odd. Then $7^{e-1}+9$ is a power of two, as it is coprime to seven. Its exponent is even by reduction modulo three. Factoring $7^{e-1}=(2^j-3)(2^j+3)$ forces the smaller factor to be one, since seven cannot divide both. Thus $e=2$ and $q=25$ is composite.

For all remaining $p$, write $p^e+7=2^A s$ and $s+1=2^d p^v$. When $4\mid e$, reduction modulo 16 gives $A=3$, so $p^e+15=2^{d+3}p^v$. For $p\ne5$ the valuation gives $v=0$. Modulo five the exponent $d+3$ is divisible by four. This makes 15 the difference of distinct positive fourth powers, the smaller at least $p^4>1$, which is impossible. For $p=5$ we get $v=1$ and $5^{e-1}+3=2^{d+3}$. If $8\mid e$ the left side is 16 modulo 32 and exceeds 16. At $e=4$ the displayed $5^4$ ledger is obtained.

Finally suppose $e=2$. If $v>0$ then $s\ge2p-1$ and $p\mid2^A+7$, whereas $2^A=(p^2+7)/s<p-7$ for $p>15$. The small primes $5,11,13$ give respectively $s=1$, $s=1$, and composite $q$. If $v=0$, then $p^2=2^A(2^d-1)-7$ and $p\le10^{13}$ gives $A,d<90$. No permitted prime survives the square check below.

### Odd exponent

Here $p=2^a-1$ and $q=(p^e+1)/(p+1)$ is prime, so $e$ is prime by the plus factorisation. The congruence $q\equiv1\pmod p$ precludes a return from $q$. With $U=(p+1)2^b$ and $K=p+2+U$, the equations are
$$
q+1=2^b r,\quad r+1=2^c p^w s,\quad s+1=2^d p^v,\qquad
p^e=2^{a+b+c+d}p^{w+v}-U2^c p^w-K.
$$
Since $U$ is coprime to $p$ and $s$ differs from $p$, $w=v_p(K)$ follows from $p^e+K=U2^c p^w s$. Here $v+w<e$ by the abundance cancellation.

For completeness a uniform exponent bound works regardless of where the returns occur. Let $C=a+b+c+d$, $\delta=e-v-w$ and order the four physical rows from the smallest to the largest. Since $2^C/p^\delta$ is their abundance, it lies strictly between one and two, and $C<50e$. After removing a prefix, let $F$ be the product of its reciprocal abundances and let $x$ be the next row. The rational form $F2^C p^{-\delta}-1$ is strictly positive and at most $(1+1/x)^4-1<8/x$ for $x\ge3$. At each of the four stages apply the same three-logarithm bound as in the star calculation, taking $L=1+\log(50e)$ and $T=1+\sum_{\rm prefix}\log(x_i+1)$ as a height bound for $F$. For the empty prefix use only the two remaining arguments. This gives
$$
\log x < \log8+31\cdot10^{13}LT,\qquad T_{\rm next}<10^{15}LT.
$$
After four stages we have $e<(10^{15}L)^4$, since the largest row is $p^e$. The ratio of $e$ to $L^4$ is increasing for $e\ge3$ and the inequality fails at $e=2^{250}$. Hence $e<2^{250}$.

Now put $N=360$. If $a+b\ge N$, the equation forces $p^e\equiv-p-2\pmod{2^N}$. It suffices to try $b=N-a$ for all such $b$. For $a+b<N$ with $a+b+c\ge N$, lift $p^e\equiv-K$. For $a+b+c<N\le a+b+c+d$, lift $p^e\equiv-K-U2^cp^w$ using the exact $w=v_p(K)$. Across the eight Mersenne bases none of these residues admits an odd exponent $3\le e<2^{250}$. The powers are lifted in nine-bit blocks by the same uniqueness argument as for the original one-bit lift.

In the last case $a+b+c+d<N$, we have $p^w\le K<2^{N+1}$ and $p^{w+v}\mid K+U2^c p^w<2^{2N+2}$. The exact identity therefore gives $e<3N+2$. For each of these small exponents, strip powers of two and $p$ at each successive row and test all three simple row candidates. The two odd ledgers in the table survive. The [unrestricted 343 interval certificate](erdos1052-k3-simple-supplier-gap.py) excludes the final one, even if all its simple primes are allowed in the limiting forest.

~~~python
from math import isqrt


def strip(x, base):
    exponent = 0
    while x % base == 0:
        exponent += 1
        x //= base
    return exponent, x


def bounded_chain_log(p, bits, bound):
    modulus = 1 << bits
    inverse = pow(p, -1, modulus)
    s = strip(p*p-1, 2)[0]
    assert 1 << (bits-s+1) > bound
    step = p*p % modulus
    blocks = []
    for i in range(0, bits-s, 9):
        width = min(9, bits-s-i)
        mask = (1 << width)-1
        table = {}
        power = 1
        for digit in range(1 << width):
            key = ((power-1) >> (s+i)) & mask
            assert key not in table
            table[key] = digit, pow(power, -1, modulus)
            power = power * step % modulus
        step = power
        blocks.append((i, s+i, mask, table))

    def solve(residue):
        residual = residue * inverse % modulus
        if residual % (1 << s) != 1:
            return None
        e = 1
        for i, shift, mask, table in blocks:
            digit, adjustment = table[((residual-1) >> shift) & mask]
            e += digit << (i+1)
            if e >= bound:
                return None
            residual = residual * adjustment % modulus
        assert residual == 1 and pow(p, e, modulus) == residue % modulus
        return e
    return solve


for A in range(3, 90):
    for d in range(2, 90):
        n = (1 << A) * ((1 << d)-1)-7
        p = isqrt(n)
        assert not (p*p == n and 3 < p <= BASE_LIMIT and possible_prime(p)
                    and possible_prime((n+1)//2) and possible_prime((n+3)//4)
                    and possible_prime((1 << d)-1))

N = 360
chains = []
for a in [i for i in range(2, 44) if possible_prime(2**i-1)]:
    p = 2**a-1
    solve = bounded_chain_log(p, N, 1 << 250)
    for b in range(1, N-a+1):
        U = (p+1) << b
        K = p+2+U
        w = strip(K, p)[0]
        targets = [-K]
        targets.extend(-K-((U*p**w) << c) for c in range(1, N-a-b))
        assert all(solve(target) in (None, 1) for target in targets)
    for e in range(3, 3*N+3, 2):
        if not possible_prime(e):
            continue
        q = (p**e+1)//(p+1)
        b, r = strip(q+1, 2)
        if r in (1, p):
            continue
        c, odd = strip(r+1, 2)
        w, s = strip(odd, p)
        if s == 1:
            continue
        d, odd = strip(s+1, 2)
        v, final = strip(odd, p)
        if final == 1 and len({p,q,r,s}) == 4 and all(prime_screen(x) for x in (q,r,s)):
            chains.append((p,e,q,r,s,b,c,d,w,v))
assert chains == [(3,7,547,137,23,2,1,3,1,1), (7,3,43,11,3,2,2,2,0,0)]
print(chains)
~~~

The $5^4$ chain is an actual local core. Nevertheless its limiting forest cannot approach $125/64$ from below. The uncapped gap checker below omits the already occupied primes $5,79,157,313$ and allows at most three copies of five as odd output. It excludes the half-open interval of width $2^{-100}$, after visiting 6,081,226 states. Run this separate block from the research directory.

~~~python
from runpy import run_path
verify = run_path('erdos1052-k3-simple-supplier-gap.py')['verify']
assert verify(125, 5, (79,157,313), 2**100, 6081226) == (6081226, 2**66-2, 11)
assert verify(343, 7, (), 10**18, 1518) == (1518, 2**39-2, 7)
~~~

### Hargrave's abundance certificate for the $3^7$ chain

Mason Hargrave's version 6 certificate proves that every permitted finite configuration containing the $3^7$ core with total abundance $\rho<2$ has $\rho\le 2-2^{-90}$. This is a result about finite, forward-closed configurations with bounded receiving capacities. The gap test needs no binary seed equation. The first verifier starts from the successor closure of $3^7$, leaves $7-2=5$ incoming copies of 3 available, and checks a closed configuration even when some capacity remains unused. See the archive members *proofs/p5to8/PROOFS.txt*, §4, *proofs/p5to8/vgap4_par.py* and *proofs/verify-T2/vgap.py*. [Mason Hargrave, *Unitary perfect numbers with nearly squarefree odd part*, v6, DOI 10.5281/zenodo.24734755](https://zenodo.org/records/24734755)

Let $B$ be the abundance of a finite retained simple forest omitting $3,23,137,547$, with total odd output at 3 of at most five copies. Adjoining $3^7,547,137,23$ gives exactly such a configuration: the fixed rows fill the three simple columns and use two copies of 3, while the retained forest respects the remainder. The fixed abundance is
$$
(1+3^{-7})(1+1/547)(1+1/137)(1+1/23)=256/243.
$$
Thus $B<243/128$ implies $\rho=(256/243)B<2$, and Hargrave's certificate gives
$$
B\le\frac{243}{128}-\frac{243}{256}\,2^{-90}.
$$
In particular no retained forest belongs to $[243/128-2^{-91},243/128)$. This excludes the last chain as a limit.

We checked the public archive checksum and all 256 first-verifier chunk reports at *proofs/p5to8/gap/3^7_k90_s16_K256*. Their successful chunks cover indices 0 through 255 and report 398,163,093 nodes in total. The independent second-verifier summary at *proofs/p5to8/gap_q/q37/SUMMARY.txt* reports 149,223,606 nodes with zero violations and zero incomplete tasks. These are Hargrave's published computations. This note uses their output and checks its hypotheses and the rescaling above. Our local forest search reached 30 million states without an interval hit; it was stopped after checking Hargrave's certificate and is not used as a proof of this gap.

## An even repeated origin cannot have two direct children and one grandchild

Let the edges be $p^e\to q,r$ and $q\to s$, with $e$ even. We have $p^e+1=2qr$, and both direct children are one modulo four. Thus $r=2p^v-1$ with $v\ge1$. Modulo $p$, $2q\equiv-1$, precluding a return from $q$. Hence $q=2s-1$. Any return from $s$ would now force $p=5$ by the same congruence. If $s\equiv1\pmod4$ all four rows are low, which was excluded above. It follows that $s\equiv3\pmod4$.

If $e=2^h$, the order of $p$ modulo $q$ is $2^{h+1}$, so $s=(q+1)/2\equiv1\pmod{2^h}$. This forces $h=1$. Then $2p^v-1$ divides $p^2+1$ and the other odd factor $q$ is at least three. This implies $v=1$. As $2p\equiv1\pmod r$ we obtain $r\mid5$, hence $p=3$, for which $p^2+1$ has only one odd prime factor.

If an odd prime $\ell$ divides $e$, put $m=e/\ell$. The proper divisor $p^m+1$ has dyadic valuation one and its complementary odd quotient exceeds one. Thus its odd part is exactly $q$ or $r$. In the first case the complementary quotient is $r$, which would equal one modulo $p$ instead of minus one. In the second case $p^m+1=2r=4p^v-2$, forcing $p=3$. The equation $3^{m-1}+1=4\cdot3^{v-1}$ gives $v=1,m=2,r=5$. Here $s$ cannot return, so $s=2^d-1$. Then $q=2^{d+1}-3=(9^\ell+1)/10$, giving $9^\ell+31=10\cdot2^{d+1}$. As $\ell$ is odd, $v_2(9^\ell-1)=3$, so the left side also has valuation three. Thus $d=1$, impossible for a prime $s$. This rules out the entire even-exponent asymmetric fork.

## The odd-exponent asymmetric fork

Continue with direct children $q,r$ and one additional edge $q\to s$, now with $e$ odd. Write $a=v_2(p+1)$. The multiplicity of each simple child in $p^e+1$ is one, so at most one divides $p+1$ because the odd quotient $(p^e+1)/(p+1)$ also exceeds one. Both direct returns vanish in every case below.

- If $q\mid p+1$, then $p+1=2^a q$, and $q,s<p$, so neither can return. The other leaf $r=(p^e+1)/(p+1)$ equals one modulo $p$ and cannot return. Hence both $r,s$ are Mersenne primes. Writing $s=2^d-1$, we obtain $q=2^b s-1$ and $p=2^a q-1$. The upper bound on $p$ makes $a,b,d\le43$. For each possible base the remaining equation is $p^e+p+2=(p+1)2^c$, with $r=2^c-1$.
- If $r\mid p+1$, then $r<p$ cannot return, so $r=2^c-1$ and $p+1=2^a r$. The alternating quotient is $q$ and satisfies $q\equiv1\pmod p$, so $q$ cannot return either. The last leaf may return. Here $p^e+p+2=(p+1)2^b(2^d p^w-1)$. Again the base belongs to a finite list.
- If neither divides $p+1$, then $p=2^a-1$ is Mersenne. Its row has cost at least two, so the reciprocity lemma excludes a direct return. Thus $r=2^c-1$, $s=2^d p^w-1$, $q=2^b s-1$. In this case $(p^e+1)/(p+1)=qr$ forces $e$ prime or a prime square by the strict divisor-chain argument in the [Mersenne fork proof](erdos1052-width7-mersenne-fork.md#composite-exponents). That argument for the shape of the exponent uses only that the quotient is the product of two distinct primes. In the first two cases the alternating quotient is prime, so $e$ must be prime.

The prefix logarithm estimate in the chain section applies to all three cases. Its four steps require only that the four rows are closed and that their product of abundances equals $2^C/p^\delta$. In particular $e<2^{250}$ and every dyadic cost is below $50e$. We use $N=360$ as before.

In the first case, $c\ge N$ forces $p^e\equiv-p-2$ modulo $2^N$; otherwise $p^e<2^{N+44}$. In the second case put $U=(p+1)2^b$. If $a+b+d\ge N$, lift $p^e\equiv-p-2-U$. All $b$ with $a+b\ge N$ give the same residue. Otherwise $p^w\mid p+2+U$ by strict capacity, so $p^e<2^{2N+89}$, using $r<2^{44}$.

For the third case set $B=a+b+d$ and $H=(p+1)(2^b+1)$. The exact identity is
$$
p^e+1=2^B p^w(2^c-1)-H(2^c-1).
$$
If $B\ge N$, lift the residue $-H(2^c-1)-1$, testing all possible $c<N$ and the single class $c\ge N$. All $b$ with $a+b\ge N$ also give the same residue. If $B<N$ and $c<N$, then $p^w\mid H(2^c-1)+1$ by strict capacity. Using $H<2^{N+1}$ gives $p^e<2^{4N+2}$.

It remains that $B<N$ and $c\ge N$. For each fixed $a,b$ the exact bound $w$ comes from
$$
H2^c\equiv H-1\pmod{p^w},\qquad 0<c<50\cdot2^{250}.
$$
If $p\mid H$ this forces $w=0$. Otherwise lift $2^c=(H-1)/H$ at $p$ exactly as in the terminal-return calculation. Each step determines $c$ modulo $a p^{j-1}$. When no positive representative is small enough, all larger $j$ are excluded. This bounds $w$, allowing both $s=2^dp^w-1$ and $q=2^b s-1$ to be calculated explicitly from $b,d<N$. Then lift $p^e\equiv-(p+1)q-1\pmod{2^N}$. In every large-index test an exponent producing $p^e+1<2^{N-2}$ is impossible. Indeed $q\ge2^{b+d-2}$ in the last case, and the other cases have at least the same size bound from the designated large exponent or exponent sum.

The necessary primality screens leave 62 bases in the first case and 35 in the second. They give 62 and 12,129 large-index tests respectively. In the third case the upper bounds for $w$ when $B<N$ are $168,94,53,38,21,16,14,9$ for the eight increasing Mersenne bases. None of the three cases leaves a valid local ledger. This rules out the asymmetric fork for both parities.

~~~python
N, exponent_bound = 360, 1 << 250
mersenne_indices = [
    j for j in range(2, N) if possible_prime(j) and possible_prime(2**j-1)
]


def reject_large(solve, p, residue):
    e = solve(residue)
    assert e is None or e < 3 or (e < 1000 and p**e+1 < 2**(N-2))


def reject_rows(p, q, r, s):
    assert len({p, q, r, s}) < 4 or not all(prime_screen(x) for x in (p, q, r, s))


initial_counts = []
for case in (1, 2):
    bases = set()
    for j in mersenne_indices:
        leaf = 2**j-1
        for b in range(1, 45 if case == 1 else 2):
            used = (leaf << b)-1 if case == 1 else leaf
            if not prime_screen(used):
                continue
            for a in range(1, 45):
                p = (used << a)-1
                if p > BASE_LIMIT:
                    break
                if p not in (used, leaf) and possible_prime(p):
                    bases.add((p, a, used, leaf))

    lifts = 0
    for p, a, used, leaf in sorted(bases):
        solve = bounded_chain_log(p, N, exponent_bound)
        if case == 1:
            reject_large(solve, p, -p-2)
            lifts += 1
        else:
            for b in range(1, N-a+1):
                reject_large(solve, p, -p-2-((p+1) << b))
                lifts += 1
        for e in range(3, N+45 if case == 1 else 2*N+90, 2):
            if not possible_prime(e):
                continue
            quotient = (p**e+1)//(p+1)
            if case == 1:
                if (quotient+1).bit_count() == 1:
                    reject_rows(p, used, quotient, leaf)
            else:
                _, s = strip(quotient+1, 2)
                if s <= 1 or s == p:
                    continue
                _, odd = strip(s+1, 2)
                if strip(odd, p)[1] == 1:
                    reject_rows(p, quotient, used, s)
    initial_counts.append((len(bases), lifts))
assert initial_counts == [(62, 62), (35, 12129)]


def asymmetric_return_bound(p, a, b):
    H = (p+1)*(2**b+1)
    if H % p == 0:
        return 0
    T = H-1
    c = next((i for i in range(a) if (H*2**i-T) % p == 0), None)
    if c is None:
        return 0
    j, modulus, period = 1, p, a
    while c <= 50 * exponent_bound and (c or period <= 50 * exponent_bound):
        higher = modulus*p
        old = pow(2, c, higher)
        target = T * pow(H, -1, higher) % higher
        assert (target-old) % modulus == 0
        digit = ((target-old)//modulus) * pow(old, -1, p) % p
        c += digit*period
        period *= p
        modulus = higher
        j += 1
    return j-1


third_counts = []
for a in [i for i in range(2, 44) if possible_prime(2**i-1)]:
    p = 2**a-1
    solve = bounded_chain_log(p, N, exponent_bound)
    caps = {b: asymmetric_return_bound(p, a, b) for b in range(1, N-a)}
    small_leaves = []
    for w in range(1+max(caps.values())):
        for d in (mersenne_indices if w == 0 else range(1, N)):
            if w and gcd(w, d) > 1:
                continue
            s = (p**w << d)-1
            if s != p and prime_screen(s):
                small_leaves.append((w, d, s))
    big_B = big_c = 0
    for b in range(1, N-a+1):
        H = (p+1)*(2**b+1)
        for c in mersenne_indices + [N]:
            if 2**c-1 != p:
                reject_large(solve, p, -H*(2**c-1)-1)
                big_B += 1
        if b in caps:
            for w, d, s in small_leaves:
                if a+b+d >= N or w > caps[b]:
                    continue
                q = (s << b)-1
                if q != p and prime_screen(q):
                    reject_large(solve, p, -(p+1)*q-1)
                    big_c += 1
    for e in range(3, 4*N+91, 2):
        if not possible_prime(e) and isqrt(e)**2 != e:
            continue
        quotient = (p**e+1)//(p+1)
        for c in mersenne_indices:
            r = 2**c-1
            if r == p or quotient % r:
                continue
            q = quotient//r
            if q <= 1:
                continue
            _, s = strip(q+1, 2)
            if s in (1, p):
                continue
            _, odd = strip(s+1, 2)
            if strip(odd, p)[1] == 1:
                reject_rows(p, q, r, s)
    third_counts.append((a, max(caps.values()), big_B, big_c))

assert third_counts == [
    (2,168,4296,1683), (3,94,4284,311), (5,53,4260,183), (7,38,4236,109),
    (13,21,4164,93), (17,16,4116,78), (19,14,4092,78), (31,9,3948,78),
]
print(initial_counts, third_counts)
~~~
