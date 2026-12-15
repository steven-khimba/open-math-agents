# Independent v3 branch prototype

The old-writer fence is unnecessary if the new search is explicitly a fork,
not an ownership transfer. The old v2 log and a new v3 branch may share one
immutable origin prefix while retaining separate cache identities, histories,
heads and completion claims. Neither history can be appended to, merged into,
or used as an exact-once continuation of the other.

[`erdos1052-a55-independent-v3-branch.py`](erdos1052-a55-independent-v3-branch.py)
implements only a fixture initializer and validator. It has no production
creation or search command and has not created a real branch.

While holding the cooperative v2 lock, the initializer opens an inode-anchored
view of the legacy log, captures the canonical manifest and cache document,
and validates each selected operation through the pinned v3 semantics. It
builds a new bounded compressed store and a new cache identity in an otherwise
absent temporary directory. The store predecessor binds a random branch ID,
legacy inode identities, manifest and cache hashes, exact operation count and
head, and both engine hashes. Only after the store, cache, origin and branch
descriptor have been fsynced and checked against byte and free-space limits is
the complete directory renamed to its final path. The source lock is released
after publication.

The branch descriptor states `independent-no-merge`, `this-branch-only`,
`origin_may_advance_independently=true`, `merge_supported=false`, and has no
continuation runner. Later movement of the old log neither invalidates nor
extends the branch. It may duplicate work performed on the old branch, and no
claim of exact-once coverage across the two histories is valid.

The temporary self-test creates two 17-operation branches from the same saved
origin. Their semantic states and origin heads agree, while their branch IDs,
origin digests, cache IDs and store identities differ. It also checks that
pre-publication interruptions expose no final branch and that a branch visible
after the atomic rename validates completely. All test branches are removed.

This removes the old-writer fencing requirement only by abandoning takeover
and merge semantics. Production use still needs:

1. an independently audited full-prefix branch creation using the already
   verified 21,273-operation v2/v3 bridge;
2. a bounded v3 suffix runner which locks and appends only this branch's store
   and cache, starting at its exact operation head and semantic state;
3. crash-qualified external head retention for the new branch;
4. an explicit operator rule that the old and new histories are never merged
   and that any completeness claim names exactly one branch.

A local party able to rewrite and rehash every branch artefact remains outside
the prototype's integrity model. An independently retained expected descriptor
or append-only witness is still required for rollback detection.
