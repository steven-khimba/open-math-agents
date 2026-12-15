# Fixture-only production-v4 saturation registry

`erdos1052-a55-event-dfs-production-v4.py` is a new, isolated semantic
version. It does not edit production-v3, reinterpret a v3 operation, expose a
search command, or write outside temporary self-test directories.

## The semantic change

Version 3 has four denominator-specific exact prunes. Version 4 retains those
semantics as a fallback and gives three saturated states a stronger reusable
proof path. At those exact stable cursors it invokes the independently audited
`erdos1052-primitive-order-saturation-prune.py` theorem before the factor
dispatcher. The v4 registry pins:

- the v3 adapter and inherited v3 registry;
- the generic theorem module, theorem name and decision schema;
- each exact singleton-candidate certificate and provenance replay;
- the residual target, candidate base and exponent;
- canonical denominator-support and used-prefix digests; and
- all arithmetic, prime-count, exponent, GP timeout, event-size and candidate
  row limits.

The registry is replayed before any v4 runtime can be constructed. A separately
imported v4 stack cannot inherit another process's verification flag.

## Stable-cursor premises

A v4 saturation event is emitted only from a canonical `state` work item. The
pruner recomputes and checks the state ID, exact reduced numerator and
denominator, budget 18, ordered accepted rows, previous row and the complete
physical-base set. For these certificates every accepted row is itself prime,
so the physical-base set must equal the certified prefix. This closes the
older synthetic-fixture gap in which rows could be present while the state's
base set contained only the fixed base 5.

The candidate is not accepted merely from a registry tuple. The pinned
enumerator bound is replayed, its minimum and maximum must match the
certificate, and its complete cost-one eligible list must be the singleton
`(q^e,q)`. The row is then recomposed from the separately recorded base and
exponent under a 4096-bit ceiling.

## Replayable proof event

The versioned exact event retains the six v3 linkage fields:

- `certificate_id`, `target_sha256`, `budget`,
  `accepted_rows_sha256`, `operation_sequence`, `before_state_id`.

It additionally carries the full generic proof input, its digest, the complete
generic decision document and decision digest, the singleton-candidate
certificate, candidate base and exponent, canonical support and prefix
digests, module/theorem/certificate/provenance/registry hashes, validated
limits and the pre-factorisation guard identity. Operation replay freshly
recomputes the event; changing and rehashing an outcome is therefore rejected.

The v4 operation schema is distinct from v3. A v4 operation is rejected by the
v3 validator even if all non-schema payload fields happen to agree.

## Boundary from v3

`erdos1052-a55-v3-v4-semantic-bridge.py` supplies the explicit upgrade record.
It independently replays the complete supplied v3 prefix with the hash-pinned
v3 validator. The bridge binds the terminal work stack, totals, exact events,
operation count and head, plus the first v4 sequence, predecessor digest and
before-state ID. It also requires a fresh v4 cache identity whose factor and
classification maps exactly clone the terminal v3 maps.

Bridge validation resolves both manifest cache paths, loads and fully
validates the immutable boundary snapshots, and binds their IDs and contents.
At bridge creation those snapshots must exactly equal the manifest-named live
files. Later combined replay requires each runtime's case, cache path and cache
ID to match its owning manifest, and its freshly loaded live maps to be exact
supersets of the boundary maps. Legitimate suffix cache growth therefore does
not stale the bridge, while deleting or changing a genesis entry does.
Supplying an unrelated cache document or replay runtime cannot validate a
chain whose manifests name different state.

Combined replay has two phases: every historical operation is validated as v3,
then every successor operation is validated as v4. There is no shared schema
path and no boundary manifest digest substituted for the operation-chain head.

This is the interface a future v4 suffix store must consume. Such a runner must
use a new store manifest and scope, replay its immutable v3 prefix and v3
suffix first, validate this boundary, and only then replay a v4 suffix. Existing
v3 branch, suffix-runner and wrapper artefacts remain immutable.

## Resource and trust boundaries

PARI/GP `isprime` runs with a 20-second subprocess timeout and fixed 256 MiB GP
stack. Integer, prime-count and exponent limits are enforced by the generic
module before expensive construction. The v4 layer also limits a candidate row
to 4096 bits and an exact event to 2 MiB. The registry has at most 16 entries.

The event records an executable primality verification, not a portable proof
object. The three pinned candidate certificates establish the search-specific
singleton premise; the generic theorem establishes the contradiction after
that premise. A future caller must still establish its stable cursor by replay,
which is why the bridge binds the entire work stack rather than only a head
digest.

## Fixture coverage

The v4 self-test exercises all three registered states with a factor function
that raises if reached, validates and replays their v4 operations, rejects a
changed candidate exponent, rejects a fully rehashed false decision, rejects a
changed stable cursor, rejects resource-limit drift, and confirms that v3 will
not accept a v4 operation.

The bridge self-test creates one temporary v3 operation and one temporary v4
operation, independently replays both sides, checks exact cache-map cloning and
rejects boundary-head, cache-map, arbitrary cache-identity, wrong runtime case,
wrong runtime cache, changed live cache document and first-v4-predecessor
changes. It also inserts and certifies a new post-bridge factor entry, then
successfully replays the combined chain against that monotone cache growth. Both tests
hash-check their immutable dependencies and verify that source artefacts are
byte-for-byte unchanged.
