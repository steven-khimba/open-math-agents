# Charged-leaf bands for first-seven prefix (23,31,47,127,383)

In the \(j=1\) class, one new charge occurs on an optional leaf \(p\)
and one on an ordinary nonleaf \(q\). There are three charge units on
the prescribed leaves beyond the already fixed 5 and 11. The normalized
gain in the original retained forest lies in \((2-2^{-114},2)\).

If \(q\) is an ancestor of \(p\), deleting the whole upward path starting
at \(p\) removes both additional charges. The resulting forest still
contains the first seven leaves and can have any number of further
neutral leaves. The cap-three neutral projection has a gap of radius
\(2^{-70}\), replayed in 260,284 nodes. If \(p\) is charged and ordinary,
the next label \(2p-1\) is composite, since it is a multiple of 3. Thus
the full upward path factor is at most \(1+3/(2p-1)\). Removing it changes
the normalized gain by no more than \(6/(2p-1)\). This forces
\(p<2^{72}\) in the comparable case. No early-merge hypothesis is imposed
on the cap-three projection.

For a fixed comparable leaf, refine the projection using its first
supplier \(q_1=mp-1\). Below \(256p-1\), the multiplier has a power of
two, at most one factor 3 and at most one extra ordinary prime factor.
That last factor is at least 11 because the ordinary prime 5 has already
been supplied and 7 belongs to the fixed core. Two such distinct odd
primes already have product at least \(11\cdot13>127\). A side child of
the first supplier survives the path deletion and has no supplier in
the projection. The band checker reserves that child. It can require the
side child when it is outside the forced prefix.

The factor of the removed path is at least \((1+1/p)(1+1/q_1)\) and at
most \((1+1/p)(q_1+1)/(q_1-1)\). Divide the normalized gain window by
these endpoint factors to get an exact projection band. For a lower
bound on \(q_1\), use the same upper factor with that lower label and
retain only \(1+1/p\) for the lower factor. All comparisons use rational
arithmetic with outward rounding. The cutoff and bounds are not claims
that any screened candidate is prime.

- \(p=55340232221128654847\) has only multipliers 132 and 184 below 256.
  Those exact bands reserve 11 and 23, respectively. They and the
  band for all multipliers at least 256 are excluded.
- \(p=108086391056891903\) has only multipliers 48 and 244 below 256.
  The exact 244 band reserves 61. The first parent at multiplier 48
  is charged, so any later successor is neutral. All its candidate
  multipliers below 128 are screened out. The strengthened 48 band
  and the tail, sharpened from 256 to 438, are excluded.

The comparable charged-leaf menu now has just five labels, 6143,
786431, 51539607551, 824633720831 and 26388279066623.

For an incomparable pair, removing both upward paths is still a valid
cap-three projection. Adding the two possible path losses is safe even
if the paths later meet. If \(p=226673591177742970257407\), this implies
\(q<2^{72}\). Deleting just the leaf path retains the charge at \(q\), so
the new bands use exact cap four, with that nonleaf deadline. Below
multiplier 256 the only screened neutral first parent has multiplier
22 and side 11. Screening the remaining initial multipliers sharpens
the tail to \(m\ge604\). The exact band with side 11 is excluded. The
tail is excluded by a 13,618-call chronological depth-fourteen census
with eight modulo-eight parts. Subdivision replaces capped parts by
their corresponding modulo-sixteen or modulo-thirty-two parts. All
parts close, so the largest optional charged leaf is excluded in both
shapes. For the next-largest leaf \(55340232221128654847\), the exact
incomparable band at multiplier 184 with reserved side 23 is excluded.
For higher multipliers, recursively factor the shift of each prospective
side child. Every ordinary descendant belongs to the projected forest.
The screen rejects repeated ordinary supply, a use of 5 other than its
fixed supply by 19, a fixed-core label, an extra small leaf, an extra
charged leaf, or more than one nonprescribed charge. After this hereditary
screen the further multipliers below 8192 are 454, 592, 2056, 2092, 2206,
3046, 3322 and 5872. All eight exact bands are excluded. The tail from
8192 is excluded in a second 13,618-call census, with the same disjoint
modulo-eight partition and subdivisions. The two largest screened
optional charged leaves are therefore excluded in both shapes.

For \(p=108086391056891903\) and incomparable charges, the neutral
first-parent multipliers below 8192 surviving the hereditary screen
are 244, 1468, 2356, 3544 and 7288. All five exact reserved-side bands
are excluded. In the tail, a candidate projected forest with gain
\(G\) need not admit the first parent required by its normalized
deficit. Put \(S=G(1+1/p)\) and \(\tau=2-2^{-114}\). If \(S<\tau\),
then the first parent \(v=mp-1\) must satisfy
\[
       \frac{S}{2-S}<v<1+\frac{2S}{\tau-S}.
\]
The left bound uses the gain of that vertex. The right uses the
telescoping cap of its full upward path. For a state with an outward
gain interval, use the lower gain to bound \(v\) from below and the
upper gain to bound it from above. If the upper gain times \(1+1/p\)
is at least \(\tau\), retain the case.

The multiplier contains exactly a power of two and the product of its
side children. If the upper multiplier divided by two is below the
next projected label, no future child can be a side child. All possible
side children are then among the current open slots, since their
supplier is on the deleted path. Enumerating this finite multiplier
interval and screening candidate parents can exclude the whole state.
The verifier leaves an interval unresolved if the enumeration bound is
too large. This interval cut excludes the prior relaxed witnesses in
two shards. It applies only at or below the audited partition depth,
so all 13,618 chronological calls retain the same ordinals. All shards
and subdivisions close, excluding this third-largest leaf in the
incomparable shape too.

Thus in either shape the charged optional leaf is one of 6143, 786431,
51539607551, 824633720831 and 26388279066623. A valid optional
charged-leaf ceiling for the full \(j=1\) class of this prefix is
\(2^{45}\). The class still has open continuations below that ceiling.

Run the ledger and multiplier audit with `python3 audit-leaf-charge.py`.
For numerical replay, compile each checker source with
`c++ -O3 -std=c++20 source.cpp -lgmpxx -lgmp -o executable` and pass
`--checker-dir` with the directory holding all corresponding executable
stems. The checker `leaf-charge-required-band.cpp` may be shared from the
parent directory. The remaining target is still open.

## First additional neutral leaf

The charged-leaf menu (p\in\{6143,786431,51539607551,824633720831,
26388279066623\}) holds for both ancestor configurations. Consider
removing the upward paths of all additional neutral leaves. Each
retained vertex still has all its children. The projected forest has
exactly eight ordinary leaves, with (p) eighth. Its charge is at most
five beyond 5, 11 and 19, with any of that charge allowed to disappear.
The projection checker imposes no early nonpure supplier condition.
`projection-budget.cpp` excludes the interval \((2-2^{-62},2)\) on
all five projected cases.

Every neutral ordinary leaf is a Mersenne prime. If all additional
neutral leaves exceed \(2^{61}\), their exponents are at least 67,
since the exponent of a Mersenne prime must itself be prime. A path
beginning at \(r\) has factor at most \(1+2/(r-1)\). The normalized
loss on removing these paths is bounded by the sum of the individual
upper losses, including when paths join, and satisfies
\[
  \sum_{e\ge67}\frac{4}{2^e-2}
   \le 4\sum_{e\ge67}2^{1-e}=2^{-63}.
\]
Together with the original deficit \(2^{-114}\), this would put the
projection inside the excluded band. The first additional neutral
leaf \(n\) thus exists and its screened menu is 8191, 131071, 524287,
2147483647 and 2305843009213693951.

The full-forest checker with the original gap and early supplier
condition uses zero additional leaf charge beyond the prescribed
charged leaf. For the ten cases with \(n\) one of the two largest
menu labels, \(p,n\) occupy ranks eight and nine in sorted order.
For \(n=524287\), if \(p>n\) the only possible intervening ordinary
leaf is 2147483647. Replaying presence and absence whenever that
label is below \(p\) covers the ordered prefixes. All 15 pairs with
\(n\ge524287\) close. The remaining possibilities have
\(n\in\{8191,131071\}\) and one of the five charged labels.

`python3 audit-ninth-menu.py` checks the ledgers, source hashes and
finite disjoint case coverage. Pass `--checker-dir` with the compiled
`projection-budget` and `eight-tight` binaries to rerun all five
projections and all terminal full-forest rows. Build the first binary
from the source in this directory and the second from `../eight-tight.cpp`
with C++17 and GMP, as above.

For the four larger choices of \(p\) with \(n=131071\), \(n\) must
be the eighth leaf. The `leaf-charge-fixed` checker prescribes that
rank and requires the one additional charged leaf to equal \(p\).
It allows intermediate neutral leaves and any location for the single
remaining charged nonleaf. All four runs close within 750,000 nodes.
To include these four replays, place the `leaf-charge-fixed` binary
built from the corresponding source in the same checker directory.
The six pairs still open in this ledger are the five choices of \(p\)
with \(n=8191\), and \((p,n)=(6143,131071)\).

In the pair \((786431,8191)\), the ordered prefix without either
131071 or 524287 before 786431 is excluded in 408,021 nodes. Those
are the only two possible intervening leaves, so one of them must
be present in that pair.

Two remaining pairs also admit a nonleaf deadline. Remove the
upward path starting at the charged nonleaf \(q\). In both ancestor
configurations the charged leaf \(p\) remains, because a leaf cannot
be an ancestor of \(q\). The neutral first extra leaf 8191 and all
other leaves remain. The projection uses cap four and no early
nonpure condition. The gap of radius \(2^{-64}\) is excluded for
\(p=51539607551\) and \(p=26388279066623\), in 247,253 and 238,781
nodes respectively. Since \(q\equiv2\pmod3\), its first parent, if
any, is at least \(4q-1\). The normalized loss of the path is at most
\(6/(2q-1)\). For \(q\ge2^{66}\) this and the original deficit are
less than \(2^{-64}\), so both pairs require \(q<2^{66}\).
Compile `nonleaf-charge-projection.cpp` under the same name to replay
these projections from the auditor.

The same ordered-prefix check excludes the branch with no neutral
leaf between 8191 and any of the three larger choices of \(p\).
Their second additional neutral leaf must be one of 131071, 524287
or 2147483647. The three replays use 271,586, 268,717 and 267,144 nodes
in ascending order of \(p\).

The sharper nonleaf deadlines below use the same path deletion. A
proved radius \(2^{-b}\) forces \(q<2^{b+2}\) by the same loss bound.
The row with \(p=6143\) prescribes both extra leaves in order and has
zero charged-leaf reserve, because 6143 has already spent that charge.

| Charged leaf \(p\) | First neutral \(n\) | Gap bit \(b\) | Nodes | Bound on \(q\) |
| ---: | ---: | ---: | ---: | ---: |
| 6143 | 131071 | 66 | 220715 | \(<2^{68}\) |
| 786431 | 8191 | 66 | 297297 | \(<2^{68}\) |
| 51539607551 | 8191 | 63 | 247256 | \(<2^{65}\) |
| 824633720831 | 8191 | 66 | 244770 | \(<2^{68}\) |
| 26388279066623 | 8191 | 62 | 238782 | \(<2^{64}\) |

The label pair \((6143,8191)\) and the five rows above remain open.

With the resulting deadline on \(q\), the comparable shape for
\((p,n)=(6143,131071)\) closes in 905,060 nodes. The specialized
checker marks the prescribed leaf 6143 and updates its marked open
ancestor whenever a new supplier consumes that slot. When the charged
nonleaf is selected, it is comparable precisely when it consumes
that marked ancestor. A charged nonleaf selected before 6143 cannot
be its ancestor because labels strictly increase upward. Use the
`leaf-charge-prescribed-shape` binary for this replay. The remaining
shape for this pair is incomparable.

The path reinsertion refinement uses a projected gain interval
\([G_-,G_+]\) and the original lower endpoint \(\tau=2-2^{-114}\).
When \(G_+<\tau\), an admissible first removed vertex must satisfy
\[
 q>\frac{G_-}{2-G_-},\qquad
 q<\frac{1+3G_+/(\tau-G_+)}{2}.
\]
The first inequality uses the factor \(1+1/q\) alone. The second uses
\(1+3/(2q-1)\) as an upper bound for the entire removed path.
Every child of \(q\) is a distinct open terminal of the projected
forest, and \(q+1=3\cdot2^a\) times the product of those children.
For each admissible \(q\), try its neutral successor and then each
further successor. At a partial gain interval \([S_-,S_+]\) below
\(\tau\), a next label \(v\) must lie between
\(S_-/(2-S_-)\) and \(1+2S_+/(\tau-S_+)\). Its shift is the
previous tip times a power of two and a product of unused open
terminals. The upper endpoint uses the generic upward-path factor
\(1+2/(v-1)\). If the gain could already lie in the original window,
if any necessary label could reach the projected continuation cutoff,
or if a path reaches the fixed recursion limit, the checker accepts
that reinsertion as possible. These alternatives only retain branches.
Exact completed projected forests have no future slots. At a partial
projection, a reinserted label below the continuation cutoff cannot
use a new projected child, because children are smaller than parents.
This justifies applying the same test to a continuation gain interval.
The binary is `nonleaf-charge-compatible-full-state`.

Starting from \(q<2^{68}\), eleven consecutive reinsertion bands
with gain bits 64, 62, 60, 58, 56, 54, 52, 46, 40, 38 and 36 yield
\(q<2^{38}\) for \((6143,131071)\). Each band uses the immediately
preceding upper deadline, and a gain bit \(b\) excludes the remaining
range \(q\ge2^{b+2}\). For first neutral leaf 8191, the reinsertion
bounds for \(p=786431,51539607551,824633720831,26388279066623\), in
order, are \(q<2^{66},2^{62},2^{66},2^{62}\). The last three of these
pairs also exclude the comparable shape, in 406,293, 400,191 and
394,953 nodes in ascending order of \(p\).

Two more adjacent bands at bits 34 and 32 sharpen the deadline from
\(q<2^{38}\) to \(q<2^{34}\) for \((6143,131071)\). The earlier
\(q<2^{42}\) already suffices to exclude both cases without the next
neutral label 524287. With 2147483647 absent or present the exclusions
use 692,741 and 767,449 nodes respectively. Both labels are Mersenne,
so excluding the label excludes only its appearance as a leaf. In the
remaining incomparable shape, 524287 is the tenth ordinary leaf.
The two cases with 524287 present reached the 950,000-node cap in this
four-way replay. The `leaf-charge-prescribed-neutral` binary implements
the two optional Mersenne-label exclusions.

With the tenth leaf retained in the projection, consecutive bands
at bits 30 and 28 sharpen the deadline further to \(q<2^{30}\) in
1,023,844 and 1,583,231 nodes. The next band at bit 26 reached its
1,900,000-node cap.

## Finite subtree below the charged nonleaf

In the incomparable branch with \((p,n)=(6143,131071)\), the subtree
below \(q\) cannot contain leaf 6143 and contains no additional
charged nonleaf. Its remaining available leaves below \(2^{30}\)
are 5, 11, 23, 31, 47, 127, 383, 131071 and 524287. As 5 already has
its unique parent 19, the generator treats 19 together with 5 as one
atom. All generated internal vertices below \(q\) are neutral. For
each nonempty group of rooted subtrees on disjoint leaf supports, it
tries a parent with shift equal to their root product times a positive
power of two. It also tries \(q\) with three times that shift. An
existing rooted label uniquely determines its immediate children
by factorization, so claimed disjoint supports suffice for unique
supply. The integer product bound makes each combination loop finite.
Induction on the parent label shows that the group generation includes
all possible subtrees. A failed compositeness screen discards a label,
while a surviving label may be retained in the menu without a separate
primality certificate. As a smaller cross-check, an independent
factorization sweep for labels below \(2^{18}\) recovered the same
188 rooted labels and 201 charged nonleaf labels.

There are 6,335 candidate rooted labels below \(2^{30}\), including
the nine atoms. The 7,524 candidate choices for \(q\) have arity
counts 1,891, 3,260, 1,957, 395 and 21 for arities one through five.
At a chronological cutoff, any candidate \(q\) still to be selected
must have every child-to-parent edge crossing that cutoff backed by
an open slot. Each subtree with at least two children of \(q\) uses
an atom no larger than 131071, because at most one available atom
is larger. A unary subtree uses an atom no larger than 524287. After
the corresponding atom deadline every still feasible \(q\) has an
edge crossing the cutoff, so testing trees indexed by open slots
covers all candidates. Slots record the actual subtree below their
labels by unique factorization. The test only removes a partial
forest when every remaining candidate tree is inconsistent.

At the original gain gap, arities two through five close in 454,387,
45,219, 6,132 and 3,801 nodes respectively. Only the unary charged
nonleaf can remain in this specific leaf pair. Run
`python3 audit-carrier-tree.py` to regenerate the menu, check its
checksum, and verify all certified arity rows. The optional
`--checker-dir` uses `leaf-charge-carrier-arity` to rerun them.

In the unary remainder, the reinsertion step can use only a single
child for \(q\), and that child cannot be the projected terminal
above 6143. This follows from incomparability. Every later successor
on the removed path may still have any allowable number of children.
The resulting bands at bits 26, 24 and 22 close in 2,005,773,
1,925,064 and 1,522,995 nodes, giving \(q<2^{24}\) in the unary
remainder. The additional replay binary is
`nonleaf-charge-compatible-unary`.

The smaller menu below \(2^{24}\) has 421 unary candidate charged
nonleaves. The least atom in the unique subtree of each candidate
partitions this menu into eight disjoint classes. After the largest
possible least atom of a class has passed the cutoff, every candidate
in that class must have at least one edge crossing the cutoff. The
same open-slot test applies. The selected charged nonleaf is required
to be a label from the current class. All eight replays at the
original gap close.

| Least atom | Candidate labels | Nodes |
| ---: | ---: | ---: |
| 11 | 154 | 582721 |
| 19 | 139 | 436741 |
| 23 | 43 | 430660 |
| 31 | 49 | 250402 |
| 47 | 15 | 590022 |
| 127 | 5 | 442346 |
| 383 | 14 | 125971 |
| 524287 | 2 | 204722 |

This completes the pair \((p,n)=(6143,131071)\), including both
ancestor configurations and any number of further neutral leaves.
`audit-carrier-tree.py` verifies the smaller menu and the disjoint
coverage. `leaf-charge-carrier-unary-anchor` is the binary for the
last eight replays. For the \(j=1\) class, only the five charged-leaf
choices with first additional neutral leaf 8191 remain. The earlier
ninth-menu ledger records the independent restrictions on those
five pairs.
