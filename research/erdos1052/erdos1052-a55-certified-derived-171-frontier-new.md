# Certified read-only 171-item `a = 55` frontier artefact

## Result

`checkpoints/a55-certified-derived-frontier-171-20261206-01.json` is a new,
create-only research artefact containing the ordered remainder of the frozen
177-item frontier after six independently reviewed whole-item closures:

| frozen 177 index | state ID prefix | certificate |
|---:|---|---|
| 86 | `3e46349de0d2` | short-cursor DFS, 8 operations |
| 144 | `dd7dabff4b20` | small DFS, 5 operations |
| 170 | `63bc9d69ff97` | bounded DFS, 29 operations |
| 173 | `2787a9c48a89` | small DFS, 8 operations |
| 175 | `ad465eac43ce` | bounded DFS, 22 operations |
| 176 | `d4b0505eaeb3` | small DFS, 5 operations |

The result has 171 items: 164 stable states and seven candidate
continuations. Their ordered canonical digest is
`6d670bd2921b4e32bb7dc377980feddf1d093c3390ffcfd137cea97d0ed8c712`.

This is not an executable checkpoint. It does not update the persisted search
branch, cache, event log or production state, and it does not claim that any
of the 171 remaining items, the full `a = 55` case, or Erdős 1052 is solved.

## Lineage and integrity

The generator pins the immutable 177-item source by file hash, canonical
document digest and ordered work digest. It also pins all three proof scripts
and their explanatory notes. Before removing an item, it independently checks
the frozen source index, stable-state kind, full state ID and canonical work
digest.

Each generation reruns the three exact certificates under isolated Python and
requires their exact success markers. The proof scripts themselves reconstruct
the saved semantic branch and exhaust all children of the six selected states.
The generator snapshots its inputs, rejects overwrite and symlinked destination
parents, publishes through a read-only staged hard link, and checks that every
pinned input remains unchanged.

Pins for this derivation are:

- 177-item source SHA-256:
  `c718787b4b3bf150ec3b5f300c8db986591b9d2262aa8f657a6245029cd6309f`
- generator SHA-256:
  `e4ff3d9c851ffc4332446984637ebb1633e18b5958a89a6d939889230a951fe1`
- self-test SHA-256:
  `845c521fbdf962d28173c80abcff3fe209484dd0f2b041ab4de0e846b927193f`
- output file SHA-256:
  `ab5080339e212dc5516c6ec581864516f8177c202362dd6a63c85102a356b3b3`
- output canonical document digest:
  `d2dc4205d7a7f19742ab25a0cc6f5ab63a5431c88e0d28d87bedeaaf4828e360`

## Verification

The self-test generated two byte-identical temporary artefacts with a fixture
certificate runner, then generated the exact expected bytes with all three real
certificate replays. It checked the ordered remainder directly against the
source, immutable permissions, collision refusal, staged-write failure cleanup,
symlink-parent rejection, optimisation refusal and source preservation.

Observed result:

```text
a55 certified derived 171 frontier self-test: PASS (temporary outputs only; ordered 177 - 6 = 171)
```

The final create-only generation observed:

```text
a55 certified derived 171 frontier: PASS (177 - 6 = 171; digest=d2dc4205d7a7f19742ab25a0cc6f5ab63a5431c88e0d28d87bedeaaf4828e360; file_sha256=ab5080339e212dc5516c6ec581864516f8177c202362dd6a63c85102a356b3b3)
```
