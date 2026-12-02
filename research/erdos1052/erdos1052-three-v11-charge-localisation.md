# Locating the small transfers for sole repeated $3^{11}$

In both [remaining phases for sole repeated $3^{11}$](erdos1052-three-v11-final-phase-anchors.md), rows at most $821$ already supply at least three copies of $3$ in the simple binary forest. Rows at most $2^{45}$ supply at least four, and rows at most $2^{57}$ supply at least five. In particular at least three copies come from strict descendants of the seed roots. There are at most four copies supplied directly by simple seed roots for odd prime $a=v_2(n)$, or at most five for $a$ a power of two.

If the odd prime exponent is at least $2^{44}$, its simple seed roots supply at most three copies. Their number sending any copies is $0$ or $2$ for $a\equiv1\pmod6$ and $1$ or $3$ for $a\equiv5\pmod6$. If $a$ is a power of two at least $2^{43}$, its simple seed roots supply at most four copies, with one or three roots sending any copies.

If the odd prime exponent is at least $2^{56}$, simple seed roots supply at most two copies. For $a\equiv5\pmod6$ there is exactly one charged seed root and it sends one or two copies. For $a\equiv1\pmod6$ there are either zero charged seed roots, or two with one copy each. If $a$ is a power of two at least $2^{55}$, simple seed roots supply at most three copies. In the case of three charged seed roots, they send one copy each.

## The deletion argument

The core leaves a simple forest with abundance $W/(1+2^{-a})$, where $W=6561/4096$, and at most eight copies of $3$ to send. Call a row charged when it sends a positive number of copies. Delete every charged row $p>H$ and its simple ancestors. The retained forest is closed under simple children, because a deleted child also deletes its parent. There are at most eight deleted ancestor chains. Consecutive rows above $p$ grow by at least the recurrence $x\mapsto2x-1$, so deleting one such chain loses relative abundance at most $2/(p+1)$. The product deficit is at most the sum, also when the chains overlap. Therefore the absolute deficit from $W$ after deletion is bounded by

$$
W\left(2^{-a}+\frac{16}{H+1}\right).
$$

The resulting forest still omits the core primes and still obeys the [restriction on rows supplying $5$](erdos1052-three-v11-final-phase-anchors.md#the-forced-rows-and-their-suppliers). If rows at most $H$ supplied at most two copies, then the retained forest would have at most two copies. The exact gap at radius $2^{-5}$ excludes this for $H=821$, since $a\ge1259$ in the remaining phases. With radius $2^{-40}$ and retained budget at most three, the same argument applies at $H=2^{45}$. With radius $2^{-52}$ and retained budget at most four, it applies at $H=2^{57}$.

For odd prime $a$, the seed supplies one copy of $3$ directly, so the simple forest supplies seven. Each of its seed roots is at least $2a+1\ge2519$. For power-of-two $a$, the simple forest sends eight copies and the seed roots are at least $4a+1$. This gives the direct budgets by comparing with the two cutoffs. Finally each charged simple seed root is $-1\bmod3$. The simple seed product is $(2^a+1)/3\equiv1$ or $-1\bmod3$ when the odd prime $a$ is $1$ or $5\bmod6$, respectively. It is $2^a+1\equiv-1\bmod3$ for a power of two. This yields the stated parity restrictions.

## Replay

Run from the research directory. The [bounded-return verifier](erdos1052-semiprime-three-intervals.py) admits all forest sizes and checks each half-open interval using exact rational arithmetic.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
core = {3, 7, 17, 67, 83, 331, 661}
parents = {19, 29, 59, 79}
centre = Fraction(6561, 4096)

def allowed(prime):
    return prime not in core and ((prime + 1) % 5 or prime in parents)

def uncharged(roots, cutoff, horizon):
    return (row for row in pure['next_vertices'](roots, cutoff, horizon) if allowed(row[0]))

def charged(prime):
    return allowed(prime) and pure['could_be_prime'](prime)

for copies, bits, cutoff, expected in (
    (2, 5, 821, (119, 1669)),
    (3, 40, 2**45, (2562, 787870445511)),
    (4, 52, 2**57, (206338, 26648082278904392)),
):
    radius = Fraction(1, 2**bits)
    assert centre * (Fraction(1, 2**1259) + Fraction(16, cutoff + 1)) < radius
    result = verify(centre - radius, centre, uncharged, charged, budget=copies, omit_three=True)
    assert result == expected
    print(copies, cutoff, *result)
PY
~~~
