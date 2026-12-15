# Representative bounded factor diagnostic

One five-component diagnostic was run against the 66 unresolved cyclotomic
cofactors at most 512 bits.  The selection used fixed bit-length-ordered
quantile indices `0,16,32,49,65`, giving inputs of 282, 405, 445, 469 and 508
bits.  Each component ran in a separate process with:

- a 5.0-second subprocess timeout;
- a 384 MiB shell data-size limit; and
- a 256 MiB PARI/GP stack.

Exactly one run was performed.  No full-tranche run followed it.

## Observed result

The 282-, 445-, 469- and 508-bit cases timed out at approximately five seconds
with empty standard output and error.  They remain **unknown**; timeout is not
a compositeness result or exclusion.

The 405-bit record `(s,e,d)=(41275621,17,17)` completed in 0.5198 seconds with
the exact factorisation

```text
11848729
* 1107522716701
* 5408457688833549230862039673113926793375934190644073445165623799897845846235121344426801853164659847709.
```

The replay independently proof-certifies all three primes, multiplies them
back to the cofactor and verifies exact order 34.  Only `11848729^17` lies in
the parent interval.  Its `(y+1)/2` has no allowed smooth factor and retains a
399-bit cofactor, so it is not a smooth1 row.  The other two bases have no
power in the interval.  This eliminates the complete record.

The certified frontier therefore improves to:

- 189 unresolved components;
- 65 unresolved components at most 512 bits;
- at most 114,815 candidate prime-power rows; and
- at most 378 exponent-one prime rows.

## Feasibility conclusion

The one-in-five completion rate is not a statistical runtime model, but it is
enough to reject an assumption that all 66 inputs will factor quickly under
the same cap.  Bounded opportunistic factorisation can yield exact progress;
blindly launching the full tranche is not yet evidence-based.

A better next tranche should first apply deterministic algebraic methods,
additional batch gcds, small certified factor bases or ECM with explicit
per-curve budgets.  Every component must retain an independent `complete`,
`partial` or `timeout/unknown` status and exact factor/cofactor product.

## Evidence and scope

- `erdos1052-a55-representative-factor-runner.py` preserves the exact command,
  GP stdin program, timeout handling and five inputs.  It records the expected
  PARI/GP 2.19.1 environment and requires explicit `--run`, so the certificate
  replay cannot accidentally start a second diagnostic.
- `erdos1052-a55-representative-factor-artifact.json` preserves the selected
  inputs, source hashes, runner hash, command, program hashes, tool versions,
  limits, elapsed observations, return/timeout semantics, complete output and
  four timeout classifications.
- `erdos1052-a55-representative-factor-replay.py` reconstructs the selection
  from the pinned saved head, verifies the complete factor certificate and
  exclusion, treats all timeouts as unknown, checks the updated bounds, and
  proves saved-bundle nonmutation.

The runner is a post-run exact transcription of the executed interactive
heredoc, not a precommitted executable, so the elapsed timings remain recorded
observations rather than a cryptographic proof of resource enforcement.  The
replay validates the command semantics, current matching GP version and
mathematical certificate; it deliberately does not rerun the five factor
subprocesses.  This diagnostic closes one additional record, not the remaining
parent continuation or Erdős 1052.
