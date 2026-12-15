# Production-v2 event DFS: first bounded batch

Status: **one batch run; incomplete and not restarted**.

The independently approved adapter
`erdos1052-a55-event-dfs-production-v2.py` at SHA-256
`4ad0d7b5c165459623703db62156a2cc6ee7295767a64b5a976c7033af6d7cff`
initialised these separately named artefacts:

- event log: `checkpoints/a55-simple5-event-dfs-production-v2-log/`;
- cache: `checkpoints/a55-simple5-event-dfs-production-v2-pari-cache.json`;
- cache identity: `69983e71-dc13-4d3f-832c-6135e8e1bb38`.

Initial status was 186 work items, zero operations, 197 baseline visits,
zero prunes, zero exact-prune events and no solutions.  The fresh cache was an
exact content clone with 26 factorisations and 1,290 classifications.  All
four v2 source artefacts matched their pre-initialisation hashes.

Exactly one command was issued with a 45-second wall guard, a 512 MiB Python
RSS guard and a limit of 1,000,000 operations.  The wall guard fired and the
process exited 124 after terminating/reaping GP.  It was not restarted.

Full semantic replay of the committed prefix passed and reported:

- operations: 21,273, sequences 0 through 21,272;
- work items: 193, so the search is incomplete;
- visits: 210, comprising the 197 baseline plus 13 committed visit deltas;
- prunes: 2, both ordinary support prunes;
- exact-prune events: 0;
- solutions: none;
- cache: still 26 factorisations and 1,290 classifications.

Committed operation outcomes were:

- 20,668 candidate positions with no yielded item;
- 578 rejected candidates: 298 cached large non-prime-powers, 225 forbidden
  gcds, 41 sieve failures, 13 non-prime-powers and one cost rejection;
- 13 accepted candidates producing child states;
- 9 prepared candidate cursors;
- 3 state closures for required-budget failure;
- 2 support-pruned states.

The last committed operation is sequence 21,272, a `candidate_no_item`
transition with digest
`d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5`.
The manifest SHA-256 is
`03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446`;
the post-batch cache SHA-256 is
`bdc41640b91f4eb9888ef00dff3a52448f699475f50c23442f0d372ee368a06d`.

After the batch, every original v2 source hash still matched.  No adapter or GP
process remained.  This is progress within the first pending subtree only; it
does not exclude that subtree, complete a=55, or add the fourth exact-state
certificate.
