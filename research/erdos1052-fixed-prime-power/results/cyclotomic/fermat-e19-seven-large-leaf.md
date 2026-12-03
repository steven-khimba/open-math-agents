# The seventh leaf in the pure \(3^{19}\) Fermat packet

For an exactly seven-leaf packet at height \(t\ge50\),
the [six-leaf gap](fermat-e19-six-leaves.md) gives
\(p_7\le2^{82}\). If \(p_7>2^{61}\), it is necessarily
charged. The only possible neutral leaf exponents in
this range are \(67,71,73,79\), and their Mersenne
numbers have proper divisors \(193707721,228479,439,2687\)
respectively.

Delete the whole upward path of \(p_7\). The lost gain
is at most \(3R/[2(p_7-1)]\), where \(R=4782969/4194304\).
The retained six-leaf support lies in the bit-60
interval since \(3R/2<2\) and its original deficit
was less than \(2^{-128}\). Through \(3\cdot10^{18}\)
the retained support spends at most 12 units of charge.
The charged terminal, which is not a leaf, lies above
the cutoff. The removed leaf supplies a separate unit,
whether it lies below or above the cutoff.

The six-leaf frontier already generated for \(3^{19}\)
contains the projected support. To check the leaf bounds,
work in the genuine seven-leaf forest. If \(p_5>2^{44}\),
deleting its path and the two later ones loses at most
\(6R/2^{44}\), putting the retained four-leaf support
in the bit-41 gap. If \(p_6>2^{62}\), delete its path
and the path from \(p_7\). The general cap on the first
path and the charged cap on the second give loss at most
\(7R/(2\cdot2^{62})\). With the original deficit this is
strictly below \(2^{-60}\), putting the retained five-leaf
support in the bit-60 gap. Thus the original fifth and
sixth leaves satisfy the six-leaf frontier bounds.
All leaf-cap tests for the six-leaf frontier use only
\(R-2^{-60}\) as the lower gain target.

## Result

The cap-12 replay visits 9,146,207 states and leaves four
endpoints. The exact first-supplier band test closes
all four in five states. The maximum terminal floor
required is \(10679675283127973605\). The modular
terminal-floor scan excludes every candidate through
that bound, so the charge cap 12 applies through the
entire band replay. Therefore for an exactly seven-leaf
packet \(p_7\le 2^{61}\).
The [rank and charge projections](fermat-e19-seven-charge-projections.md) further restrict these packets.
[Continuation](fermat-e19-six-cap12-gap60.out),
[band output](fermat-e19-six-cap12-seed-band.out)

## Replay

Regenerate the \(3^{19}\) frontier as in the
[six-leaf replay](fermat-e19-six-leaves.md), then run its
GMP continuation with bit 60 and cap 12 over all
checkpoints. The following three ranges give the same
enumeration in parallel.

    "$replay/continue" "$replay/frontier" 3000000000000000000 60 0 3000 4611686018427387904 12 19
    "$replay/continue" "$replay/frontier" 3000000000000000000 60 3000 8000 4611686018427387904 12 19
    "$replay/continue" "$replay/frontier" 3000000000000000000 60 8000 25949 4611686018427387904 12 19

Pass the concatenated continuation output to the band
test and verify the terminal floor as follows.

    python3 check_fermat_e13_six_seed_band.py cap12.out 60 19 3000000000000000000
    python3 check_fermat_e19_five_terminal_floor.py 10679675283127973605
