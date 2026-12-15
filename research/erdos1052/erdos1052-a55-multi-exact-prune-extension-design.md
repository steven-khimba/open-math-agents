# Design: versioned multi-certificate exact-denominator pruning

Status: **design only; disabled**. No search was launched and no existing
driver, descriptor, checkpoint or cache was changed for this design.

The next candidate rule is
[`erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py`](erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py),
currently SHA-256
`b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327`.
Its independent audit is pending, so it is deliberately absent from any active
registry. Its discovery replay is
[`erdos1052-a55-simple5-cached-timeout2-provenance-discovery.py`](erdos1052-a55-simple5-cached-timeout2-provenance-discovery.py),
SHA-256 `bfccd97aff51c6436207d4425af92d9ddbb2944c361311c76ec2d158dd739681`.

## Scope

The extension will apply only finite, independently audited rules of the form:

> residual denominator equals the exact integer `D`, no used base divides
> `D`, and remaining budget is at most `B`; an isolated certificate proves
> that more than `B` distinct future bases are necessary.

It will not match a prefix, substring, similar factorisation or approximate
state. One exact rule is not a simple-5 or exponent-55 exclusion.

## Explicit version and clone

Implementation will use a new file and schema, provisionally:

```text
erdos1052-a55-cached-multi-prune-driver.py
erdos1052-a55-cached-multi-prune-run-v1
```

It will import the audited cached checkpoint driver directly rather than edit
the existing single-certificate driver. Activation creates new outer and inner
descriptors, a new exact frontier clone and a new cache clone. The source
snapshot remains immutable.

The current intended source has:

* frontier SHA-256
  `44c3ca2ddfad13755d94139caf9cdfede11b268a1d244c1ad8e8ca2fcb28f502`;
* 186 pending states, zero completions, 197 visits and no solution;
* cache SHA-256
  `53c922f1c7205fd98a47c6d4b3a3afffc6d62362ddf64ca7cf7ac83e671c26ef`;
* 23 certified factorisations and 1,143 classifications.

Those are design-time facts, not permission to accept a changed source.
Initialisation must lock and revalidate the complete source descriptor stack,
checkpoint and cache. It then uses the audited base migration for exact
frontier coverage, creates a fresh cache identity, and copies the validated
factor/classification maps under both cache locks. It reloads the target cache
with the new expected identity and compares the maps exactly. The outer
descriptor is published last. A crash may leave orphan files but never a
usable partial run.

## Immutable registry

The active registry is a literal tuple in the new driver. Every entry contains:

```text
certificate_id
exact target denominator
inclusive maximum budget
certified future-base lower bound
literal certificate path and SHA-256
exact isolated certificate output
literal provenance path and SHA-256
exact isolated provenance output
adapter version
```

Construction rejects duplicate IDs or denominators, noncanonical integers and
any lower bound not strictly greater than its budget. The canonical registry
hash is stored in both the outer descriptor and cloned checkpoint. A registry
change changes the driver/version and requires another explicit clone; a
manifest cannot add a rule to an existing run.

Certificate code runs with `python -I`, a fixed timeout, exact stdout, empty
stderr and zero status. The adapter also uses explicit exceptions to recheck
all facts consumed by its rule, rather than trusting certificate `assert`s:
exact residual/budget, denominator recomposition, primality, coprimality,
support count, and any forced-row or non-power witness.

The already audited 384-digit timeout rule becomes entry 1. The pending
`331^48` rule may become entry 2 only after audit. Its proposed semantics are:

* exact target denominator beginning `146238030804547...` and ending
  `...4967188029863`;
* exact physical prefix of 20 rows and initial budget 18;
* exact 18-base denominator recomposition in `SUPPORT_FACTORS`;
* the pinned enumerator bounds leave the unique cost-one row `331^48`;
* that row leaves budget 17, removes the old 331 block, and adds the coprime
  block `(331^48+1)/2`;
* 17 old blocks plus the new block require at least 18 bases, contradicting
  budget 17.

The discovery script is not yet a final provenance certificate. A final audit
must confirm that it reaches the exact target from pending state
`a05c3e26ca04e5c86fc8429e16d95753438c0785a3526174fc759c41183d8ba4`
with prefix and budget 18, and refuses to factor the target.

## Dispatcher and fail-closed factor guard

The pruner performs an exact integer lookup:

```text
no match                       -> existing support pruner
match with budget above B      -> existing support pruner
match with 0 <= budget <= B    -> record and prune
match with invalid budget      -> abort
```

The proof that denominator support is future support depends on the audited
manager invoking the callback only after checking that no used or absent base
divides the denominator. The multi driver therefore literal-pins that manager
hash and checks the hook structurally. It also guards every registered target
against factorisation in the compiled enumerator globals, support mapping and
retained generic-function globals. Any callback-order regression aborts.

## Atomic exact-prune ledger

The existing manager records total support prunes but not which exact rule
fired. The new checkpoint clone adds:

```json
{
  "exact_prune_schema": "erdos1052-a55-exact-prune-ledger-v1",
  "exact_prune_registry_sha256": "...",
  "exact_prune_events": []
}
```

During `process_one`, the dispatcher accumulates events containing certificate
ID, target-denominator digest, budget, parent state ID and accepted-row digest.
Only after `process_one` returns are events bound to its manager operation and
included in the same atomic checkpoint write. Timeout, memory exit, cache
failure or crash commits neither the manager operation nor exact-prune event.
Cache work may remain independently durable.

Load validation requires every event to name an active registry entry and
reachable operation/parent, satisfy that entry's budget, match its target
digest, appear in canonical order without duplication, and keep the number of
exact events no greater than the manager's total support-prune count.

## Audit gates before enablement

1. Independently replay each arithmetic certificate and final provenance
   replay; discovery output alone is insufficient.
2. Test budgets `B`, `B+1`, zero, negative and JSON/Python bool rejection.
3. Reject duplicate registry IDs/denominators and non-strict bounds.
4. Tamper-test every dependency pin, registry field, descriptor, cache identity
   and ledger event.
5. Prove the factor guard covers every target and retained globals mapping.
6. Prove migration preserves exact frontier coverage and exact cache maps while
   assigning a new identity and leaving all source hashes unchanged.
7. Simulate interruption before outer publication, after cache persistence and
   before checkpoint commit, and during checkpoint replacement.
8. Reproduce small exhausted searches with no target match.
9. Run an independent adversarial integration audit after the `331^48`
   certificate audit.

Only after both audits pass may a production clone be initialised. That
initialisation is not a search run; any bounded continuation needs separate
explicit authorisation and must distinguish cache progress, observed prunes
and committed subtree completion.
