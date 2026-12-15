# Three more complete a55 states close by tiny exact DFS trees

Three distinct stable states in the immutable 177-item `a=55` frontier have
complete descendant trees of only 5, 8 and 5 engine operations. Every branch
ends either in an elementary candidate rejection or a strict exact-abundance
upper-bound obstruction.

These are closures of the complete saved work items, not samples or isolated
children. They are disjoint from the separately audited index-86 short-cursor
closure. Applying all four certificates logically reduces the 177-item view to
173 items. No saved frontier has been rewritten.

| source index | state ID prefix | complete candidate path | operations | largest factor input |
| ---: | --- | --- | ---: | ---: |
| 144 | `dd7dabff4b20` | `105` rejected; `107` child closes | 5 | 67 bits |
| 173 | `2787a9c48a89` | `39` rejected; `41 -> 43` child closes | 8 | 66 bits |
| 176 | `d4b0505eaeb3` | `25` rejected; `27` child closes | 5 | 59 bits |

## Exact exhaustion

At index 144 the prepared parent cursor has exact interval `[105,107]`.
Row 105 fails the small-primary sieve. Row 107 is prime and creates child
`25808e88...89beab`, whose exact remaining-abundance upper bound is below its
residual. The parent cursor then returns no item.

At index 173 the parent cursor has exact interval `[39,41]`. Row 39 fails the
small-primary sieve; prime row 41 creates child `dbb48c05...84b2f5`. That
child's complete cursor yields only prime row 43, producing
`cc0ad7fb...59478b`. The final child closes by the exact abundance bound, then
both the child and parent continuations return no item.

At index 176 the parent interval is `[25,27]`. Although 25 is a prime power,
its base 5 is already used, so it is rejected. Row `27=3^3` uses the required
new base 3 and creates child `c6476a91...970d5f`, which closes by the exact
abundance bound. The parent cursor then returns no item.

For all three terminal children, the replay reconstructs the exact residual
fraction, mandatory future bases, least future row and rational relaxed bound.
Each exact gap `residual - bound` is positive. The ordered three-record bundle
has canonical SHA-256

```text
a9a2127772e9bca1dc5016cc1f114fe2cd8b7b2ab4978785067cebeab25ab357
```

## Bounded replay

[`erdos1052-a55-three-small-dfs-closures-replay.py`](erdos1052-a55-three-small-dfs-closures-replay.py)
pins the complete 177-item artefact, its canonical and ordered-work digests,
the three exact source indices, state IDs and full-work-item digests, the
saved-head audit, and the generic exact-abundance code. It also hash-pins the
separate index-86 closure replay and checks that item's exact state ID and work
digest, making the combined `177 -> 173` count certificate-bound rather than
an arithmetic inference from four unlinked indices.

It executes the real replacement-stack semantics in memory until each stack is
empty, requiring the exact 5/8/5 operation traces and terminal no-item cursor
outcomes. All 18 factor inputs are independent of the saved cache, are checked
by exact multiplication, and are at most 67 bits. Every factor prime and every
accepted prime or prime-power base is batch-certified with PARI/GP `isprime`.
The replay refuses optimised Python and verifies byte identity of the complete
branch bundle, frontier and pinned sources before and after the calculation.

Recorded command:

```bash
python3 research/erdos1052/erdos1052-a55-three-small-dfs-closures-replay.py
```

This closes three further bounded work items. It does **not** close the other
173 logical items, all of `a=55`, the unrestricted binary exponent, or Erdős
1052.
