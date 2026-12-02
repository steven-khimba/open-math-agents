# Odd exponent exclusions from small seed factors for sole $3^{11}$

Write $a=v_2(n)$ and suppose the sole repeated odd component is $3^{11}$. Three further exclusion tests apply to the [remaining odd prime phase](erdos1052-three-v11-final-phase-anchors.md).

* If $a\equiv5\pmod6$, the seed has at least two simple prime roots. If $a\equiv1\pmod6$ and the seed has just one simple prime root, then $a-2$ is also prime and the root has at least two simple children.
* If $a\ge2^{81}$, $a\equiv17\pmod {36}$, and $2a+1$ is prime, this exponent is impossible. For example $2417851639229258349426329$ is excluded by this rule.
* In the range $1500<a<10000$, the exact scan below excludes $219$ prime exponents by closing the verified seed factors $q=1+2ja$ with $1\le j\le32$. For example, $a=1601$ forces $3203\to89$, and $89$ would supply $5$ outside the allowed supplier list. For $a=1733$, the seed factor $3467$ would supply $17$ twice. The bound on $j$ applies to the witnesses used by the scan. Each exclusion holds for every possible simple forest and every factorisation of the remaining seed cofactor.

## The one-root subphase

If the seed has only one simple prime root, it is $P=(2^a+1)/3$. The [prime-seed descent](erdos1052-incomparable-large-binary-primes.md#every-large-odd-exponent-and-every-large-power-of-two) gives another unitary perfect number $n/(4P)$ with the same repeated component $3^{11}$ and binary exponent $a-2$. Therefore $a-2$ satisfies the same odd-prime restriction. This rules out a single simple root when $a\equiv5\pmod6$, since $3$ divides $a-2>3$. If $a\equiv1\pmod6$, the descended exponent is a prime congruent to $5\bmod6$, so its seed has at least two simple roots by the first conclusion. These roots are the simple children of $P$ in the original forest.

## The large arithmetic subfamily

If $a\equiv17\pmod {36}$, then $a\equiv1\pmod4$ and $a\equiv-1\pmod9$. For prime $q=2a+1$ we have $q\equiv3\pmod8$, so Euler's criterion for $2$ gives $2^a\equiv-1\pmod q$. Thus $q$ is a simple seed root. Its successor $q+1=2(a+1)$ supplies at least two copies of $3$. But the [six-copy cutoff](erdos1052-three-v11-sharper-charge-cutoffs.md) allows at most one simple copy from rows greater than $2^{82}$ in the odd phase. Since $q>2^{82}$, this is a contradiction.

## Exact scan and examples

Every simple seed prime satisfies $q\equiv1\pmod {2a}$. The replay tests the seed congruence and certifies primality by trial division for its small witnesses. It factors all their successors by trial division. The core already supplies each of $7,17,67,83,331,661$ exactly once, and the remaining simple forest has seven copies of $3$ to send. A repeated supply of any simple prime, excess supply of $3$, or a supplier of $5$ outside $\{19,29,59,79\}$ contradicts the preceding results.

```python
from math import isqrt

core = {7, 17, 67, 83, 331, 661}
suppliers_of_five = {19, 29, 59, 79}

def prime(value):
    return value >= 2 and all(value % p for p in range(2, isqrt(value) + 1))

def factors(value):
    p = 2
    while p * p <= value:
        exponent = 0
        while value % p == 0:
            value //= p
            exponent += 1
        if exponent:
            yield p, exponent
        p += 1
    if value > 1:
        yield value, 1

def contradicts(roots):
    seen = core | set(roots)
    todo = list(roots)
    copies = 0
    while todo:
        p = todo.pop()
        for q, exponent in factors(p + 1):
            if q == 2:
                continue
            if q == 3:
                copies += exponent
                if copies > 7:
                    return True
                continue
            if exponent > 1 or q in seen or (q == 5 and p not in suppliers_of_five):
                return True
            seen.add(q)
            todo.append(q)
    return False

exclusions = []
for a in range(1501, 10000, 2):
    if not prime(a):
        continue
    candidates = (2 * j * a + 1 for j in range(1, 33))
    roots = [q for q in candidates if pow(2, a, q) == q - 1 and prime(q)]
    if contradicts(roots):
        exclusions.append(a)

assert len(exclusions) == 219 and {1601, 1733, 1889, 1973} <= set(exclusions)
print('Excluded odd prime exponents:', *exclusions)
```

```gp
{
    a = 2417851639229258349426329;
    q = 2*a + 1;
    if(a < 2^81 || a % 36 != 17 || !isprime(a) || !isprime(q), error("index or prime"));
    if(Mod(2,q)^a != -1 || valuation(q+1,3) < 2, error("seed or transfer"));
    print("Large odd exponent certified: ", a);
}
```
