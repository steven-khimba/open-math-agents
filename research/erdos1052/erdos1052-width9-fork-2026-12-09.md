# The remaining width-nine two-repeat fork (2026-12-09)

The width-nine two-repeat case reduces, through
`width9-anchor-odd-repeats.md` and `width9-anchor-nonreturning-fork.md`, to:

> the second repeated row `q^f` feeds two simple daughters `s, t`, neither
> returns to `q`, `f` is prime, and either one daughter is a baseline
> daughter (`s | q + 1`) or both are high (`s = t = 3 mod 4`).

## The LTE consequence used here

For `f` an odd prime and an odd prime `P` dividing `q + 1`, the borrowed LTE
lemma gives the exact value

    v_P(q^f + 1) = v_P(q + 1) + [P = f].

Verified exactly here for `q <= 199`, `f` prime `<= 29`, and every odd
`P | q + 1`: zero mismatches.

So the emission of `q^f` splits as `(q + 1)/2^c` times the odd alternating
sum `H_f(q) = (q^f + 1)/(q + 1)`, and the primes dividing `q + 1` occur in
`q^f + 1` with exactly their `q + 1` multiplicities, except that `f` itself
gains one.  In particular a baseline daughter `s | q + 1` can occur in
`H_f(q)` only if `s = f`.

## Bounded enumeration

Exact system searched:

* `p < q` odd primes, `q <= 199`;
* `f` prime, `f <= 19`;
* the odd part of `q^f + 1` is exactly `p^u * s * t` with `s != t` daughters;
* no return to `q`: the odd part of `s + 1` is a power of `p`, and likewise
  for `t`;
* at least one of: a daughter divides `q + 1` (baseline), or both daughters
  are `3 mod 4` (high).

**Result: zero candidates.**  So in this box no nonreturning fork with a
baseline daughter or two high daughters exists.

## Honest scope

This is a bounded check (`q <= 199`, `f <= 19`) of one sub-case of one
width-nine case.  It does not close the sub-case, because the notes' own
reduction leaves `f` unbounded and `q` unbounded; the Matveev-type bounds in
the notes are what would bound them, and those are not re-derived here.

## What would close it

Combining the LTE consequence with the notes' structure, the remaining work
is: bound `f` (prime) and `q` for the fork, then run the exact screen over
the resulting finite range, as the one-repeat star note does with
`e < 2^260`.  The one-repeat case shows the pattern is workable; the fork
needs its own Matveev estimate with the two daughters as additional
arguments.
