# A durable validated PARI sidecar cache

[`erdos1052-a55-durable-pari-cache.py`](erdos1052-a55-durable-pari-cache.py)
implements an isolated atomic cache for complete factorisations and prime-power
classifications. It does not modify the pinned enumerator, support wrapper or
checkpoint manager, so the existing persisted checkpoint remains valid and
continues uncached.

Each sidecar records a random immutable identity and the exact cache-module,
generic-enumerator and support-wrapper hashes. A future checkpoint may opt in
only by recording this descriptor. Supplying an expected identity for a
missing or different sidecar fails; the module never silently recreates or
migrates it.

Factor hits require canonical structure, exact recomposition and fresh
primality validation of every factor. Positive prime and prime-power hits
require exact powering and fresh root-primality validation. Negative hits rerun
the original classifier because they have no compact structural certificate.
Thus factor hits avoid expensive refactorisation, while negative classification
entries chiefly preserve provenance. Exact integer fields reject JSON booleans,
and the empty factor list is accepted only for the factorisation of `1`.

Updates take a nonblocking exclusive lock, reload and validate the latest
sidecar, reject conflicting results, fsync a temporary file, replace atomically
and fsync the directory. A cache failure aborts the active subtree while its
checkpoint parent remains pending, so cache availability cannot change search
coverage.

Running the module directly executes its standalone self-test. It covers the
factorisation of `1`, factor/prime/prime-power/negative misses and hits,
identity-checked reload, avoidance of a second complete factorisation, atomic
replacement failure, refusal to recreate a missing required cache, and
rejection of a recomputed-digest boolean-exponent tamper. Compilation and
formatting checks pass.

Integration remains deliberately unfinished. It requires explicit new
checkpoint cache metadata; an existing checkpoint without that metadata must
run uncached and must never be silently migrated.
