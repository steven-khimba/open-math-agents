# Certified read-only 161-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-161-20261206-01.json` is a new,
create-only research artefact containing the qualified 162-item frontier with
one further stable state removed:

| frozen 177 index | qualified 162 index | state ID prefix | certificate |
|---:|---:|---|---|
| 88 | 87 | `6113e47d68b2` | bounded DFS, 19 operations |

The result has 161 items: 154 stable states and seven candidate continuations.
Their ordered canonical digest is
`49c51b8c3aa22c2d94956c1222e16a7363fb9439a6657278154736f9db4981f1`.

This document is explicitly non-executable. It does not update the persisted
search branch, cache, event log or production state, and it does not claim that
any remaining item, the full `a = 55` case, or Erdős 1052 is solved.

## Binding and preservation

The generator pins the immutable 162-item source by file hash, document digest
and ordered work digest. It validates the complete fifteen-index frozen-177
removal ancestry. The new state must have one unique full state ID and
canonical work digest at the independently calculated position 87.

The proof script and note are hash-pinned and rerun under isolated Python.
Generation requires the exact success marker, snapshots the inputs, verifies
source preservation and publishes through a create-only, staged, read-only
hard link. Collisions and symlinked destination parents are rejected.

Pins:

- 162-item source SHA-256:
  `cafec623d0767bc8df102b367b2b2d28f8a2315df861eb422c6951b374c79d0e`
- proof replay SHA-256:
  `f438d23d3429657e57e6cb0c81d7f9bc4024032632a3fef7755fd7c520cdd955`
- generator SHA-256:
  `de6a201f62369ea619045f8536e0d41614f70c1b0b1eb47676c8153f34a4d875`
- self-test SHA-256:
  `bf1d5ea57e66345d3a22e784836e633a3ed6a1b314f81e819c7bf94da06005af`
- output SHA-256:
  `fae37c6246bc07d6d33c2364c6634152af1dedd9608e7ac2cd3882e4d172e22e`
- document digest:
  `00c6759c91304d916d3f30c82441a2b05dc5506dba0a32a68586acf7cf2f4ea2`

## Verification

The self-test checks deterministic fixture generation, real certificate
replay, direct ordered-remainder reconstruction, identity mapping, canonical
digests, read-only permissions, overwrite refusal, staged-link failure
cleanup, symlink-parent rejection, optimisation refusal and source
preservation.

```text
a55 certified derived 161 frontier self-test: PASS (temporary outputs only; ordered 162 - 1 = 161)
a55 certified derived 161 frontier: PASS (162 - 1 = 161; digest=00c6759c91304d916d3f30c82441a2b05dc5506dba0a32a68586acf7cf2f4ea2; file_sha256=fae37c6246bc07d6d33c2364c6634152af1dedd9608e7ac2cd3882e4d172e22e)
```
