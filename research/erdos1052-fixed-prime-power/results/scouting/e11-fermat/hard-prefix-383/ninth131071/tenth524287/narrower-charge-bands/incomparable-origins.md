# Distinct charged origins at a search cut

At an increasing-label cut \(L\), an unselected charged nonleaf has
some current open component or future leaf below it. An open
component's label is the root of the already selected part, so any
extension above that component joins at its current root. Two
incomparable nonleaves require distinct origins, since no ordinary
vertex can have two upward paths. If the smaller charge has already
been selected, the larger charge cannot use the open component that
currently contains it.

For an open root \(x\), a direct charged parent has label \(6xn-1\)
with \(3\nmid n\). The scan checks candidates in increasing order and
stops optimistically on the fifth admissible multiplier or the first
candidate that survives the composite screen. If the path first
visits a different vertex \(y\), that first parent is neutral because
there are no other charges available below the charged vertex on the
same branch. For the check when one charge is already placed, its
marked component was excluded. For the check when both charges are
still owed, their incomparable branches exclude placing the other
charge at \(y\). Thus a known lower bound \(Y\) for \(y\) gives
\(6Y-1\) as a lower bound for the indirect route. A future leaf \(z\)
requires a charged ancestor at least \(6z-1\). Taking the smallest
one or two lower bounds from distinct origins is a relaxation of the
same sorted list of actual charged labels. Both the common ceiling
and the two-path reciprocal inequality can use these lower bounds.

The [patch](incomparable-origins.patch) also tightens the terminal-path
upper bound. Among first parents, it recursively handles the least
screened admissible candidate and applies the ordinary telescoping
bound at the next screened candidate or larger. Once a path's root
has passed the charge ceiling all its ancestors are neutral. This
terminal change applies before the split, so it can change split
ordinals. The distinct-origin check itself only applies at or below
the shape-checking depth.

In the conditional eleventh-leaf case \(2^{61}-1\), the four depth-15
shards at ceiling \(2^{58}\) all reached their 3,800,000 node limit.
The [partial receipts](eleventh61-origin58.out) do not exclude the
branch. Each shard established its assigned split ordinals strictly
below its reported `splits-1`, with that ordinal retained for any
continuation using the same split census.

From this directory, the partial runs can be reproduced as follows.

~~~sh
scratch=$(mktemp -d)
cp ../../../eight-charge-deletion-capped.cpp "$scratch/direct.cpp"
patch "$scratch/direct.cpp" < ../../../../leaf-prefix-383-q0-ninth524287-tenth-floor.patch
patch "$scratch/direct.cpp" < incomparable-origins.patch
c++ -O3 -std=c++20 "$scratch/direct.cpp" -lgmpxx -lgmp -o "$scratch/direct"
export E11_OPTIONAL_LEAF_CHARGE=0 E11_NONLEAF_POSITIVE_KIND=1
export E11_CHARGE_SHAPE=2 E11_CHARGE_DELETION_BITS=68
export E11_CHARGED_NONLEAF_MAX_BITS=58 E11_CHARGE_SCREEN_PARENTS=1
for shard in 0 1 2 3; do
  "$scratch/direct" e11-fermat 117 3800000 15 4 "$shard" \
    23 31 47 127 383 8191 131071 524287 2305843009213693951
done
~~~
