# The least repeated origin reaches all four fixed rows with two repeated bases

Suppose an unbounded-transfer sequence at residual width eight has four fixed rows, two repeated and two simple. The downstream closure of the least repeated base contains all four fixed rows. Here a fixed row is one whose value is constant along the chosen subsequence.

The closure has at least two rows by the [bounded downstream result](erdos1052-bounded-denominator-finiteness.md#an-obligatory-bounded-group-at-every-fixed-residual-width). A simple base within a closed downstream set has its unique supply already filled by that set. An extra fixed simple row outside the closure can be added as a root to the retained binary forest whenever all fixed repeated bases are in the closure. Its abundance factor cancels the effect of deleting it from the fixed set, and its odd output to the closed repeated bases spends the same capacity. It cannot supply any simple row in the old binary forest or the closure, because their supplies are already filled. This is the [absorption argument](erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows).

## A proper three-row closure is impossible

If the closure has both repeated rows, absorb the extra fixed simple row as above. The existing [fixed-triple gaps](erdos1052-width7-fixed-triple.md) then exclude the same limiting forest.

If the closure has only one repeated row, it contains both simple rows. The fourth row $q^e$ has no odd recipient except the least repeated base $p$. The [local fixed-triple classification](erdos1052-width7-fixed-triple.md#the-one-repeated-row-has-odd-exponent-and-mersenne-base) leaves the cores $(81,41,7)$, $(243,61,31)$, $(25,13,7)$, $(121,61,31)$ and $(32761,16381,8191)$. The first two have $p=3$. An even exponent at $q$ cannot supply 3. For an odd exponent the sole possible odd prime 3 would give $(q^e+1)/(q+1)=3^{v_3(e)}\le e$ by lifting, impossible for $q\ge5$.

For the other three cores, $p^2$ is the repeated row and $q>p$. Then $q^e+1=2^c p^u$ with $u\le2$. The bound $2^c\le q+1$ and the strict inequality $q^2-q+1>p^2$ exclude $e\ge3$. At $e=2$, $c=1$, and $q>p$ forces $u=2$. Of $2p^2-1$ for $p=5,11,181$, only $49$ is a square. Its root 7 is already the fixed simple row of the core $(25,13,7)$.

## A proper two-row closure is impossible

The closed pair must be $(9,5)$ or $(27,7)$ by the [two-row classification](erdos1052-two-row-mersenne-anchor.md). Call the remaining repeated row $q^e$ and the remaining simple row $s$. Then $q\ge5$. If $q$ does not supply $s$, its sole possible odd recipient is 3, which is impossible by the same lifting argument. Thus
$$
q^e+1=2^c3^u s,\qquad s+1=2^d3^v q^w,
$$
where $u+v\le3$, and $u+v\le1$ for the pair $(9,5)$.

If $e$ is even then $c=1$, $u=0$ and $s\equiv1\pmod4$, so $d=1$. Substitution gives $q^e+3=4\cdot3^v q^w$. If $w>0$ this gives $q\mid3$. If $w=0$, the possible values of $q^e$ are $1,9,33,105$, none an even power of $q\ge5$. Hence $e$ is odd.

The simple prime $s$ cannot divide $q+1$, since otherwise the odd quotient $(q^e+1)/(q+1)$ could use only 3 and would again be at most $e$. Thus $q+1=2^c3^i$, and Bang–Zsigmondy at each order $2a$ for $a>1$ dividing $e$ shows that $e$ is prime: each such order needs a different primitive prime, and only $s$ is available. Put $j=u-i$. By lifting, $j=1$ if $i>0$ and $e=3$, and $j=0$ otherwise.

If $w>0$, reciprocity gives $c=d=1$. Thus $q\in\{5,17,53\}$, and $q\mid 2\cdot 3^u+1$ by substitution. With $i\le u\le3$ this forces $q=5$ and $u=3$, contradicting $j\le1$. Therefore $w=0$, and we have
$$
q=2^c3^i-1,\qquad s=\frac{q^e+1}{3^j(q+1)},\qquad s+1=2^d3^v,\qquad i+j+v\le3.
$$

### Bounding and checking the local equations

The equations give $2^d>q^{e-1}/162$. If $q\ge200$ then $d\ge c$, and the alternating quotient modulo $2^c$ gives $e\equiv-3^j\pmod{2^c}$. If $q<200$, then $c\le7$. Thus $2^c\le\max(128,e+3)$ and $q<3500(e+1)$.

The positive form
$$
2^{c+d}3^{i+j+v}q^{-e}-1=(2^c3^{i+j}+1)q^{-e}
$$
is less than $4q^{1-e}$. Its coefficients are bounded by $2e\log_2 q$, since the form is less than one. The degree-one, three-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) with logarithmic heights $\log2,\log3,\log q$ and constant less than $1.5\cdot10^{11}$ gives
$$
e<2+1.2\cdot10^{11}\bigl(1+\log(2e\log_2 q)\bigr).
$$
For $e\ge2^{50}$ the logarithmic factor is less than $4\log e$, by $q<3500(e+1)$. Then the right side is already below $e$ at $e=2^{50}$ and the ratio to $e$ decreases thereafter. Hence $e<2^{50}$ and $c\le50$.

For $d\ge128$, we have $q^e\equiv-1-(q+1)3^j\pmod{2^{c+128}}$. With $h=v_2(q^2-1)$, solving for the even exponent $e-1$ after division by $q$ gives a unique residue modulo $2^{c+129-h}$, or no residue. Indeed $v_2(q^{2^k}-1)=h+k-1$ for $k\ge1$, so each next exponent bit is determined by one extra congruence bit. Over every $c\le50$, $i+j\le3$ and admissible $j$, the least positive representative of $e$ exceeds $2^{50}$. If $d<128$, then $e\log_2 q<c+d+5<182$, so it is enough to check odd $3\le e<91$. The replay below allows composite $q,s$ and leaves only $(q^e,s)=(125,7)$, with $i+j=2$. This cannot accompany $(9,5)$ because its repeated base is 5, or $(27,7)$ because its simple prime is 7.

~~~python
def v2(n):
    return (n & -n).bit_length() - 1


def exponent_residue(q, c, j):
    width = c + 128
    h = v2(q*q - 1)
    modulus = 1 << width
    target = (-1 - (q + 1)*3**j) * pow(q, -1, modulus) % modulus
    if target % (1 << h) != 1:
        return None

    n = 0
    for bit in range(1, width - h + 1):
        bit_modulus = 1 << (h + bit)
        if pow(q, n, bit_modulus) != target % bit_modulus:
            n += 1 << bit
        assert pow(q, n, bit_modulus) == target % bit_modulus
    return n + 1


large_residues = []
small_solutions = []
for c in range(1, 51):
    for i in range(4):
        q = (1 << c)*3**i - 1
        if q < 5:
            continue
        for j in range(2 if 1 <= i < 3 else 1):
            residue = exponent_residue(q, c, j)
            if residue is not None:
                large_residues.append(residue)

        for e in range(3, 91, 2):
            j = int(i > 0 and e == 3)
            if i + j > 3:
                continue
            quotient = (q**e + 1) // (q + 1)
            if quotient % 3**j:
                continue
            s = quotient // 3**j
            d = v2(s + 1)
            if d < 128 and (s + 1) >> d in {3**v for v in range(4-i-j)}:
                small_solutions.append((q, e, s, i+j))

assert len(large_residues) == 294
assert min(large_residues) == 7130534625951748990117953404927
assert min(large_residues) > 2**50
assert small_solutions == [(5, 3, 7, 2)]
~~~

## If the larger origin cannot return to the smaller and has even exponent

Write $p<q$ for the repeated bases and suppose the larger origin cannot reach $p$. As $p$ reaches every fixed row, the only way for this to happen is for the closure of $q$ to use one or both simple rows. It cannot be a closed pair, since every such pair has repeated base 3. Thus its closure contains both fixed simple rows, and their supplies are filled. The row at $p$ can only send to $q$.

Suppose the exponent at $q$ is even. By the [local even fork and chain classification](erdos1052-width7-fixed-triple.md#the-one-repeated-row-has-odd-exponent-and-mersenne-base), the closure at $q>p\ge3$ is one of the chains at $q=5,11,181$, and its exponent is two. Therefore $p^e+1=2^c q^h$ with $h\le2$. Since $2^c\le p+1$, this implies $p^{e-1}\le (1+1/p)q^2<3^{10}$, so $2\le e\le10$. The finite check below leaves $(p,e,q,h)=(3,2,5,1)$ and $(19,2,181,1)$.

~~~python
from math import isqrt

ledgers = []
for q in (5, 11, 181):
    for p in range(3, q, 2):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        for e in range(2, 11):
            successor = p**e + 1
            c = (successor & -successor).bit_length() - 1
            odd = successor >> c
            if odd in (q, q*q):
                ledgers.append((p, e, q, 1 if odd == q else 2))
assert ledgers == [(3, 2, 5, 1), (19, 2, 181, 1)]
~~~

The two four-row sets have fixed input products $D_S=45$ and $65341$, respectively. Both previously appeared in the [four-row enumeration](erdos1052-four-row-transfer-range.md). For the limiting forest, their old fixed-epoch binary seed checks need not apply, since the trees under consideration have already had the outgoing supply to growing rows erased. The following replay proves the needed gaps without imposing any seed restriction. For $D=45$, it omits $\{3,5,7,13\}$. For $D=65341$, it omits $\{19,181,8191,16381\}$ and allows simple 3 either present or absent.

Put $W=D/2^{\lfloor\log_2D\rfloor}$. At a prefix, let its abundance divided by $W$ be $2^b/P$ with $P$ odd, and put $g=P-2^b>0$. A completion to $W(1-2^{-64})$ needs relative gain in the inverse abundance of at least $g/P-2^{-64}$. The retained roots and the [exact terminal tail bound](erdos1052-low-transfer-exact.md) give the horizon. The terminal estimate includes arbitrary terminal depth using the [chain deficit inequality](erdos1052-uncapped-243-gap.md#search-coverage); at most $\Omega(B)$ charged terminals can spend the remaining budget $B$. For a candidate next row whose successor is $2^k$ times the odd product $M$ of its children and charge, the state updates to $b+k$ and $2^kP-P/M$. This is an exact rearrangement of the abundance multiplication. The code only prunes on proven prefix or horizon bounds. Run it from the research directory.

~~~python
from fractions import Fraction
from runpy import run_path

helpers = run_path("erdos1052-low-transfer-exact.py")
bounded_children = helpers["bounded_children"]
could_be_prime = helpers["could_be_prime"]
divisors = helpers["divisors"]


def gap(D, omitted):
    epsilon = Fraction(1, 2**64)
    tail = helpers["tail_bound"](omitted)
    b = D.bit_length() - 1
    stack = [(D, b, D, ())]
    if 3 not in omitted and 3*D > 1 << (b+2):
        stack.append((3*D, b+2, D, (3,)))
    states = maximum_power = 0

    while stack:
        product, b, budget, roots = stack.pop()
        states += 1
        dyadic = 1 << b
        gap_to_target = product - dyadic
        deficit = Fraction(gap_to_target, product) - epsilon
        assert deficit > 0
        cutoff = max(roots[-1] if roots else 3, dyadic // gap_to_target)
        power = (cutoff + 1).bit_length()
        if Fraction(2*len(roots), cutoff + 1) + tail(power - 1, budget) < deficit:
            continue
        while Fraction(2*len(roots), 1 << power) + tail(power, budget) >= deficit:
            power += 1
        maximum_power = max(maximum_power, power)
        horizon = (1 << power) - 2

        for child_product, children in bounded_children(roots, (horizon + 1)//2):
            other = tuple(root for root in roots if root not in children)
            for charge in divisors(budget):
                odd = child_product * charge
                if odd > (horizon + 1)//2:
                    break
                cost = max(1, ((cutoff + 1)//odd).bit_length())
                successor = odd << cost
                factor, remainder = divmod(product, odd)
                assert remainder == 0
                while successor <= horizon + 1:
                    candidate = successor - 1
                    if candidate not in omitted and could_be_prime(candidate):
                        assert (gap_to_target << cost) > factor
                        stack.append((
                            (product << cost) - factor, b + cost,
                            budget // charge, (*other, candidate),
                        ))
                    successor <<= 1
                    cost += 1

    return states, maximum_power


assert gap(45, {3, 5, 7, 13}) == (112, 8)
assert gap(65341, {19, 181, 8191, 16381}) == (918306, 63)
~~~

Thus an unbounded sequence cannot have the non-reciprocal graph with an even exponent at its downstream repeated origin.

## If the larger origin cannot return and its odd-exponent base is non-Mersenne

As in the even case, the two simple rows lie in the closed triple at the larger repeated base $q$. Suppose its exponent $f$ is odd and $q$ is not Mersenne. The [local fixed-triple reduction](erdos1052-width7-fixed-triple.md#the-one-repeated-row-has-odd-exponent-and-mersenne-base) leaves only the terminal fork with
$$
q+1=2^d(2^z-1),\qquad \frac{q^f+1}{q+1}=2^b-1 .
$$
Here $d\ge3$, and $b,z$ are prime. The existing [terminal-family sieve](erdos1052-terminal-mersenne-sieve.md) gives $d\ge33$ and the six listed triples for $(d,z,b)\pmod{64}$. It also gives $f\equiv-1\pmod{2^d}$, hence $d\le\log_2(f+1)$.

The smaller repeated origin can send only to $q$. Since $q$ is $3\bmod4$, its supplier has odd exponent. With just one odd recipient, its base must be Mersenne, by lifting at $q$ if $q$ were in its baseline. Write $p=2^m-1$, with $m\le43$ by the least-base bound, and
$$
p^e+1=2^m q^h,\qquad 1\le h\le f .
$$
We now bound $f$ independently of $q$. Put $B_0=1+\log(2f(d+z)+86)$. The positive form
$$
2^{b+d}(2^z-1)q^{-f}-1=(q+2)q^{-f}
$$
has coefficient bound $2f(d+z)$ and rational heights bounded by $\log2,z\log2,\log q$. This gives
$$
f<2+1.5\cdot10^{11} z B_0
$$
by the same three-argument Matveev bound as above.

For the other comparison, write $q=2^{d+z}(1-x)$, where $0<x=2^{-z}(1+2^{-d})<2^{1-z}$. If $hx>1/4$, then $z<\log_2(8f)$. Otherwise the positive form
$$
2^{m+h(d+z)}p^{-e}-1=(1+p^{-e})(1-x)^{-h}-1
$$
is less than $40h\,2^{-z}$. Indeed its logarithm before subtracting one is at most $p^{-e}+2hx$, with $p^{-e}\le q^{-1}<2^{-z}$. The exponent parameter is at most $43+f(d+z)$, and the two logarithmic heights are $\log2,\log p$. Thus Matveev gives $z<3.1\cdot10^{10}B_0$, also true in the case $hx>1/4$.

If $f\ge2^{90}$, then $d\le2\log f$, and these estimates give
$$
B_0\le 1+\log(7\cdot10^{10}fB_0)
<26+\log f+\log B_0
\le \tfrac32\log f+B_0/4 .
$$
Here $B_0>1+\log f$ ensures $\log B_0\le B_0/4$. Thus $B_0\le2\log f$, so $f<2+1.86\cdot10^{22}(\log f)^2$. The upper bound is smaller than $f$ at $2^{90}$ and its ratio to $f$ decreases thereafter. Consequently $f<2^{90}$ and $d\le90$. The residue restriction $d\equiv1\pmod{32}$ leaves $d=33$ or $65$.

Use the prime $\ell=274177$, with $\ell-1=256\cdot1071$ and $\operatorname{ord}_{\ell}(2)=128$. The quotient equation gives $q^f\equiv(2^b-1)(q+1)-1\pmod\ell$. Since $f\equiv-1\pmod{256}$, a necessary congruence is
$$
\big(q((2^b-1)(q+1)-1)\big)^{1071}\equiv1\pmod\ell.
$$
This fails for every lift of the existing triples modulo 64 when $d$ is 33 or 65.

~~~python
from math import isqrt

modulus = 274177
assert all(modulus % k for k in range(2, isqrt(modulus) + 1))
assert modulus - 1 == 256 * 1071
assert pow(2, 64, modulus) == modulus - 1
allowed = {
    (1, 1, 1), (1, 33, 1), (1, 33, 33), (1, 63, 63),
    (33, 1, 1), (33, 1, 33),
}
checked = 0
for d in (33, 65):
    for z in range(1, 128, 2):
        for b in range(1, 128, 2):
            if (d % 64, z % 64, b % 64) not in allowed:
                continue
            checked += 1
            q = (pow(2, d, modulus)*(pow(2, z, modulus) - 1) - 1) % modulus
            t = pow(2, b, modulus) - 1
            assert pow(q*(t*(q + 1) - 1), 1071, modulus) != 1
assert checked == 24
~~~

This excludes the non-Mersenne odd downstream origin in a non-reciprocal four-row closure.

## Small total dyadic cost

A fixed quadruple of this type cannot have total dyadic cost at most 13, regardless of its graph. Indeed its fixed input product is odd and has bit length equal to the total dyadic cost, since the fixed abundance lies in $(1,2)$. The [ordered local enumeration](erdos1052-four-row-transfer-range.md#exact-residual-enumeration) over all odd input products through 8191, including primes, gives exactly the following two-repeated, two-simple ledgers.

| Fixed input product | Fixed rows |
| --- | --- |
| 45 | $7,9,13,25$ |
| 441 | $11,27,43,343$ |
| 7203 | $11,27,191,16807$ |

The seed-free interval gap at 45 was checked above. The existing [uncapped gaps for 441 and 7203](erdos1052-transfer441-7203-exclusion.md) apply directly to the erased forests: neither certificate needs to impose a binary seed equation for its interval exclusion. Thus every remaining ledger has total dyadic cost at least 14.

~~~python
from runpy import run_path

enum = run_path("erdos1052-four-row-transfer-replay.py")
ledger, count = [], 0
for D in range(9, 8193, 2):
    rows, states = enum["residuals"](D, tighten=True)
    count += states
    for quartet in rows:
        if sum(x != enum["BASE_OF"](x) for x in quartet) == 2:
            ledger.append((D, quartet))
assert count == 3559605
assert ledger == [
    (45, (7, 9, 13, 25)),
    (441, (11, 27, 43, 343)),
    (7203, (11, 27, 191, 16807)),
]
~~~

## If the larger origin cannot return and its odd-exponent base is Mersenne

As above, the two simple rows are in the closed triple at the larger repeated base. An odd Mersenne fork is impossible by the [elementary fork exclusion](erdos1052-width7-mersenne-fork.md). For a chain with Mersenne repeated base greater than 3, a positive return from its last row is impossible by the odd order of 2 modulo that base. Indeed the first quotient is one modulo the Mersenne base, so the return would require $2^{c-1}\equiv-1$ there. It remains to exclude
$$
q=2^m-1,\qquad
\frac{q^f+1}{q+1}+1=2^c(2^z-1)
$$
for odd $m\ge3$ and odd $f\ge3$. The following extension of the [width-seven chain calculation](erdos1052-width7-mersenne-chain.md) requires no a priori bound on $m$.

As in that calculation, reducing modulo $2^m-1$ and $2^{m-1}-1$ gives $c,z\equiv1\pmod{m(m-1)}$. If $c>1$ then $c>m$, and the displayed quotient is $-1\bmod 2^m$. If $c=1$, then $z>m$ and the quotient is $-3\bmod 2^m$. In both cases the quotient is also $f\bmod2^m$ by its alternating sum. Hence $2^m\le f+3$.

The two multiplicative forms used in the width-seven calculation are
$$
2^{m+c+z}q^{-f}-1<4\cdot2^{-z},\qquad
2^{m+c}(2^z-1)q^{-f}-1=(q+2)q^{-f}.
$$
Both are positive, and $m+c+z\le 2fm$. With $B_1=1+\log(2fm)$, the same real rational Matveev bounds give
$$
z<2+10^9mB_1,\qquad f<2+1.5\cdot10^{11} z B_1.
$$
If $f\ge2^{100}$ then $m<2\log f$ and $B_1<3\log f$, hence $f<2+2.97\cdot10^{21}(\log f)^3$. This upper bound is smaller than $f$ at $2^{100}$ and its ratio to $f$ decreases thereafter. Consequently $f<2^{100}$ and $m\le100$.

The same bit-lifting argument as at width seven now uses modulus $2^{m+256}$ instead of $2^{m+128}$. When $c\ge256$ it lifts $q^f\equiv-q-2$. When $c<256$ and $z\ge256$ it lifts $q^f\equiv-q-2-2^{m+c}$. The 165 residues of $f-1$ all exceed $2^{100}$. If both $c,z<256$ then $f< (m+510)/(m-1)\le256.5$, leaving a finite direct check. The replay permits every odd $3\le m\le99$, without testing primality.

~~~python
def exponent_residue(m, c):
    width = 256
    q = (1 << m) - 1
    modulus = 1 << (m + width)
    constant = -q - 2
    if c:
        constant -= 1 << (m + c)
    target = constant * pow(q, -1, modulus) % modulus
    assert target % (1 << (m+1)) == 1
    residue = 0
    for bit in range(1, width):
        step_modulus = 1 << (m + bit + 1)
        if pow(q, residue, step_modulus) != target % step_modulus:
            residue += 1 << bit
        assert pow(q, residue, step_modulus) == target % step_modulus
    return residue

residues = []
for m in range(3, 100, 2):
    period = m * (m-1)
    for c in [0, *range(1, 256, period)]:
        residues.append(exponent_residue(m, c))

    q = (1 << m) - 1
    for f in range(3, 257, 2):
        successor = (q**f + 1) // (q + 1) + 1
        c = (successor & -successor).bit_length() - 1
        if not (1 <= c < 256 and (c-1) % period == 0):
            continue
        r = successor >> c
        assert all(r != (1 << z) - 1 for z in range(period+1, 256, period))

assert len(residues) == 165
assert min(residues) == 1230311940135789429696842302804181325163894545316837477842940
assert min(residues) > 2**100
~~~

Together with the even and non-Mersenne downstream exclusions, this proves that the repeated origins in this width-eight fixed count must reach each other.

## Split direct children when both repeated origins directly supply each other

Suppose $p<q$ and the repeated rows directly supply each other's bases. Their costs are both one by reciprocity. Suppose each repeated row also directly supplies its own simple child, called $s$ at $p$ and $t$ at $q$. If both repeated exponents are even, both simple children also cost one, contrary to the small-cost exclusion above. We exclude two further exponent patterns below.

If the smaller exponent $e$ is odd, $p+1=2s$, since the odd part of $p+1$ can use only $s$ or the larger prime $q$, and the simple exponent at $s$ is one. Thus $s<p$ and cannot supply either repeated base. Since the other simple row already has its supplier, $s+1$ is a power of two. Put $s+1=2^c$, so $p=2s-1$. The first quotient equation is
$$
\frac{p^e+1}{p+1}=q^h,\qquad h>0 .
$$
If $q\equiv-1\pmod p$, then $h$ is even by this equation modulo $p$. That is impossible by the square case of the Nagell–Ljunggren equation at negative base. [Terai, Lemma 2.1](https://doi.org/10.1017/S0004972713000981)

If the exponent $f$ at $q$ is also odd, this excludes $p$ from the odd part of $q+1$, so $q+1=2t$ and $(q^f+1)/(q+1)=p^v$. Bang–Zsigmondy now makes $e,f$ prime, with $\operatorname{ord}_p(q)=2f$, so $h\le f\le(p-1)/2$. Put $\alpha_p=\log(1+1/p)-\log(1+p^{-e})$ and similarly $\alpha_q$. Eliminating $\log q$ from the two quotient equations gives
$$
\big((e-1)(f-1)-hv\big)\log p=(f-1)\alpha_p+h\alpha_q.
$$
The right side is strictly between zero and one, since $h\le f\le(p-1)/2$ and $q>p$. The left side is a positive integer multiple of $\log p>1$, a contradiction.

If the exponent $f$ at $q$ is even, $t$ also has cost one and we can write
$$
q^f+1=2t p^u,\qquad t+1=2p^\alpha q^\beta .
$$
The total cost is $c+3$, so the fixed input product $D_S$ lies in $(4(s+1),8(s+1))$ and uses only $p,q$. For $s\ge7$, $p^2,pq,q^2$ all exceed the upper bound. Also $p<4(s+1)$. Thus $D_S=q$, except for the possibility $s=3,p=5,D_S=p^2$. In that exceptional case $f-\beta=h$ and $u+\alpha=e-2$ by the column capacities, and substitution gives $q^h<4p^{e-2}$. But $(5^e+1)/6>4\cdot5^{e-2}$ for odd $e\ge3$, which is a contradiction.

For $D_S=q$ the exact capacities give $f-\beta=h+1$ and $u+\alpha=e$. Substituting for $p^e$ and $q^f$ yields
$$
q^{h+\beta}\bigl(4(p+1)-q\bigr)=4q^\beta+2p^u+1 .
$$
If $\beta=0$, reducing modulo $p$ and using $q^h\equiv1\pmod p$ gives $q\equiv-1\pmod p$, already excluded above. If $\beta>0$ but $\alpha=0$, then $u=e$ and reducing $q^f+1=2t p^e$ modulo $q$ gives $1\equiv2$, since $t\equiv p^e\equiv-1$. If both $\alpha,\beta>0$, then $p^u\le p^{e-1}<(1+1/p)q^h$. Dividing the displayed equation by $q^{h+\beta}$ makes its right side at most
$$
\frac4q+\frac{2(1+1/p)}q+\frac1{q^2}<1
$$
because $p\ge5$ and $q\ge7$. This contradicts the strictly positive integer on the left. Therefore with reciprocal direct supply and separate direct children, only the exponent pattern with even $e$ and odd $f$ remains.

### The smaller exponent is even and the larger is odd

In the remaining split case suppose the exponent $e$ at $p$ is even and $f$ at $q$ is odd. The simple child $s$ of $p$ is low, so only the child $t$ of $q$ can have high cost. By the small-cost exclusion, $d=v_2(t+1)\ge11$. Write the reciprocal equations as
$$
p^e+1=2s q^h,\qquad s+1=2p^\alpha q^\beta,\qquad
q^f+1=2t p^v,\qquad t+1=2^d p^u ,
$$
where $h,v>0$. The last equation has no factor of $q$ by reciprocity with the high child.

First suppose $p\mid q+1$. Then $t$ is primitive at order $2f$, since $p$ lies in the baseline. Bang–Zsigmondy also makes $f$ prime because $t$ is the only available primitive prime for every nontrivial divisor of $f$. As $t$ is primitive, $q+1=2p^j$ with $j\ge1$. Lifting gives
$$
\frac{q^f+1}{q+1}=p^{v_p(f)}t.
$$
Since $q\equiv1\pmod4$ and $t\equiv3\pmod4$, this forces $p\equiv3\pmod4$ and $f=p$. Reducing the first equation modulo $p$ when $q\equiv-1$ now restricts $p$ to 3 or 7. Indeed $s\equiv-1$ if $\alpha>0$, and $s\equiv1$ or $-3$ if $\alpha=0$, so $2s(-1)^h-1$ is one of $1,-3,5,-7$.

The primitive order $2p$ gives $t\equiv1\pmod p$, so $u=0$ and $t+1=2^d$. At $q=-1+2p^j$ the alternating quotient satisfies
$$
\frac{q^p+1}{q+1}=\sum_{k=0}^{p-1}(1-2p^j)^k\equiv p\pmod{p^{j+1}}.
$$
Thus $t\equiv1\pmod{p^j}$ and $\operatorname{ord}_{p^j}(2)\mid d-1$. These orders are $2\cdot3^{j-1}$ for $p=3$ and $3\cdot7^{j-1}$ for $p=7$, by odd lifting from $2^2-1=3$ and $2^3-1=7$. On the other hand $t+1<q^{p-1}+1$ gives $d<3+4j$ for $p=3$ and $d<7+17j$ for $p=7$. Since $d\ge11$, these bounds force $j\le2$. At $(p,j)=(3,1),(3,2),(7,1),(7,2)$ the values of $t+1$ are respectively $8,92,640292,117781755800$. None is a power of two of exponent at least 11.

It follows that $p\nmid q+1$. Thus $q+1=2t$ and $p^v=(q^f+1)/(q+1)$. Now $p$ is primitive at order $2f$, so $p\ge7$ and $q\ge11$. Also $q+3=2^{d+1}p^u$. Write the exact fixed input product as $D_S=p^P q^Q$ with $P,Q\ge0$. Since the total cost is $d+3$, we have $2^{d+2}<D_S<2^{d+3}$. If $u>0$ then $q>D_S$, so $Q=0$. If $u=0$, then $D_S<4(q+3)$, and $Q>0$ would force $Q=1$ and $P=0$: both $q^2$ and $pq$ exceed $4(q+3)$. In this case $h+\beta=f-1$ and $e=\alpha+v$. But
$$
p^e+1=4p^\alpha q^{f-1}-2q^h
\ge2p^\alpha q^{f-1}>2p^{\alpha+v}=2p^e ,
$$
where $q^{f-1}=p^v+(p^v-1)/q>p^v$. Thus $Q=0$ in all cases.

Now $h+\beta=f$, and with $K=P+u=e-\alpha-v$ the equations yield the positive integer
$$
4(q+1)-p^K=\frac{2q^h+4p^\alpha+1}{p^{\alpha+v}}.
$$
If $\beta\ge1$ and $\alpha\ge1$, the right side is at most $2(1+1/q)/p+4/p+1/p^2<1$. If $\alpha=0$ and $\beta\ge2$, it is at most $2(1+1/q)/q+5/p<1$. If $\alpha=0$ and $\beta=1$, it lies strictly between 2 and 3, since $q^{f-1}/p^v\in(1,1+1/q)$ and $2/q+5/p<1$. All these cases are impossible for an integer. Therefore $\beta=0$ and $h=f$. Then $s+1=2p^\alpha$ with $\alpha>0$, and $q^f\equiv-1\pmod p$. Reducing $p^e+1=2s q^f$ modulo $p$ gives $1\equiv2$, a contradiction.

Thus the two repeated origins cannot directly supply each other while each has a different direct simple child.

## Reciprocal direct supply and an odd fork at one repeated origin

Write $a^e$ for the repeated row supplying both simple children $s,t$, and $b^f$ for the other repeated row. Suppose the repeated rows directly supply each other. Both have cost one, and their equations take the form
$$
a^e+1=2b^v st,\qquad b^f+1=2a^u,\qquad u,v>0.
$$
Since $b^f$ has just one recipient and is low, $f$ is even. Factoring $b^f+1$ at the divisors of the odd part of $f$ shows that $f$ is a power of two, since each divisor requires its own primitive prime. The equation for $b$ makes $a\equiv1\pmod4$. Cohn's classification of $X^2+1=2Y^u$ gives $u\le2$ except when $b^{f/2}=239$, $a=13$ and $u=4$. That exception gives $f=2$ and $b=239\equiv3\pmod4$. If $e$ is even it cannot supply $b$, and if $e$ is odd then $a+1=2\cdot7$, making one child $s=7$. Since $s+1=8$, it is terminal. The quotient $(13^e+1)/14$ must then contain $239$. But $13^4\equiv (239^2+1)/2\equiv1/2\pmod{239}$ and direct squaring gives $\operatorname{ord}_{239}(13)=238$, hence $119\mid e$. The primitive layers at the three divisors $7,17,119$ alone require three nonbaseline recipients, while only $239$ and the other child are available. Thus the exceptional case is impossible. For $f\ge4$, the quartic equation $X^4+1=2Y^2$ excludes $u=2$. [Cohn's classification](https://doi.org/10.1017/S0017089500031207) · [Quartic reduction](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

If $e$ is even both simple children are low, which was already excluded. Hence $e$ is odd. Suppose first that $b>3$. The prime $b$ cannot divide $a+1$, since reduction of the equation at $b$ would give $1\equiv2(-1)^u\pmod b$. If both simple children divide $a+1$, then $(a^e+1)/(a+1)=b^v$. The square case at negative argument forces $v$ odd, so $v<f$. If $f\ge4$ then $u=1$, and $b^v<b^f=2a-1<(a^e+1)/(a+1)$. If $f=2$, then $v=1$ and $b<\sqrt2\,a<(a^e+1)/(a+1)$. Both are impossible.

Thus exactly one simple child, say $s$, divides $a+1$ and $a+1=2s$. Since $s<a$ and $t$ already has its supplier, $s+1=2^c b^\beta$. If $\beta>0$, then $a\equiv-3\pmod b$, so $b\mid2(-3)^u-1$. The possibilities are $(b,u)=(7,1),(17,2)$. The second gives $f=2$ and $a^2=145$. In the first,
$$
7^f+7=2^{c+2}7^\beta .
$$
Valuation at 7 gives $\beta=1$, and valuation at 2 in $7^{f-1}+1$ gives $c=1$ and $f=2$, hence $a=25$. Thus $s=2^c-1$ is terminal and $a=2^{c+1}-3$, where $c$ is prime.

If $u=1$, then $b^f+7=2^{c+2}$. The [Ramanujan–Nagell theorem](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf#page=1) and $b>3$ give $f=2$ and $b\in\{5,11,181\}$. Since $2a\equiv1\pmod b$, the order of $a$ modulo $b$ equals the order of 2. At 5 and 181 these orders are divisible by 4, impossible because $b\mid a^e+1$ and $e$ is odd. At 11 the order is 10, so $5\mid e$. The only nonbaseline primes for the primitive layers are $b,t$, so $e=5$ or $25$. Both give $v=1$ and $v_2(t+1)=2$ in $t=(61^e+1)/(62\cdot11)$. Here $s=31$ has cost five, so the total cost is nine, already excluded.

If $u=2$, then $f=2$ and $b^2-2a^2=-1$ with $a=2^{c+1}-3$. For odd $c$, the quadratic-residue checks at $5,17,257,6700417$ successively force $c\equiv1\pmod{4},\pmod8,\pmod{16},\pmod{64}$. In particular $c\ge65$ because $c$ is prime. These remaining exponents are excluded by a short real logarithm comparison.

Let $\eta=1+\sqrt2$. Positive solutions of $b^2-2a^2=-1$ have $b+a\sqrt2=\eta^n$ with odd $n>0$: multiplying by $3-2\sqrt2$ reduces a positive solution to a smaller one until $(b,a)=(1,1)$. In fact, for $a\ge3$ one has $4/3<b/a<3/2$, so both new coordinates are positive and the coordinate at $\sqrt2$ decreases; $a=2$ does not solve the equation. Then
$$
\eta^n+\eta^{-n}=2\sqrt2(2^{c+1}-3),\qquad
\Lambda=2^{2c+5}\eta^{-2n}-1>0 .
$$
Since $\eta^n>2^c$ for $c\ge65$, this gives $\Lambda<40\cdot2^{-c}$. Also $n<c+3$, so the exponent bound $3c$ applies. In degree two, the two-argument Matveev constant multiplied by the heights $2\log2,\log\eta$ is less than $10^{10}$. It follows that
$$
c\log2<\log40+10^{10}(1+\log(3c)),
$$
hence $c<2^{42}$ and $2n<2^{44}$.

The rational $113597707693115/89337747313058$ approximates $\xi=\log\eta/\log2$ with absolute error less than the inverse square of its denominator $B$. The denominator satisfies $2^{46}<B<2^{47}$ and the numerator is coprime to it. Thus $|(2c+5)-2n\xi|>1/(2B)>2^{-48}$, since $0<2n<B/2$. This contradicts the upper bound $\log(1+\Lambda)/\log2<60\cdot2^{-c}$ for $c\ge65$. The residue and approximation checks follow below. Thus $c=2$ in the Pell case, so $(a,b,s)=(5,7,3)$. The order of 5 modulo 7 is six, whence $3\mid e$ and the same two-prime argument gives $e=3$ or 9. At $e=3$ the second child would duplicate $s=3$. At $e=9$ the second child has cost only three, giving total cost seven. This completes the odd fork with $b>3$.

~~~python
from fractions import Fraction
from math import gcd, isqrt

for prime, prior, following in ((5,2,4), (17,4,8), (257,8,16), (6700417,16,64)):
    assert all(prime % d for d in range(2, isqrt(prime) + 1))
    assert pow(2, following, prime) == 1
    assert [
        c for c in range(1, following, prior)
        if pow((2*(pow(2,c+1,prime)-3)**2-1) % prime, (prime-1)//2, prime) != prime-1
    ] == [1]

def logarithm_bounds(z):
    term, lo = z, Fraction(0)
    for k in range(64):
        lo += 2*term/(2*k+1)
        term *= z*z
    return lo, lo + 2*term/(129*(1-z*z))

scale = 10**100
lower_z = Fraction(isqrt(2*scale**2), scale) - 1
upper_z = lower_z + Fraction(1, scale)
log2_lo, log2_hi = logarithm_bounds(Fraction(1, 3))
lower_xi = logarithm_bounds(lower_z)[0] / log2_hi
upper_xi = logarithm_bounds(upper_z)[1] / log2_lo
A, B = 113597707693115, 89337747313058
assert gcd(A,B) == 1 and 2**46 < B < 2**47
assert max(abs(lower_xi-Fraction(A,B)), abs(upper_xi-Fraction(A,B))) < Fraction(1,B*B)

for a,b,e,expected_cost in ((61,11,5,2), (61,11,25,2), (5,7,3,2), (5,7,9,3)):
    quotient = (a**e+1)//(a+1)
    while quotient % b == 0:
        quotient //= b
    successor = quotient + 1
    assert (successor & -successor).bit_length() - 1 == expected_cost
~~~

### The odd fork with sole-recipient base three

For $b=3$ we have $a=(3^f+1)/2$: the only remaining value $u=2$ would have $f=2$ and $a^2=5$. Here the baseline $a+1=(3^f+3)/2$ contains exactly one copy of 3. It cannot contain both simple children, because then no primitive prime would be available for the top layer of $a^e+1$.

If the baseline contains one child $s$, then $a+1=6s$ and $s=(3^{f-1}+1)/4$. Since $s<a$ and $3\nmid s+1=(3^{f-1}+5)/4$, the child $s$ is terminal. At $f=2$ it is not prime. For $f\ge8$, the power-of-two condition on $f$ gives $3^{f-1}+5\equiv16\pmod{32}$ with $3^{f-1}+5>16$, so $s+1$ is not a power of two. This leaves $f=4$, $a=41$ and $s=7$. The other child $t$ is the only nonbaseline recipient and $e$ is prime by the distinct primitive layers. The small-cost exclusion gives $v_2(t+1)\ge9$ because the other three rows have total cost five. At $e=3$ one has $t=547$ and its cost is two. At any other odd prime $e$, odd lifting gives
$$
41^e+43=42(t+1).
$$
The left side is four modulo 16, so $t+1$ has cost one. This is again impossible.

If neither child divides the baseline, then $a+1=6$ and $a=5,f=2$. There are at most two nonbaseline recipients for the primitive layers, so $e$ is prime or a prime square. If $3\mid e$, the possibilities $e=3,9$ fail respectively because the successor has only one simple prime or because $3^3\mid5^9+1$ exceeds the capacity at 3. Thus
$$
st=\frac{5^e+1}{6},\qquad 3\nmid e.
$$
This product is one modulo four. Some child is high by the small-cost exclusion, so both children are $3\bmod4$, and neither can supply 5 by reciprocity. They can supply at most one copy of 3 between them. Write
$$
s+1=A2^c,\qquad t+1=B2^d,\qquad AB\in\{1,3\},\qquad 2\le c\le d .
$$
The product gives $v_2(st-1)\ge c$, whereas
$$
st-1=\frac{5(5^{e-1}-1)}6,\qquad
v_2(st-1)=1+v_2(e-1).
$$
Thus $s<6e$. The positive form
$$
6Bs\,2^d 5^{-e}-1=(6s+1)5^{-e}
$$
has arguments $6Bs,2,5$, the first below $108e$, and coefficients bounded by $4e$. The three-argument rational Matveev estimate gives
$$
e\log5<\log(37e)+1.5\cdot10^{11}(1+\log(4e))\log(108e)\log2\log5 .
$$
The right side is smaller than the left at $e=2^{64}$ and its ratio to $e$ decreases thereafter. Hence $e<2^{64}$ and $c\le64$.

For $d\ge128$, one has $5^e\equiv -1-6s\pmod{2^{128}}$. The even exponent $e-1$ is lifted after dividing by 5. All 126 possible pairs $(c,A)$ give residues above $2^{64}$. If $d<128$, then $5^e+1=6st<18\cdot2^{191}$ implies $e<87$, and direct checking gives no pair of children.

~~~python
modulus = 1 << 128
residues = []
for c in range(2, 65):
    for A in (1, 3):
        target = (1-6*A*(1 << c)*pow(5,-1,modulus)) % modulus
        assert target % 8 == 1
        e_minus_one = 0
        for bit in range(1, 126):
            step = 1 << (bit+3)
            if pow(5,e_minus_one,step) != target % step:
                e_minus_one += 1 << bit
            assert pow(5,e_minus_one,step) == target % step
        residues.append(e_minus_one)
assert len(residues) == 126
assert min(residues) == 111375393920286812946319125843542016
assert min(residues) > 2**64

for e in range(3, 87, 2):
    if e % 3 == 0:
        continue
    product = (5**e+1)//6
    for c in range(2, 65):
        for A in (1, 3):
            s = (A << c)-1
            t, remainder = divmod(product,s)
            if remainder or t == s:
                continue
            d = ((t+1) & -(t+1)).bit_length()-1
            assert not (c <= d < 128 and A*((t+1) >> d) in (1,3))
~~~

This excludes all odd forks with reciprocal direct supply. An even fork already has four low costs and is excluded by the small fixed input bounds.

## Reciprocal direct supply and an odd chain at one repeated origin

Keep the reciprocal direct supply, but suppose the simple rows make a chain $a^e\to s\to t$ with $e$ odd. Then
$$
a^e+1=2s b^v,\qquad b^f+1=2a^u.
$$
As in the fork, $f$ is an even power of two, $u\le2$, and $u=1$ for $f\ge4$. For the exceptional Cohn case $(b,f,a,u)=(239,2,13,4)$, the baseline $a+1=14$ forces $s=7$, which cannot supply a simple child. We may therefore omit this exception.

If $b>3$, it cannot divide $a+1$ by reducing the equation at $b$. Thus $a+1=2s$, and the quotient $(a^e+1)/(a+1)=b^v$ makes $v$ odd by the square case at negative argument. In particular $v<f$. If $f\ge4$ then $u=1$ and $b^v<2a$, while if $f=2$ then $v=1$ and $b<\sqrt2\,a$. In either case this is below the quotient at $a$.

If $b=3$ then $u=1$ and the baseline $a+1=(3^f+3)/2$ contains exactly one copy of 3. If it also contains $s$, the quotient has no nonbaseline prime and cannot have a primitive divisor, a contradiction. Otherwise $a+1=6$, hence $(a,b,f)=(5,3,2)$. The only recipient outside the baseline is $s$, so $e$ is prime by the distinct primitive layers. At $e=3$ the child $s=7$ cannot have a simple child. Otherwise $3\nmid e$, and
$$
s=\frac{5^e+1}{6}\equiv1\pmod4,\qquad s\equiv1\pmod5.
$$
Thus $s$ has cost one and cannot return to 5. We have
$$
s+1=2\cdot3^\beta t,\qquad t+1=2^d5^\gamma3^\delta,\qquad\beta+\delta\le1
$$
since $5^e+1$ supplies one of the two copies of 3. Substitution gives
$$
5^e+C=2^{d+2}5^\gamma3^{1+\beta+\delta},\qquad C\in\{19,43\},
$$
where $C=7+12\cdot3^\beta$. Since neither $C$ is divisible by 5, $\gamma=0$.

For $d<128$ the last equation gives $e<60$ and the finite check below has no solution. For $d\ge128$ the positive form $2^{d+2}3^{1+\beta+\delta}5^{-e}-1=C5^{-e}$ has coefficient bound $4e$ and heights $\log2,\log3,\log5$. The degree-one Matveev estimate gives $e<2^{64}$. On the other hand $5^e\equiv-C\pmod{2^{128}}$, and each of the two even exponent residues of $e-1$ after division by 5 exceeds $2^{64}$.

~~~python
modulus = 1 << 128
residues = []
for constant in (19, 43):
    for e in range(5, 60, 2):
        value = 5**e + constant
        exponent = (value & -value).bit_length() - 1
        assert value >> exponent not in (3, 9)

    target = -constant*pow(5,-1,modulus) % modulus
    assert target % 8 == 1
    e_minus_one = 0
    for bit in range(1, 126):
        step = 1 << (bit+3)
        if pow(5,e_minus_one,step) != target % step:
            e_minus_one += 1 << bit
        assert pow(5,e_minus_one,step) == target % step
    residues.append(e_minus_one)
assert residues == [20409528576881799739185713615723019158,
                    40132715696734151353519281097970199868]
assert min(residues) > 2**64
~~~

Thus an odd chain at one repeated origin is impossible under reciprocal direct supply.

## Reciprocal direct supply and an even chain at one repeated origin

Suppose both repeated exponents are even and the simple rows form the chain $a^e\to s\to t$. With direct reciprocal supply between the repeated rows, the equations are
$$
a^e+1=2s b^v,\qquad b^f+1=2a^u,\qquad
s+1=2t a^\alpha b^\beta,\qquad t+1=2^d a^\gamma b^\delta ,
$$
where $u,v>0$. Both repeated bases and $s$ are $1\bmod4$, as their suppliers have even exponents. Thus $s$ has cost one and $d\ge11$ by the small-cost exclusion. Since $a$ is the only recipient of $b^f$, the distinct primitive layers force $f$ to be a power of two. Cohn gives $u\le2$, since the exceptional $b=239$ is $3\bmod4$. The quartic equation $X^4+1=2Y^2$ gives $u=1$ when $f\ge4$. [Cohn's classification](https://doi.org/10.1017/S0017089500031207) · [Quartic reduction](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

Substitution gives $a^e+2b^v+1=4t a^\alpha b^{v+\beta}$. If $\alpha>0$, then $2b^v\equiv-1\pmod a$. Since $b^f\equiv-1\pmod a$, raising to $2f$ gives $a\mid2^{2f}-1$, so $a\le2^f+1$. For $u=1$, the equation $a=(b^f+1)/2$ contradicts this because $b\ge5$. For $u=2$ we have $f=2$, so $a\le5$ and hence $a=5,b=7$, contrary to $b\equiv1\pmod4$. Therefore $\alpha=0$.

Now $s=2t b^\beta-1\equiv5\pmod8$, since $t\equiv-1\pmod8$ and $b\equiv1\pmod4$. The order of $a$ modulo $s$ has dyadic valuation $1+v_2(e)$ and divides $s-1$, so $v_2(e)=1$. Every divisor $j$ of the odd part of $e$ requires a distinct primitive prime of order $4j$. Only $s,b$ are available, so $e=2$ or $e=2\ell$ for an odd prime $\ell$.

### Exponent twice an odd prime

If $e=2\ell$, the primitive primes at orders $4$ and $4\ell$ occupy the two receiving bases. If $b$ is in the baseline, then $a^2+1=2b^w$ with $w\le2$, again by Cohn since $a\equiv1\pmod4$. For $f\ge4$ we would have $u=1$ and $a=(b^f+1)/2>b^2$, contradicting $a^2+1\le2b^2$. For $f=2$, the two equations $a^2+1=2b^w$ and $b^2+1=2a^u$ are impossible. If $u=w=1$, multiply the inequalities $a^2<2b$ and $b^2<2a$. If $u=w=2$, add the two equations. If one valuation is one and the other is two, eliminate the square with coefficient two to give $a^2-4a+3=0$ or the same equation at $b$.

If $s$ is in the baseline, then $s=(a^2+1)/2$. The congruence $s\equiv5\pmod8$ forces $a\equiv5\pmod8$. The chain gives $a^2+3=4t b^\beta$. If $\beta>0$ and $u=1$, then $a\equiv1/2\pmod b$ forces $b=13$. Also $a\equiv5\pmod8$ forces $f=2$ since $a=(b^f+1)/2$, hence $a=85$ is composite. If $\beta>0$ and $u=2$, then $a^2\equiv1/2\pmod b$ forces $b=7$, contrary to $b\equiv1\pmod4$. Thus $\beta=0$ and $t+1=(a^2+7)/4$.

If $\delta>0$ and $u=1$, reduce $a^2+7$ modulo $b$ to obtain $b=29$. Again $f=2$, giving $a=421$ and $v_2(t+1)=3<11$. If $\delta>0$ and $u=2$, then $b\mid15$ and hence $b=5$, but this gives $a^2=13$. Also $\gamma>0$ would force $a\mid7$, inconsistent with $a\equiv1\pmod4$. Hence $t$ is terminal and $a^2+7=2^{d+2}$. The [Ramanujan–Nagell theorem](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf#page=1) leaves $a=181$ at cost $d\ge11$. Then $u=1$ gives $b=19$ and $f=2$, contrary to $b\equiv1\pmod4$. For $u=2$, $f=2$ and $b^2=65521$ is not a square.

### Square at the chain origin

It remains that $e=2$. If $u=2$, then the two equations at $a,b$ give $a^2\equiv-1\pmod b$ and $a^2\equiv1/2\pmod b$, forcing $b=3$. This is impossible. If $u=1$, then $a\equiv1/2\pmod b$ and $a^2\equiv-1\pmod b$, so $b=5$ and $a=(5^f+1)/2$. Reduction modulo $25$ gives $v_5(a^2+1)=1$, so $v=1$. The equation
$$
s+1=(a^2+11)/10
$$
then gives $\beta=0$, since $a^2+11\equiv45/4\pmod{25}$ has valuation one. Consequently
$$
t+1=\frac{a^2+31}{20}
    =\frac{5^{2f}+2\cdot5^f+125}{80}.
$$
For $f=2,4,8$, the valuations at 2 of this expression are $1,2,6$, respectively. For every power of two $f\ge16$, put $w=5^f-1$. Lifting gives $64\mid w$. The numerator is $128+4w+w^2$, of valuation seven, so $d=3$. All cases contradict $d\ge11$.

~~~python
def v2(n):
    return (n & -n).bit_length() - 1

assert v2((421**2 + 7)//4) == 3
assert 255**2 < 65521 < 256**2
assert [
    v2((5**(2*f) + 2*5**f + 125)//80) for f in (2,4,8)
] == [1,2,6]
~~~

Therefore no two-repeat four-row fixed set can have direct reciprocal supply between its repeated rows.

## Mutual reachability with neither direct repeated-to-repeated edge

If the repeated origins reach each other but neither directly supplies the other, each must have a simple child supplying the other repeat. These are distinct children: a simple row has only one supplier, and both paths need at least one simple row. Thus the four rows have the equations
$$
p^e+1=2^a s,\qquad q^f+1=2^b t,\qquad
s+1=2^c p^\alpha q^\beta,\qquad t+1=2^d p^\gamma q^\delta ,
$$
with $\beta,\gamma>0$. An even repeated exponent gives cost one at the repeat and its simple child. An odd repeated exponent and a sole simple recipient force the base to be Mersenne: otherwise the baseline $p+1$ and the odd quotient would both have to use the same simple prime. The child of a high repeated origin cannot return to it by reciprocity. If both exponents are even, all four costs are one, already excluded.

### Opposite exponent parities

Relabel so that $p=2^a-1$ and $e$ is odd, while $f$ is even. Neither repeated base can be 3. If $p=3$, then $t=(q^f+1)/2\equiv1\pmod3$, so $t$ cannot supply $p$. If $q=3$, then the other Mersenne base $p>3$ is $1\bmod3$, and $s=(p^e+1)/(p+1)\equiv1\pmod3$, so $s$ cannot supply $q$.

As $f$ is even, $t$ is low and $q^f+1=2t$. If $\delta>0$, reducing this last equation modulo $q$ gives $1\equiv-2\pmod q$, impossible. Thus $t+1=2p^\gamma$ and $q^f+3=4p^\gamma$. If $\gamma$ is even, a difference of two positive squares equals 3 and forces $p=1$. At $\gamma=1$, the equation becomes $q^f+7=2^{a+2}$, and the [Ramanujan–Nagell solutions](https://projecteuclid.org/journals/arkiv-for-matematik/volume-4/issue-2-3/The-Diophantine-equation-x272n/10.1007/BF02592006.pdf#page=1) give only $p=13,61,16381$ for $q\ne3$, none Mersenne. At odd $\gamma\ge3$, the classical classification of $X^2+3=4Y^\gamma$ gives $(X,Y,\gamma)=(37,7,3)$ for $Y>1$. [Chakraborty, Hoque and Sharma, Proposition 3.1](https://arxiv.org/abs/1812.11874) Here $X=q^{f/2}$, so $q=37$ and $f=2$. But $q\mid s+1$ would require $7^e\equiv-9\pmod{37}$. This is impossible because $7^9\equiv1$ and $(-9)^9\equiv-1\pmod{37}$.

### Both exponents odd

Let $p=2^a-1<q=2^b-1$ be the two Mersenne bases. As above, neither can be 3, since the quotient at the other cannot supply 3. Their own children do not return, so
$$
p^e+p+2=2^{a+c}q^\beta,\qquad
q^f+q+2=2^{b+d}p^\gamma,\qquad
1\le\beta\le f,\quad 1\le\gamma\le e.
$$
The least-base bound gives $a\le43$. We derive an explicit bound for $b$ using this bound only at $p$.

The two positive multiplicative forms given by division through by $p^e,q^f$ respectively, then subtraction of one, have values $(p+2)/p^e$ and $(q+2)/q^f$. The coefficient in front of $\log2$ in either does not exceed one plus the binary logarithm of the respective power. For the form with denominator $p^e$ take coefficient bound $\max(f,86e)$, not assuming $\beta\le e$; however the identity gives $q^\beta<p^e+p+2<2p^e$, so $q>p$ gives $\beta\le e$. Thus $86e$ suffices. For the form with denominator $q^f$ the identity gives $p^\gamma<2q^f$, so $2bf$ bounds $\gamma$ as well as the other coefficients. Applying the real rational three-argument Matveev estimate as above gives the deliberately relaxed bounds
$$
e<2+1.5\cdot10^{11}b(1+\log(86e)),\qquad
f<2+4.5\cdot10^{12}(1+\log(2bf)).
$$
The terms $\log(p+2)/\log p$ and $\log(q+2)/\log q$ are each below two.

Now use
$$
1+\Lambda=2^{b+d-bf}p^\gamma=(1-2^{-b})^f+(2^b+1)2^{-bf}.
$$
The right side is below one and above $1-f2^{-b}$. The first inequality uses $f\ge3$ and $(2^b+1)2^{-bf}<2^{-b}$. Thus $\Lambda\ne0$, its magnitude is less than $f2^{-b}$, and the two-argument Matveev bound with coefficient parameter $\max(bf,e)$ gives
$$
b<\log_2 f+3\cdot10^{10}(1+\log\max(bf,e)).
$$
If $b\ge2^{60}$, the preceding three-argument bounds imply $e<b^2$ and $f<b$, by testing at those thresholds and using monotonicity of the bounds divided by the exponent. Then $b<7\cdot10^{10}\log b$, impossible for $b\ge2^{60}$. With $b<2^{60}$, the same inequalities give $e<2^{110}$ and $f<2^{60}$ by testing at those powers of two.

Write $\xi=\log p/\log2$. For each possible $a$ there is a rational $A/B$ with $\gcd(A,B)=1$, $2^{111}<B<2^{122}$ and $|\xi-A/B|<1/B^2$. The exact interval computation below verifies this from rational logarithm series enclosures. Hence for $0<\gamma\le e<2^{110}$ and integer $k$,
$$
|k+\gamma\xi|>1/(2B)>2^{-123}.
$$
If $b\ge256$, then $|\Lambda|<f2^{-b}$ gives $|\log(1+\Lambda)|/\log2<3f2^{-b}<2^{-194}$, a contradiction at $k=b+d-bf$. Thus $b<256$, and the three-argument bounds now give $e,f<2^{52}$. Repeating the approximation with $2^{53}<B<2^{61}$ gives $|k+\gamma\xi|>2^{-62}$ and rules out $b\ge128$.

If $c\ge128$, the first successor equation gives $p^e\equiv-p-2\pmod{2^{a+128}}$. If $d\ge128$, there is an analogous relation at $q$. The even residue of the exponent minus one after division by the base is unique by the same lifting argument used for the Mersenne-chain equations above. Over all odd Mersenne indices $3\le a,b<128$, these least residues exceed $2^{52}$. Thus $c,d<128$.

The total cost now satisfies $C=a+b+c+d\le424$. Let $D_S=p^{e-\gamma}q^{f-\beta}$ be the fixed input product. Multiplication gives
$$
0<2^C-D_S
=D_S\left(\left(1+\frac{p+2}{p^e}\right)\left(1+\frac{q+2}{q^f}\right)-1\right).
$$
Since $D_S<2^C$ and $p,q\ge7$, the right side is less than one if both $e,f>220$. So at least one exponent is at most 220. The finite check below tests each side as the possible small exponent with the appropriate bounds on the base indices and cost. It even allows composite Mersenne bases and composite odd exponents.

~~~python
from fractions import Fraction

def log2_bounds(terms=180):
    z = Fraction(1,3)
    lo = sum(2*z**(2*k+1)/(2*k+1) for k in range(terms))
    return lo, lo + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))

log2_lo, log2_hi = log2_bounds()

def ratio_bounds(a, terms=180):
    x = Fraction(1, 1 << a)
    lo = sum(x**k/k for k in range(1,terms+1))
    hi = lo + x**(terms+1)/((terms+1)*(1-x))
    return a-hi/log2_lo, a-lo/log2_hi


def verify_approximation(a, lower_bits, upper_bits):
    lo, hi = ratio_bounds(a)
    value = lo
    previous_numerator, numerator = 0, 1
    previous_denominator, denominator = 1, 0
    while denominator <= 1 << lower_bits:
        k = value.numerator//value.denominator
        previous_numerator, numerator = numerator, k*numerator + previous_numerator
        previous_denominator, denominator = denominator, k*denominator + previous_denominator
        value = 1/(value-k)
    assert denominator < 1 << upper_bits
    approximant = Fraction(numerator,denominator)
    assert approximant.denominator == denominator
    assert max(abs(approximant-lo), abs(approximant-hi)) < Fraction(1,denominator**2)


for a in range(3,44,2):
    verify_approximation(a,111,122)
    verify_approximation(a,53,61)

for m in range(3,128,2):
    base = (1 << m)-1
    modulus = 1 << (m+128)
    target = (-base-2)*pow(base,-1,modulus) % modulus
    assert target % (1 << (m+1)) == 1
    residue = 0
    for bit in range(1,128):
        step = 1 << (m+bit+1)
        if pow(base,residue,step) != target % step:
            residue += 1 << bit
        assert pow(base,residue,step) == target % step
    assert residue > 2**52

for a in range(3,44,2):
    p = (1 << a)-1
    for b in range(a+2,128,2):
        q = (1 << b)-1
        for base, other in ((p,q), (q,p)):
            for e in range(3,221,2):
                successor = (base**e+1)//(base+1)+1
                c = (successor & -successor).bit_length()-1
                if not 0 < c < 128:
                    continue
                odd = successor >> c
                if odd <= 1:
                    continue
                while odd % other == 0:
                    odd //= other
                assert odd != 1
~~~

Together with the mixed and even cases, this excludes mutual reachability when neither repeated origin supplies the other directly.

## Exactly one direct edge, split children, and an even exponent at its receiver

Let $a\to b$ be the only direct edge between the repeated origins, and let $s,t$ be their respective direct simple children. The return $b\to t\to a$ is required. Suppose the exponent $f$ at $b$ is even. If the exponent $e$ at $a$ were even then all four costs would be one, already excluded. Thus $e$ is odd. The rows $b^f,t$ are low. If the row at $a$ is high, reciprocity forbids $s$ returning to $a$. If it is low, then $s$ is high by the small-cost exclusion, and the same reciprocity again forbids that return. We have
$$
a^e+1=2^c s b^h,\qquad b^f+1=2t,\qquad
s+1=2^i b^\beta,\qquad t+1=2a^u b^v,\qquad h,u>0.
$$
The distinct primitive layers force $f$ to be a power of two. Substitution gives $b^f+3=4a^u b^v$.

If $b=3$, then $v=1$ and $a^u=(3^{f-1}+1)/4$. The case $f=2$ would give $a=1$. Otherwise the right side is the odd alternating quotient at 3 with exponent $f-1$, so is $1\bmod3$. But $a\equiv-1\pmod3$ by the direct supply from $a$ to $b$. Thus $u$ is even, contrary to the square case of Nagell–Ljunggren at negative argument.

If $b\ne3$, then $v=0$. Even $u$ in $b^f+3=4a^u$ is impossible by factoring a difference of squares equal to 3. If odd $u\ge3$, the [classification of $X^2+3=4Y^u$](https://arxiv.org/abs/1812.11874) gives $b=37,f=2,a=7,u=3$. The order of 7 modulo 37 is nine, inconsistent with the direct supply to 37. Thus $u=1$ and $a=(b^f+3)/4$.

Suppose first $b\ne7$. The odd prime $b$ cannot divide $a+1$, since $4a\equiv3\pmod b$ would then give $b\mid7$. If $s$ does not divide $a+1$, then $a+1=2^c$ and $b^f+7=2^{c+2}$. The Ramanujan–Nagell solutions give $(b,a)=(5,7),(11,31),(181,8191)$ and $f=2$. The orders of $a$ modulo $b$ in these three cases are $4,5,10$. Only the last admits $b\mid a^e+1$ for odd $e$, and then $5\mid e$. The nonbaseline primes $b,s$ allow at most two nontrivial primitive layers, so $e=5$ or 25. For both, the $181$ valuation of $(8191^e+1)/8192$ is one, and removing that factor leaves $s+1$ with an odd factor other than 181, contrary to its equation.

If $s$ divides $a+1$, then $a+1=2s$ and $s+1=(b^f+15)/8$. If $\beta>0$, then $b\mid15$, so $b=5$. The valuation at 5 gives $\beta=1$ and $5^{f-1}+3=2^{i+3}$. At $f=2$ this gives $s=4$, and at $f=4$ it gives $a=157$, whose order modulo 5 is four. For every $f\ge8$ the exponent $f-1$ is $7\bmod8$ and $5^{f-1}+3\equiv16\pmod{32}$, impossible. If $\beta=0$, then $s=2^i-1$ and $b^f+15=2^{i+3}$. If $i=2$, then $b^f=17$, impossible. Otherwise $i$ is odd because $s$ is Mersenne prime. Factoring the difference of the two squares gives $b^{f/2}=1$ or 7, contrary to $b\ne7$.

Finally suppose $b=7$. If $f=2$, then $a=13$ and $a+1=14$. The only nonbaseline recipient is $s$, so $e$ is prime by the distinct primitive layers. Here $h=1+v_7(e)$. The three rows other than $s$ have cost one, so $i\ge11$. Thus $s\equiv-1\pmod{16}$ and $13^e+1\equiv-2\cdot7^h\pmod{16}$. If $h=1$ the residue on the right is 2 and is impossible for odd $e$; if $h=2$ it is 14 and forces $e\equiv1\pmod4$, contrary to $e=7$. If $f\ge4$, the odd part of $a+1$ is $7(7^{f-1}+1)/8$ with the quotient odd and greater than one. Hence $s=(7^{f-1}+1)/8$ and $s+1=(7^{f-1}+9)/8$ is prime to 7, so $7^{f-1}+9$ is a power of two. Its values at $f=4,8$ are not powers of two. For $f\ge16$, one has $7^f\equiv1\pmod{128}$ and $7^{f-1}+9\equiv64\pmod{128}$, again impossible.

~~~python
def order(x, p):
    value = x % p
    exponent = 1
    while value != 1:
        value = value*x % p
        exponent += 1
    return exponent

assert order(7,37) == 9
assert [order(a,b) for a,b in ((7,5),(31,11),(8191,181))] == [4,5,10]
for e in (5,25):
    quotient = (8191**e+1)//8192
    assert quotient % 181 == 0 and quotient % (181**2) != 0
    successor = quotient//181 + 1
    assert successor % 181 != 0 and successor & (successor-1)
for f in (4,8):
    value = 7**(f-1)+9
    assert value & (value-1)
~~~

Thus an even exponent at the receiver of the direct edge excludes the split placement.

## Exactly one direct edge and a fork at the receiving origin

Let $a\to b$ be the sole direct edge. Suppose both simple rows are children $s,t$ of $b$. The row at $a$ has only recipient $b$, and at least one of $s,t$ must return to $a$. We exclude both mixed-parity cases. The both-even case has four low costs and was already excluded.

### The donor is odd and the fork origin is even

The base $a=2^c-1$ is Mersenne, with $c\ge11$ by the small-cost exclusion since all other rows have cost one. Its sole prime recipient is primitive at order $2e$, so $e$ is prime. Write
$$
b^h=\frac{a^e+1}{a+1},\quad b^f+1=2st,\quad
s=2a^u b^v-1,\quad t=2a^w b^x-1 .
$$
Here $u+w>0$, and $b\ne3$ because the quotient at $a$ is $1\bmod3$. The fixed input product is $D_S=a^P b^Q$ for $P=e-u-w\ge0$, $Q=f-h-v-x\ge0$, and $4(a+1)<D_S<8(a+1)$.

If $P>0$, then $P=1$ and $b^Q$ is 5 or 7. The primitive order excludes $b=5$, while $b=7$ forces $e=3$ and would require $b^h=a^2-a+1\equiv3\pmod8$, impossible. Hence $P=0$. Put $X=a^u b^v$ and $Y=a^w b^x$. The exact identity is
$$
D_S=8(a+1)\frac{(1-1/(2X))(1-1/(2Y))}{(1+a^{-e})(1+b^{-f})}.
$$
If $u,w>0$ and both are at least two, then the positive integer $8(a+1)-D_S$ is less than one. Indeed its upper bound is
$$
8(a+1)\left(\frac1{2X}+\frac1{2Y}+\frac2{a^e}\right),
$$
using $b^f=2st-1\ge XY\ge a^e$. If one of $u,w$ is one, the other is at least two because $u+w=e$ is odd and at least three. When the exponent-one child also sends to $b$, its corresponding $X$ or $Y$ is at least $5a$, so the same upper bound is still below one. Otherwise, its value of $X$ or $Y$ is $a$. The loss from this factor alone is $4(a+1)/a>4$, while the same upper bound is below five. Thus no positive integer gap is possible when $u,w>0$.

If one exponent is zero, say $u=0$, then $w=e$ and $v>0$. Both children cannot supply $b$, since then $2st\equiv2\pmod b$. Thus $x=0$. Modulo $b$, the equation $b^f+1=2st$ now gives $1\equiv-2(2a^e-1)\equiv6$, so $b=5$, already impossible by the primitive order.

### The donor is even and the fork origin is odd

The donor satisfies $a^e+1=2b^h$, where $e$ is a power of two and $b\equiv1\pmod4$. Cohn gives $h\le2$, with $h=1$ for $e\ge4$. For the exceptional Cohn case $(a,e,b,h)=(239,2,13,4)$, the baseline at $b$ forces $s=7$ and the other child is low because it is the quotient at $b=13$. Thus the total cost is six, already excluded.

Exactly one simple child $s$ divides $b+1$: at least one does because $b$ is low, and both cannot because of the primitive prime required at the top layer. Hence $b+1=2s$ and $t=(b^f+1)/(b+1)\equiv1\pmod4$. Thus $s$ is high, and since $s<b$, its equation is $s+1=2^c a^u$ with $c\ge11$. If $u>0$, then $b\equiv-3\pmod a$. The equation at $a$ gives $2(-3)^h\equiv1\pmod a$, forcing $(a,h)=(7,1)$ or $(17,2)$. In the first case $7^e+7=2^{c+2}7^u$, hence $u=1$ and $c=1$ by taking valuations at 7 and 2. In the second, $e=2$ and $b^2=145$. Thus $u=0$, so $b=2^{c+1}-3$ and $c$ is prime.

If $h=1$, then $a^e+7=2^{c+2}$. Ramanujan–Nagell with $c\ge11$ gives $a=181,e=2,b=16381$. But $t\equiv1\pmod b$, so the low child $t$ can only send to $a$, giving $t+1=2a^w$ with $w\le2$. This contradicts $t=(b^f+1)/(b+1)>b^2/2>2a^2$. If $h=2$, then $e=2$ and $a^2-2b^2=-1$ with $b=2^{c+1}-3$ and $c$ prime. The Pell calculation above excludes $c\ge11$.

## Exactly one direct edge and an even chain at the receiving origin

Let $a\to b$ be the only direct edge between the repeated rows. Suppose both exponents are even and both simple rows lie below $b$, in a chain $b^f\to s\to t$. Write
$$
a^e+1=2b^h,\qquad b^f+1=2s,\qquad
s+1=2t a^\alpha b^\beta,\qquad t+1=2^d a^\gamma b^\delta .
$$
Here $b\equiv1\pmod4$ and $s$ is low, so only $t$ can be high and the small-cost exclusion gives $d\ge11$. The sole recipients at both repeats force $e,f$ to be powers of two by the distinct primitive layers. By [Cohn's classification](https://doi.org/10.1017/S0017089500031207), $h\le2$, with the sole exception $(a,e,b,h)=(239,2,13,4)$. If $h=2$, then $e=2$ by the quartic equation $X^4+1=2Y^2$. [Quartic reduction](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

Substitution gives $b^f+3=4t a^\alpha b^\beta$, so $\beta>0$ would force $b=3$. Hence $\beta=0$. In the exceptional Cohn case, $\alpha>0$ would give $13^f\equiv-3\pmod{239}$ with $f$ even, impossible since $-3$ is a nonsquare modulo 239. Thus $\alpha=0$, so $t+1=(13^f+7)/4$. At $f=2$ its cost is two, and at $f\ge4$ reduction modulo 16 gives cost one. This excludes the exception.

### The case where the two summands have a small even part

The full chain equation is
$$
(b^f-1)+4(a^\alpha+1)=b^f+4a^\alpha+3
=2^{d+2}a^{\alpha+\gamma}b^\delta.
$$
If $\alpha$ is even (including zero) or $a\equiv1\pmod4$, the second term on the left has valuation three at 2. Hence the first term must also have valuation three. Since $b\equiv1\pmod4$, lifting gives $f=2$ and $v_2(b-1)=2$.

If $\alpha>0$ then $a\mid b^2+3$. For $h=1$, this gives $a=13$ because $b\equiv1/2\pmod a$. In fact $v_a(b^2+3)=1$, since $4(b^2+3)=a^{2e}+2a^e+13$ and $e\ge2$. Thus $\alpha=1$ and
$$
t+1=\frac{a^{2e}+2a^e+221}{16a}.
$$
At $e=2$ the valuation at 2 of the numerator is six. At every power of two $e\ge4$, write $w=13^e-1$, so $16\mid w$. The numerator is $224+4w+w^2$, of valuation five. In both cases $d<11$. If $h=2$, then $e=2$ and $2(b^2+3)=a^2+7$ gives $a=7,b=5,\alpha=1$. This gives $t=1$, impossible.

If $\alpha=0$, then $t+1=(b^2+7)/4$. Hence $\delta=0$, since otherwise $b\mid7$, and $\gamma>0$ is needed for the return path to $a$. If $h=2$, the identity $2(b^2+7)=a^2+15$ gives $a=3$ or 5, both yielding a nonsquare $b^2$. If $h=1$, then $4(b^2+7)=a^{2e}+2a^e+29$ gives $a=29$. At $e=2$ the numerator has valuation seven. At $e\ge4$ write $w=29^e-1$, with $16\mid w$; the numerator is $32+4w+w^2$, of valuation five. Again $d<11$.

### The remaining high-congruence case

Thus $\alpha$ is odd and $a\equiv3\pmod4$. Put $A=v_2(a+1)$, $E=v_2(e)$ and $F=v_2(f)$. The second term $4(a^\alpha+1)$ has valuation $A+2$. From $2(b^h-1)=a^e-1$, the first term $b^f-1$ has valuation $A+E+F-1$ if $h=1$, and $A+F-1$ if $h=2$ (then $e=2$).

Equality of these valuations with $h=1$ requires $\{e,f\}=\{2,4\}$. Since $\alpha>0$, reducing $b^f+3$ modulo $a$ would give $a\mid3\cdot2^f+1$. For $f=2$ this gives $a=13$, incompatible with $a\equiv3\pmod4$. For $f=4$ it gives $a=7,e=2,b=25$, not a prime. With $h=2$, equality requires $f=8$, and the reduction gives $a\mid3\cdot2^4+1$, so $a=7,b=5$. Here $v_7(5^8+3)=2$, inconsistent with $\alpha$ odd and $\alpha\le e=2$.

Thus the valuations are unequal and $d\le A$. In particular $a\ge2047$, and $b\ge a/\sqrt2$ because $b^h=(a^e+1)/2$ with $h\le2$ and $e\ge2$. Define $P=e-\alpha-\gamma$, $Q=f-h-\delta$, and $D_S=a^P b^Q$. The integer $K=2^{d+3}-D_S$ is positive. Rearrangement of the chain equation gives
$$
K=\frac{2^{d+2}}{b^h}+
  \frac{a^P(4a^\alpha+3)}{b^{h+\delta}}.
$$
If $\gamma+\delta>0$, then $P+\alpha=e-\gamma$ and $2^d\le a+1$ give
$$
0<K\le \frac{8(a+1)}{a^2}+\frac{14}{a^\gamma b^\delta}<1,
$$
a contradiction. If $\gamma=\delta=0$, substitute $a^e=2b^h-1$ to get
$$
K=8+\frac{2^{d+2}-4+3a^P}{b^h}.
$$
The correction is positive and is bounded above by $8(a+1)/a^2+6/a<1$ since $P=e-\alpha\le e-1$. This is incompatible with integral $K$.

~~~python
def v2(n):
    return (n & -n).bit_length() - 1

assert pow(-3,119,239) == 238
assert v2((13**2 + 7)//4) == 2
assert v2(13**4 + 2*13**2 + 221) == 6
assert v2(29**4 + 2*29**2 + 29) == 7
assert (5**8 + 3) % 7**2 == 0 and (5**8 + 3) % 7**3 != 0
~~~

Thus an even chain cannot realise the one-direct-edge configuration when both repeated exponents are even.

## Exactly one direct edge, split odd exponents, and a low donor

Let $a\to b$ be the only direct edge, and let the two repeated rows have their separate direct simple children $s,t$. Suppose both exponents are odd and the donor at $a$ is low. The row at $b$ has sole recipient $t$, so $b=2^m-1$ is Mersenne. Its high cost forbids the child returning to $b$, and the return path must be $b\to t\to a$. Thus
$$
a^e+1=2s b^h,\qquad
t=\frac{b^f+1}{b+1},\qquad t+1=2^j a^u,\qquad u,h>0.
$$
If $b\nmid a+1$, then $a+1=2s$ and $(a^e+1)/(a+1)=b^h$. Since $a\equiv1\pmod4$ and $b\equiv3\pmod4$, this makes $h$ even, contrary to the square case of Nagell–Ljunggren at negative argument.

Hence $b\mid a+1$. The baseline cannot also contain $s$, since the top primitive prime is outside it. Thus $a=2b^r-1$ with $r\ge1$, and $b$ is the least repeated base, so $b\le10^{13}$. The distinct primitive layers force $e$ prime because $s$ is the only recipient outside the baseline. Lifting gives
$$
\frac{a^e+1}{a+1}=b^{v_b(e)}s .
$$

### High simple child

If $s\equiv3\pmod4$, the quotient is $1\bmod4$, so $e=b$ and $v_b(e)=1$. The child cannot return to $a$ by reciprocity. Also its primitive order for base $a$ is $2b$, hence $s\equiv1\pmod b$ and it cannot supply $b$. Thus $s=2^i-1$ is terminal. The expansion at $a=-1+2b^r$ gives
$$
b s=\sum_{k=0}^{b-1}(1-2b^r)^k\equiv b\pmod{b^{r+1}}.
$$
Consequently $2^{i-1}\equiv1\pmod{b^r}$, and the order is $mb^{r-1}$ by lifting from $2^m-1=b$. In particular $i-1\ge mb^{r-1}$. On the other hand $s<a^{b-1}/b$ gives $i-1<(b-1)(1+rm)$. For $r\ge3$ this upper bound is below $mb^{r-1}$, both for $b=3,m=2$ and for $b\ge7,m\ge3$. Thus $r\le2$.

The identity is now $a^b+2b^{r+1}+1=2^{i+1}b^{r+1}$. The exact valuation check below, for $m=2$ or odd $m\le43$ and $r=1,2$, leaves only $b=3,r=1,a=5$. In this case $t+1=(3^f+5)/4$ cannot supply 5, a contradiction.

### Low simple child

If $s\equiv1\pmod4$, then the quotient identity forces $v_b(e)=0$, so $s=(a^e+1)/(a+1)$. Now $s+1\equiv2\pmod a$, so $s+1=2b^\beta$ with $\beta>0$. Also $s+1>2b^r$, since $e\ge3$, so $\beta>r$. Reduction of the alternating sum modulo $b^r$ gives $s\equiv e\pmod{b^r}$, hence $b^r\mid e+1$. We have
$$
a^e+a+2=4b^{r+\beta}.
$$
The positive form $4b^{r+\beta}a^{-e}-1=(a+2)a^{-e}$ has coefficient bound $2e(r+1)\le2e^2$, by the size of the right side and $b^r\le e+1$. Its logarithmic heights are $\log2,\log b,\log a$, with $\log b<30$. Matveev gives
$$
e<2+4.5\cdot10^{12}(1+\log(2e^2)),
$$
so $e<2^{50}$ by comparison at that point and monotonicity of the right side divided by $e$ thereafter. Thus $b^r\le2^{50}+1$.

Let $N$ be least with $b^N\ge2^{100}$. If $\beta\ge N$, then $(-a)^e\equiv a+2\pmod{b^{r+N}}$. Each next digit of the exponent in base $b$ is determined, because $(-a)^{b^k}\equiv1-2b^{r+k}\pmod{b^{r+k+1}}$ for every $k\ge0$. This last congruence follows by induction from the binomial theorem and uses only that $b$ is odd. Over the 99 candidate pairs $(m,r)$, the least exponent residue exceeds $2^{50}$. If $\beta<N$, then $s+1<2^{101}$, whereas $s>a^{e-1}/2$ with $a\ge5$, so $e<80$. The exact check is empty.

~~~python
indices = [2, *range(3,44,2)]
high_survivors = []
for m in indices:
    b = (1 << m)-1
    for r in (1, 2):
        a = 2*b**r-1
        modulus = 1 << 256
        residue = (pow(a,b,modulus) + 2*b**(r+1) + 1) % modulus
        assert residue != 0
        valuation = (residue & -residue).bit_length()-1
        lower = b*(a.bit_length()-1) - (r+1)*b.bit_length()
        if valuation >= lower:
            high_survivors.append((b,r))
assert high_survivors == [(3,1)]

large_residues = []
for m in indices:
    b = (1 << m)-1
    power, N = b, 1
    while power < 1 << 100:
        power *= b
        N += 1
    r = 1
    while b**r <= (1 << 50)+1:
        a = 2*b**r-1
        target = a+2
        e0 = 0
        for k in range(N):
            scale = b**(r+k)
            modulus = b*scale
            old = pow(-a,e0,modulus)
            assert (target-old)%scale == 0
            coefficient = (pow(-a,b**k,modulus)-1)//scale % b
            digit = ((target-old)//scale*pow(coefficient,-1,b)) % b
            e0 += digit*b**k
            assert pow(-a,e0,modulus) == target % modulus
        large_residues.append(e0)

        for e in range(3,80,2):
            s = (a**e+1)//(a+1)
            odd = (s+1)//2
            while odd % b == 0:
                odd //= b
            assert odd != 1
        r += 1
assert len(large_residues) == 99
assert min(large_residues) == 7178979843564162746649677
assert min(large_residues) > 2**50
~~~

Thus in the remaining split odd-exponent configuration the direct donor must itself be high.

## Exactly one direct edge, split odd exponents, and a high donor

In the remaining split case both repeated origins are odd and high. Keep $a\to b$, with respective children $s,t$ and the path $b\to t\to a$. Reciprocity forbids either child returning to its direct parent. Thus
$$
a^e+1=2^c s b^h,\qquad s+1=2^i b^\beta,\qquad
b^f+b+2=2^{m+j}a^u,\qquad b=2^m-1 ,
$$
where $h,u>0$, $h+\beta\le f$, $u\le e$, and $f$ is prime. At $a$ the possible odd factors of $a+1$ are $b,s$, and both cannot occur because the top primitive prime needs a recipient outside the baseline. We treat the baselines supported on $b$, supported on $s$, and purely dyadic.

### Quantitative bounds for the split equations

Suppose first $b<a$, so $m\le43$ by the least-base bound. Choose a smooth comparison value $\widetilde a$ as follows.

| Baseline at $a$ | $\widetilde a$ | Size parameter $X$ |
| --- | --- | --- |
| $a+1=2^c b^r$ | $a+1$ | $a$ |
| $a+1=2^c s$ | $2^c(s+1)$ | $s$ |
| $a+1=2^c$ | $a+1$ | $a$ |

The middle case has the additional restriction $c<m$. Indeed the quotient at $a$ is $b^h$, where $h$ is odd by the square case at negative argument and $e\le(b-1)/2$ by the primitive order at $b$. If $c\ge m$, then the quotient modulo $2^m$ gives $e\equiv-1\pmod{2^m}$, impossible. In all three rows $\widetilde a=2^k b^l$, $\log(\widetilde a/a)<2/X$, and $\log a\le\log X+30$. Also $b^f>ba$ by the downstream equation and $u>0$, and $u<f$ since $a>b$. Thus the positive logarithm
$$
\log(2^{m+j+ku} b^{lu-f})
=\log(1+(b+2)/b^f)+u\log(\widetilde a/a)
<2(f+1)/X
$$
has integer coefficients bounded by $3fm$: $\widetilde a<2a$ and $(b+1)2^j a^u<2b^f$. If $X\ge2(f+1)$, the corresponding multiplicative form is less than $4(f+1)/X$. The two-argument Matveev estimate on $2,b$, or the elementary bound if $X$ is smaller, gives
$$
\log X<3.1\cdot10^{10}(1+\log(3fm)).
$$
The three-argument estimate on $(b+1)2^j a^u b^{-f}-1=(b+2)b^{-f}$, with coefficient bound $2fm$, gives $f<2+1.5\cdot10^{11}\log a(1+\log(3fm))$. Together these imply $f<2^{90}$ by testing at that threshold and using decrease of the logarithmic bound divided by $f$ thereafter. The fixed ratio $\log b/\log2$ has a rational approximant with denominator between $2^{99}$ and $2^{104}$ and error below the inverse square of its denominator, as verified below. Since $|lu-f|\le3fm<2^{98}$, the nonzero normalised form has magnitude greater than $2^{-105}$ (also true if $lu-f=0$). Its upper bound therefore gives $X<2^{256}$.

Suppose next $a<b$. The baseline cannot use $b$. If it uses $s$, then $s<a<b$ and $s$ cannot supply $b$, so $s=2^i-1$ is terminal and $a=2^c(2^i-1)-1\le10^{13}$. Otherwise $a$ is Mersenne and has the same upper bound. These give the finite least-base candidates in the replay below.

Write $L=1+\log(86e)$. In the baseline-simple case $\Phi_e(a)=b^h$, so $e<3+fm$. In the Mersenne case
$$
2^{c+i}b^{h+\beta}a^{-e}-1=(2^c b^h+1)a^{-e}<2/s .
$$
The coefficient bound is $86e$, since $2^{c+i}b^{h+\beta}<2a^e$. Matveev bounds $\log s$ by $\log2+1.5\cdot10^{11}\log2\log a\log b\,L$. Using $h\le f$ in the equation at $a$ consequently gives
$$
e<4+fm+1.5\cdot10^{11}mL .
$$
As in the no-direct case, the two forms at $b$ give
$$
f<2+4.5\cdot10^{12}(1+\log(2fm)),\qquad
m<\log_2 f+3\cdot10^{10}(1+\log\max(mf,e)).
$$
If $m\ge2^{60}$, the bounds at $a$ and $b$ imply $f<m/2$ and $e<m^2$, which contradict the last bound. Thus $m<2^{60}$, $f<2^{50}$ and $e<2^{112}$ by those same bounds. The two-log form at $b$ has
$$
0<1-2^{m+j-mf}a^u<f2^{-m}.
$$
The rational approximants to $\log a/\log2$ with denominator between $2^{113}$ and $2^{132}$ give $m<256$. Then the three-argument bounds give $f<2^{49}$, $e<2^{59}$, and the same approximation with denominator between $2^{60}$ and $2^{80}$ gives $m<160$. Both rational denominator tests are included below. These estimates use only the monotonicity of the stated upper bounds divided by the exponent. The approximation step uses $|u\,\log a/\log2+k|>1/(2B)$ when $0<u<B/2$ and the approximant with denominator $B$ has error below $1/B^2$. The form has smaller magnitude if $m$ reaches the proposed cutoff.

### Baseline supported on the other repeat

If $a+1=2^c b^r$ with $r>0$, then $b<a$ and $a<2^{256}$ by the bound just proved. The only possible primitive prime outside the baseline is $s$, so $e$ is prime and $\Phi_e(a)=b^{v_b(e)}s$. If $e=b$, the primitive order at $s$ gives $s\equiv1\pmod b$, so $s$ is terminal. Thus $a^b+(a+1)b+1$ is a power of two times $b^{r+1}$. The exact valuation and size tests below exclude this.

If $e\ne b$, then
$$
a^e+a+2=2^{c+i}b^{r+\beta}.
$$
The positive form with ratio $a^{-e}$ has coefficient bound $512e$ and heights $\log2,\log b,\log a$. Its value is $(a+2)/a^e$, so Matveev gives $e<2^{60}$. If $i\ge128$ or $b^\beta\ge2^{128}$, respectively, use the congruence $(-a)^e\equiv a+2$ modulo $2^{c+128}$ or modulo $b^{r+N}$, where $N$ is least with $b^N\ge2^{128}$. The base $-a$ is one modulo $2^c$ or $b^r$, with exact valuation of its difference from one, so one exponent digit lifts at each step. The replay shows both residues exceed the bound on $e$. Otherwise $a^e<2^{512}$ and $a\ge11$, so the finite direct check suffices.

### Baseline supported on the simple child

Here $\Phi_e(a)=b^h$ and $h$ is odd. If $b<a$, then $\Phi_e(a)>b$ and hence $h\ge3$. The primitive order gives $2e\mid b-1$, so $a^{b-1}\equiv1\pmod{b^3}$ is necessary. For each permissible $b$, the bounds $c<m$ and $s+1=2^i b^\beta$, $s<2^{256}$ give a finite list; none passes this congruence and the necessary primality filters.

If $a<b$, then the donor belongs to the thirty least-base candidates below, and $b$ has Mersenne index below 160. For $h\ge3$ the same congruence excludes all pairs. For $h=1$, exact enumeration of the small $e$ directly tests $\Phi_e(a)=b$; the bound on $b$ gives $e<160$. There is no pair.

### Pure dyadic baseline

Both bases are Mersenne. Whichever is the least, the bounds above put their indices at most 256. At each pair, the order of $a$ modulo $b$ has dyadic valuation one and its odd part divides $e$. This odd part is greater than one because $b$ does not divide $a+1$. The at most two available nonbaseline primes imply that $e$ is prime or a prime square. The factorisation of $b-1$ therefore gives a short exact exponent list. The eighteen candidates have $e\le961$; the corresponding $s$ values never have $s+1$ supported on 2 and $b$, except the invalid $s=1$.

### Exact replay for the high split case

The logarithm intervals use $\log x=2\sum_{k\ge0}z^{2k+1}/(2k+1)$ with $z=(x-1)/(x+1)$ and a geometric upper bound on the positive tail. The Mersenne list uses Lucas–Lehmer. All membership tests on other candidate primes are necessary tests only; composite false positives cannot invalidate the exclusion. Run from the research directory.

~~~python
from fractions import Fraction
from math import gcd, isqrt, prod
from runpy import run_path

could = run_path("erdos1052-pure-forest-gap.py")["could_be_prime"]

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3,isqrt(n)+1,2))

def lucas_lehmer(m):
    if m == 2:
        return True
    b = (1 << m)-1
    value = 4
    for _ in range(m-2):
        value = (value*value-2) % b
    return value == 0

def log_bounds(z):
    term, lo = z, Fraction(0)
    for k in range(180):
        lo += 2*term/(2*k+1)
        term *= z*z
    return lo, lo + 2*term/(361*(1-z*z))

log2_lo, log2_hi = log_bounds(Fraction(1,3))

def approximation(a, min_bits, max_bits):
    k = a.bit_length()-1
    a_lo,a_hi = log_bounds(Fraction(a-2**k,a+2**k))
    lo,hi = k+a_lo/log2_hi,k+a_hi/log2_lo
    value = lo
    previous_n,n,previous_d,d = 0,1,1,0
    while d <= 1 << min_bits:
        q = value.numerator//value.denominator
        previous_n,n = n,q*n+previous_n
        previous_d,d = d,q*d+previous_d
        value = 1/(value-q)
    assert d < 1 << max_bits and gcd(n,d) == 1
    assert max(abs(lo-Fraction(n,d)),abs(hi-Fraction(n,d))) < Fraction(1,d*d)

def v2(n):
    return (n & -n).bit_length()-1

def lift(a, base, R):
    # Solve (-a)^e = a+2 in the subgroup 1 mod base^R,
    # to exponent modulus at least 2^128.
    power = 1
    residue = 0
    while power < 1 << 128:
        scale = power*base**R
        modulus = base*scale
        old = pow(-a,residue,modulus)
        difference = (a+2-old) % modulus
        assert difference % scale == 0
        coefficient = (pow(-a,power,modulus)-1)//scale
        assert gcd(coefficient,base) == 1
        digit = (difference//scale * pow(coefficient,-1,base)) % base
        residue += digit*power
        assert pow(-a,residue,modulus) == (a+2)%modulus
        power *= base
    return residue

ms = [m for m in range(2,257) if is_prime(m) and lucas_lehmer(m)]
assert ms == [2,3,5,7,13,17,19,31,61,89,107,127]
sm = [m for m in ms if m <= 43]
least_baseline = set()
for i in sm:
    s = (1 << i)-1
    c = 2
    while (a := (s << c)-1) <= 10**13:
        if could(a):
            least_baseline.add(a)
        c += 1
assert len(least_baseline) == 30
for a in least_baseline | {(1 << m)-1 for m in sm}:
    approximation(a,113,132)
    approximation(a,60,80)
for m in sm:
    approximation((1 << m)-1,99,104)

checked = 0
for m in sm:
    b = (1 << m)-1
    r = 1
    while 4*b**r <= 1 << 256:
        c = 2
        while (baseline := (1 << c)*b**r) <= 1 << 256:
            a = baseline-1
            if could(a):
                checked += 1

                # e=b, and the primitive child is terminal Mersenne.
                modulus = 1 << (c+1024)
                residue = (pow(a,b,modulus)+baseline*b+1) % modulus
                lower = b*(a.bit_length()-1) - (r+1)*b.bit_length()
                if not residue or v2(residue) >= lower:
                    assert b < 100
                    s = (a**b+1)//(baseline*b)
                    assert s & (s+1)

                # e != b. Either a large lift or the small-exponent range.
                assert lift(a,2,c) > 2**60
                assert lift(a,b,r) > 2**60
                for e in range(3,259,2):
                    if e == b:
                        continue
                    value = (a**e+1)//baseline+1
                    i = v2(value)
                    if i >= 128:
                        continue
                    odd = value >> i
                    while odd % b == 0:
                        odd //= b
                    assert odd != 1
            c += 1
        r += 1
assert checked == 1048

# Baseline simple, a least: high powers fail the Wieferich condition,
# and the prime quotient case has no Mersenne solution.
for a in least_baseline:
    for m in ms:
        b = (1 << m)-1
        if a < b:
            assert pow(a,b-1,b**3) != 1
    for e in range(3,161,2):
        quotient = (a**e+1)//(a+1)
        if quotient >= 1 << 160:
            break
        assert quotient & (quotient+1) or not could(quotient)

# Baseline simple, b least.
checked = 0
for m in sm:
    b = (1 << m)-1
    for i in range(1,257):
        power = 1
        while power << i <= 1 << 256:
            s = (power << i)-1
            if s >= 3 and could(s):
                for c in range(2,m):
                    a = (s << c)-1
                    if a > b:
                        checked += 1
                        assert pow(a,b-1,b**3) != 1 or not could(a)
            power *= b
assert checked == 3524

# Pure dyadic baseline: exact factor support of b-1 at the possible bases.
factors = {
    2: (2,),
    3: (2,3),
    5: (2,3,5),
    7: (2,3,3,7),
    13: (2,3,3,5,7,13),
    17: (2,3,5,17,257),
    19: (2,3,3,3,7,19,73),
    31: (2,3,3,7,11,31,151,331),
    61: (2,3,3,5,5,7,11,13,31,41,61,151,331,1321),
    89: (2,3,5,17,23,89,353,397,683,2113,2931542417),
    107: (2,3,107,6361,69431,20394401,28059810762433),
    127: (2,3,3,3,7,7,19,43,73,127,337,5419,92737,649657,77158673929),
}
assert set(factors) == set(ms)
assert all(is_prime(p) for p in {p for fs in factors.values() for p in fs})
for m, fs in factors.items():
    assert prod(fs) == (1 << m)-2

checked = 0
for c in ms:
    a = (1 << c)-1
    for m in ms:
        if m == c or min(c,m) > 43:
            continue
        b = (1 << m)-1
        order = b-1
        fs = set(factors[m])
        for p in fs:
            while order % p == 0 and pow(a,order//p,b) == 1:
                order //= p
        if order % 4 != 2:
            continue
        k = order//2
        if k in fs and k % 2:
            exponents = [k,k*k]
        elif isqrt(k)**2 == k and isqrt(k) in fs and isqrt(k) % 2:
            exponents = [k]
        else:
            exponents = []
        for e in exponents:
            assert e <= 961
            checked += 1
            s = (a**e+1)//(a+1)
            while s % b == 0:
                s //= b
            if s <= 1:
                continue
            odd = (s+1) >> v2(s+1)
            while odd % b == 0:
                odd //= b
            assert odd != 1
assert checked == 18
~~~

Together with the low-donor and even-receiver exclusions, this rules out every exactly-one-direct split configuration.

## The odd chain and the odd fork with a Mersenne receiver

Suppose the single direct edge is $a\to b$, both repeated exponents $e,f$ are odd, and both simple rows lie below $b$. The donor has only one odd recipient, so its baseline $a+1$ is a power of two: any odd factor of the baseline would be $b$, leaving no recipient for a primitive divisor at order $2e$. The same argument applies at $b$ if the simple rows form a chain. We first treat the case where both $a=2^m-1$ and $b=2^n-1$ are Mersenne. This includes every chain with both exponents odd.

### A common bound on the Mersenne receiver

The source equation is
$$
\frac{a^e+1}{a+1}=b^h,\qquad h\ge1.
$$
The distinct primitive layers force $e$ to be prime and $\operatorname{ord}_b(a)=2e$. The negative base $-a$ is outside the exceptional bases of [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). Thus if $h>1$, the equation forces $h$ odd and $h\mid a-1$, since $a$ is prime. These facts also hold for $h=1$. If $n\le m$, the left side is $e\bmod 2^n$ and the right side is $-1\bmod 2^n$, impossible since $e\le(b-1)/2$. Therefore $a<b$. The least-base bound gives $a\le10^{13}$, so $m\le43$ and $h\le(a-1)/2<2^{42}$.

Set $\Lambda=2^{nh+m}a^{-e}-1$. The source equation gives
$$
1+\Lambda=(1+a^{-e})(1-2^{-n})^{-h}.
$$
Here $h2^{-n}<1/4$ and $a^{-e}<2h2^{-n}$. Bernoulli's inequality yields $0<\Lambda<4h2^{-n}$. The exponent parameter is at most $2nh$ since $e<nh+m$ and $m<n$. Applying the real rational two-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) on $2,a$, with constant $10^{10}$ before the logarithmic heights, yields
$$
n<\log_2(4h)+3\cdot10^{11}(1+\log(2nh)).
$$
The right side divided by $n$ decreases for $n\ge2^{60}$ and is less than one there, even at $h=2^{42}$. Hence $n<2^{60}$ and $e<2^{103}$. For each possible $m\le43$, the replay gives a reduced $A/B$ with $2^{104}<B<2^{128}$ and $|\log_2 a-A/B|<1/B^2$. Therefore any integer $k$ satisfies $|k-e\log_2 a|>1/(2B)>2^{-129}$, by $0<e<B/2$. Yet the displayed form at $k=nh+m$ gives
$$
0<nh+m-e\log_2 a< 6h2^{-n}<2^{45-n}.
$$
This forces $n<175$. The [exact Mersenne order scan through index 521](erdos1052-mersenne-order-scan.gp) leaves only $a=3,b=7,e=3$, giving $h=1$. This order reduction uses only the source equation and applies equally to both placements of the simple rows.

### Chain at the receiver

For $(a,b)=(3,7)$ the first simple row is $s=(7^f+1)/8$, with $s+1=(7^f+9)/8$. This successor is prime to 3 and 7. Hence it supplies only the second simple row $t$, and $s+1=2^c t$. Since $s\equiv1\pmod7$, a return from $t$ to 7 would force $2^{c-1}\equiv-1\pmod7$, inconsistent with order three. Mutual reachability now forces
$$
t+1=2^d3^\gamma,\qquad 1\le\gamma\le3,\qquad
7^f+9+2^{c+3}=2^{3+c+d}3^\gamma.
$$
The odd rational units $-7$ and $9$ are multiplicatively independent. Corollary 1 of [Bugeaud and Laurent](https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf) with $p=2$, $D=1$, and log heights $3\log 2,4\log 2$ gives
$$
3+c=\nu_2((-7)^f-9)<1320(10+\log f)^2.
$$
Use the positive real form $2^{3+c+d}3^\gamma7^{-f}-1=(9+2^{c+3})7^{-f}$, whose coefficients are bounded by $6f$ because $2^{3+c}= (7^f+9)/t$ with $t\ge3$. The degree-one three-argument Matveev constant is less than $1.5\cdot10^{11}$ before the log heights. This gives
$$
f<c+4+1.5\cdot10^{11}(1+\log(6f)).
$$
Combining the bounds gives $f<2^{50}$ by testing at that threshold and using decrease of the logarithmic bound divided by $f$ thereafter. If $c\ge128$, lift $7^f\equiv-9\pmod{2^{131}}$. If $c<128$ and $d\ge128$, lift $7^f\equiv-9-2^{c+3}$ to the same modulus. The least odd residues all exceed $2^{50}$. If both costs are below 128 then $7^f<2^{262}$, so $f<131$. The exact check leaves $(f,c,d,t,3^\gamma)=(3,2,2,11,3)$, of total cost nine. The [small-cost exclusion](#small-total-dyadic-cost) rules it out.

### Fork at the Mersenne receiver

The children satisfy $st=(7^f+1)/8\equiv1\pmod3$. At least one child must return to 3, so both are $2\bmod3$ and both return. For any child $x\in\{s,t\}$ the order of 7 modulo $x$ is $2r$ for some odd $r$, since $7^f\equiv-1\pmod x$ and $f$ is odd. Euler's criterion then gives $(7/x)=(-1)^{(x-1)/2}$. Reciprocity gives $(x/7)=1$, so neither child is $-1\bmod7$ or returns to 7. Thus $s+1=2^c3^u$ and $t+1=2^d3^v$, with $u,v\ge1$ and $u+v\le3$. If one exponent is two, its child is $1\bmod7$, the only possible nonzero square of the form $9\cdot 2^d-1\bmod7$. A child with exponent one is either 2 or 4 modulo 7. These cannot multiply to $st\equiv1\pmod7$. Hence $u=v=1$.

Relabel so $c<d$ because $s=3\cdot2^c-1$ and $t=3\cdot2^d-1$ are distinct. Lifting at 2 in
$$
7^f-7=8(9\cdot2^{c+d}-3\cdot2^c-3\cdot2^d)
$$
gives $c=\nu_2(f-1)$, so $s<3f$. The positive form $3\cdot2^{d+3}s7^{-f}-1=(8s+1)7^{-f}$ has coefficient bound $6f$, since $3\cdot2^{d+3}s<2\cdot7^f$. The four-argument degree-one Matveev estimate has constant below $2\cdot10^{13}$ before the log heights. It gives
$$
f<2+\log(3f)+2\cdot10^{13}\log(3f)(1+\log(6f)).
$$
This is impossible for $f\ge2^{80}$ by the same monotonicity check, so $c\le80$. For $d\ge256$, lift $7^f\equiv7-24\cdot2^c\pmod{2^{256}}$. The 80 odd residues all exceed $2^{80}$. For $d<256$ we have $7^f<2^{342}$ and thus $f<171$. The exact check leaves $(f,s,t)=(5,11,191)$, with $c=2,d=6$ and total cost 13. The small-cost exclusion applies again.

### Exact odd-chain and Mersenne-fork replay

The first part certifies the logarithm approximants by positive rational series as in the high split replay. For the lifts, $\nu_2(7^2-1)=4$, so each exponent bit flips the next congruence bit. Run the linked PARI order scan separately from this directory.

~~~python
from fractions import Fraction
from math import gcd


def log_bounds(z):
    term, lower = z, Fraction(0)
    for k in range(165):
        lower += 2*term/(2*k+1)
        term *= z*z
    return lower, lower + 2*term/(331*(1-z*z))


lo2, hi2 = log_bounds(Fraction(1, 3))
for m in (2, 3, 5, 7, 13, 17, 19, 31):
    a = 2**m - 1
    b = 2**(m-1)
    lower, upper = log_bounds(Fraction(a-b, a+b))
    lo, hi = m-1+lower/hi2, m-1+upper/lo2
    value = lo
    previous_n, n, previous_d, d = 0, 1, 1, 0
    while d <= 2**104:
        q = value.numerator//value.denominator
        previous_n, n = n, q*n+previous_n
        previous_d, d = d, q*d+previous_d
        value = 1/(value-q)
    rational = Fraction(n, d)
    assert 2**104 < d < 2**128 and gcd(n,d) == 1
    assert max(abs(lo-rational), abs(hi-rational)) < Fraction(1,d*d)


def v2(n):
    return (n & -n).bit_length() - 1


def odd_residue(target, width):
    modulus = 1 << width
    target = target*pow(7,-1,modulus) % modulus
    assert target % 16 == 1
    even = 0
    for bit in range(1,width-3):
        step = 1 << (4+bit)
        if pow(7,even,step) != target % step:
            even += 1 << bit
        assert pow(7,even,step) == target % step
    return even+1


chain_residues = [odd_residue(-9,131)]
chain_residues += [odd_residue(-9-2**(c+3),131) for c in range(1,128)]
assert len(chain_residues) == 128 and min(chain_residues) > 2**50
chain = []
for f in range(3,131,2):
    successor = (7**f+9)//8
    c = v2(successor)
    t = successor >> c
    d = v2(t+1)
    odd = (t+1) >> d
    if t >= 3 and c < 128 and d < 128 and odd in (3,9,27):
        chain.append((f,c,d,t,odd))
assert chain == [(3,2,2,11,3)]

assert min(odd_residue(7-24*2**c,256) for c in range(1,81)) > 2**80
fork = []
for f in range(3,171,2):
    c = v2(f-1)
    s = 3*2**c-1
    product = (7**f+1)//8
    t, remainder = divmod(product,s)
    if remainder == 0 and t > s and t % 3 == 2:
        d = v2((t+1)//3)
        if t+1 == 3*2**d:
            fork.append((f,s,t,c,d))
assert fork == [(5,11,191,2,6)]
~~~

The exactly-one-direct chain with both exponents odd is therefore excluded. The [non-Mersenne receiver argument](erdos1052-width8-nonmersenne-odd-fork.md) completes the fork case with both exponents odd.

## The remaining chain has an odd donor and an even receiver

The reductions below lead to separate exclusions for a [larger receiver](erdos1052-width8-mixed-chain-larger-receiver.md) and a [smaller receiver](erdos1052-width8-mixed-chain-smaller-receiver.md). Together they close the fixed two-repeat case.

Let $a^e\to b^f\to s\to t$ be the remaining chain. If $e$ were even then $b\mid a^e+1$ would give $b\equiv1\pmod4$. An odd $f$ with just one odd recipient requires $b+1$ to be a power of two, since a primitive divisor of $b^{2f}-1$ lies outside the baseline. This gives $b\equiv3\pmod4$ and excludes that orientation.

In the other orientation, $a$ is Mersenne, $e$ is an odd prime, and $b^h=(a^e+1)/(a+1)$ with $\operatorname{ord}_b(a)=2e$. The exponent $h$ is odd by [the same Nagell–Ljunggren restriction](#a-common-bound-on-the-mersenne-receiver). In particular $b\ne3$. Since $f$ is even, $b^f+1=2s$ and $s\equiv1\pmod4$, and $b\nmid s+1$ since $2(s+1)\equiv3\pmod b$. Thus
\[
b^f+3=4ta^\alpha,\qquad t+1=2^d a^\gamma b^\delta,
\qquad \alpha+\gamma>0.
\]
The base $a=3$ would force $\alpha=0$ and $t\equiv1\pmod3$, hence $\gamma=0$, a contradiction. So $a\ge7$. If $\delta>0$, then $4a^\alpha\equiv-3\pmod b$. Raising to $e$ gives $b\mid 4^e\pm3^e$. This forces $h\ge3$: at $h=1$ and $e\ge5$, the quotient $b$ exceeds $6\cdot7^{e-2}>4^e+3^e$. At $e=3$ the same comparison holds for Mersenne $a\ge31$, and the remaining $a=7$ gives $b=43$, which divides neither $4^3+3^3$ nor $4^3-3^3$. Thus a return to the even receiver requires a higher power in the donor's successor.

In fact $\alpha>0$. If $\alpha=0$ then $b^f+7=2^{d+2}a^\gamma b^\delta$ with $\gamma>0$. A positive $\delta$ would force $b=7$, and the [Mersenne receiver calculation](#a-common-bound-on-the-mersenne-receiver) gives $a=3$ using just the donor's equation. Otherwise $\delta=0$. If $f=2$ then $h=1$ by the column capacity and oddness of $h$. This gives $b\equiv1\pmod a$, contradicting $a\mid b^f+7$. The exponent $f$ is a power of two, since any odd divisor of $f$ greater than one would give a proper even divisor of $b^f+1=2s$ exceeding two. At $f\ge4$ reduce $b^f+7$ modulo 16 to get $d=1$, so $b^f+7=8a^\gamma$. If $\gamma=e$, the donor equation gives $b^h(8(a+1)-b^{f-h})=15$. This is impossible since $b\ne3,5$ by the primitive order. If $\gamma<e$, then $b^{f-h}<8(a+1)/a<11$ and $f-h\ge1$, so $b=7$, already excluded. Therefore the first child returns to $a$. Also $h=1$ would give $b\equiv1\pmod a$, contradicting $a\mid b^f+3$. By the same Nagell–Ljunggren restriction as above, the surviving donor has $a\ge10^4$.
