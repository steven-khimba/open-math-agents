# Experiment 10 live audit — 2026-12-15

## Verdict

The cap-13 computation is live, healthy, and incomplete.  It must not yet be
reported as a certificate.  No new worker was launched during this audit.

At 2026-12-15 14:11 UTC, 1,602 exact-request checkpoint chunks covered 40,050
of 82,478 prefixes.  They recorded 1,518,518,848 visits and zero unresolved
states.  The request-bound missing ranges were

```text
[30950,30975), [34625,34675), [34700,60000), [65425,82478).
```

The first two short gaps were active, expensive chunks scheduled out of order,
not evidence of lost work.  The live output had already completed
`[34675,34700)`.

## Process and capacity check

The existing detached sessions were present:

```text
36778.h2cap13gap1   detached
41077.h2cap13chain  detached
```

The Python driver PID 36789 had four live native children.  Their sampled CPU
use was about 90% each.  The chain process PID 41080 was sleeping while it
waited for gap 1.  The checkpoint directory occupied only 6.3 MB and the data
volume had about 33 GB available.

The machine was already saturated by all concurrent work: 97.2% sampled CPU
use, load average 32.70 on 8 logical CPUs, 15 GB physical memory in use, and
2.4 GB compressed memory.  Starting another replay would have competed with
the preserved four-worker run, so this audit started none.

## Identity and coverage evidence

The observed hashes match the runbook:

```text
e8a7f0016b729cb5692855439a897fccef580cbeedf420e41b25dcfa7d6fcce5  experiments/h2_3e19_charge_replay.py
a513732699e974e1bc124801ab4c4953253c65a1840860a22eb58e658768c273  .cache_hargrave/h2-charge/deep-full
4358ff291ad989ca678f8f9421b5ba00b860c185e490fce7b7ae98ea798fd46e  .cache_hargrave/h2-charge/ten-cap13-requests.txt
```

`python3 -B ten/10_monitor.py` reconstructed the checkpoint membership from
the 3,300-entry request manifest, checked the executable and manifest hashes,
validated non-negative integer result triples, and produced the coverage
figures above.  `python3 ten/10_progress.py`, which regenerates every request
key instead of trusting the manifest, independently returned the same coverage
state as it stood a few minutes earlier.

During this audit, `python3 -B ten/10_crosscheck.py` again completed its
independent reverse-forest generation.  It reported 66 possible endpoint
trees, 1,467,501 forest visits, and exactly 82,478 retained states, with the
same state set, remaining charges, and abundances as the forward generator.
Its subsequent regeneration of the already verified manifest was interrupted
to release the extra CPU core.  The output file is written only after all names
have been generated, so the interruption did not alter the existing manifest.

The existing rebuilt-backend and reverse-control evidence remains recorded in
`ten/10_rebuild.log`.  A fresh independent `[0,25)` replay remains in
`ten/10-sample-0-25.log` and closed 1,126,544 visits with zero unresolved.

## Automatic continuation audit

`ten/10-chain-after-gap1.sh` waits on the currently correct driver PID 36789.
It requires the gap-1 log to contain the final zero-unresolved horizon line,
then runs `[65425,82478)`, then an all-prefix request-digest replay and the
structural coverage checker.  `set -euo pipefail` prevents continuation after a
failed gap-2 or aggregate command.

`ten/10-chain.log` contains two historical `gap 1 did not finish` lines from
earlier chain attempts.  Those lines do not describe the current screen
sessions.  Completion should be judged from the current gap logs, aggregate
log, coverage log, and exact checkpoint audit, not from the historical lines.

The hard-coded PID makes the continuation specific to this launch.  It is
correct while PID 36789 remains the live driver.  After a reboot or manual
driver relaunch, the chain must be relaunched with the new PID or changed to a
request-identity liveness check.  No such change is appropriate while the
current run is live.

## Consequence if the replay closes

A complete zero-unresolved cap-13 replay is a computational sub-lemma for the
fixed branch in which `3^19` is the sole repeated odd component.  With the
reductions already stated in the research notes it would:

1. exclude odd binary exponent `A = v2(N)` in this fixed branch;
2. give `t = v2(A) <= 200` for even `A`, using the direct order sieve;
3. combine with the completed 4-modulo-8 replay, which excludes every
   `A congruent to 4 (mod 8)`, and the prime-power-layer obstruction to leave
   only `A = 2^t`;
4. therefore give the explicit branch bound `A <= 2^200`.

The older cap-13 note says that a `4*l` prime-index branch would remain.  That
sentence predates the completed 4-modulo-8 replay and is stale.  The updated
even-exponent-shapes note records the stronger conclusion above.

Even after cap-13 closes, existing local documentation says that 117
pure-power indices through `t = 200` remain after the known finite and phase
exclusions.  Resolving those cases is a separate finite computation and must
be audited before claiming that the `3^19` branch is impossible.  More
importantly, this fixed-core result alone is not a uniform bound for all
unitary perfect numbers and does not solve Erdős #1052.

## Remaining verification obligations

- Finish all 82,478 request-bound prefixes with zero unresolved results.
- Obtain the aggregate zero-unresolved line and gap-free structural coverage.
- Run `experiments/h2_supply_audit.py 19cap13` after completion.
- Repeat a deterministic sample of completed chunks in a clean checkpoint
  directory and compare visit/unresolved triples.  The request hashes bind the
  inputs and executable, but do not cryptographically prove the saved output
  counts.
- Reconcile the 117 remaining pure-power indices and independently validate
  every exclusion used in the resulting finite list.
- Formalise the mathematical reductions in Lean.  The native traversal itself
  is an external computational certificate and is not presently kernel-checked.

## Reproducible read-only checks

Run from the research root:

```sh
python3 -B ten/10_monitor.py
python3 ten/10_progress.py
screen -ls
ps -p 36789,41080 -o pid,ppid,etime,time,%cpu,state,command
tail -n 100 ten/10-full-resume-gap1.log
shasum -a 256 experiments/h2_3e19_charge_replay.py \
  .cache_hargrave/h2-charge/deep-full \
  .cache_hargrave/h2-charge/ten-cap13-requests.txt
```

Do not run a second cap-13 worker against the same live computation merely to
obtain a status snapshot.

## Independent follow-up

At 14:25 UTC a separate read-only screen session h2cap13audit started postcheck.py --wait. It watches for successful completion of the original chain and exits if that chain disappears early. Its output is postcheck.log here. Run python3 -B ten/cap-new/postcheck.py from the research root for an immediate full audit after completion. The partial flag --partial tests the identities while the search is incomplete. That dry run passed on 1,852 available chunks. The later manifest snapshot at 14:26:53 UTC had 50,525 prefixes and 1,712,386,802 visits with no unresolved states yet. No final certificate is implied.
