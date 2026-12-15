# Versioned three-certificate cached continuation

[`erdos1052-a55-cached-multi-prune-v2-driver.py`](erdos1052-a55-cached-multi-prune-v2-driver.py)
is a separate v2 extension of the audited two-certificate driver.  It leaves
the v1 driver and every v1 descriptor, frontier and cache unchanged.

The immutable registry retains both v1 rules and adds the third exact state:

* its denominator has 18 distinct certified support bases;
* at budget 18 the complete 20-row prefix and the full reduced residual
  numerator and denominator must match the certificate;
* the exact next-row interval then forces `11^116`, after which 18 unused
  bases are required with budget 17;
* at budgets at most 17, the denominator alone gives the direct 18-over-17
  support contradiction, but the driver explicitly fails closed if any
  accepted row overlaps a support base.

The third certificate and provenance are pinned at SHA-256
`58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60`
and
`af62a6568de8ca236224018dfda0e243ad172d8491cabf095892ef4d06f92f51`.
The source v1 driver is pinned at
`de9fe677ac1e51af79d4a3f5acaf50c1b19c6da90faa25968d04a42eaf65b4b4`.
The v2 driver refuses optimised Python, protects all retained factor callback
mappings, and replays the third provenance against the bound v1 frontier
before initialisation.

An independent adversarial audit found one audit-ledger weakness: inherited
validation accepted any 64-character accepted-row digest.  The v2 validator
now requires canonical lowercase SHA-256 for every event and binds budget-18
events for both forced-successor certificates to their exact certified-prefix
digests.  Negative tamper tests were added.  The independent re-audit passed
with no remaining finding at final driver SHA-256
`b210e89ad5c7fd76df18bf21a009709e7f8a816a309a9f62423ebf27a5265cdf`.

The production v2 clone initialised successfully after the live third
provenance replay:

* outer descriptor: `checkpoints/a55-simple5-cached-multi-prune-v2-run.json`;
* inner descriptor: `checkpoints/a55-simple5-cached-multi-prune-v2-base-run.json`;
* frontier: `checkpoints/a55-simple5-cached-multi-prune-v2-frontier.json`;
* cache: `checkpoints/a55-simple5-cached-multi-prune-v2-pari-cache.json`;
* fresh cache identity: `1738b547-6f75-4e45-9774-49f852534fed`.

It began as an exact logical clone of the v1 run: 186 pending states, zero
completions, 197 visits, zero prunes/events and no solution, with 25 cached
factorisations and 1,270 cached classifications.

## The single bounded task

After the final independent audit, exactly one first-pending task ran with
`--max-tasks 1 --wall-seconds 45 --memory-mib 512`.  All three exact rules
fired in order.  The search then completely factored the next denominator

```text
1602925769949359883770813588209622299862826839741261886597330670629161660768207268164457701765236998712022532405420247674920915012295879504055339209083760560593380403268165359519017824180091900668610692166966234454450104650479696490712211665682827970314197232878361
```

as

```text
3^89 * 11^75 * 29^7 * 59^2 * 227 * 331 * 683 * 2971 * 4999 * 5393
* 25391 * 49391 * 41275621 * 48912491 * 7241830529
* 56089752671707511 * 43566774524335144948371487
* 39170694337062518001758950746875173.
```

The 45-second guard then exited 124.  The parent task therefore remains
pending.  Because the subtree did not return, the frontier stayed at 186
pending, zero completed, 197 visits, zero recorded support prunes and zero
exact-prune events.  This is the intended atomic ledger behaviour: observed
prunes are not committed without their containing manager operation.

The v2 cache durably advanced to 26 factorisations and 1,290 classifications.
Final SHA-256 values are:

* outer: `bada6ee5c8b6840a12dc788c2b188bcb272db0ea932788606777148b53a4bea6`;
* inner: `4408ce06643882f2d34b617b56c8701299e690add3f39d65a59c379a9c8dc09b`;
* frontier: `2f68459bf2ffe047fc11c0bd1f87b77bf27270b004de7cc647a30a6a136a8b9c`;
* cache: `8cf181d5b6dde837a512c7b8945de7f53b676767de59c479765631980bbd3427`.

The v1 outer/inner/frontier/cache hashes remained respectively
`6dd3a351...`, `d7a0dddd...`, `eaa689bd...`, and `f2c6dd28...`.  No GP or
driver process remained.  The task was not retried.  This is durable finite
search progress, not completion of the pending subtree, the `a=55` case, or
Erdos 1052.
