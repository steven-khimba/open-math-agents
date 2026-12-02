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
