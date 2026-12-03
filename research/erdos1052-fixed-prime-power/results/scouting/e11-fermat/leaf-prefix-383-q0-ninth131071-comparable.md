# Ninth leaf 131071 with comparable charged nonleaves

In the late \(3^{11}\) Fermat case \(a=2^t\), \(t\ge94\), take the
retained ordinary forest whose first nine leaves are
\(11,19,23,31,47,127,383,8191,131071\). Suppose every later leaf is
neutral and exactly two nonleaves \(p<q\) each spend one unit of charge.
The comparable case, in which \(q\) lies above \(p\), is impossible.
The continuation allows arbitrarily many later neutral leaves.

The [retained gain window](e11-charged-root-floor.md) is
\((2-2^{-117},2)\). The [charge deletion bound](leaf-prefix-383-q0-charge-deletion.md)
supplies bit 68 for the shadow after deletion of the charged path.
The [ninth-specific projected menu](hard-prefix-383/ninth131071/README.md)
gives \(q<2^{64}\) for both ancestries. The continuation uses this strict
ceiling \(H=2^{64}\) in the earlier [required-gain floor](leaf-prefix-383-q0-ninth524287-tenth.md)
as well as the new test below.

## Marked component and the second charge

In increasing-label search order, let \(L\) be the current cutoff. If
neither charge has appeared, then \(p\ge L\) and \(q\ge6p-1\). Indeed, at
\(q\) an ordinary child on the path from \(p\) has label at least \(p\),
and its label divides \((q+1)/6\). Consequently the search can close
when \(6L-1\ge H\).

When \(p\) has appeared and \(q\) is still owed, let \(x\) be the open
component containing \(p\). If \(q\) consumes \(x\) directly, then
\(q=6xn-1\) for a positive integer \(n\) with \(3\nmid n\). The first
multiplier tested is \(\lceil(L+1)/(6x)\rceil\). Only candidates proved
composite are discarded. The bounded scan accepts the branch if a
candidate survives, or if it has checked four admissible candidates and
a fifth remains below \(H\). If \(q\) reaches \(x\) through another
vertex, the first parent \(y\) of \(x\) must be neutral and satisfy
\(y\ge L\), \(2x\mid y+1\), and \(3\nmid y+1\). The existing screened
parent lower bound gives \(y\ge Y\), so this route requires
\(6Y-1<H\). These tests also apply when the parents have additional
ordinary children.

## Four disjoint shards

The unmodified required-gain checker traversed a depth-15 split with
assignments \(i\bmod4\). Shard zero completed and shards one through
three reached their node limit. If a capped pass reports \(s\) split
positions reached, every assigned position of index strictly below
\(s-1\) has completed. The split counter increments before descending
into each position and the global node-limit exception ends the pass.
Hence position \(s-1\) remains in the continuation even when the pass
has already exited that position.

The [marked-component patch](leaf-prefix-383-q0-ninth131071-comparable-marker.patch)
only invokes its added test at depth 15 or deeper in these runs, matching
the scope of the existing comparable-charge check. It changes no node
above the split and therefore preserves the full split census and order.
The resumed run for each capped shard skips only the assigned positions
established by its first pass and closes every other assigned position.
All complete shard traversals counted 76,116 split positions. The seven
passes visited 14,164,470 nodes in total.

The [receipts](leaf-prefix-383-q0-ninth131071-comparable.out) give the
exact node counts and the [auditor](leaf-prefix-383-q0-ninth131071-comparable-audit.py)
checks the combined coverage. The auditor can also replay all passes.
From this directory, build the checker variants as follows.

~~~sh
scratch=$(mktemp -d)
cp hard-prefix-383/eight-charge-deletion-capped.cpp "$scratch/direct.cpp"
patch "$scratch/direct.cpp" < leaf-prefix-383-q0-ninth524287-tenth-floor.patch
cp "$scratch/direct.cpp" "$scratch/marker.cpp"
patch "$scratch/marker.cpp" < leaf-prefix-383-q0-ninth131071-comparable-marker.patch
c++ -O3 -std=c++20 "$scratch/direct.cpp" -lgmpxx -lgmp -o "$scratch/direct"
c++ -O3 -std=c++20 "$scratch/marker.cpp" -lgmpxx -lgmp -o "$scratch/marker"
python3 leaf-prefix-383-q0-ninth131071-comparable-audit.py --checker-dir "$scratch"
~~~
