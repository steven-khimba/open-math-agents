# Exactly six leaves in the \(3^{19}\) Fermat packet

For the pure Fermat branch with repeated part \(3^{19}\)
at \(a=2^t\) and \(t\ge50\), the bit-80 exclusion below
forces at least seven ordinary leaves. The seventh
is at most \(2^{85}\), or at most \(2^{82}\) if there
are exactly seven leaves. The [charge-12 projection](fermat-e19-seven-large-leaf.md) further improves the latter bound to \(2^{61}\).

Use the fixed core, gain \(R=4782969/4194304\), and
13-unit leaf-charge cap from the
[five-leaf gap](fermat-e19-five-leaves.md). A genuine
packet at height \(t\ge50\) has gain in \([R-2^{-128},R)\).
The earlier bit-41 exclusion of at most four leaves and
the bit-60 exclusion of at most five leaves bound the
largest leaves of any exactly six-leaf packet.

- If \(p_5>2^{44}\), deleting the paths from the fifth
  and sixth leaves loses at most \(4R/(p_5-1)\) of the
  gain. The resulting four-leaf support lies in the
  bit-41 gap.
- If \(p_6>2^{62}\), deleting its path loses at most
  \(2R/(p_6-1)\), leaving the remaining five-leaf support
  in the bit-60 gap.

List leaves \(2^b3^j-1\) through those two bounds.
The first four use the residue path caps from the
[five-leaf gap](fermat-e19-five-leaves.md). Testing the six
depth-six path caps against \(R-2^{-60}\) leaves 2547
tuples. Among these tuples the largest fifth and sixth
leaves are \(16698832846847\) and \(2462343096264818687\).

The frontier through 4000 gives 25949 checkpoints
with 124083 pending alternatives. By the order of 2
and an exact scan of the terminal's possible residue
class, there is no charged terminal through \(3\cdot10^{18}\)
for heights \(t\ge50\). Thus at most 13 units of charge
are spent up to this bound. This initial cutoff is above
every pending leaf.

The exact continuation excludes the bit-80 interval
except for 37 endpoints at this cutoff after visiting 34,913,444
states. The local
first-supplier test excludes every endpoint in 42 band
states. It checks the charged terminal congruence
only on candidates in the individual band, including
the extra charge that a terminal there would require.

An independent check uses the largest band endpoint,
\(1012255657863975445903\), as a global terminal floor.
Only \(219055085875300925441\) survives the direct
Fermat congruence and fixed-core shift tests, at height
58. Its shift requires 139, whose shift in turn
requires 5 and 7, already supplied in the fixed core.
This excludes the candidate. The same 37 endpoints
also close using the numerical first-supplier test
with 13 units of charge up to the global floor.
[Full continuation](fermat-e19-six-bit80.out),
[local band output](fermat-e19-six-local-band.out),
[global terminal scan](fermat-e19-six-terminal-floor.out)

## The seventh leaf

These replays exclude the bit-80 gain interval for
downward-closed ordinary forests with at most six leaves
that avoid the fixed core, use at most 13 leaf charge,
and use at most 13 charge up to the global floor.
The same proofs of the fifth- and sixth-leaf bounds
apply to such a forest, since its initial deficit is at
most \(2^{-80}\). The charge bounds persist under
deleting whole upward paths.

If \(p_7>2^{85}\), keep the first six leaves and delete
the union of the upward paths of the later leaves.
The gain loss is at most \(R(14\cdot3/2+77/30)/(p_7-1)\)
by the charged and neutral path caps. The numerator is
less than 27, so the resulting forest lies in the excluded
bit-80 interval. For exactly seven leaves the loss is at
most \(2R/(p_7-1)\), yielding \(p_7\le2^{82}\).
[Path caps](residue-path-gain-caps.md)

## Replay

Run from this directory. The continuation exit code
is 1 when it leaves endpoints for the last stage.

    replay=$(mktemp -d)
    python3 check_fermat_e19_five_terminal_floor.py 3000000000000000000
    python3 check_fermat_e19_six_envelope.py > "$replay/tuples"
    python3 check_fermat_e13_six_frontier.py 4000 60 "$replay/tuples" write 19 > "$replay/frontier"
    gmp_dir=$(brew --prefix gmp)
    c++ -O3 -std=c++17 -I"$gmp_dir/include" -L"$gmp_dir/lib" check_fermat_e13_six_continue.cpp -lgmpxx -lgmp -o "$replay/continue"
    "$replay/continue" "$replay/frontier" 3000000000000000000 80 0 25949 4611686018427387904 13 19 > "$replay/stage1"
    python3 check_fermat_e13_seven_seed_local_band.py "$replay/stage1" 80 3000000000000000000 19
    python3 check_fermat_e13_six_seed_band.py "$replay/stage1" 80 19 3000000000000000000
    python3 check_fermat_e19_five_terminal_floor.py 1012255657863975445903
