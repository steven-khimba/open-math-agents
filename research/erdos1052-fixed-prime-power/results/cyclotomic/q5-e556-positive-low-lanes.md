# Positive-core allocation at binary charges 17 and 18

A witness with repeated part \(5^{556}\) cannot have
binary charge 17. Binary charge 18 is also excluded
if the binary exponent is odd or divisible by 4.
[Exact path-cap checks](check_q5_e556_positive_low_lanes.py) · [Output](q5-e556-positive-low-lanes.out)

First consider a core that lacks ordinary 3. Every core
vertex is positive modulo 3. For an arbitrary
positive-residue forest, cover it by upward paths from
ordinary leaves. Enumerate potential leaves through
\(2^{14}\), and apply the depth-three refined gain
cap to each allowed leaf. For larger leaves use the
sieved reciprocal tail and the upper gain conversion
\((1-\sum 1/p)^{-1}\). All of these bounds allow
arbitrary widths and charges. The core has the fixed
subtree of gain \(320/313\), whose sole leaf is 79.
After paying that component, remove 79 from the
available leaf list.
[Refined positive paths](q5-binary-packet-count.md)

The exact full core gain at charge \(w\) is
\(2/[R_w(1+5^{-556})]\). At \(w=17\), excluding any
one of 7, 19 and 31 makes the positive forest cap
smaller than this gain. All three are therefore core
vertices. At \(w=18\) the core gain is below
\((320/313)(8/7)\), ruling out 7 in the core. With
7 forbidden, excluding either 19 or 31 likewise makes
the cap too small, so both belong to the core. The
core gain at 18 is smaller than \(4/3\), so there is
no additional core case containing ordinary 3.

For odd \(a\) the ordinary 3 is isolated in the binary
forest. The [odd factor screen](q5-odd-binary-prime-screen.md)
gives \(a\ge613\). For \(v_2(a)\ge2\), use the
[height exclusions](q5-binary-fermat-heights.out) to get
\(v_2(a)\ge13\); the binary terminal supplying 3
has label at least 32769. Remove ordinary 3, and also
this terminal in the even-height case. The remaining
binary labels are positive modulo 3. Their gain is at
least
\[
 \frac{3R_w}{4(1+2^{-613})(1+1/32769)}.
\]
The available leaves exclude the mandatory core labels
identified above, as well as 79. The refined cap is
below the displayed gain at both charges, giving the
contradiction for odd or high binary height.

For \(w=17\) at binary height one, use the
[Aurifeuillean charge criterion](q5-e556-aurifeuillean-lanes.md).
The two adjusted charges of the first pair can only
be \((1,16),(4,13),(7,10)\), up to exchange. Every
individual gain in these pairs is below \(4/3\), so
neither packet contains ordinary 3 or a negative-residue
vertex. The first entry in every pair requires leaf
7 by the positive path cap without 7 or 79. The second
requires 19 because 7 is used in the other packet and
the cap without 7, 19 and 79 is too small. Both
requirements contradict the positive core ownership.

The remaining case \(w=17\) has ordinary 3 in the
core. Its exact search starts with the complete subtree
containing 3 at cutoff \(2^{16}\). The search finds
8,845,952 cut states and 16,350 relaxed cuts. Every
relaxed cut fails in the 306,741 complete insertion
states of the finite continuation recurrence.
[Core search and replay](q5-e556-minimum-binary-charge.md)
