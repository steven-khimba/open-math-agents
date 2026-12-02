# Width nine with two or three fixed repeated rows

Suppose an unbounded-transfer family has nine residual rows. The [four-growing-row bound](erdos1052-width5-transfer-bound.md) and the [seed-free fixed-set exclusions through four fixed rows](erdos1052-width8-four-repeats.md#consequence-for-width-eight) leave five fixed rows and four growing rows on a subsequence. Let $S$ be the five fixed rows. Cancel their internal supply to get
\[
 D_S A_S=2^{C_S},\qquad A_S=\prod_{x\in S}(1+1/x).
\]
Here $C_S$ is their total dyadic cost and each valuation of the odd number $D_S$ is the corresponding remaining capacity. The [least repeated base bound](erdos1052-terminal-prime-bounds.md#a-bound-for-the-least-repeated-prime-for-any-bounded-count) still gives $p\le 10^{13}$ at width nine. The pruned binary forests approach $W=2/A_S=D_S/2^{C_S-1}$ from below. Their outputs are bounded by $D_S$ and every fixed base is omitted from the simple forest.

The exact replays below exclude $D_S\le1023$, in particular the all-low case. With exactly two fixed repeats, if the least repeated origin cannot reach the other, its closure is a two-row anchor and the other repeated row has odd exponent.

[The fixed frontier argument](erdos1052-width9-fixed-frontier.md) shows that every fixed simple row is reached from a fixed repeated row. It absorbs any other fixed simple rows into the retained binary forest, reducing the closed core to at most four rows.

## When the least repeated origin cannot reach the other repeated row

Write $p^e$ for the least repeated origin and $q^f$ for the other. The closure at $p$ has at least two rows and contains only one repeated row.

### Four-row closure

The [one-repeat four-row classification](erdos1052-width8-one-repeat.md#the-chain-of-three-simple-descendants) leaves three local chains with roots $5^4,3^7,7^3$, respectively. The other repeated row $q^f$ has only one possible odd recipient, $p$, since every simple recipient is filled. A primitive recipient cannot be 3. If $p=7$, the singleton prime order gives $f=3$ and the odd singleton forces $q$ Mersenne. The [singleton Mersenne edge theorem](erdos1052-width8-three-repeats.md#a-singleton-edge-between-mersenne-bases) would give $q=3$, already a simple row of that chain. Thus $p=5$. The primitive order gives $f=2$, and the available capacity at $5^4$ gives $q^2+1=2\cdot5^h$ for $1\le h\le3$. The only roots are 3 and 7. The former also violates $q>p$, but it is harmless to test both. Their deficits are $225,245$, and the exact gaps below exclude them.

### Three-row closure and an even exponent at $q$

The [one-repeat three-row classification](erdos1052-width8-two-repeats.md#a-proper-three-row-closure-is-impossible) leaves roots $3^4,3^5,5^2,11^2,181^2$ with spare exponents $\delta=3,5,2,2,2$, respectively. The fourth and fifth rows are $q^f$ and a simple row $s$. That simple row must be supplied by $q^f$, since it is outside the first closure and is reached by a repeated origin. As $f$ is even, $s\equiv1\pmod4$ and
\[
 q^f+1=2p^u s,\qquad s+1=2p^v q^w,\qquad
 q^f+1+2p^u=4p^{u+v}q^w,\qquad u+v\le\delta,\quad w\le f.
\]
If $p\equiv3\pmod4$, then $u=0$. If $w=0$, the replay checks all even powers $q^f=4p^{u+v}-2p^u-1$ with $q>p$. The only numerical case gives $s=1$.

If $w>0$, then $q\mid1+2p^u$, requiring $p=5$ or 181 and $1\le u\le2$. At $w=f$ the equation is impossible since $4p^{u+v}-1>1+2p^u$. Thus $w<f$ and $w=v_q(1+2p^u)$. The only prime divisors $q>p$ are $(p,u,q)=(5,1,11),(5,2,17),(181,2,21841)$, each of valuation one. The bound $q^{f-1}<4p^\delta$ then gives $f=2$ for these candidates. None fits the displayed equation.

### Three-row closure and an odd exponent at $q$

The same five local cores apply. Write $q^f+1=2^c p^u s$, where $s$ is the only fixed simple row outside the closure at $p$. If $s$ is in the baseline $q+1$, the primitive recipient must be $p$. This is impossible for $p=3$, and for the other three cores the quotient $H_f(q)=(q^f+1)/(q+1)$ would be $p^u\le p^2<q^2-q+1$. Thus $s$ is primitive, so $f$ is prime by the distinct higher primitive orders. The equations become
\[
 q=2^c p^i-1,\qquad
 s=H_f(q)/p^j,\qquad s+1=2^d p^v q^w,\qquad
 i+j+v\le\delta,\qquad j=\mathbf 1_{i>0,\ f=p}.
\]
The condition on $j$ is lifting at $p$.

If $w>0$, reciprocity gives $c=d=1$. The equation
\[
 q^f+1+2p^{i+j}=4p^{i+j+v}q^w
\]
rules out $w=f$ since $4p^{i+j+v}-1\ge 1+2p^{i+j}$. Otherwise $w=v_q(1+2p^{i+j})$ and $q^{f-w}<4p^\delta$. The replay checks this finite list and leaves no solution.

Suppose $w=0$. From $2^d>q^{f-1}/(2p^\delta)$, if $q\ge2p^\delta$ then $2^d>q$ and therefore $d\ge c$. Reducing $H_f(q)=p^j s$ modulo $2^c$ gives $f\equiv-p^j$ and hence $2^c\le f+p$. If $q<2p^\delta$, we have $2^c\le2p^\delta+1$. In particular $q<3\cdot10^9(f+1)$ since $p^\delta\le32761$.

The positive form
\[
 \Lambda = 2^{c+d}p^{i+j+v}q^{-f}-1
 = \frac{1+p^j(q+1)}{q^f}
 <2p q^{1-f}
\]
is below one. Its coefficient bound can be taken as $B=2f\log_2 q$, since $2^{c+d}<2q^f$ and $i+j+v\le5$. The degree-one, three-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) used in the [width-eight return calculation](erdos1052-width8-two-repeats.md#bounding-and-checking-the-local-equations) has constant less than $1.5\cdot10^{11}$ and heights $\log2,\log p,\log q$. Comparing the upper and lower bounds for $\Lambda$ gives
\[
 f<3+6\cdot10^{11}(1+\log B),
\]
using $\log(2p)<2\log q$. For $f\ge2^{55}$, the bound for $q$ gives $\log q<2\log f$ and $1+\log B<4\log f$. The resulting upper bound is below $f$ already at $f=2^{55}$ and its ratio to $f$ decreases thereafter. Consequently $f<2^{55}$ and $c\le56$.

If $d\ge128$, we have $q^f\equiv-1-p^j(q+1)\pmod{2^{c+128}}$. After dividing by $q$, put $h=v_2(q^2-1)$ and use $v_2(q^{2^k}-1)=h+k-1$ for $k\ge1$. The congruence determines the even exponent $f-1$ one bit at a time, or is incompatible modulo $2^h$. Across all $c\le56$, $i+j\le\delta$ and $j$ allowed above, every least positive representative of $f$ exceeds $2^{55}$. If $d<128$, then $f\log_2 q<c+d+\delta\log_2 p<200$. The check for $f\le100$ leaves one local ledger, $q^f=125$ and $s=7$ alongside $(243,61,31)$. Its deficit $3375$ is excluded by the forest replay.

~~~python
def valuation(n, p):
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value

def small_prime(n):
    from math import isqrt
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def exponent_residue(q, c, baseline_multiplier):
    width = c + 128
    h = valuation(q*q - 1, 2)
    modulus = 1 << width
    target = (-1 - (q + 1)*baseline_multiplier) * pow(q, -1, modulus) % modulus
    if target % (1 << h) != 1:
        return None
    n = 0
    for bit in range(1, width - h + 1):
        bit_modulus = 1 << (h + bit)
        if pow(q, n, bit_modulus) != target % bit_modulus:
            n += 1 << bit
        assert pow(q, n, bit_modulus) == target % bit_modulus
    return n + 1

counts = []
solutions = []
for p, cap, core in (
    (3, 3, (81, 41, 7)), (3, 5, (243, 61, 31)), (5, 2, (25, 13, 7)),
    (11, 2, (121, 61, 31)), (181, 2, (32761, 16381, 8191)),
):
    residues = 0
    for c in range(1, 57):
        for i in range(cap + 1):
            q = (1 << c)*p**i - 1
            if q <= p or q in core:
                continue
            for j in range(2 if 1 <= i < cap else 1):
                residue = exponent_residue(q, c, p**j)
                if residue is not None:
                    assert residue > 1 << 55
                    residues += 1
                if c != 1:
                    continue
                u = i + j
                constant = 1 + 2*p**u
                if constant % q:
                    continue
                w = valuation(constant, q)
                f = w + 1
                while q**(f-w) < 4*p**cap:
                    if f >= 3 and f % 2 and small_prime(f) and j == int(i > 0 and f == p):
                        for v in range(cap-u+1):
                            assert q**(f-w) + constant//q**w != 4*p**(u+v)
                    f += 1
            for f in range(3, 101, 2):
                if not small_prime(f):
                    continue
                j = int(i > 0 and f == p)
                if i+j > cap:
                    continue
                quotient = (q**f + 1)//(q+1)
                if quotient % p**j:
                    continue
                s = quotient//p**j
                if s in core or s in (p, q):
                    continue
                d = valuation(s + 1, 2)
                if d < 128 and (s + 1) >> d in {p**v for v in range(cap+1-i-j)}:
                    solutions.append((core, q, f, s))
    counts.append(residues)

assert counts == [329, 550, 218, 218, 213]
assert solutions == [((243, 61, 31), 5, 3, 7)]
~~~

### Two-row closure and an even exponent at $q$

The closure at $p$ is $(9,5)$ or $(27,7)$, with $p=3$ and spare exponent $\delta=1$ or 3. Both other simple rows must be reached from $q^f$.

In a fork, the daughters $s,t$ are both low. Write $q^f+1=2st$. If both return $q$ then reducing modulo $q$ gives $1\equiv2$. If neither returns $q$, then $s=2\cdot3^u-1$, $t=2\cdot3^v-1$, with $u,v>0$ and $u+v\le\delta$. Distinct daughters force $s,t=5,17$, giving $q^f=169$ with anchor $(27,7)$ and combined deficit $169$.

If exactly one daughter returns, write $s+1=2\cdot3^u q^v$, $t+1=2\cdot3^w$ with $v,w>0$ and $u+w\le\delta$. The equation
\[
 q^f+1+2t=4\cdot3^u t q^v
\]
gives $q\mid2t+1=4\cdot3^w-1$. The candidates are $q=11$ for $w=1$, $q=5,7$ for $w=2$, and $q=107$ for $w=3$. They all have valuation one in $2t+1$. The case $v=f$ is impossible since $4\cdot3^u t-1>1+2t$. Thus $v=1$, and $q^{f-1}<8\cdot3^\delta\le216$ gives $f=2$ or 4. The replay excludes this list even without testing collisions.

In a chain, write $q^f+1=2s$, $s+1=2\cdot3^u q^v t$, and $t+1=2^z3^\ell q^w$. The equation $q^f+3=4\cdot3^u q^v t$ gives $u=v=0$, since $q>3$ and $f$ is even. Then $q^f+7=2^{z+2}3^\ell q^w$, with $\ell=0$ by reduction modulo 3. If $w>0$, then $q=7,w=1$ and $7^{f-1}+1=2^{z+2}$. Its dyadic valuation is three, giving $f=2$ and composite $s=25$. If $w=0$, the [Ramanujan–Nagell classification](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf) gives $q^{f/2}=5,11,181$. The chain at 5 collides with an anchor base in either case. The deficits for the chains at 11 and 181 are $363,3267,98283,884547$. The gap replay excludes all four.

## Exact local checks

~~~python
from math import isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

powers = []
for p, cap in ((3, 3), (3, 5), (5, 2), (11, 2), (181, 2)):
    for u in range(cap + 1) if p % 4 == 1 else (0,):
        for v in range(cap - u + 1):
            target = 4*p**(u+v) - 2*p**u - 1
            for q in range(p + 2, isqrt(target) + 1, 2):
                if not prime(q):
                    continue
                value = q*q
                while value < target:
                    value *= q*q
                if value == target:
                    powers.append((p, u, v, q, (value + 1)//(2*p**u)))
assert powers == [(5, 2, 0, 7, 1)]

divisors = []
for p in (5, 181):
    for u in (1, 2):
        value = 1 + 2*p**u
        for q in range(p + 2, value + 1, 2):
            if value % q or not prime(q):
                continue
            assert value % (q*q) and q**3 >= 4*p*p
            assert all(q + value//q != 4*p**(u+v) for v in range(3-u))
            divisors.append((p, u, q))
assert divisors == [(5, 1, 11), (5, 2, 17), (181, 2, 21841)]

for cap in (1, 3):
    for w in range(1, cap + 1):
        t = 2*3**w - 1
        for q in (5, 7, 11, 107):
            if (1 + 2*t) % q:
                continue
            assert (1 + 2*t) % (q*q)
            for u in range(cap + 1 - w):
                for f in (2, 4):
                    assert q**f+1+2*t != 4*3**u*t*q
~~~

## Exact deficit and forest checks

The [ordered residual enumeration](erdos1052-four-row-transfer-replay.py) works with five rows because it accepts a width parameter. The listed forest gaps use the same [uncapped tail and prefix argument](erdos1052-width8-two-repeats.md#if-the-larger-origin-cannot-return-to-the-smaller-and-has-even-exponent) as the width-eight limiting gaps. For a retained prefix, its abundance divided by $W$ is $2^b/P$ with $P$ odd. To approach $W$ within relative deficit $2^{-64}$, the remaining inverse-abundance decrease is at least $(P-2^b)/P-2^{-64}$. The root and terminal tails give the horizon. Simple 3 is included separately when it is allowed and below $W$.

Run from the research directory.

~~~python
from fractions import Fraction
from runpy import run_path

replay = run_path('erdos1052-four-row-transfer-replay.py')
base_of = replay['BASE_OF']
helpers = run_path('erdos1052-low-transfer-exact.py')

def gap(D, omitted):
    tail = helpers['tail_bound'](omitted)
    dyadic_cost = D.bit_length() - 1
    stack = [(D, dyadic_cost, D, ())]
    if 3 not in omitted and 3*D > 1 << (dyadic_cost + 2):
        stack.append((3*D, dyadic_cost + 2, D, (3,)))
    states = maximum_power = 0
    while stack:
        product, b, budget, roots = stack.pop()
        states += 1
        dyadic = 1 << b
        gap_to_target = product - dyadic
        deficit = Fraction(gap_to_target, product) - Fraction(1, 1 << 64)
        assert deficit > 0
        cutoff = max(roots[-1] if roots else 3, dyadic // gap_to_target)
        power = (cutoff + 1).bit_length()
        if Fraction(2*len(roots), cutoff + 1) + tail(power - 1, budget) < deficit:
            continue
        while Fraction(2*len(roots), 1 << power) + tail(power, budget) >= deficit:
            power += 1
        maximum_power = max(maximum_power, power)
        horizon = (1 << power) - 2
        for child_product, children in helpers['bounded_children'](roots, (horizon + 1)//2):
            other = tuple(root for root in roots if root not in children)
            for charge in helpers['divisors'](budget):
                odd = child_product * charge
                if odd > (horizon + 1)//2:
                    break
                cost = max(1, ((cutoff + 1)//odd).bit_length())
                successor = odd << cost
                quotient, remainder = divmod(product, odd)
                assert remainder == 0
                while successor <= horizon + 1:
                    candidate = successor - 1
                    if candidate not in omitted and helpers['could_be_prime'](candidate):
                        assert (gap_to_target << cost) > quotient
                        stack.append(((product << cost) - quotient, b + cost,
                                      budget // charge, (*other, candidate)))
                    successor <<= 1
                    cost += 1
    return states, maximum_power

cases = (
    (27, (13, 25, 41, 49, 81), (6, 5)),
    (169, (5, 7, 17, 27, 169), (1, 0)),
    (195, (7, 17, 25, 27, 169), (7, 5)),
    (225, (9, 79, 157, 313, 625), (670, 9)),
    (245, (49, 79, 157, 313, 625), (245, 10)),
    (343, (5, 9, 11, 43, 343), (1, 0)),
    (363, (5, 9, 31, 61, 121), (17, 7)),
    (441, (11, 41, 43, 81, 343), (84, 7)),
    (845, (7, 25, 79, 157, 2197), (48279, 56)),
    (875, (11, 27, 43, 125, 343), (1, 0)),
    (945, (31, 49, 61, 125, 243), (57, 6)),
)
rows_seen = []
states = 0
for D in range(3, 1024, 2):
    rows, visited = replay['residuals'](D, tighten=True, width=5)
    states += visited
    rows_seen.extend((D, row) for row in rows)
assert states == 1564968
assert rows_seen == [(D, row) for D, row, expected in cases]

extra_cases = (
    (3267, (7, 27, 31, 61, 121), (44, 7)),
    (3375, (7, 31, 61, 125, 243), (87, 6)),
    (98283, (5, 9, 8191, 16381, 32761), (40, 9)),
    (884547, (7, 27, 8191, 16381, 32761), (120, 9)),
)
for D, row, expected in (*cases, *extra_cases):
    total_cost = sum(((x+1) & -(x+1)).bit_length() - 1 for x in row)
    abundance = Fraction(1)
    for x in row:
        abundance *= Fraction(x+1, x)
    assert D * abundance == 1 << total_cost
    assert gap(D, frozenset(map(base_of, row))) == expected
~~~

This gives $C_S\ge11$ for any surviving width-nine fixed set. In particular at least one of the five fixed rows is high. The odd larger repeated origin above a two-row anchor, and cases where the least origin reaches the other repeated origin, remain open here.
