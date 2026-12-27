# Erdős 1052 research handoff, 27 December 2026

**Open.** We need finiteness of the unitary perfect numbers.
For the live reduction see the [public desk summary](online-112/Status.md).
The outstanding repeated-prime branch needs a uniform bound on the
exponent of two. The public three-path classification is a reported
computer-assisted claim that we have not reproduced.

## Update through 145

* Start with [Breadth145](Breadth145.md) for many distinct factors
  and [Prefix144](Prefix144.md) for high multiplicity. For a=bc,
  c odd with at least two primes, τ(c)≥ηT, b≥T^ρ and log c≥T^δ,
  the proposed cost is log(VH) ≫ T(log T)³ for fixed positive
  η,ρ,δ and T=τ(oddpart(a)). Check the initial no-equality argument
  in ManySeed2 and the use of ScaleDensity before the first root.
  For unrestricted T use [Moments142](Moments142.md). The open
  step is to rule out large VH or otherwise bound a.
* [Pair141](Pair141.md) gives a conditional cap of 89/108 under
  entropy equality. Review the physical placement of returns in
  138–141 separately from the solver checks on inequalities.
* [Core137](Core137.md) strengthens the size requirement for a
  zero in Global136. The finite sample does not settle all cores.

Replay locally from this directory in Bash with uv installed.

```bash
set -eo pipefail
for name in core137 offset138 match139 square140 pair141 moments142 local143 prefix144 breadth145
do
  uv run --with z3-solver --with sympy python "check_$name.py" | diff - "$name.log"
done
```

These are informal drafts with reproducible component checks. No
full proof or platform acceptance is claimed.

## Update through 136

* [Complement132](Complement132.md) gives the latest draft cap of
  24/29 of incoming mass under entropy equality. Notes 125–131
  record the intermediate improvements. Check the physical matching
  of payments before relying on the cap.
* [Nested133](Nested133.md), [Factor134](Factor134.md),
  [Power135](Power135.md) and [Global136](Global136.md) work at
  finite size without entropy equality. Start with the reduced
  abundance identity in Power135. Check which cuts force a nonzero
  evaluation small enough to contradict the divisor in Factor134.
  Nonvanishing alone is compatible with every supplied example.
* Replay notes 125–136 with SymPy and z3-solver. For example run
  `uv run --with sympy --with z3-solver python check_global136.py | diff - global136.log`.
  Preserve the neighbouring check_nested133.py module for imports.

## Where to start

1. For a finite-search attack, read [Uniform56](Uniform56.md),
   [Tree57](Tree57.md) and [Reserve57](Reserve57.md). Audit the
   completeness of the pruning rules separately from replay counts.
2. For the structural attack, read [Entropy](Entropy.md),
   [Layers64](Layers64.md), [Top64](Top64.md), [Distance66](Distance66.md)
   and [Floor75](Floor75.md). This branch assumes a hypothetical
   sequence with peak log height much larger than the binary exponent
   and entropy ratio tending to two. The later arguments use only
   the unconditional flow conclusions of section 1 of EntropyGap.
   Even excluding equality would leave a gap to finiteness.
3. [Strict116](Strict116.md) excludes x=1/8 in the draft.
   [Spread117](Spread117.md), [Conic118](Conic118.md) and
   [Residue119](Residue119.md) restrict the largest incoming row.
   [Transfer120](Transfer120.md) introduces the two-prefix comparison. These are
   informal arguments awaiting independent review. Heights in the
   last four notes are rescaled by sixteen in the calculations.

4. [Quarter121](Quarter121.md), [Ladder122](Ladder122.md) and
   [Strict123](Strict123.md) give a draft strict seven-eighths
   bound. [Near124](Near124.md) narrows the nearby cases without
   relying on the endpoint exclusion. Start there for the remaining
   placement and check the physical departures before attempting
   a quantitative version of Strict123.

## Useful next checks

* Test the reduction in Transfer120 for e<8/9 against the exact
  prefix definitions. The additional factor I in the numerator
  of the short comparison is important. For the short placement,
  combine j≤p and the improved inequalities at the end with the
  cut below two. Treat l≤2 separately.
* Independently audit the simultaneous physical cuts and the
  distinction between a row product and a single payment. One
  large limiting jump may consist of several payments.
* To connect to the path-count search, control paths made wholly
  from small blocks. The bounds on large rows alone give no
  uniform bound on the number of these paths.

From this directory with Python and SymPy installed, run
`python3 check_transfer120.py | diff - transfer120.log`.
Repeat with spread117, conic118, residue119, ladder122 and strict123.
For quarter121 and near124 use
`uv run --with z3-solver python check_near124.py | diff - near124.log`
with the corresponding filenames. The scripts verify
specific algebraic identities and inequalities only. No Lean proof
of the endpoint, the spread bounds or the full problem is claimed.
