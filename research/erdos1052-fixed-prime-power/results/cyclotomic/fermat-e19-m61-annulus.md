# Removing the M61 path in the exactly-seven \(3^{19}\) branch

Let \(P=2^{61}-1\) be the seventh leaf of a pure \(3^{19}\)
Fermat packet at height \(t\ge50\). The rank and charge
cuts leave 381 such tuples after closing the triplet
\((17,53,71)\). There are 328 for \((17,47,53)\) and 53
for \((17,47,71)\).
[Rank and charge cuts](fermat-e19-seven-charge-projections.md)

The prime \(P\) cannot be terminal because it is 7 modulo 8.
Its first parent is \(mP-1\) for an even integer \(m\).
For \(m<18\) every candidate either is composite or would
demand a fixed-core prime. If the upward path from \(P\)
contained a charged nonterminal or had a terminal of charge
at least two, deleting the path would leave charge at most
12 through the verified [six-leaf terminal floor](fermat-e19-seven-large-leaf.md).
In the nonterminal case, reserve one additional terminal unit
above the floor, unless that unit also leaves with the path.
In the terminal case, the two deleted units already suffice.
The deleted gain loss is at most
\[
  R\left(\frac1P+\frac{2}{18P-2}\right),
\]
where \(R=4782969/4194304\). Adding the original deficit
below \(2^{-128}\) gives less than \(2^{-60}\). The
charge-12 six-leaf gap excludes both cases.

Every nonterminal on the path is therefore neutral. A
charged first parent would have to be terminal. From
\(mP-1\equiv1\bmod 2^{52}\) it would follow that
\(m\equiv-2\bmod 2^{52}\), since \(P\equiv-1\bmod2^{52}\).
For all smaller multipliers, only neutral candidates need
be considered. Factoring \(m\), checking the forced sibling
closures and applying compositeness tests gives the first
possible multiplier \(4352=2^8\cdot17\) in both triplets.
[Exact parent replay](check_fermat_e13_m61_neutral_path.py)

Removing the path also removes the known factor
\((P+1)/P\). The retained six-leaf gain lies in \([L,U)\),
where
\[
 U=R\frac{P}{P+1},\qquad
 L=U-2^{-128}-\frac{2R}{4352P-2}.
\]
This interval lies above \(R-2^{-60}\), so an existing
six-leaf frontier at bit 60 contains every possible retained
support. Restrict its pending alternatives to the relevant
six-leaf tuples and use \(L,U\) as exact rational bounds.

For \((17,47,53)\) this closes the two highest sixth-leaf
levels \(79164837199871\) and \(26388279066623\). The ten
tuples yield 1490 checkpoints with 2462 pending alternatives.
The exact continuation visits 404863 states with zero
endpoints. Thus when \(p_7=P\), this triplet has
\(p_6\le7421703487487\).

The same annulus excludes the six intermediate levels above
\(2^{31}-1\). These give 52 more tuples, 3261 checkpoints and
9019 pending alternatives. The continuation visits 591380
states with zero endpoints. Thus \(p_7=P\) forces
\(p_6\le2^{31}-1\) in the remaining triplet.
[Intermediate levels](fermat-e19-m61-above-m31.out)

For \((17,47,71)\) the analogous two levels give 242
checkpoints and 9549 states with zero endpoints. The
full branch also closes by the separate seven-leaf replay.
[First triplet output](fermat-e19-m61-top-53.out),
[second triplet output](fermat-e19-m61-top-71.out)

## Replay

From this directory, generate the residual seven-leaf
tuples and the bit-60 six-leaf frontier as in the
[rank replay](fermat-e19-seven-charge-projections.md) and
[six-leaf replay](fermat-e19-six-leaves.md). Use the current
six-leaf continuation binary, which accepts optional exact
upper and lower rational bounds after the core profile.

    python3 check_fermat_e13_m61_neutral_path.py "$replay/residual-tuples.txt" 19
    python3 check_fermat_e19_m61_annulus.py "$replay/residual-tuples.txt" "$replay/six-frontier" "$replay/bounds" 53 > "$replay/annulus-frontier"
    upper=$(sed -n '1p' "$replay/bounds")
    lower=$(sed -n '2p' "$replay/bounds")
    "$replay/continue" "$replay/annulus-frontier" 3000000000000000000 120 0 1490 79164837199871 13 19 "$upper" "$lower"

Use 71 and 242 in the last two commands for the second triplet.

For the intermediate levels, pass `--above-m31` after
the argument 53 to the frontier script and use 3261
in place of 1490 in the continuation.
