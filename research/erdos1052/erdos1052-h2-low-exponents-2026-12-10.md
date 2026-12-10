# H2 low exponents: verified status for `3 <= e <= 18` (2026-12-10)

This note closes the evidence gap for the low-exponent part of the H2 leaf.
The leaf assumes a unique repeated odd prime `z < 1269` whose exponent is at
least three.  The local exact cascade is replayed by

```text
python3 -B experiments/h2_cascade.py
```

The external source inspected here is Mason Hargrave's version 6 archive,
record `24734755`, file `erdos1052-v6.zip`, MD5
`ba167e3a7842dff30c00317a25669a14`.  Its definitions of
`properUnitaryDivisors` and `IsUnitaryPerfect` are textually identical to the
formal-conjectures definitions used by the upstream leaf.  The archive was
read and its lightweight certificates were replayed locally.  The full
external Lean development was not rebuilt in this stream.

## Local exact cascade

For each fixed `e`, `experiments/h2_cascade.py` considers all 204 odd primes
`3 <= z < 1269`.  It completely factors `z^e + 1`, recursively factors the
successors `p + 1`, and excludes a pair when a simple prime receives demand
greater than one or `z` receives demand greater than `e`.  It then applies
the exact fixed abundance test.  The surviving pairs are

| `e` | local cascade survivors |
|---:|:---|
| 3 | `z = 3, 7, 13` |
| 4 | `z = 3, 5, 7, 11` |
| 5 | `z = 3` |
| 6 | none |
| 7 | `z = 3` |
| 8, 9, 10 | none |
| 11 | `z = 3` |
| 12 | none |
| 13 | `z = 3` |
| 14, 15, 16, 17, 18 | none |

Thus the local cascade unconditionally excludes every low-exponent pair
except the eleven pairs in the table.  A cascade survivor is an unresolved
necessary configuration.  It is not a unitary perfect number.

## External theorems matched to the upstream shape

Every external fixed-power theorem is stated using a decomposition
`n = 2^a * z^e * m` with `m` odd, squarefree, and coprime to `z`.  The
upstream leaf states the same mathematical shape through natural-number
factorizations.  The local theorem `powerShape_of_unique_repeated` in
`erdos1052-h1-hargrave-bridge.lean` now checks this conversion for arbitrary
`e >= 2`.

### Exponent three

The archive theorem `Row6.theoremP3_unconditional` has type

```text
{z : Nat} -> z.Prime -> z != 2 -> P2.NoUPN z 3
```

where `P2.NoUPN z 3` excludes every unitary perfect decomposition
`n = 2^a * z^3 * m` with `m` odd, squarefree, and not divisible by `z`.
The archived `Row6Main.out` reports a successful build and only
`propext`, `Classical.choice`, and `Quot.sound`.  This theorem covers all
three local cascade survivors once the upstream factorization hypotheses
are converted to that decomposition.

The exact specialization `cubeShape_of_unique_repeated` takes the H2
exponent-three subset verbatim and yields `PowerShape 3 n`.  It checks under
Lean 4.33.1 with the standard three axioms.  Importing and applying
`Row6.theoremP3_unconditional`, then passing the exact upstream OMA checker,
remain outstanding.  Exponent three is externally kernel-checked and now
has a locally checked shape bridge, with upstream acceptance pending.

### Exponent four

The archive theorem `P4.theoremP4` classifies the fourth-power shape and
leaves only Wall's number, whose repeated part is `5^4`.  Its Lean theorem
takes four explicit computational hypotheses.  In the present `z < 1269`
branch the Fermat-list hypothesis serves only the discarded large-`z`
case.  Bounds for `3^4`, `5^4`, and `11^4` still supply the finite
classification.  The archived build log succeeds with the standard three
axioms.

As a direct positive control, exact integer factorization gives
`Wall = 2^18 * 3 * 5^4 * 7 * 11 * 13 * 19 * 37 * 79 * 109 * 157 * 313`.
The product of its prime-power unitary sums is exactly twice Wall, and `5`
is its unique repeated odd prime.  It therefore lies in the upstream H2
subfamily at exponent four.

I replayed all 285 structural certificates used by the P4 scan and finite
chase with the local independent verifier
`experiments/verify_h2_external_certificates.py`.  Every line passed.  I did
not rerun the large gap computations that establish the three `a` bounds.
The supported status is therefore a conditional Lean classification backed
by independently reimplemented computations, with Wall's number as the one
positive case.  This establishes finiteness of the `e = 4` subfamily at that
evidence level.

### Exponents five through eight

Hargrave version 6 reports that no unitary perfect number has a unique
repeated odd prime to exponent 5, 6, 7, or 8.  The result is labelled
computer-assisted with independent implementations and uses Lean inputs.
For the present `z < 1269` branch, the local exact cascade already closes
`e = 6` and `e = 8`.  The external gap searches close the remaining
`(3,5)` and `(3,7)` cases.

I replayed all 1,018 P5--P8 structural certificate lines with
`experiments/verify_h2_external_certificates.py`.  Every line passed.  The
local verifier reads the archive's JSON lines directly and does not import
its verifier.  These certificates cover the
small-prime scan, the finite chases, and the Fermat candidates.  They do not
rerun the two very large gap searches for `3^5` and `3^7`, so the evidence
level remains the archive's independently reimplemented computer-assisted
claim.

## Consolidated status

| Exponents | Status after combining the local and external evidence |
|:---|:---|
| `3` | unconditional archived Lean exclusion and checked local shape bridge, pending theorem integration and OMA check |
| `4` | only Wall's number, conditional on the three stated computational `a` bounds |
| `5, 7` | excluded by independently reimplemented computer-assisted gap searches |
| `6, 8, 9, 10, 12, 14..18` | excluded by the local exact cascade |
| `11, 13` | open at `z = 3` |

The low-exponent branch is therefore reduced to the known Wall solution at
`e = 4`, the two open configurations `3^11` and `3^13`, and upstream
integration of the external evidence.  No claim here proves the entire H2
leaf.

## Reproduction record

At `2026-12-10 14:59 UTC` the local certificate replays reported

```text
P4:    checked 285 certificate lines, 0 failed
P5-P8: checked 1018 certificate lines, 0 failed
```

The archive's own complete P4--P8 verification log reports 1,303 lines,
which is the sum of those two independently replayed groups.

Replay all 1,303 structural certificates with

```text
python3 -B experiments/verify_h2_external_certificates.py \
  /path/to/erdos1052-v6.zip
```

Sources:

* Hargrave archive: <https://zenodo.org/records/24734755>
* Upstream split: <https://github.com/lefttosolve2/open-math-agents/pull/241016>
