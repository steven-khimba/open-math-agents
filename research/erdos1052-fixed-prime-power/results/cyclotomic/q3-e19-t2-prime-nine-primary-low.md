# Exact-nine primary replay, groups below 2800

This prefix of the \((47,53,71,127)\) exact-nine input has
2,800 groups and 16,455 tuples. All are excluded in 295,777,266
completed proof nodes. The [audit and replay manifest](q3-e19-t2-prime-nine-primary-low.out)
counts the union of completed whole groups and disjoint per-option
certificates. Open rows and capped calls supply no exclusions.

Generate the input with `--nine-input 47,53,71,127` and build
the continuation checker with the flags listed in the
[main note](q3-e19-t2-prime-odd-part.md). The initial shard runs
arguments `0 2800 160000`. Run capped groups individually at
1,200,000 nodes, or at 900,000 for the two baseline comparison
groups 1 and 41. The remaining 15 groups use the following
partition, with zero-based option indices.

1. For a group \(g\) with \(n\) ninth-leaf options, run the
   necessary annulus with `g g+1 550000 0 n annulus`. Count only
   closed options. An annulus window hit leaves the option open.
2. Keep the original eight labels and the original metadata for
   the annulus-open options, adjusting the option count on that
   one input line. Run the new row with `0 1 7000000`. When this
   remains capped, try fixed options at 1,800,000 nodes. The
   recorded ledger uses original option indices, even when the
   narrowed checker input has renumbered them.
3. For a fixed option \(i\), list all possible first nonleaves
   with `0 1 CAP i i+1 first-options`. Sort the distinct labels.
   Use half-open slices bounded by the labels at indices
   \(0,1,2,3,6,8\) and one more than the maximum, removing
   duplicates if necessary. Run each with
   `0 1 3600000 i i+1 LOWER UPPER`.
4. On a capped first slice, enumerate the actual first labels
   in that slice. For each label \(p\) list its second moves with
   `0 1 CAP i i+1 second-options p`. Partition the second moves at
   indices \(0,1,2,4,8,13\) and one more than the maximum, as
   above. Run a second slice with
   `0 1 3600000 i i+1 second-slice p LOWER UPPER`.
5. On a capped second slice, for each actual second label \(s\)
   in the slice list the next moves with
   `0 1 CAP i i+1 prefix-options p,s`. Partition those labels
   using the preceding index rule and run
   `0 1 3600000 i i+1 prefix-slice p,s LOWER UPPER`.
   Repeat this through the fourth and fifth nonleaves on capped
   slices, extending the comma-separated prefix each time. The
   fifth slices use cap 6,000,000. For the last option of group
   113, fix each still-open fifth label into its own integer
   interval and use cap 12,000,000. The manifest records the
   resulting exact prefix and interval for every completed slice.

The audit checks per-option identity against the original input.
It marks a tuple excluded only when its successful slices cover
every listed first move. For a first move proved by second slices,
it also checks disjoint coverage of the entire second list.
The same condition applies to a second move proved by third slices.
