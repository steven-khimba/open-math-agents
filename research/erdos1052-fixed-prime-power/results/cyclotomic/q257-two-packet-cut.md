# The two-packet cutoff closes the exceptional 257 height

Let \(q=257\), \(a=8m\) with \(m\) odd, and let
\(\nu=v_{257}(2^a+1)\). An H2 witness is impossible when
\(u=w+\nu\le180\), where \(w\) is the binary charge spent by
ordinary shifts. The [even-valuation argument](q257-binary-seed-height.md)
already closes even \(\nu\). The exact joint cut below closes
**every odd-valuation lane through 180**, including \(u=44\).

## The gains and the packet containing 5

For odd \(\nu\), ordinary \(5\) supplies ordinary \(3\) internally,
and all other ordinary labels aside from \(3\) are \(1\bmod3\).
The [inherited core exclusions](internal-three-supplier.md#inherited-core-roots-restrict-the-height-of-e)
give \(2^{10}\mid e\). The [odd multiplier exclusions](q257-odd-seed-multiplier-paths.out)
rule out divisibility of \(m\) by \(3,5,7,11\); the separate \(a=8\)
test rules out \(m=1\). Thus \(a\ge104\) and \(e\ge1024\).

Put \(D=\lfloor\log_2(257^u)\rfloor\), \(R=257^u/2^D\), and
\(T=2/R\). The binary gain is \(R/(1+2^{-a})\), the core gain
is \(T/(1+257^{-e})\), the binary charge is at most \(u-1\),
and the core dyadic span is at most \(D\). The packet containing
both \(3\) and \(5\) has gain at least \(8/5\), so its target
ceiling must be at least \(8/5\). At most one of \(R,T\) can
meet this condition. It fixes the owner of the subtree containing
\(5\) without using the earlier allocation replay.

## Packing the two finite cuts together

For a numerical cutoff \(Y=2^B\), generate every possible
subtree rooted at a prime at most \(Y\). Allow \(3,5\), then only
positive-residue odd primes other than \(257\). Recursively
factor each \(p+1\) and reject any subtree with a missing
ordinary child or two children sharing a leaf. Sharing an
ordinary descendant would force sharing one of its descendant
leaves, so the leaf mask suffices to detect duplicate supply.
Store the subtree gain \(2^S257^J/p\), its local span \(S\),
charge \(J\), and mask of leaves.

Start by choosing a subtree containing \(5\), which already
contains \(3\), and assigning it to the required owner. Every
other component either uses or skips the least available leaf.
Assign each chosen root to one side with its own budget and
remove its mask from the leaves available to **both** sides.
To prune, bound each side separately by the exact maximum
gain obtainable with its remaining budget and leaf mask, ignoring
competition from the other side. This only enlarges the bound.
All comparisons are rational. No bound on the number, depth or
shape of components above the cutoff is needed.

## Bounds beyond the cut

As in the [complete numerical-cut replay](complete-isolated-three-cut.md#bounding-the-part-above-the-cut),
cover omitted vertices by paths starting at omitted leaves or
at the first omitted supplier of a cut terminal. Let \(L\)
be the number of eligible leaf labels at most \(Y\). The terminal
paths cost at most \(2L/Y\) in reciprocal sum per packet. For a
charged omitted leaf with shift \(2^b257^j\), the positive
residue condition fixes the parity of \(b\). At fixed \(j\)
sum the resulting geometric upper bound with ratio four.
Once \(2\cdot257^j\ge 2^{20}Y\), bound the entire remaining
sum by the geometric series in \(257^{-j}\). Thus the bound
allows arbitrary charge on the core side without assuming a
bound on \(e\).

In the sharper replay, charge and neutral leaf shifts are
sieved only by certified small prime divisors. For each cut
terminal \(p\), let \(M\) be the least integer with \(Mp-1>Y\)
and \(M\equiv2\pmod6\) if \(p\equiv1\pmod3\), or
\(M\equiv4\pmod6\) if \(p=5\). Any omitted supplier meets these
conditions and therefore adds at most \(2/(Mp-2)\) to the
reciprocal sum along its path. This replaces the per-terminal
generic bound \(2/Y\) in the final acceptance test, while the
search pruning still uses the looser uniform bound.

For any upper bound \(U<1\) on the omitted reciprocal sum, the
omitted gain is at most \(1/(1-U)\). Therefore the required
cut gain lies between \(R(1-U)/(1+2^{-104})\) and \(R\) on the
binary side, and between \(T(1-U)/(1+257^{-1024})\) and \(T\)
on the core side.

## Exact closure

The [replay](check_q257_two_packet_cut.py) starts independently
from all 180 charges. At \(Y=2^{18}\) there are 329 eligible
subtrees and eight leaf labels. The ordinary gain floors and
coarse joint cut leave just \(u=44\). At \(Y=2^{20}\) there
are 573 subtrees and 11 leaf labels. The sharpened terminal
and leaf estimates leave **no feasible pair of cuts** for
\(u=44\). [Exact output](q257-two-packet-cut.out)
