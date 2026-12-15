# Descriptor-bound journal storage fixture

`erdos1052-a55-dirfd-journal-fixture.py` closes one isolated storage race from
the process-supervisor prototype. It cannot import or invoke an Erdős 1052
runner and does not touch a checkpoint, cache, suffix authority or production
journal.

The root is opened component by component from `/`. Every component uses
`O_DIRECTORY | O_NOFOLLOW`, so neither the final root nor an intermediate
component may be a symlink. The fixture retains the resulting directory file
descriptor and its device/inode identity. Lock creation, temporary creation,
publication, reading, failed-publication cleanup and directory fsync are all
relative to that descriptor. No journal operation resolves the supplied path
again.

The journal itself records the bound root identity. Writes use an exclusive
regular temporary, fsync it, atomically replace `supervisor.json` with
`src_dir_fd` and `dst_dir_fd` set to the retained root, then fsync the root.
Reads use `O_NOFOLLOW`, bound size and link count, compare the open file before
and after reading, and compare it to the name still visible through the same
root descriptor.

## Stateful tests

The self-test covers:

- a normal descriptor-bound write/read round trip under an inode-bound lock;
- renaming the root and creating an attacker-controlled replacement at the
  original path while the handle remains open: later writes reach only the
  original inode, and the replacement remains byte-for-byte unchanged;
- rejection of a symlink root and a symlink intermediate component;
- rejection of a symlink journal on read, followed by safe atomic replacement
  of the link itself without changing its external target; and
- repeated rejection of a multiply-linked lock, proving the failure path does
  not leak its newly opened file descriptor; and
- rejection and cleanup of an oversized publication.

This qualifies descriptor-relative storage for the lifetime of a retained
handle. It does not authenticate a root reopened after every owner has died:
that requires a separately pinned root identity or a persistent owner which
keeps the descriptor open.

The lock is cooperative, not adversarial. A same-privilege writer can unlink
and replace `.lock` while it is held, creating a second lock inode and split
brain. Interrupted `.supervisor.json.<hex>` temporaries from owner death are
not inventoried or bounded. The document digest detects accidental corruption
but is unkeyed, and `sequence` is not compared with an external authority, so
the fixture supplies no anti-rollback guarantee. These findings are explicit
production blockers, alongside process recovery, resource containment and
real-runner integration. The fail-closed production caller must remain
disabled until those independent requirements and the eventual combined
caller pass review.
