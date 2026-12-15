# V2-to-v3 bridge and the old-writer fence barrier

[`erdos1052-a55-v2-v3-fence-bridge.py`](erdos1052-a55-v2-v3-fence-bridge.py)
has two deliberately separate results. It does not migrate or resume the
search and it does not install a fence on the saved log.

## The saved prefix is semantically compatible with v3

The read-only qualifier holds the existing v2 writer lock, clones the pinned
production cache twice, and replays all 21,273 saved operations independently
through the pinned production-v2 and production-v3 `derive_at` semantics.
Both replays produced the same operation documents and the same final state:

* operation head
  `d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5`;
* 193 pending work items, 210 visits, two prunes and no solution;
* work digest
  `9a663680e49a65f8028c56299540d02dcc23308730e9e1b9d24aa39759b4e1f5`;
* bridge digest
  `414ef904e36ffebcf8c8b9c122d8eb1938be6877ad21c7ce7751f891ef4b094b`.

Thus the new fourth rule does not retroactively change the saved prefix. This
proves a semantic boundary only. A bounded v3 suffix runner still has to bind
that exact bridge state, sequence and operation head.

This qualifier is read-only and runs under the cooperative v2 flock, but its
manifest, operation and cache reads are pathname-based rather than an
adversarial no-follow, inode-anchored snapshot. The separately audited
compressed-log qualifier supplies that stronger v2-prefix read boundary. The
result here should therefore be used as evidence of v2/v3 semantic agreement,
not as an ownership or hostile-filesystem handoff proof.

## Replacing only the lock pathname is not a fence

The fixture test also rejects a tempting ownership protocol. While holding
the old flock, one can atomically replace `<event-log>.lock` by a symlink to a
directory. This blocks every v2 writer which opens the pathname afterwards
and survives the tested replacement crash points.

It does not block a process which called `open()` just before replacement but
has not yet called `flock()`. The pinned v2 `exclusive()` opens the lock inode,
then flocks that descriptor, and does not compare the inode with the pathname
after acquiring the lock. Once the installer releases its flock, the stale
descriptor can acquire the now-unlinked inode and proceed. The self-test
reproduces that race deterministically.

Therefore a lock-path replacement cannot authorise ownership transfer. A
production handoff needs at least one of:

1. a changed old writer which rechecks a durable fence or lock identity after
   acquiring the flock;
2. externally verified quiescence and termination of every process capable of
   holding a pre-opened old descriptor, followed by installation before old
   execution is allowed again; or
3. relocation or disabling of the legacy data path under a separately audited
   prepared/committed protocol, so even a stale descriptor cannot load or
   append the old authority.

The last alternative changes production ownership and has not been
implemented or tested here. A local marker also cannot detect a coordinated
rollback of all local authorities; the independently retained witness from
the persistent-handoff note remains necessary.
