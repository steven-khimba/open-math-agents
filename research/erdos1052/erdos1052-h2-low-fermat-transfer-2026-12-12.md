# Transferring the Fermat-factor certificates to 3¹¹ and 3¹³

Write A for the binary exponent. The [binary shape reduction](erdos1052-h2-low-binary-shapes-2026-12-12.md)
leaves odd primes and powers of two. This note gives further local
computer-assisted results. There is no Lean or upstream verdict.

## Exclusions independent of the supply search

The [ledger](../../experiments/reports/h2_low_fermat_512.json) contains
231 verified pairs of a repeated exponent e and a height t. Each excludes
every A with \(v_2(A)=t\). It reuses Fermat factors from the
[3¹⁹ catalogue replay](erdos1052-h2-3e19-fermat-catalogue-2026-12-10.md),
with successor edges checked against the new repeated component.
For \(t\ge4\) the earlier probe covered 40 heights per family.
The ledger includes all 40 for both families. The 114 entries for
e = 11 therefore add 74, and the 117 for e = 13 add 77. The largest
excluded height in each is 480. Among heights 9 through 176, 96
remain open in each family, beginning at 20.

A certificate checks that a prime q divides \(2^{2^t}+1\).
Since \(A/2^t\) is odd, q divides the seed. Every edge is an exact
prime-power divisibility from an already forced row, and no edge may
be counted twice. The final collision exceeds a simple prime's capacity
of one or the capacity e at 3. For example, at height 160 the successor
of the seed factor
1014636747094880794614972066871046493126084253283324393917775873
contains both 6851147870869949010117605143 and
10078762476934897715454516788797. Both successors supply 53, enough
for a contradiction. The original 3¹⁹ collision at 31 did not apply
to the fixed 3¹¹ core.

Offline checks from the repository root with Python, SymPy and PARI/GP:

~~~sh
python3 -B experiments/h2_low_fermat_transfer.py
python3 -B experiments/h2_fermat_partial_collisions.py experiments/reports/h2_low_fermat_512.json
python3 -B experiments/h2_3e19_large_fermat_roots.py --cutoff-power 200 --min-height 177
~~~

Both replay commands use the same collision verifier. Discovery with
the optional catalogue input is time dependent and is unnecessary for
verification.

## Supply searches completed for 3¹¹ and 3¹³

The [local audit](../../experiments/reports/h2_low11_13_supply.json)
covers both families with zero unresolved cases.

| Repeated component | Prefixes matched | Visits |
|---|---:|---:|
| 3¹¹ | 3,256 / 3,256 | 236,286,355 |
| 3¹³ | 357 / 357 | 212,844,982 |

The independent enumeration matched all prefixes, all 20 reachable
controls per family were recovered and the height screen returned no candidates at
each height 177 through 197. Together with the binary shape reduction
and the argument below this gives **A ≤ 2^176 for both branches**. Each branch is
therefore finite. Indeed both 2^A and 3^e are bounded, so the maximum
prime argument in [size_bound](https://github.com/steven-khimba/open-math-agents/blob/9049fdde6c950f1c888613383fc94b724c8aae61/reductions/Erdos1052.erdos_1052.R49.H2.R1.H4.R1.H2.R1.lean)
bounds n without any abc assumption. The supply search itself is outside
Lean. The audit checks input and binary hashes and counts, while a fresh
search is required to reproduce those counts.

## Bound from full small-prime supply

Set \(B=2^{200}\). Suppose the remaining simple primes through B
supply all b copies of 3, with b = 8 or 9 respectively. Odd A would
supply an extra 3 at the seed, which is impossible. For \(A=2^t\)
the seed is 2 modulo 3, so at least one of its prime factors q is 2
modulo 3. The successor of q supplies 3, hence \(q\le B\).
For \(t\ge3\), the order of 2 at q is \(2^{t+1}\), so q is
1 modulo 8, making 2 a square. Thus \(q=1+k2^{t+2}\), excluding
\(t\ge198\). The third command above enumerated all 21 heights
177 through 197. After eliminating candidates divisible by small
primes, none passed repeated squaring to give minus one modulo q.
Thus under the supply hypothesis \(A\le2^{176}\).

The following are the separate searches needed for that hypothesis.
The conclusion requires zero unresolved cases for the entire applicable
run. The collision ledger alone does not establish it.

~~~sh
python3 -B experiments/h2_low_forest.py 11 --drop 1
python3 -B experiments/h2_low_forest.py 13 --drop 1
python3 -B experiments/h2_low_controls.py --supply
python3 -B experiments/h2_supply_audit.py 11 13
~~~

If supply through B is below b, either the total simple charge already
is at most b minus one, or a charged vertex above B can be deleted
together with its path towards the root. This leaves a valid forest
with charge at most b minus one and abundance at least
\(T/((1+2^{-257})(1+2/B))\), strictly below T. The path loss
bound follows by telescoping since each parent is at least twice
its child minus one. The two searches start from 3,256 and 357
prefixes respectively. The reverse tree enumeration agreed on all
of them, and 20 reachable targets per family were recovered.
