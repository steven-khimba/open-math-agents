# Read-only full-history bridge qualification

`erdos1052-a55-full-bridge-qualifier.py` is a wrapper around the independently
audited v2-to-v3 semantic bridge. It leaves that bridge module unchanged.

The wrapper holds the existing cooperative event-log lock for the entire
qualification. Under that lock it:

1. fingerprints the raw manifest, every operation record and every externally
   bound source/cache file;
   for a full run, it rejects any extra or missing operation and checks the
   pinned manifest and final head while the lock is held;
2. replays the requested prefix through the pinned bridge in a temporary
   directory next to the module;
3. constructs and verifies the exact v3 bridge and derives its first v3
   operation in isolated cache clones;
4. enforces a 64 MiB per-file limit, a 256 MiB aggregate scratch limit and a
   1.5 GiB post-operation free-space reserve; the pinned bridge writes only
   two cache files with at most one atomic temporary file, so the 192 MiB
   simultaneous-file ceiling is below the aggregate quota;
5. fingerprints all source material again and requires byte-for-byte equality;
6. removes the temporary directory without publishing a bridge, cache, segment
   or operation.

The `selftest` action exercises a copied 17-operation prefix. The `qualify`
action additionally pins the production manifest, operation count and final
head, then requires the previously audited terminal state: 193 pending work
items, 210 visits, two prunes, zero exact events and no solutions.

This remains a read-only qualification. It does not fence the old writer,
publish a durable bridge, migrate the compressed store, append the derived v3
operation or provide a search runner. A successful result establishes that the
complete committed v2 history has one exact, reproducible v3 continuation
boundary; it does not transfer production ownership.

The production event-log lock is the only lock held. External source and cache
files have separate cooperative writers. The wrapper anchors their inodes and
hashes them before and after the replay, so it fails if their pathname identity
or contents change; it does not prevent an external writer from attempting a
change during the qualification.

## Full qualification result

After the wrapper passed independent audit, the final module SHA-256
`df3cb37d50712042b943205b5a03837eb31033be364c25975c0254556afda664`
completed a full read-only run on 2026-12-06. The result was:

* 21,273 historical operations replayed under v2;
* historical head
  `d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5`;
* 193 work items, 210 visits, two prunes, zero exact events and no solutions;
* bridge digest
  `dca8e9a2d0f1fe73ac6830998d3db6944a3517886d0c5b9441e64d6128471826`;
* boundary digest
  `b499d4d5c5d2e04a8f1e38e7673541f701ad20edbf898e75d3d9f80e101b9d3f`;
* successor manifest digest
  `9fbfb24a99a99a1763520d9d7ee38152c97fc68fec62f935bd43a2d711bfc6cd`;
* first uncommitted v3 operation at sequence 21,273, with digest
  `8ac117028dbade9d51198406886fb69b8768fb137b449e8de310d56a1a4d0d59`
  and outcome `candidate_no_item`;
* 359,940 bytes of qualification scratch, below every limit.

The aggregate operation-file fingerprint was
`9ac1d208af90c93ef5b8aae2f14a81e8c4508cfd796a7273003a7f7ece1d715f`.
The before/after fingerprints matched, the production manifest remains
`03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446`,
and the temporary directory was removed. The derived v3 operation was not
appended, so the saved frontier and coverage did not advance.
