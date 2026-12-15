# Standalone primitive-order saturation prune

[`erdos1052-primitive-order-saturation-prune.py`](erdos1052-primitive-order-saturation-prune.py)
implements the theorem in
[`erdos1052-a55-primitive-order-saturation-prune-new.md`](erdos1052-a55-primitive-order-saturation-prune-new.md)
as a bounded, driver-independent decision function. It has no filesystem
write path and no imports from a search driver.

The caller supplies the reduced residual numerator and denominator, the
complete prime-power factorisation of the denominator, the already used odd
prime bases, the remaining dyadic budget, and one candidate base and exponent.
The module then:

1. enforces integer, count, bit-length, subprocess-time and GP-stack bounds;
2. certifies every support and prefix base with PARI/GP `isprime`;
3. recomposes the complete residual denominator;
4. strips powers of two and prefix primes from the residual numerator, proving
   that no other odd numerator support can cancel a primitive recipient;
5. requires prefix/support disjointness and exact support saturation;
6. conservatively treats every `e=1` index-two case as outside this theorem,
   because the Zsigmondy exception is possible when `q+1` is a power of two;
7. checks every available prefix or remaining support base against the
   necessary exact-order conditions `2e | r-1` and `q^(2e)=1 mod r`.

If no available base passes even those necessary conditions, the mandatory
primitive recipient is new and the candidate is pruned. A base which passes
is retained conservatively without factoring `2e` to distinguish exact from
proper-divisor order. This can miss a prune but cannot create a false one.

The schema-stable reason identifier `zsigmondy_index_two_exception` denotes
that conservative index-two domain exclusion. It does **not** assert that an
actual Zsigmondy exception occurred for every declined `e=1` input; the actual
exception additionally requires `q+1` to be a power of two. The identifier is
retained to avoid changing the independently audited decision schema and every
hash-pinned v4 consumer for a wording-only correction.

The returned canonical decision binds the exact residual, validated resource
limits, theorem schema, proof inputs, primality certificate, available
congruence candidates and reason under a SHA-256 digest. The public framing
validator rejects a changed residual or any other un-rehashed field. Hard
ceilings prevent a caller from defeating the per-call bounds by supplying a
larger `Limits` value. Malformed, composite, incomplete or oversized proof
inputs fail closed.
The stronger verifier reruns the complete bounded decision, including fresh
primality checks, and rejects a false outcome even when the caller recomputes
the outer digest.

The self-test includes a positive prune, a negative compatible-recipient case,
the `e=1` power-of-two exception, rejection of the base-two/index-six exception
from the odd-row domain, a non-unit-cost candidate, false proof inputs, and a
valid unsaturated state where the theorem declines to apply.
The tests also alter a residual inside a completed decision and require digest
validation to reject it, then create a fully rehashed false outcome and require
the arithmetic verifier to reject that as well.

The separate
[`erdos1052-primitive-order-saturation-prune-a55-replay.py`](erdos1052-primitive-order-saturation-prune-a55-replay.py)
hash-pins the module and all three existing exact-state certificates, replays
their arithmetic, and obtains a validated generic prune decision for each.

The runner team confirmed that any future integration must use a versioned
new driver and semantic bridge. Existing v3 histories and runners remain
unchanged. This module is not registered in any driver and has not read or
modified a production frontier, cache or event log.
