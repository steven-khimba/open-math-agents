# Certified read-only 167-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-167-20261206-01.json` is a new,
create-only research artefact containing the ordered remainder of the qualified
171-item frontier after four further whole-item closures. The proof scripts
identify these states by their frozen 177-item indices. The generator maps them
to the qualified 171-item source independently:

| frozen 177 index | qualified 171 index | state ID prefix | certificate |
|---:|---:|---|---|
| 165 | 163 | `3eb3a16f19f0` | bounded DFS, 14 operations |
| 166 | 164 | `c2e60856ed19` | bounded DFS, 6 operations |
| 171 | 168 | `46d4ac2f7dd4` | bounded DFS, 29 operations |
| 172 | 169 | `97efad9ddfb1` | bounded DFS, 22 operations |

The result has 167 items: 160 stable states and seven candidate
continuations. Their ordered canonical digest is
`a26087248c51af120342be33c4274d293b9dc19ab29b49c95207c21f8c441627`.

This is not an executable checkpoint. It does not update the persisted search
branch, cache, event log or production state, and it does not claim that any
of the 167 remaining items, the full `a = 55` case, or Erdős 1052 is solved.

## Identity mapping and proof binding

The generator pins the immutable 171-item source by file hash, canonical
document digest and ordered work digest. It verifies the complete six-index
177-to-171 removal lineage. For each new closure, it searches the 171-item
source for the complete state ID and canonical work digest, requires exactly
one match, and separately checks the expected order-preserving index obtained
by subtracting the earlier removals. The resulting map is
`165 -> 163`, `166 -> 164`, `171 -> 168`, `172 -> 169`.

Both proof engines and their notes are hash-pinned. Each generation reruns the
exact certificates under isolated Python and requires exact success markers.
Those engines reconstruct the saved semantic branch and exhaust all children
of the four selected states. The generator snapshots every pinned input,
rejects overwrite and symlinked destination parents, publishes through a
read-only staged hard link, and checks that the 171-item source remains
byte-for-byte unchanged.

Pins for this derivation are:

- 171-item source SHA-256:
  `ab5080339e212dc5516c6ec581864516f8177c202362dd6a63c85102a356b3b3`
- proof engine SHA-256 values:
  `b52b7562a5087835cb27f7fd50c82d48d671251f1cd8bdf000bcbf16cc817d76`,
  `ff644c0f118af9c12af6485977dc91d4c3ef0e128475b88729a4480cffac228c`
- generator SHA-256:
  `15308ec9149eb29366545e8f1f8a691cf9430bb99d799b05eeebcf9c8e52534f`
- self-test SHA-256:
  `4d34f31b5a864b6b399d6c249867ad00cc4b9b306ce04a7b271d4e539c7a512a`
- output file SHA-256:
  `a4127455877fe1f9f6caec71606998ea5419374363edb91cfeded4147c84d8f3`
- output canonical document digest:
  `9793c7e5e0b4597321558e259a457459feec4612a399ab550403939156d6a65b`

## Verification

The self-test generated two byte-identical temporary artefacts with a fixture
certificate runner, then generated the exact expected bytes with both real
certificate replays. It reconstructed the ordered remainder directly from the
source and checked the identity map, immutable permissions, collision refusal,
staged-write failure cleanup, symlink-parent rejection, optimisation refusal
and source preservation.

Observed results:

```text
a55 certified derived 167 frontier self-test: PASS (temporary outputs only; ordered 171 - 4 = 167)
a55 certified derived 167 frontier: PASS (171 - 4 = 167; digest=9793c7e5e0b4597321558e259a457459feec4612a399ab550403939156d6a65b; file_sha256=a4127455877fe1f9f6caec71606998ea5419374363edb91cfeded4147c84d8f3)
```
