# Charged leaf 786431 with first neutral 8191

The parent ledger gives \(q<2^{66}\) and requires the next neutral
to be 131071 or 524287. Reinsertion bits 52, 44 and 38 give a uniform
\(q<2^{40}\). The bit-32 reinsertion band gives \(q<2^{34}\) when
524287 is next. It gives the same deadline for the comparable shape
regardless of the next neutral. In the comparable calculation, the
first reinserted children of \(q\) must include the projected terminal
above the retained charged leaf. At a continuation cutoff beyond
\(q\), that terminal already appears. The comparable test otherwise
relaxes the ancestry constraint.

The menu below \(q\) includes the charged leaf 786431 as a possible
atom. For the comparable shape it is required in the subtree, and
for the incomparable shape it is excluded. A case with next neutral
524287 omits 131071 from the menu. Both shapes for next neutral
524287 close at the original gain gap, in 147,076 and 1,093,626
nodes. The comparable shape with next neutral 131071 closes in
1,017,671 nodes, regardless of later neutral leaves.

For the remaining incomparable shape with next neutral 131071,
reinsertion bits 34, 32 and 30 give \(q<2^{32}\). Arity three or
higher closes in 119,427 nodes and arity two closes in 764,439 nodes.
When \(q\) is unary, the case without 524287 closes in 1,205,379
nodes and the bit-28 reinsertion test gives \(q<2^{30}\) in
1,949,982 nodes. Thus 524287 is the third added neutral and only
an incomparable unary nonleaf remains at this point.

Run `python3 audit.py` to regenerate the necessary menu inputs and
check all ledger scopes. Optional `--checker-dir` uses
`leaf-charge-q786-carrier` and the named path-reinsertion binaries in
this directory, its parent and the high-p-26388 sibling.

At \(q<2^{30}\) the unary menu has 1,923 possible carrier labels.
Their least atoms give ten disjoint cases. The original-gap replays
retain 8191, 131071 and 524287 and admit any further neutral leaves.

| Least atom | Candidate labels | Nodes |
| ---: | ---: | ---: |
| 11 | 904 | 715893 |
| 19 | 620 | 536265 |
| 23 | 183 | 846287 |
| 31 | 130 | 393541 |
| 47 | 29 | 653271 |
| 127 | 8 | 731493 |
| 383 | 35 | 299117 |
| 8191 | 6 | 156679 |
| 131071 | 4 | 180405 |
| 524287 | 4 | 337929 |

All ten cases close. This completes the charged-leaf pair 786431
and 8191, including both ancestor configurations.
