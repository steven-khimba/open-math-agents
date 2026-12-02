# An early fork below the charged Fermat seed root for sole $3^{11}$

Let $a=2^t$ with $t\ge98$ be the binary exponent of a unitary perfect number whose sole repeated odd component is $3^{11}$. By the [six-copy localisation](erdos1052-three-v11-six-small-charges.md), exactly one seed root $q$ is charged, and all rows greater than $2^{85}$ together supply at most two copies of $3$. Starting from $q$, some row among the first six rows along its simple successor path must have at least two simple children. For $q\equiv8$ or $20\pmod {27}$, the fork must already occur at $q$.

This gives a local test on a proposed charged seed root and its observed descendants. It does not exclude roots that do fork within the bound. The same test applies for $t\ge83$ when that root satisfies $q>9\cdot2^{96}$, and the residue-dependent size thresholds below sometimes suffice at smaller root heights.

## The unary residue test

Because $q\mid 2^{2^t}+1$, its base-two order is $2^{t+1}$. The root is $1\bmod8$, so quadratic reciprocity gives $q\equiv1\pmod {2^{t+2}}$. In particular $q\equiv1\pmod{2^{13}}$. Charged roots are $-1\bmod3$, and $q\equiv26\pmod {27}$ would spend three copies at $q$ alone. The table covers the other eight residues.

For a row with exactly one simple child, that child is obtained by dividing the successor by its full factors at $2$ and $3$. The starting class modulo $2^{13}\cdot27$ determines each unary step until the path has used three copies of $3$. At each step with dyadic cost $c$ and charge $j$, the representative and its successor are known modulo the current modulus; after dividing, knowledge passes to the next row modulo the previous modulus divided by $2^c3^j$. The replay checks that enough dyadic precision remains to determine the exact dyadic valuation at each step. For the charge only the remaining precision through the third copy is needed.

| $q\bmod27$ | Permitted unary steps before spending a third copy at the next row | Dyadic cost before that row | Copies already spent |
|---:|---:|---:|---:|
| 2 | 2 | 3 | 2 |
| 5 | 3 | 5 | 2 |
| 8 | 1 | 1 | 2 |
| 11 | 5 | 9 | 2 |
| 14 | 6 | 11 | 2 |
| 17 | 4 | 7 | 2 |
| 20 | 1 | 1 | 1 |
| 23 | 2 | 3 | 1 |

If the table says cost $C$ and copies $J$, every visited row through the failing row is at least $q/(2^C3^J)$, since each step adds one before dividing. Hence the contradiction applies whenever $q>2^{85+C}3^J$. This bound is weaker than $q>9\cdot2^{96}$ in every line. For $t\ge98$ the inequality $q\ge2^{t+2}+1$ gives the latter automatically. An earlier row cannot be terminal: its size exceeds $2^{85}$, its exact dyadic cost is at most four, and its successor with the dyadic part removed is therefore larger than $3^2$. If no row forked earlier, reaching the failing row would spend at least three copies above $2^{85}$. This proves the claimed fork. In the two one-step lines the only place to fork before failure is the seed root itself.

## Sharper height thresholds

The [sharper charge cutoffs](erdos1052-three-v11-sharper-charge-cutoffs.md) give the same total cap of two copies above $H=3\cdot2^{81}$, with exactly one charged seed root in every surviving stage $t\ge63$. The unary argument applies with this lower cutoff. In a row of the table with cumulative cost $C$ and cumulative charge $J$, a fork must occur before the failing row if $q>H\,2^C3^J$. The largest threshold is $27\cdot2^{92}$, so the first-six-rows conclusion applies in all surviving stages $t\ge95$, where $q\ge2^{t+2}+1$. The immediate-fork conditions improve to $q>27\cdot2^{82}$ for $q\equiv8\pmod {27}$ and $q>9\cdot2^{82}$ for $q\equiv20\pmod {27}$.

The first-six-rows conclusion in fact holds in every surviving stage $t\ge70$. For $70\le t\le94$ the replay directly tests every candidate $q=1+j2^{t+2}$ at or below its residue-class threshold for the necessary congruence $2^{2^t}\equiv-1\pmod q$. The two hits are in stages $71$ and $73$, both already excluded by the [Fermat screen](erdos1052-three-v11-fermat-stage-screen.md). For $63\le t\le69$ the same check in the classes $8$ and $20\bmod27$ has no hits, so those two classes require an immediate fork at every surviving stage $t\ge63$. The replay discards candidates divisible by a small prime, since each candidate exceeds all the primes used for that sieve.

In the class $q\equiv8\pmod {27}$, the root itself uses both copies permitted above $H$. Its simple children have product $(q+1)/18\equiv-1\pmod3$, so at least one of them supplies a copy of $3$ and lies at or below $H$.

## Exact replay

~~~sh
python3 - <<'PY'
def valuation(n, p):
    result = 0
    while n % p == 0:
        n //= p
        result += 1
    return result

expected = {
    2: (2, 3, 2), 5: (3, 5, 2), 8: (1, 1, 2), 11: (5, 9, 2),
    14: (6, 11, 2), 17: (4, 7, 2), 20: (1, 1, 1), 23: (2, 3, 1),
}
for residue, answer in expected.items():
    bits, copies_left = 13, 3
    lift = (residue - 1) * pow(2**bits, -1, 27) % 27
    row = 1 + 2**bits * lift
    for step in range(7):
        c = valuation(row + 1, 2)
        j = min(valuation(row + 1, 3), copies_left)
        assert 1 <= c <= 4 and c < bits
        if j == copies_left:
            break
        bits -= c
        copies_left -= j
        row = (row + 1) // (2**c * 3**j)
    else:
        raise AssertionError(residue)
    assert (step, 13 - bits, 3 - copies_left) == answer
    print(residue, *answer)
H = 3 * 2**81
thresholds = {residue: H * 2**cost * 3**copies
              for residue, (_, cost, copies) in expected.items()}
assert max(thresholds.values()) == 27 * 2**92 < 2**97 + 1
assert thresholds[8] == 27 * 2**82 and thresholds[20] == 9 * 2**82

def small_seed_hits(stages, residue_bounds):
    sieve_primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59)
    hits = []
    for t in stages:
        stride = 2**(t + 2)
        assert stride > max(sieve_primes)
        count = (max(residue_bounds.values()) - 1) // stride
        allowed = bytearray(b'\x01') * (count + 1)
        for prime in sieve_primes:
            first = -pow(stride, -1, prime) % prime
            if first <= count:
                allowed[first::prime] = b'\x00' * ((count - first) // prime + 1)
        inverse = pow(stride, -1, 27)
        for residue, bound in residue_bounds.items():
            first = ((residue - 1) * inverse - 1) % 27 + 1
            for j in range(first, (bound - 1) // stride + 1, 27):
                if allowed[j]:
                    q = 1 + j * stride
                    if pow(2, 2**t, q) == q - 1:
                        hits.append((t, residue, q))
    return hits

assert small_seed_hits(range(70, 95), thresholds) == [
    (71, 17, 6450752615599935361908737),
    (73, 14, 188894659314785808547841),
]
assert not small_seed_hits(range(63, 70), {r: thresholds[r] for r in (8, 20)})
print('Checked all general and immediate-fork height exceptions.')
PY
~~~
