# A charge survives in private limits with fixed ordinary 7

Fix a repeated part \(3^e\) whose ordinary core forest contains 7
and leaves at most 33 units of charge available to the binary side.
This includes \(3^{11},3^{13},3^{19}\). Suppose there are infinitely
many witnesses. Choose a subsequence and remove the fixed ordinary
forests as in the [shared-seed reduction](incomparable-private-seed-forests.md).
Then the limiting private forest contains a fixed ordinary vertex below
170000 whose shift supplies 3. The bound is 50000 for
\(3^{11},3^{13},3^{19}\). This applies both at fixed binary height and
when the binary heights tend to infinity.

In each finite private forest the total ordinary 3-charge is a fixed
integer \(1\le J\le33\). For the three stated examples the fixed-core
charges are 3, 4 and 5, respectively. The fixed core owns ordinary 7,
so 7 is unavailable to the private forest. If the private
limit were neutral, all its leaves would be Mersenne primes and
all its ordinary labels would be 1 modulo 3.
[Fixed core closures and charges](q3-charge-bounds.md#charge-counts-and-core-examples)

## Neutral gain intervals without ordinary 7

Put \(T=12285/12281\). The combined upward paths from all Mersenne
leaves of exponent at least 13 have gain at most \(T\), and the
combined gain of a neutral forest without 7 is at most
\(B=313098240/294903653\). These estimates come from the usual
path cover, allowing arbitrary forks and counting any overlap twice
for an upper bound. The only other possible leaves are 31 and 127.
[Path caps](q3-charge-bounds.md) · [Local successor bounds](e2-large-t-proof.md)

Write \(\rho\) for the limit gain.

| Ordinary labels present | Necessary interval for \(\rho\) |
| --- | --- |
| Neither 31 nor 127 | \([1,T]\) |
| 127 without 31 | \([128/127,\ (128/127)(65024/65022)T]\) |
| 31 without 61 or 127 | \([32/31,\ (32/31)(992/990)T]\) |
| 31 and 127 without 61 | \([4096/3937,\ (4096/3937)(992/990)(7874/7872)T]\) |
| 31 and 61 without 127 | \([64/61,\ (64/61)(488/486)T]\) |
| 31, 61 and 127 without 487 | \([8192/7747,\ (8192/7747)(1952/1950)(7874/7872)T]\) |
| 31, 61, 127 and 487 | \([65536/61849,\ B]\) |

When 127 is present without 31, the pure first parents for binary
valuations 1, 3, 5 and 7 are \(253,1015,4063,16255\), all composite.
Any mixed parent uses another child with a descendant leaf at least
8191, so its label is even larger than \(65023=512\cdot127-1\).
When 31 is present without 61, the next pure option \(247=13\cdot19\)
is composite, while any mixed parent uses another child at least
127. The first possible parent is therefore at least 991. Finally,
when 31 and 61 are present without 127, 61 supplies 31 because
\(61+1=2\cdot31\). Its own unit successor 121 is composite, so its
parent is at least 487. If 487 is absent its next pure option is 1951,
and a mixed parent would require a distinct leaf at least 127.
When 31 is present, a mixed parent of 127 has label at least
\(2\cdot127\cdot31-1=7873\), and the smaller pure options are composite.
After any of these thresholds \(r\), all
further growth on the path is bounded by the telescoping gain
\((r+1)/(r-1)\). This proves the table, including cases with no
successor or with infinitely many later merges.

## Excluding all neutral private limits

The exact fixed-core cancellation makes the private limiting gain
the unique dyadic rescaling in \((1,2)\) of \(3^J(1+2^{-d})\), where
\(2^d+1\) is the shared seed. When the heights grow, the shared seed
is 1 and the factor \(1+2^{-d}\) is omitted. For \(d=1,\ldots,11\)
the [verifier](check_private_three_charge_retention.py) tests the gain
against all seven intervals for each \(1\le J\le33\). For \(d\ge12\)
it covers the whole interval obtained by varying the correction
continuously between 1 and \(1+2^{-12}\). Every comparison is strict.
No gain is possible, proving that some fixed ordinary 3-charge
survives stabilization while the actual private binary roots escape.
In particular, when the exponents are odd and the common exponent is
\(d\), at most \(J-1\) private prime factors counted with multiplicity
can be 2 modulo 3. Each such factor forces a distinct directly charged
root that escapes, and at least one unit of charge survives.
[Direct charges forced by odd exponent factors](odd-exponent-direct-charge.md)

## An explicit bound on a surviving charged label

Delete the upward paths from every positively charged vertex of the
private limit. The retained forest is downward closed and neutral.
If all charged vertices are at least \(P\), each removed path starts
at a vertex \(p\equiv2\pmod3\) and has gain at most
\(1+3/(2p-1)\). Indeed its first possible parent is at least
\(4p-1\), and the rest of the path has the ordinary doubling cap.
There are at most \(J\) such paths, which can overlap. Hence the
decrease in gain is less than \(6J/(2P-1)\), using the fact that the
original gain is less than 2. The verifier checks the separation
from the largest neutral interval strictly below the target, and
in each case it exceeds that possible decrease for \(P=170000\).
For \(J\le14\), it exceeds the bound with \(P=50000\). Thus a
charged label below the stated threshold occurs in the private
limit and in every sufficiently late witness of the subsequence.

The same bound applies directly to finite private forests at
\(a\ge31\). One can remove the ordinary core forest and the forest
of any proper inherited seed \(2^d+1\) whose 3-valuation equals
that of \(2^a+1\), where \(a/d\) is odd. The residual ordinary
charge is positive by [neutral contraction](charged-seed-order-lcm.md).
One may also remove only the core forest when the binary seed has
zero 3-valuation. The private gain is \(R/(1+2^{-a})\) for the
same normalized \(R\), because the exact comparisons leave this
quantity in \((1,2)\). Its distance below \(R\) is less than
\(2^{1-a}\le2^{-30}\). The verifier reserves this additional
\(2^{-30}\) in every gain comparison, so the charged label bound
holds for these finite forests as well.

## Two charged labels below 2000 when the shared seed is 1 or 3

For \(3^{11},3^{13},3^{19}\), the effective binary charges after
removing the fixed core forest are \(w=8,9,14\), respectively.
If the shared seed is 1 or 3, the private limiting gain is the
dyadic normalization of \(3^w\). The shared seed 3 spends one unit,
but its contribution to the normalization is \(1+1/2=3/2\), giving
the same normalized gain as shared seed 1.

Suppose the private limit has at most one charged label below 2000.
Delete the upward paths of all charged labels at or above 2000.
The lost gain is less than \(6w/3999\). The remaining forest has at
most one charged label \(p\). Cover its vertices by the upward path
from \(p\) and the Mersenne paths, stopping each of the latter
before it reaches \(p\). The Mersenne path bounds continue to
apply to these truncated paths.

- For \(3^{11}\), the charged path has gain at most \(4/3\), by
  \((1+1/p)(1+2/(4p-2))\) at the smallest possible \(p=5\).
  The Mersenne paths contribute at most \(B\).
- For \(3^{13}\), 5 is fixed in the core. If \(p=11\) and 43 is
  absent, the first possible parent is at least 175. If 43 is
  present, it supplies 11, and its next parent is at least 1375
  because 85 and 343 are composite and a mixed parent would
  need another leaf at least 31. If \(p\ne11\), then \(p\ge23\)
  because 17 and 19 are fixed. These three path caps, each
  multiplied by \(B\), give the one-charge bound.
- For \(3^{19}\), 5, 11 and 31 are fixed, so the charged label is
  at least 17 and its path cap is at most \((18/17)(68/66)\).
  The Mersenne path factor is at most \((112/111)T\).

In each case the verifier checks that the normalized gain exceeds
the one-charge bound by more than \(6w/3999+2^{-30}\). Thus at
least two fixed ordinary charged labels lie below 2000. The same
conclusion holds for the corresponding finite private forests at
\(a\ge31\).

## Three low charged labels for \(3^{11}\) and \(3^{19}\)

In the same shared-seed cases, \(3^{11}\) requires at least three
charged labels below 2000, and \(3^{19}\) requires at least three
below 3500. Delete paths from all charged labels at or above the
stated cutoff. If at most two charged labels remain, cover their
paths and all Mersenne paths, stopping each path before it reaches
another charged label. For a charged \(p\) the general path cap
is \(C(p)=(1+1/p)(1+2/(4p-2))\), decreasing in \(p\).

For \(3^{11}\), if 5 is absent the product of the two charged
path caps is at most \(C(11)C(17)\). If 5 is present without 11,
it is at most \(C(5)C(17)\). For the pair 5 and 11, the path from
11 either starts through 43 or its first parent is at least 109.
Indeed the next pure option is 175 and a mixed parent with side
child 5 is at least 109. If 43 is present, its first pure options
85 and 343 are composite. A mixed parent with side child 5 has
even binary valuation, hence is at least 859. An uncharged side
child is at least 19, since 7 is used by the core and 13 would
supply 7 again. This also puts the parent above 859. Thus
the charged path product is bounded by
\[
 C(5)\max\left\{(12/11)(110/108),
              (12/11)(44/43)(860/858)\right\}.
\]
The Mersenne path cap is still \(B\). A neutral parent on a path
with side child 5 has multiplier at least 20 relative to its
neutral child, since the binary valuation must be even. Thus
allowing that exceptional side child does not weaken the mixed
step lower bounds used for \(B\).

For \(3^{19}\), if 17 is absent the two charged path caps are at
most \(C(29)C(41)\), since 5, 11 and 23 belong to the core. If 17
is present, its first neutral parent is 67 or at least 271. A
mixed parent uses a distinct leaf or charged component, of label
at least 29. The pure successors 133 and 535 of 67 are composite,
and a mixed parent of 67 must either use an uncharged side child
at least 127 or a side child carrying the other charge. A charged
side child is at least 29 and forces an even binary valuation. If
the side child has already been supplied by a neutral vertex,
that neutral label is at least 127, since the 29 path cannot first
reach a neutral label before 463. In all cases the first parent
of 67 is at least 2143. The path from 17 is therefore bounded by
\[
 \max\left\{(18/17)(272/270),
           (18/17)(68/67)(2144/2142)\right\}.
\]
For the other charged label, if it is 29 its first pure parent
115 is composite, and a mixed parent with side child at least 17
is larger than 463. Its cap is \((30/29)(464/462)\). If the other
label is larger it has cap at most \(C(41)\). The Mersenne paths
contribute at most \((112/111)T\), with 31 in the fixed core.

The verifier checks both two-charge bounds against the respective
normalized targets, including the loss from deleting high charged
paths and the finite binary correction.

## The third charged label for \(3^{13}\)

For shared seed 1 or 3, the ordinary target for \(3^{13}\) is
\(R=19683/16384\). A finite enumeration excludes every gain in
\([R-2^{-22},R)\) with at most two charged ordinary labels. A label
counts once regardless of how many copies of 3 its shift supplies.
The [prefix replay](check_e13_two_charge_gap.py) enumerates ordinary
labels through 2,200,000, enforcing unique supply and excluding the
fixed core. It retains two cuts, both already containing the two
charged labels 11 and 71. Their exact gains and current roots are
recomputed by the verifier. Any completion from either cut is
therefore neutral. The [continuation checker](check_q3_two_packet_continue.cpp)
excludes both cuts in eight calls, using an upper path bound even
when a completion continues above the numerical search horizon.

If the private forest had at most two charged labels below
\(2^{27}\), deleting every path from a charged label at or above
\(2^{27}\) would leave a forest of at most two charged labels.
The lost gain is less than \(54/(2^{28}-1)\). Including the finite
binary correction still puts the gain in the excluded interval.
For a limit with gain exactly \(R\), the upper endpoint is also
impossible with at most two charges. Both surviving prefixes have
gain strictly below \(R\), as the verifier checks. In the
continuation, equality at a finite nonempty cut is impossible
because its largest ordinary prime occurs in the reduced denominator,
whereas \(R\) is dyadic. Thus at least three charged labels lie below
\(2^{27}\), in the limit or in the corresponding finite cases
with \(a\ge31\).

~~~sh
c++ -O3 -std=c++17 check_q3_two_packet_continue.cpp -lgmpxx -lgmp -o continue
python3 check_e13_two_charge_gap.py ./continue
~~~
