# Certified read-only 163-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-163-20261206-01.json` is a new,
create-only research artefact containing the ordered remainder of the qualified
165-item frontier after two more whole-item closures:

| frozen 177 index | qualified 165 index | state ID prefix | certificate |
|---:|---:|---|---|
| 123 | 122 | `0581398996a1` | bounded DFS, 19 operations |
| 134 | 133 | `6ab41b128535` | bounded DFS, 11 operations |

The result has 163 items: 156 stable states and seven candidate
continuations. Their ordered canonical digest is
`4a744b0dd11951de67c5e4c699967551e50306ae9e9f9d251942bcbcd9773bb1`.

This document is explicitly non-executable. It does not update a search
branch, cache, event log or production state, and it makes no claim that any
remaining item, the full `a = 55` case, or Erdős 1052 is solved.

## Binding and preservation

The generator pins the qualified 165-item source by file hash, document digest
and ordered work digest. It verifies the source's final two removal records
and its complete twelve-index frozen-177 lineage. Each new removal must have
one unique full state ID and canonical work digest, at the exact position
calculated by subtracting all earlier frozen-177 removals.

Both proof scripts and notes are hash-pinned and rerun under isolated Python.
Generation requires their exact success markers, snapshots every certificate
input, and verifies that neither the inputs nor the 165-item source changed.
Publication is create-only, staged, read-only and refuses collisions or
symlinked output parents.

Pins:

- 165-item source SHA-256:
  `597f5b21cf762f5f649fcf41a742f8af6002b2787625336829c62b3430cf05bc`
- proof script SHA-256 values:
  `6b1171123289f954568b8d05e46c7f6c7df73ca06615d04abb7210b80e21ca1b`,
  `a3c995e3a99e3fa2c0668d14ea2d06b7cd8e5ece629acfe41789fe56d5c12dc9`
- generator SHA-256:
  `c362b71923c60bd6d963aa1eed87980718fa061cd53dcd0290985dca9bc9caf8`
- self-test SHA-256:
  `32540142e03c14c69eb70f13014ebced4e21ca6976b6c53cb042d59fb4903a40`
- output SHA-256:
  `d78561f0ff44f898908b537b077c6fc3cf1a7916dd5737f7eb5ee7715fa962d1`
- document digest:
  `66b49444c5802c268db6aa25443dc1741d22f3896c9ca8db4436553ec5662e17`

## Verification

The self-test checks deterministic fixture generation, both real certificate
replays, direct ordered-remainder reconstruction, identity mapping, canonical
digests, read-only permissions, overwrite refusal, staged-link failure
cleanup, symlink-parent rejection, optimisation refusal and source
preservation.

```text
a55 certified derived 163 frontier self-test: PASS (temporary outputs only; ordered 165 - 2 = 163)
a55 certified derived 163 frontier: PASS (165 - 2 = 163; digest=66b49444c5802c268db6aa25443dc1741d22f3896c9ca8db4436553ec5662e17; file_sha256=d78561f0ff44f898908b537b077c6fc3cf1a7916dd5737f7eb5ee7715fa962d1)
```
