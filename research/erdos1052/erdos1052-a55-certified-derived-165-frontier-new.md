# Certified read-only 165-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-165-20261206-01.json` is a new,
create-only research artefact containing the ordered remainder of the qualified
167-item frontier after two further whole-item closures. The proof scripts use
the frozen 177-item indices; the generator independently maps them into the
qualified 167-item source:

| frozen 177 index | qualified 167 index | state ID prefix | certificate |
|---:|---:|---|---|
| 151 | 149 | `4e3c381c7740` | bounded DFS, 7 operations |
| 159 | 157 | `96875f4e0bb3` | bounded DFS, 15 operations |

The result has 165 items: 158 stable states and seven candidate
continuations. Their ordered canonical digest is
`cfa0267eb4880b2ca6d0bf612a543742bc18a148d17235bd0b05640b2c3c82ba`.

This is not an executable checkpoint. It does not update the persisted search
branch, cache, event log or production state, and it does not claim that any
remaining item, the full `a = 55` case, or Erdős 1052 is solved.

## Identity mapping and proof binding

The generator pins the immutable 167-item source by file hash, canonical
document digest and ordered work digest. It verifies that source's complete
ten-index frozen-177 removal lineage. For each new closure, it searches the
167-item source by full state ID and canonical work digest, requires exactly
one match, and separately checks the expected order-preserving position after
subtracting the ten earlier removals. The resulting map is `151 -> 149` and
`159 -> 157`.

Both proof scripts and their notes are hash-pinned. Every real generation
reruns both exact certificates under isolated Python and requires exact success
markers. The scripts rebuild the pinned search semantics and exhaust all
children of the selected states. The generator snapshots every pinned input,
rejects overwrite and symlinked destination parents, publishes through a
read-only staged hard link, and checks that the 167-item source remains
byte-for-byte unchanged.

Pins for this derivation are:

- 167-item source SHA-256:
  `a4127455877fe1f9f6caec71606998ea5419374363edb91cfeded4147c84d8f3`
- proof script SHA-256 values:
  `df72f05dc42a1f77901228bfd6bf50132a22fcab12d9a4cc123d865b3070f027`,
  `ca936239ab1fb4819f6438097e754425dce8a70867be2b87ad31e94f1c3f0b33`
- generator SHA-256:
  `a40c98a66647c39fb190acd2b6f6ffd587b008b7cfcf19e33c70ba5514e245d4`
- self-test SHA-256:
  `ec7b0a85e836fab83c63fc0bc904c55dc1dc4de22386b6bd66d10d3ad2fbdf06`
- output file SHA-256:
  `597f5b21cf762f5f649fcf41a742f8af6002b2787625336829c62b3430cf05bc`
- output canonical document digest:
  `5fa62487118d6024521c9206d8c576ebf0d3afa4c8112c67fb13a8529fc30773`

## Verification

The self-test generated two byte-identical temporary artefacts with a fixture
certificate runner, then generated the exact expected bytes with both real
certificate replays. It reconstructed the ordered remainder directly from the
source and checked the identity map, immutable permissions, collision refusal,
staged-write failure cleanup, symlink-parent rejection, optimisation refusal
and source preservation.

Observed results:

```text
a55 certified derived 165 frontier self-test: PASS (temporary outputs only; ordered 167 - 2 = 165)
a55 certified derived 165 frontier: PASS (167 - 2 = 165; digest=5fa62487118d6024521c9206d8c576ebf0d3afa4c8112c67fb13a8529fc30773; file_sha256=597f5b21cf762f5f649fcf41a742f8af6002b2787625336829c62b3430cf05bc)
```
