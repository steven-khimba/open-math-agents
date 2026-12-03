# The seven-leaf exclusion for pure \(3^{19}\) Fermat packets

If \(a=2^t\) with \(t\ge50\), a pure Fermat packet with
repeated part \(3^{19}\) has at least eight ordinary leaves.
Its eighth smallest leaf is at most \(2^{133}\). If there
are exactly eight leaves, the eighth is at most \(2^{130}\).

Use the fixed core, gain \(R=4782969/4194304\), and earlier
exclusion of at most six leaves from the
[six-leaf replay](fermat-e19-six-leaves.md). The bound on
the seventh leaf and the rank and charge projections give
the initial seven-leaf envelope and the verified tuple
exclusions used here.
[Seventh-leaf bound](fermat-e19-seven-large-leaf.md),
[rank and charge projections](fermat-e19-seven-charge-projections.md),
[M61 annulus](fermat-e19-m61-annulus.md)

## Coverage of the finite replay

The original bit-82 frontier through 4000 contains 38985
rows and 634154 pending alternatives. Its bit-120 exact
continuation was run in four ranges. The ranges
\([0,5000)\), \([12500,24000)\) and \([24000,38985)\)
completed in full. The run from row 5000 processed rows
through 6518 before we replaced the remaining rows by a
smaller search. The archived continuation records an
endpoint from row 6519, establishing completion of the
earlier rows in that sequential run. Only its endpoints
strictly below row 6519 are used in the verification.

All original rows in \([6519,12500)\) are covered by
filtering each pending option against the residual
seven-leaf tuples. This uses the verified charge and rank
cuts, the closed branches \((17,53,71)\) and \((17,47,71)\),
and the first two M61 annulus exclusions for the remaining
triplet. The other M61 annulus exclusions are optional for
this replay. Filtering leaves 4336 rows and 76997 pending
alternatives, and these all ran through the same cutoff
\(3\cdot10^{18}\).

| Stage | Range | Numerical endpoints |
| --- | ---: | ---: |
| Original | \([0,5000)\) | 340 |
| Original | \([5000,6519)\) | 737 |
| Original | \([12500,24000)\) | 121 |
| Original | \([24000,38985)\) | 33 |
| Filtered | \([0,650)\) | 175 |
| Filtered | \([650,1650)\) | 9 |
| Filtered | \([1650,2900)\) | 15 |
| Filtered | \([2900,4336)\) | 17 |

All 1447 endpoints close in the exact first-supplier band
test, using 1940 states. The maximum terminal floor is
\(17068160813017584811138\). The global modular scan proves
the charged terminal is above this floor for every
\(t\ge50\). The only surviving candidate in the direct
scan is the height-58 value \(219055085875300925441\).
Its shift requires 139, which would reuse the fixed-core
primes 5 and 7. The pure numerical band test yields the
same closure, using the globally verified charge cap
through the entire band range.
[Original continuations](fermat-e19-seven-raw-stages.out),
[filtered continuations](fermat-e19-seven-filtered-stages.out),
[local band output](fermat-e19-seven-final-band.out),
[global terminal scan](fermat-e19-seven-final-terminal-floor.out)

## The eighth leaf

The replay also applies to a downward subforest of a
genuine packet that retains exactly seven leaves and has
gain at least \(R-2^{-128}\). In every rank projection,
charge still refers to the same original shifts, and the
reserved original charged terminal is distinct from the
leaves. Use the globally verified terminal floor for the
numerical band test. In the M61 argument, if deleting paths
has left M61 without a parent, its upward path consists
only of itself and already satisfies the annulus bound.
Otherwise the first parent on a charged path is either
a genuine terminal satisfying the Fermat congruence, or
an original nonterminal that spends a charge distinct from
the reserved terminal. Thus the same parent and annulus
bounds apply.

If the eighth leaf exceeds \(2^{133}\), delete the union
of the upward paths of the eighth and every later leaf.
By the residue path caps, this loses gain at most
\(R(14\cdot3/2+77/30)/(p_8-1)<27/2^{133}\).
The original Fermat deficit is less than \(2^{-131}\),
so the retained seven-leaf gain lies above \(R-2^{-128}\),
a contradiction. When there are exactly eight leaves,
a single path costs at most \(2R/(p_8-1)\), yielding the
bound \(p_8\le2^{130}\).
[Residue path caps](residue-path-gain-caps.md)

## Replay

From this directory, compile the current continuation and
generate both envelopes as in the
[rank replay](fermat-e19-seven-charge-projections.md).
Generate the original and filtered frontiers with

    python3 check_fermat_e13_seven_interval_frontier.py 4000 82 "$replay/envelope" core=19 > "$replay/full-frontier"
    python3 filter_fermat_e19_frontier.py "$replay/residual-tuples.txt" "$replay/full-frontier" 6519 12500 > "$replay/filtered-frontier"

Run the four original ranges and the four filtered ranges in
the table. For each range, set `first` and `stop` to its
endpoints, and `frontier` to the corresponding frontier file.

    "$replay/continue" "$frontier" 3000000000000000000 120 "$first" "$stop" 2305843009213693952 13 19

The C++ stages normally exit with status 1 when they have
endpoints for the band test. Concatenate the completed original
ranges and the filtered ranges before running the band test.
Both the local and global band variants can check the same
concatenated output.

    python3 check_fermat_e13_seven_seed_local_band.py "$replay/stages" 120 3000000000000000000 19
    python3 check_fermat_e13_six_seed_band.py "$replay/stages" 120 19 3000000000000000000
    python3 check_fermat_e19_five_terminal_floor.py 17068160813017584811138
