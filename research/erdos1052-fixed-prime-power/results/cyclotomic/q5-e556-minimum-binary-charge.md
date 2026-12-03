# A lower bound on binary charge at e = 556

A witness with repeated part \(5^{556}\) needs binary
charge \(w\ge18\) by the calculations below, regardless of the
location of ordinary 3. The next core search raises this to
\(w\ge26\). The [charge-26 calculation](q5-e556-w26-ownership.md) raises this to \(w\ge27\). [Required-leaf core cuts](q5-e556-anchor-core.md)
The exact search below excludes \(w\le12\) and the
case \(w=14\) with ordinary 3 in the core. The
[Aurifeuillean tests](q5-e556-aurifeuillean-lanes.md)
exclude \(w=13,16\) at every binary height. The
[positive-core calculation](q5-s2-exact-core.md)
excludes the remaining case at \(w=14\) and all cases
at \(w=15\), since the latter's core gain is below
\(4/3\). Charge 17 is excluded by the
[positive-core path bounds](q5-e556-positive-low-lanes.md)
and the additional required-3 cut below.
[Exact verifier](check_q5_e556_low_binary_charge.py) · [Output](q5-e556-low-binary-charge.out)

The exact core span is \(D=\lfloor\log_2(5^w)\rfloor\).
Indeed the binary gain has form \(2^kR_w/(1+2^{-a})\),
where \(R_w=5^w/2^D\). The choice \(k<0\) gives gain
less than one. The choice \(k>0\) gives exact complementary
core gain \(2^{1-k}/[R_w(1+5^{-556})]<1\). Thus \(k=0\)
and the core normalization gives the span. The mandatory
subtree \(313\to157\to79\) uses span six. This already
excludes \(w\le2\). The remaining core forest must have
gain exactly
\[
  U=\frac{2^{D+1}}{5^w(1+5^{-556})}\cdot\frac{313}{320}
\]
and may spend span \(D-6\).

The primitive factor \(P=(5^{556}+1)/626\) is composite,
as the exact base-two Fermat witness verifies. It must
therefore have at least two distinct prime factors
in the squarefree core seed. Every such prime has
multiplicative order 1112 for 5 and is hence 1 modulo 1112.
The replay verifies every positive candidate in this
progression through \(2^{20}\) fails to divide \(P\). Hence those
two terminal vertices are larger than \(2^{20}\) and
reserve two units of dyadic span.
[Order and primitive factor](q5-e556-primitive-components.md)

At the smaller cutoff \(Y=2^{18}\), the replay enumerates
the eligible complete ordinary subtrees by factoring all
ordinary shifts of prime labels through \(Y\). The three
mandatory core labels are removed. A shift whose ordinary
children cannot all occur, or whose subtrees intersect,
cannot be used. The procedure allows negative residues
modulo 3 and allows ordinary 3 among the labels. Every
collection of disjoint subtrees is examined within the
span budget after reserving the two large terminals.
For each chosen subtree with root \(p\), span \(b\)
and charge \(j\), its gain is exactly \(2^b5^j/p\).

If the chosen cut gains at least \(U\), its remaining
two terminals would exceed the target. Otherwise let
\(s\) be the remaining span, with \(s\ge2\). Its total
possible remaining gain is at most
\[
  (1+2^{-20})^2(1+1/Y)^{s-2}.
\]
This pays for two primitive terminal vertices at the
larger cutoff and for every other possible omitted
vertex using its minimum span of one and label above
\(Y\). It allows arbitrary further edges and charges.
The exact rational test excludes all cuts for
\(w=3,4,5,6,7,8,9,12\). At \(w=10,11\) it keeps
four and 84 respectively.

## Completing the surviving low cuts

Insert omitted labels in increasing order. The children of
the next label form a subset of the current open roots, with
product \(V\). For dyadic cost \(b\) and charge \(j\),
that label is \(p=2^b5^jV-1\). After inserting it, consume
the children and add \(p\) to the open roots unless \(p\)
divides \(P\), in which case its ordinary supplier is the
core seed. Check every allowed \(b,j\) and retain only labels
passing small-prime divisibility and a necessary Fermat
primality test. The omitted charge must equal \(556-w-J\),
where \(J\) includes the charge already paid in the fixed
subtree and the selected subtrees.

If the needed omitted gain is \(G>1\) and the remaining
span is \(s\), the next label has \(1+1/p\le G\).
Also, because there are at most \(s\) omitted labels, all
at least \(p\), one has \(G\le(1+1/p)^s\). The latter
implies \(p\le sG/(G-1)\). For \(p>s\), this follows
from \((1+1/p)^s\le 1/(1-s/p)\); for \(p\le s\) the
upper bound is immediate. Consequently the options for
the next label lie in an explicit finite interval. At
every state reserve the still-unpaid primitive terminals
at the larger cutoff as before. Complete only when the
remaining span and charge vanish, there are no open
roots, and required gain equals one. The two sets of
surviving low cuts are rejected in six and 378 exact
insertion states respectively.

## Charge 14 with ordinary 3 in the core

At the same cutoff the selected subtrees must now include
exactly one containing 3. Pay that subtree first and
enumerate the remaining disjoint subtrees as above. If
a different candidate alone would bring the combined
gain to the target, it cannot occur, since the two large
terminals are still unpaid. This tests 964,459 cut states
and retains 112 relaxed cuts, which then fail in 490
exact continuation states. If ordinary 3 is outside
the core, every core label is positive modulo 3: a
negative label would supply ordinary 3 in the core.
The already verified positive-core recurrence therefore
covers the complementary case at charge 14.

## Charge 17 with ordinary 3 in the core

At cutoff \(2^{16}\), apply the same forced-3 cut and
continuation method. There are 8,845,952 cut states and
16,350 relaxed cuts. The exact continuation visits
306,741 states and finds no completion. The
[positive-core calculation](q5-e556-positive-low-lanes.md)
covers the alternative at charge 17.
