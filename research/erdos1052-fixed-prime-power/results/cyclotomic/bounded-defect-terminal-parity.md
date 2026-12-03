# A parity obstruction for repeated dyadic defects

In the [missing-charge setting](charged-defect-minimal-cut-gaps.md),
write the rational gain as \(3^J/2^D\), the actual charge as
\(W<J\), and put \(C=3^{J-W}\). A finite downward cut containing
every charged vertex has tail \(CP_F/2^s\), where \(s=S+D\)
and \(P_F\) is the product of its terminal primes. Its defect
is the positive odd integer \(d=CP_F-2^s\). It is coprime to 3.

Take increasingly nested cuts after each charged vertex, and
its immediate supplier if it has one, are in the cut. Every
new vertex and every ordinary child of a new vertex is then
neutral, so every new dyadic valuation is odd.

Suppose two nested late cuts have the same defect \(d\) and
exponents \(s<s'\), with \(\Delta=s'-s\). If
\[
  2^\Delta(2^s+d)/C < (2^s/d)^2,
\]
the new vertices form a single upward path. In particular
this holds for bounded \(d,\Delta\) and large \(s\).
Write \(P_*\) for the product of the old terminals that
still persist at the second cut.

If every nonpersistent old terminal attaches at the first
step of this new path, the following condition is impossible:
every prime-power divisor of \(C P_*\) has order of 2 with
2-adic valuation one. The condition holds in particular
when \(P_*=1\).

Consequently, in a cofinal nested exhaustion, if the
permanent terminal product satisfies this order condition,
the gaps between late cuts having any specified bounded
defect \(d\) tend to infinity. The argument allows
arbitrarily many leaves.

## A single path and its shift ledger

The gain of all newly visible primes is
\((1+d2^{-s})/(1+d2^{-s'})<1+d2^{-s}\).
Each new prime therefore exceeds \(2^s/d\). A bottommost
new vertex has only old cut terminals as ordinary children.
The sets of these children for distinct bottommost vertices
are disjoint. The product of their shifts is at most
\(2^\Delta P_F=2^\Delta(2^s+d)/C\). Under the displayed
condition this precludes two bottommost new vertices.
Following unique suppliers from the sole bottommost
vertex shows that all new vertices form one upward path.

Let \(b_i\) be its dyadic valuations and \(B_i=\sum_{j\le i}b_j\).
Let \(Y_i\) be the product of old terminals not yet consumed
after insertion \(i\). As in the
[terminal-product identity](minimal-dyadic-cut-terminal-ledger.md),
inserting vertex \(i\) multiplies the previous terminal product
by \(2^{b_i}\) and subtracts \(Y_i\). It follows that
\[
  d(2^\Delta-1)=C\sum_i2^{\Delta-B_i}Y_i .
\]
In particular \(CY_1<d\,2^{b_1}\le d\,2^\Delta\), so any
old terminal scheduled to attach after the first step is
smaller than this bound.

## The binary parity test

When all old nonpersistent roots attach at the first step,
every \(Y_i=P_*\). Put \(D_*=CP_*\). The integer
\[
  K=\sum_i 2^{\Delta-B_i}=\frac{d(2^\Delta-1)}{D_*}
\]
is the integer encoded by the new path's distinct mark
positions. Since \(D_*\mid CP_F=2^s+d\) and \(d\) is odd,
\(\gcd(d,D_*)=1\). Also \(d<D_*\): the binary sum is at
most \(2^\Delta-1\), and equality would contradict
coprimality since \(D_*>1\). Thus the \(\Delta\)-bit word of
\(K\) consists of whole periods of the purely periodic
binary expansion of \(d/D_*\).

By the prime-power order condition, the order modulo
\(D_*\) is \(2M\) with \(M\) odd, and \(2^M\equiv-1\bmod D_*\).
Indeed, \(M\) is an odd multiple of the corresponding
half-order at every prime-power divisor. The binary
digits after \(M\) places are those of \(1-d/D_*\).
Since this is nondyadic, they complement the initial
digits. Each period of length \(2M\) therefore has an odd
number \(M\) of ones, so its counts of ones in odd
and even positions differ. Repeating an even-length
period cannot cancel that imbalance.

The shift ledger gives the opposite conclusion. Because
\(3\mid C\) and \(d\) is fixed, both \(2^s+d\) and
\(2^{s'}+d\) are divisible by 3, so \(\Delta\) is even.
Every \(b_i\) is odd. The marked positions
\(\Delta-B_i\) therefore alternate in parity, and their
count is even, since their gaps sum to \(\Delta\).
They have equal odd and even counts, a contradiction.

For bounded gaps in a cofinal exhaustion, every unconsumed
old prime \(p<d\,2^\Delta/C\) is eventually permanent:
the supplier of any nonpermanent prime in this finite
range is eventually included. Thus a delayed graft is
impossible at every sufficiently late bounded-gap pair.
At such pairs \(P_*\) is the whole permanent terminal
product, giving the last conclusion above.
