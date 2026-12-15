# Certified read-only 162-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-162-20261206-01.json` is a new,
create-only research artefact containing the qualified 163-item frontier with
one further whole state removed:

| frozen 177 index | qualified 163 index | state ID prefix | certificate |
|---:|---:|---|---|
| 108 | 107 | `0f5d54c1f8a5` | bounded DFS, 22 operations |

The result has 162 items: 155 stable states and seven candidate
continuations. Their ordered canonical digest is
`d5b3cfd3bcb779a8f916b51643c4f453c31acb171fd4fc50d86c42aefcb73a2e`.

This document is explicitly non-executable. It does not update the persisted
search branch, cache, event log or production state, and it does not claim that
any remaining item, the full `a = 55` case, or Erdős 1052 is solved.

## Binding and preservation

The generator pins the immutable 163-item source by file hash, document digest
and ordered work digest. It validates the complete fourteen-index frozen-177
removal ancestry. The new state must have one unique full state ID and
canonical work digest at the independently calculated position 107.

The proof script and its note are hash-pinned. Each real generation reruns the
exact certificate under isolated Python and requires its exact success marker.
The generator snapshots its inputs, verifies source preservation, refuses
collisions and symlinked destination parents, and publishes through a staged
read-only hard link.

Pins:

- 163-item source SHA-256:
  `d78561f0ff44f898908b537b077c6fc3cf1a7916dd5737f7eb5ee7715fa962d1`
- proof replay SHA-256:
  `f4e3d5c268792511d74768c7456bfa9f4db75bcf03635de28c92e9a04c5418f5`
- generator SHA-256:
  `667779e7d0e4935d00846dfc3e8c31f17c8a4d322e660f2d70010d8921d2192e`
- self-test SHA-256:
  `a5bf673ba18dfbd439cb941b70cdab65931177ced97108a9f862acd870d5c5ff`
- output SHA-256:
  `cafec623d0767bc8df102b367b2b2d28f8a2315df861eb422c6951b374c79d0e`
- document digest:
  `c04a3f641b058d3f9c03ab00982aaf106c4ff21acf1e3d285cc31b9232286fd9`

## Verification

The self-test checks deterministic fixture generation, real certificate
replay, direct ordered-remainder reconstruction, identity mapping, canonical
digests, read-only permissions, overwrite refusal, staged-link failure
cleanup, symlink-parent rejection, optimisation refusal and source
preservation.

```text
a55 certified derived 162 frontier self-test: PASS (temporary outputs only; ordered 163 - 1 = 162)
a55 certified derived 162 frontier: PASS (163 - 1 = 162; digest=c04a3f641b058d3f9c03ab00982aaf106c4ff21acf1e3d285cc31b9232286fd9; file_sha256=cafec623d0767bc8df102b367b2b2d28f8a2315df861eb422c6951b374c79d0e)
```
