# `3^19`: terminal-17 divisor ladder in phase two (2026-12-10)

The exact abundance theorem forces simple terminal 17 in every `3^19`
candidate.  In the phase

```text
a = 4u,  u odd,
```

the binary seed itself supplies 17 because `2^4+1=17`.  Thus the column at
17 is already full.  Any independent odd-row path ending at 17 is a capacity
collision.

The new replay

```text
python3 -u -B experiments/h2_3e19_terminal17_phase2_ladder.py
```

excludes every `u` divisible by one of these 20 primes:

```text
227, 229, 233, 257, 263, 269, 271, 277, 283, 311,
313, 331, 337, 347, 349, 367, 373, 379, 383, 397.
```

These are new infinite-progressions beyond the existing phase-two divisor
ledger, whose prime indices stop at 197.

## Certificate

For each displayed prime `d`, the replay stores a prime `q` satisfying

```text
2^(4d) = -1 (mod q).
```

If `d|u`, then `u/d` is odd, so `q|2^(4u)+1` and `q` is a compulsory simple
seed root.  The stored path starts at `q`, follows prime divisors of successive
`p+1`, and ends at 17.  The binary seed and this path then demand two copies
of the simple prime 17.

Examples include the direct collision

```text
d=227: 83537 -> 17
```

and the longer path

```text
d=229:
24060283912401409 -> 2406028391240141 -> 401004731873357
                    -> 937 -> 67 -> 17.
```

The proof uses no unrecorded cofactor.  The replay independently proves every
index, root, and intermediate node prime using recursive Lucas certificates;
checks the seed congruence; and checks every path edge by exact divisibility.
Known factor catalogues were discovery hints only.

## Fixed closure after adjoining 17

The forced `3^19` closure has dyadic cost 23 and sends five copies of 3 back
to the repeated row.  The terminal row `17 -> 3^2` adds cost one and two more
copies.  Therefore every phase-two survivor has a fixed closure of dyadic
cost 24 with only twelve copies of 3 remaining.

In particular `a+1>=24`.  Since `a=4u` with `u` odd, this gives `a>=28` and
`u>=7` before applying any seed collision.  This does not close phase two;
it is an exact starting state for a subsequent abundance search.

## Scope

The terminal theorem alone does not exclude other dyadic phases when a seed
root path supplies 17: outside phase two that path may be the unique supplier
required by the forced terminal.  The collision here specifically uses the
independent binary supply at `v2(a)=2`.  No claim is made for indices absent
from the displayed list.
