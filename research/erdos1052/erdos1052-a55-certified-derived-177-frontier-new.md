# Certificate-backed 177-item view of the a55 frontier

This generator creates a new immutable, non-executable research artefact from
the existing certified 189-item `a=55` view. It removes exactly the twelve
complete stable states proved impossible by the exact rational abundance-bound
certificate and preserves the other 177 work items in their original order.

Neither the published search branch nor the existing 189-item artefact is
rewritten. The 177-item document is not a runner store, has no operation log,
cache or continuation semantics, and must not be used as an executable
checkpoint.

## Source and certificate binding

The generator pins the complete 189-item source file SHA-256, canonical
document digest and ordered work-list digest; canonical digests of the source's
original provenance, prior certificates and prior four-removal records; the
saved-head audit and generic exact-abundance implementation; the twelve-state
proof replay and proof note; and the ordered exact-proof digest
`378b39f3b9327728bc253dc9228d40f8461677edb25ad3cb0d61c3f93deba028`.

It also replays the original branch head and requires the branch identity,
semantic-state digest and operation head recorded by the 189-item source. Thus
the new view is tied both to the predecessor artefact and to the original saved
search state.

## Full embedded proof records

Each of the twelve removal records contains its source index, complete state ID
and canonical full-work-item digest; the exact residual fraction `R`; the exact
relaxed remaining-abundance bound `U`; the exact positive gap `R-U`; the least
possible future row, remaining dyadic budget and mandatory base/exponent list;
and the name of the hash-pinned certificate.

The generator recomputes these fractions independently and requires their
ordered canonical digest to match the proof replay. It also exercises the
pinned state-preparation path, which must return an empty replacement with
`closed/upper_bound` for every removed state. The certificate subprocess then
reconstructs the complete 189-item source, checks all 182 stable states, and
performs the bounded factor-product and PARI/GP primality checks.

The resulting document carries the full certificate execution record,
including script, note and proof hashes, exit status, output hash and exact
success marker.

## Ordered remainder and scope

The source kind census is seven candidate continuations and 182 stable states.
All twelve removals are stable states, so the exact remainder is:

```text
7 candidate continuations + 170 stable states = 177 work items
```

The document explicitly says that it does not prove the remaining items,
define a persisted runner transition, close `a=55`, bound the unrestricted
binary exponent, or solve Erdős 1052.

## Safe creation and tests

[`erdos1052-a55-certified-derived-177-frontier.py`](erdos1052-a55-certified-derived-177-frontier.py)
writes canonical ASCII JSON through a staged file, fsyncs it, changes it to
read-only, and links it into place with create-only semantics. It refuses an
existing target, direct or symlink-aliased output inside the published branch,
and optimised Python. It snapshots the full branch bundle and the complete
189-item source before proof execution and verifies byte identity after proof
execution and after output creation.

[`erdos1052-a55-certified-derived-177-frontier-self-test.py`](erdos1052-a55-certified-derived-177-frontier-self-test.py)
uses temporary destinations only. It checks the real ordered proof-record
construction, exact 189-minus-12 remainder, seven/170 kind census, canonical
document digest, deterministic repeated bytes, read-only mode, create-only
collision handling, staged-file cleanup after injected failure, direct and
symlink-aliased branch containment, optimisation refusal and source
nonmutation.

The temporary self-test passed. A separate temporary run with the real
certificate produced deterministic candidate bytes with file SHA-256
`c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f`
and canonical document digest
`3e09bc69966705b5e138bdb3b993700b18d33fec2b1224255db0464b218963af`.
That temporary output was deleted.

No durable 177-item artefact should be created until an independent reviewer
has audited the frozen generator, self-test and proof binding. After that
review, the intended create-only command is:

```bash
python3 research/erdos1052/erdos1052-a55-certified-derived-177-frontier.py \
  --output research/erdos1052/checkpoints/a55-certified-derived-frontier-177-20261206-01.json
```
