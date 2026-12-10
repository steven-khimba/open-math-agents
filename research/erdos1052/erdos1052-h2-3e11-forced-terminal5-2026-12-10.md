# Every `3^11` candidate contains terminal 5 (2026-12-10)

Suppose a unitary perfect candidate has sole repeated odd component `3^11`.
Then its simple forest contains the terminal row 5.

This is an all-phase conclusion.  It does not assume that the binary
exponent is odd, in phase eight, or a power of two.  Replay the exact rational
certificate with

```text
python3 -u -B experiments/h2_3e11_forced_terminal5.py
```

## Fixed core and required residual abundance

Factoring `3^11+1=4*67*661` forces

```text
67 -> 17 -> 3^2,
661 -> 331 -> 83 -> {3,7}.
```

Together with terminal 7, this fixed closure has dyadic cost 13 and returns
three copies of 3.  Eight copies remain.  Its exact telescoping identity says
that the residual simple forest must have abundance at least

```text
(2*3^8/2^13) * 2^12/(2^12+1) > 1.601.
```

The binary correction uses only `a+1>=13`, so `a>=12`.

## Contradiction if terminal 5 is absent

Assume 5 is not a row.  Split possible simple terminal paths at 512.  A
terminal consuming `j` copies of 3 has the exact form

```text
q = 2^k * 3^j - 1.
```

For every eligible `q<512`, the replay finds its first possible simple
parent after rejecting:

- an occupied fixed-core prime;
- a parent that would supply an already full fixed-core column; and
- a parent supplying `q^2`.

The path abundance is at most

```text
(q+1)/q * (p+1)/(p-1).
```

An exact knapsack allocates the eight available copies of 3 among the small
charged paths.  Pure small paths are all retained.  Each large charged path
is bounded by `513/511`, while the remaining pure Mersenne tail has total
deficit at most `2/511`.  All relaxations increase the ceiling.  The resulting
exact rational bound is

```text
residual abundance without 5 < 1.415,
```

strictly below the required `1.601`.  Hence terminal 5 is compulsory.

## Phase consequences

The terminal successor is `5+1=2*3`, so adjoining 5 leaves only seven of the
eleven copies of 3 for all remaining simple rows.  It also raises the binary
exponent floor uniformly from `a>=12` to `a>=14`:

- the fixed core together with 5 has dyadic cost 14, hence `a+1>=14`;
- in phase `t=1`, the congruence `a=2 mod 4` then gives `a>=14`;
- in every other phase the binary seed does not supply 5, so a simple odd
  parent of 5 adds at least one more unit of dyadic cost.  Thus `a+1>=15`,
  again giving `a>=14` (and `a>=15` when `a` is odd).

Write `a=2^t u`, with `u` odd.

- If `t=1`, the binary seed supplies 5 because `2^2+1=5`.  LTE and the
  simplicity of 5 force `5` not to divide `u`.  The fixed closure now has
  dyadic cost 14, so `a+1>=14`; since `a=2 mod 4`, this gives `a>=14` and
  `u>=7`.  Any additional odd-row path to 5 is a capacity collision.
- If `t!=1`, the binary seed does not supply 5.  The row therefore needs a
  simple odd parent.  The exact parent screen gives `p>=19`; below 80 the
  only possible suppliers are `19,29,59,79`.

This recovers the small row used separately in the two surviving `3^11`
frontiers and makes it available before any phase reduction.  It does not
by itself close the odd-prime or pure-Fermat branches.
