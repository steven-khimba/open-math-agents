# A sparse-shift exclusion for three pure roots at odd seed five

Fix three odd prime anchors. In an unbounded family of solutions
\[
5P_1P_2P_3=2^a+1
\]
with each root reached by a pure prime path from its anchor,
each of the three paths must eventually have at least nine edges.
This excludes paths of bounded length at most eight even when their
individual costs are unbounded.

The [three-root exponent classification](erdos1052-three-moving-pure-roots.md)
shows that all three roots grow, \(a=2m\) with \(m\) an odd prime,
and their orders for the base \(2\) are \(4m\), after finitely many
exceptions in an unbounded family. In particular every root is
\(1\bmod4\) and its last edge has cost one. A path with total cost
\(S_i\) has shift \(V_i\) given by \(P_i=2^{S_i}x_i-V_i\).
The one-bits of \(V_i\) occur at its proper reverse cumulative
costs, including zero, so their number equals the number of edges.
The ending cost one gives the two initial bits \(0,1\).
The seed gives
\[
5 V_1V_2V_3\equiv-1\pmod{2^{\min_i S_i}}.
\]
All three costs tend to infinity.

Designate one path. For a finite prefix of its shift with value \(v\),
first seek a precision \(N\) that rejects the pair of other shifts
under
\[
5v V_2V_3\equiv-1\pmod{2^N}.
\]
The two-shift recursion uses the available residues modulo all odd
primes through \(47\). If its search returns no pair, the designated
shift cannot have value \(v\bmod2^N\). Thus it must have another
one-bit before position \(N\). Enumerate these possible next bit
positions and carry along their residue masks too.

At a one-bit a gap \(g\) replaces each possible prime residue \(r\)
by \((r+1)2^{-g}\). Remove residue zero at each transition. This is
valid for any fixed precision in a sufficiently large member of the
family, since the earlier vertex is at least the root divided by
\(2^k\) at reverse cumulative cost \(k\). The initial masks at
position zero allow all nonzero residues, and the known unit
edge updates them at position one. At any later bit the odd shift
product fixes the exclusive-or of the pair's new bits. The two
assignments with that exclusive-or cover all possibilities.

Start the designated path at value \(3\), with markers \(0,1\).
If all its shifts with two through eight markers are rejected,
it must have a ninth marker. The backtracking only branches when
an additional marker is required; it need not build the full set
of three joint shift words. The following self-contained Python
certificate checks the successive counts and the largest
precision used. Each iteration has fixed finite bounds.

```python
from functools import cache


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
EXPECTED = (
    (1, 14), (12, 30), (50, 40), (105, 110),
    (388, 118), (1171, 125), (2801, 137),
)


@cache
def preceding(masks, gap):
    result = []
    for prime, choices in zip(PRIMES, masks, strict=True):
        inverse = pow(2, -gap, prime)
        possible = frozenset((r + 1) * inverse % prime for r in choices) - {0}
        if not possible:
            return None
        result.append(possible)
    return tuple(result)


initial_masks = tuple(frozenset(range(1, prime)) for prime in PRIMES)
initial = (3, 1, preceding(initial_masks, 1))


def first_rejection(designated_value):
    seed = 5 * designated_value
    pairs = [(initial, initial)]
    for bit in range(2, 137):
        extended = []
        for (lv, lj, lm), (rv, rj, rm) in pairs:
            toggle = ((seed * lv * rv + 1) >> bit) & 1
            for left_bit in (0, 1):
                right_bit = left_bit ^ toggle
                left_mask = preceding(lm, bit - lj) if left_bit else lm
                right_mask = preceding(rm, bit - rj) if right_bit else rm
                if left_mask is not None and right_mask is not None:
                    extended.append((
                        (lv + (left_bit << bit), bit if left_bit else lj, left_mask),
                        (rv + (right_bit << bit), bit if right_bit else rj, right_mask),
                    ))
        pairs = extended
        if not pairs:
            return bit + 1
    raise AssertionError(f"Unrejected designated value: {designated_value}")


designated = [initial]
for count, (expected_size, expected_depth) in enumerate(EXPECTED, start=2):
    assert len(designated) == expected_size
    extensions = []
    deepest = 0
    for value, marker, masks in designated:
        depth = first_rejection(value)
        deepest = max(deepest, depth)
        if count == 8:
            continue
        for bit in range(marker + 1, depth):
            next_masks = preceding(masks, bit - marker)
            if next_masks is not None:
                extensions.append((value | (1 << bit), bit, next_masks))
    assert deepest == expected_depth
    designated = extensions
```

The integer \(a\), the anchors and the individual costs do not appear
in the finite search beyond the ones and residue conditions proved
above. The exclusion leaves the case of three paths with at least
nine edges open.
