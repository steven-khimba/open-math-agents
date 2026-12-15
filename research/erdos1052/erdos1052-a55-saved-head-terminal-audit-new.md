# Saved-head arithmetic audit at `a=55`

This is a read-only audit of the pinned independent-v3 head with 193 pending
work items.  It answers two narrow questions.  First, none of those items is
already support-saturated, so the audited primitive-order saturation theorem
does not directly remove a saved item.  Second, three complete stable-state
items are nevertheless impossible by the simpler used-base denominator
condition already implemented as the pinned engine's `base_overlap` check.

No production log, branch descriptor or factor cache was changed.  The
persisted count remains 193; the three exclusions below are mathematical
certificates for a future versioned continuation, not recorded search
operations.

The audit parses the hash-bound retained `expected-head.json`, verifies its digest,
and ties its branch, origin, cache, store-manifest and store-head fields to the
live pinned bundle.  Every regular bundle input, including all 42 compressed
segments and the store anchor, is checked for symlinks and hashed before and
after replay.

## The necessary condition

At a physical prefix write the reduced residual abundance as

\[
 \rho={A\over D},\qquad (A,D)=1,
\]

and let `U` be the set of odd prime bases already used by the prefix.  In any
completion the residual is a product of future row abundances

\[
 {A\over D}=\prod_i {q_i^{e_i}+1\over q_i^{e_i}}.
\]

Therefore every prime divisor of `D` must be one of the future physical bases
`q_i`: after the product is reduced, its denominator divides
`prod_i q_i^{e_i}`.  A prime base can occur in only one physical row of the
factorisation of `N`.  Hence a necessary condition is

\[
 \boxed{\gcd\!\left(D,\prod_{p\in U}p\right)=1.}       \tag{1}
\]

This condition does not need support saturation, successor factorisation or a
search bound.  It is not a new pruning theorem: v3 `prepare_state` already
checks it before denominator factorisation and will prune each item when it is
visited.  The contribution here is an early, read-only certification of three
queued items which the persisted search has not yet processed.  No search
operation is claimed.

For every one of the 193 work items the replay also reconstructs the physical
base of every accepted row arithmetically.  Each row is a pure power of exactly
one listed base, the extracted row bases are pairwise distinct, and the saved
base set is exactly `{5}` together with those extracted bases.  The case has
no absent bases.  Thus the set `U` used in (1) is proved from the rows rather
than trusted as independent state metadata.

## Exact saved items

The pinned log replays to 193 pending items: 185 stable states and eight
candidate continuations.  Exactly three stable states fail (1):

| saved index | state ID | used base | reduced denominator |
| ---: | --- | ---: | ---: |
| 36 | `7ab30e939d33b3665f549a17c83483226ff99aad1143272652fc681e81649442` | 13 | `13 * 2600234309655648606699` |
| 59 | `96648dff058189fb6bf02bb3c81ff5a256b8f16e966be5e01ef954e465ecfe32` | 17 | `17 * 2600234309655648606699` |
| 96 | `953d176b0b4914a748119ce626e3f7e4b2abeb79c428da711980373d9bae266c` | 13 | `13 * 96304974431690689137` |

Each item has kind `state`, rather than a continuation over a partially
examined candidate interval.  Thus (1) excludes the whole saved work item.
Deleting them logically would leave 190 items, but that count has deliberately
not been written to the branch.

## Why the primitive-order theorem does not fire here

For every pending item the replay factors the complete reduced denominator and
compares its distinct-prime support size with the remaining dyadic budget.
There are no equalities.  The smallest deficit

\[
 B-|\operatorname{supp}(D)|
\]

is one, attained at the deepest candidate continuation.  The generic theorem
requires deficit zero before a mandatory new primitive recipient contradicts
the budget.  Applying it directly to the saved head would therefore certify
no prune.

This is a sharp scope boundary, not evidence against using primitive order
after a later candidate consumes the final spare unit.  It also does not close
the remaining 190 logical items or the `a=55` case.

The closest continuation also has a genuine simple-row escape, so the gap is
not merely an artefact of counting.  Starting from its saved `smooth1` cursor,
the 18,956th bounded cursor transition (the 87th yielded row) is the prime

\[
 q=
 129284446779029990889963112167396830610988512413637152408478735565640839
 8105107568654289974056161234220715241603559902637,
\]

with

\[
 q+1=2\cdot3^{128}\cdot11^{55}\cdot29.               \tag{2}
\]

It lies in the exact saved interval, has dyadic cost one, is a new base, is
coprime to the cursor's forbidden product, and (2) uses only already required
recipient bases.  The pinned acceptance path therefore produces child state
`a680ba92...d7bfdd`, with budget 18 and denominator support 18.  The child is
support-saturated, but the parent has budget 19 and denominator support 18, so
it still has the one unit which this simple row consumes.  Its entire odd
successor is absorbed by the already required bases 3, 11 and 29.  Exponent
one is the index-two case which the generic module conservatively treats as
inapplicable; it is not itself a Bang--Zsigmondy exception here, because (2)
is not a power of two.  This identifies where the generic theorem can first
become relevant without falsely applying it one row too early.

[`erdos1052-a55-saved-head-terminal-audit-replay.py`](erdos1052-a55-saved-head-terminal-audit-replay.py)
hash-pins the saved branch artefacts, replays all 21,273 operations to the
pinned semantic digest, certifies every denominator factorisation, verifies
the absence of a saturated item, and checks the three exact overlaps.  Inputs
not already in the pinned cache are limited to 80 bits; the full replay is
limited to 256 work items and 512-bit denominators.  It also reproduces the
simple escape within a 20,000-transition cursor cap, certifies its primality
and factorisation (2), exercises the local acceptance path without a live
cache, and verifies that the resulting child is saturated.  Every distinct
prime used by cached factorisations, bounded `factorint` outputs, reconstructed
row bases, the escape and its child is batch-verified by proof-grade PARI/GP
`isprime` under a 30-second timeout and fixed 256 MiB GP stack.  Optimised
Python is refused because it would disable the replay's assertions.
