# Versioned two-certificate cached continuation

[`erdos1052-a55-cached-multi-prune-driver.py`](erdos1052-a55-cached-multi-prune-driver.py)
implements the separately versioned multi-certificate design. It does not
modify the generic enumerator, checkpoint manager, either earlier cached
driver, or any earlier checkpoint/cache.

The immutable registry literal-pins and independently replays both exact
rules:

* the 384-digit denominator needing at least 19 future bases with budget at
  most 17; and
* the second exact denominator with 18 support bases and budget 18, where the
  exact prefix/residual bounds force `331^48`, leaving 18 required bases with
  budget 17. At budgets at most 17 the second denominator is excluded directly
  by its 18 support bases.

The second budget-18 dispatch requires the exact audited prefix and recomposes
the full residual numerator and denominator. Every registered target is
guarded against factorisation in all retained globals mappings. Certificate
executables run isolated on every load; both provenance replays ran before
initialisation.

Migration created a fresh cache identity while copying the exact validated
factor/classification maps and exact frontier coverage. The cloned checkpoint
has a versioned exact-prune event ledger. Events are attached to a manager
operation and included in the same atomic checkpoint write only if the whole
subtree/refinement returns. Validation bounds event counts by the corresponding
operation's support-prune result.

An independent adversarial audit found and caused fixes for the second rule's
prefix dependence, source path/alias locking, per-operation ledger accounting,
and the duplicate imported GP process. Re-audit passed final functional driver
SHA-256 `3af45822aaf3d1f9e988e06b2b2fc7ba8c615cb4d9b1d65ad2a0b6367c76ea83`.
Initialisation then failed closed once because the exact provenance stdout
expectation omitted its RSS-watchdog line; it published no artifact. The
narrow correction passed independent verification at final driver SHA-256
`de9fe677ac1e51af79d4a3f5acaf50c1b19c6da90faa25968d04a42eaf65b4b4`.

The production multi-version clone then initialised successfully:

* outer descriptor: `checkpoints/a55-simple5-cached-multi-prune-v1-run.json`;
* inner descriptor: `checkpoints/a55-simple5-cached-multi-prune-v1-base-run.json`;
* frontier: `checkpoints/a55-simple5-cached-multi-prune-v1-frontier.json`;
* cache: `checkpoints/a55-simple5-cached-multi-prune-v1-pari-cache.json`;
* new cache identity: `e6932d1c-a302-4670-9e2d-d36bff08096a`.

It began with the source's 186 pending states, zero completions, 197 visits,
zero prunes/events and no solution, plus 23 factorisations and 1,143
classifications. Source frontier/cache hashes remained
`44c3ca2d...`/`53c922f1...`.

## The single bounded task

Exactly one `resume --max-tasks 1` ran with a 45-second wall guard and 512 MiB
RSS watchdog. Both exact rules fired in order. The cache then durably added two
complete factorisations and 127 classifications before timing out during:

```text
1554837980124520314783815436848910117257020036867460776960970246918773875968769930988479432584097371455359051502952165133197610404873857256842104327873900369574591270211019781964870479688647414469933104048360258069810969229799807929028417074338835079139709757060171
```

There was no `PARI factored` line for that value. The wall guard exited 124 and
left the parent pending. Because `process_one` did not return, neither observed
prune is recorded as a committed ledger event; this is intentional atomic
behaviour.

Authoritative final status is 186 pending states, zero completed tasks, 197
visits, zero recorded support prunes, zero exact-prune events and no solution.
The frontier is unchanged at SHA-256
`eaa689bd83e30d32ad2832489428f44bf35c4fcef8a4551f3d1e0d8ad44642f4`.
The cache now contains 25 factorisations and 1,270 classifications at SHA-256
`f2c6dd28d447880095a6448cc59623ff905fefce6820ddbb3a83e2088d89517b`.
No GP process remained. This is durable cache progress and two observed exact
prunes, not subtree completion or any broader exclusion.
