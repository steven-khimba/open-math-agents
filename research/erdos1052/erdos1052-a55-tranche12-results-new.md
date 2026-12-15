# a55 bounded 12-component tranche: certified results

## Scope and provenance

This is the result of the one authorised execution of the independently audited
12-component plan in `erdos1052-a55-tranche12-plan.json`.  The frozen runner was
invoked once with `--run` and exited successfully after writing all twelve case
records and the final checkpoint to
`checkpoints/a55-cyclotomic-tranche12-v1/`.  It was not restarted.

The run retained the audited limits: 5 seconds per component, 60 seconds maximum
requested GP time, 65 seconds runner wall time, 70 seconds supervised wall time,
384 MiB shell data limit, 256 MiB GP stack, and a 4 MiB total output cap.  The
checkpoint reports 6 complete, 6 timeout, 0 error, and no remaining sequence.
Each timeout was process-group killed and reaped with return code -9.  A timeout
is retained as unknown, never as an arithmetic elimination.

The saved branch, cache, and source pins were not changed.  The output is a
separate diagnostic artifact, not saved-branch progress.

## Proof verification

`erdos1052-a55-tranche12-results-replay.py` does not factor anything.  It:

1. pins the plan, runner, all fourteen output JSON files, and the saved-state
   arithmetic sources by SHA-256;
2. reconstructs the exact common post-representative population of 189
   unresolved one-missing cyclotomic cofactors;
3. validates every case record, GP transcript, exact factor product, timeout
   classification, checkpoint, and output-size limit;
4. independently proves every returned factor prime using PARI/GP `isprime`;
5. proves the required exact multiplicative order for every factor;
6. exhausts all prime powers in the permitted row interval and applies the exact
   allowed-smoothness test to `(q^f+1)/2`; and
7. rechecks the saved branch, cache, and source bundle after verification.

The replay passes in ordinary Python and refuses optimised Python, so its proof
assertions cannot be disabled with `-O`.

## Certified outcome

The six complete cases are all eliminated:

- `(5393, 39, 39)` — complete factorisation; no factor power is in the row
  interval.
- `(41275621, 16, 16)` — complete factorisation; no factor power is in the row
  interval.
- `(683, 46, 46)` — complete factorisation; no factor power is in the row
  interval.
- `(29, 89, 89)` — complete factorisation; no factor power is in the row
  interval.
- `(25391, 32, 32)` — its cofactor is itself a proved prime, but no power of it
  is in the row interval.
- `(11, 152, 152)` — the only interval hit is
  `1077214649569^10`; `(1077214649569^10+1)/2` has a nontrivial remainder after
  exhaustive division by the 31 allowed primes, so it cannot be an accepted
  row.

The other six planned cases timed out and remain unresolved:

- `(11, 122, 122)`
- `(227, 58, 58)`
- `(5393, 37, 37)`
- `(39170694337062518001758950746875173, 4, 4)`
- `(3, 314, 314)`
- `(3, 328, 328)`

Relative to the common 189-component post-representative baseline, this tranche
alone leaves 183 components.  Its certified union bound on candidate prime-power
rows falls from 114,815 to **112,335**, and the exponent-one row bound falls from
378 to **366**.  Of the 65 baseline cofactors at most 512 bits, 59 remain after
these six eliminations.

## Concurrent-result overlap

A separate prime-cofactor diagnostic reports four eliminations.  Exactly one,
`(25391, 32, 32)`, overlaps this tranche.  Therefore the two result sets have
nine distinct keys and would leave 180 of the common 189, not 179.  The aggregate
bit bound must be stated only after that separate certificate and its three
non-overlapping cofactor sizes pass their own audit; the tranche-local certified
bounds above do not depend on that work.
