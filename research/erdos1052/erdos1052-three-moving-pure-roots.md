# Three moving pure roots at a fixed odd seed

Fix an odd positive integer \(D\) and three positive odd anchors. There
are only finitely many solutions of
\[
D P_1P_2P_3=2^a+1,\qquad a\ge1,
\]
where each \(P_i\) is the endpoint of a prime path from its fixed anchor.
A path is pure if all edges are \(p\mapsto 2^u p-1\) for integral
\(u\ge1\), with every vertex after its anchor prime. Empty paths at
prime anchors and repeated anchors or roots are allowed.

In any infinite family, after taking a subsequence and relabelling the
paths, \(a=bm\) with \(b\) a fixed power of two and \(m\) an unbounded
odd prime. There are two possibilities.

- All three roots tend to infinity and \(D=2^b+1\).
- One root \(R\) is fixed, the other two tend to infinity, and
  \(DR=2^b+1\). The problem reduces to a two-root seed with fixed
  multiplier \(DR\).

The [two-root theorem for odd anchors](erdos1052-fixed-seed-odd-anchors.md)
excludes the second case for every fixed \(D\) and fixed \(R\).
Consequently the three-root unit seed \(D=1\) has only finitely
many solutions. The
argument below also proves finiteness for \(D=3\).

The remaining possible infinite families have all three roots
growing, \(D=2^b+1\) with \(b\ge2\) a power of two, and
\(a=bm\) with \(m\) an unbounded odd prime. Each root then has
order \(2bm\) for the base \(2\). For the first such case
\(D=5\), the [sparse-shift certificate](erdos1052-three-root-sparse-shifts.md)
requires at least nine edges in each path. The all-growing
Fermat cases with \(D\ge5\) are the remaining cases of this reduction.
The [three-root periodic certificate](erdos1052-three-root-uniform.md)
excludes all fixed power-of-two \(b\ge128\). The
[coupled residue certificate](erdos1052-three-root-coupled.md) excludes
\(b=2,4,8,16,32,64\), completing the proof. A fixed number of reverse
bits never reaches the anchor on a growing path, so that certificate
applies to arbitrary odd anchors.

The elementary factorisation proof in the next two sections is
written for prime anchors. For arbitrary odd anchors use the
[charged layer count](erdos1052-charged-layer-count.md) with every
odd step multiplier one. If \(D=1\), an odd seed exponent gives a
bounded root 3. At an even seed exponent, a root \(2\bmod3\) is
\(1\bmod4\), so its last step is unit and its predecessor is the
prime 3 or the fixed original anchor. That root is again bounded.

## A pure endpoint cannot approach an odd-scaled power of two

Fix an odd prime anchor \(x\) and an odd integer \(E\ge1\). There is no
sequence of pure prime endpoints \(P\) and integers \(j\to\infty\)
satisfying
\[
\frac{E P}{2^j}\longrightarrow1.
\]
To see this, write \(P=2^S(x-V/2^S)\), where \(S\) is the total cost
and \(V\) is the shift. The shift has markers at all proper reverse
cumulative costs, including zero. Since \(x-1<P/2^S<x\) on a
nonempty path, the integer \(j-S\) is bounded. After passing to a
subsequence take \(j-S=c\) fixed. Then
\[
\frac{V}{2^S}\longrightarrow z=x-\frac{2^c}{E},
\qquad 0\le z\le1.
\]

If \(E>1\), this limit is a nondyadic rational. For every fixed length,
the binary prefixes of \(V/2^S\) eventually agree with the corresponding
prefix of \(z\). Read from the binary point, the one-bits of \(V/2^S\)
record the forward cumulative costs. Thus the eventually periodic
binary expansion of \(z\) gives an infinite pure prime path from \(x\),
with eventually periodic costs. One period of costs composes to an
affine map of slope a power of \(2\). At a prime vertex \(p\) on the
periodic part the map is a permutation modulo \(p\), so some iterate
gives a larger multiple of \(p\), a contradiction.

If \(E=1\), the interval \([x-1,x]\) can contain the power of two
\(2^c\) only at \(x-1\), since \(x>2\) is odd. Hence \(z=1\).
The shifts lie strictly below \(1\), so their initial strings of
ones are arbitrarily long. This gives arbitrarily many initial
unit edges from \(x\), impossible because \(2^j(x-1)+1\) at
\(j=\operatorname{ord}_x(2)\) is a larger multiple of \(x\).
This also proves the bounded-factor assertion used below: fixing
two roots in the three-root problem fixes \(E\), precluding an
unbounded third root in \(E P=2^a+1\).

## Factoring the exponent

The same factorisation bound works for any fixed number \(k\ge1\)
of endpoints of pure paths from fixed odd prime anchors. Write
\(a=bm\) with \(b\) a power of two and \(m\) odd. For all but
finitely many solutions of \(D\prod_{i=1}^{k}P_i=2^a+1\),
\[
\Omega(m)\le \lfloor k/2\rfloor ,
\]
where \(\Omega\) counts prime factors with multiplicity.

In fact, put \(s=\lfloor k/2\rfloor+1\) and suppose infinitely
many solutions have \(\Omega(m)\ge s\). Choose \(d_1\) to be the
product of the largest \(\Omega(m)-s+1\) prime copies of \(m\),
and successively multiply by one of the \(s-1\) remaining copies
to get \(d_1\mid d_2\mid\cdots\mid d_s=m\). The choice of largest
copies gives \(d_1\ge m^{1/s}\), since their mean logarithm is
at least \((\log m)/\Omega(m)\). As \(a=bm\to\infty\), we have
\(bd_1\to\infty\). The \(s\) integer factors
\[
  2^{bd_1}+1,\qquad
  \frac{2^{bd_i}+1}{2^{bd_{i-1}}+1}\quad(2\le i\le s)
\]
of \(2^a+1\) are asymptotic to \(2^{bd_1}\) and
\(2^{b(d_i-d_{i-1})}\), respectively. Each tends to infinity:
all exponent differences are at least \(bd_1\). So each factor
exceeds \(D\) eventually and must take at least one of the
\(k\) endpoint prime copies after allocating prime multiplicities
from \(D\). Since \(2s>k\), one factor takes a single copy and
equals \(E P_i\) for some \(E\mid D\) and some \(i\). Hold \(E,i\)
fixed on a subsequence. That factor's asymptotic to a power of
two contradicts the preceding endpoint obstruction.

For \(k=3\), this leaves \(m=1\) or an odd prime. In the latter
case, if \(b\) grew unbounded, the divisor \(2^b+1\) and its
cofactor would again be two growing factors, each asymptotic to
a power of two. One would take a single copy, the same
contradiction. Thus for \(m>1\), pass to fixed \(b\) and
unbounded odd prime \(m\).

Put \(F=2^b+1\) and let \(B\) be the product of those root copies
whose primes divide \(F\). Only finitely many \(B\) are possible.
Each other root has order \(2bm\) for the base \(2\): its order
has 2-part \(2b\), and order \(2b\) would make it divide \(F\).
Those roots are \(1\bmod m\), giving
\[
DB\equiv 2^{bm}+1\equiv F\pmod m.
\]
Since \(DB\) and \(F\) are bounded, \(DB=F\) for sufficiently large
\(m\). The product \(B\) can include at most one root copy in an
infinite family, since two fixed roots force the third to be
bounded. This gives the two asserted cases.

It remains to exclude an unbounded sequence with \(m=1\) and
\(a=b\to\infty\). If \(D>1\), any prime divisor of \(D\) would have
order \(2b\), fixing \(b\). If \(D=1\), every root has order \(2b\)
and is therefore \(1\bmod4\) for large \(b\). All roots grow and
their paths end with a unit edge, since a final edge of cost at least
two gives a root \(3\bmod4\). A unit edge reaching \(2\bmod3\) must
start at the prime \(3\), giving the fixed root \(5\). Thus every
growing root is \(1\bmod3\), contradicting
\(P_1P_2P_3=2^b+1\equiv2\bmod3\).

## The case \(D=3\)

Here the exponent classification forces all three roots to grow and
\(a\) to be an unbounded odd prime. Indeed \(3\mid2^a+1\) forces
\(a\) odd, hence \(b=1\) and \(F=D\). A prime \(7\bmod8\) cannot
divide \(2^a+1\), since \(2\) has odd order at such a prime.
Therefore each path ends at cost one or two. Reducing the seed
modulo \(4\) shows an odd number of roots are \(3\bmod4\), so
an odd number of paths end at cost two. For a growing root ending
at cost two, the preceding prime must be \(2\bmod3\), since otherwise
the root would be a larger multiple of 3 unless the preceding prime
is 3 itself, which bounds the root. The predecessor of that preceding
prime is divisible by 3. It is therefore the prime 3, at which we
reroot the path, or the fixed original anchor. The resulting path has
precisely two steps \((u,2)\). Any one-edge path of cost two has bounded
root.

Write \(V_i\) for the shift along path \(i\) of total cost \(S_i\).
The seed implies
\[
3V_1V_2V_3\equiv-1\pmod{2^{\min_i S_i}}.
\]
Each cost-two ending has shift \(1+2^2=5\). Three such endings
would force \(3\cdot5^3+1=376\) to be divisible by unbounded powers
of two, which is impossible. Exactly one such ending leaves a
pair of shifts \(V,W\) from unit-ending paths satisfying
\[
15 V W\equiv-1\pmod{2^{\min_i S_i}}.
\]
They both have ones at positions \(0,1\).

The following certificate excludes this pair at 14 bits. For each
shift it keeps the last marker and the possible residues modulo
\(3\) and \(5\) of its vertex. Whenever the next bit is a marker
at gap \(g\), the preceding vertex residue is \((r+1)2^{-g}\).
Vertices at a fixed reverse cumulative cost all grow with the
root, so the possible residues exclude zero. At each bit test
the shift congruence to the available precision.

```python
from itertools import product


PRIMES = (3, 5)


def extend(path, position, bit):
    value, last_marker, choices = path
    if bit == 0:
        return path
    gap = position - last_marker
    earlier = tuple(
        {(residue + 1) * pow(2, -gap, prime) % prime for residue in mask} - {0}
        for prime, mask in zip(PRIMES, choices)
    )
    if all(earlier):
        return value | (1 << position), position, earlier
    return None


initial = extend(
    (1, 0, tuple(set(range(1, prime)) for prime in PRIMES)), 1, 1
)
pairs = [(initial, initial)]
counts = [len(pairs)]
for position in range(2, 14):
    extended = []
    for left, right in pairs:
        for i, j in product((0, 1), repeat=2):
            new_left = extend(left, position, i)
            new_right = extend(right, position, j)
            if new_left and new_right:
                if (15 * new_left[0] * new_right[0] + 1) % (1 << (position + 1)) == 0:
                    extended.append((new_left, new_right))
    pairs = extended
    counts.append(len(pairs))
assert counts == [1, 2, 4, 6, 9, 11, 9, 8, 6, 4, 4, 4, 0]
```

The empty last level contradicts the existence of the two remaining
growing shifts. This proves finiteness for \(D=3\) with arbitrary fixed
odd prime anchors. For the two-root reductions, see the
[uniform two-root theorem](erdos1052-fixed-seed-uniform.md).
