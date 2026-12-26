# Finiteness through five pure paths

**Computer-assisted theorem.** There are only finitely many unitary
perfect numbers whose full odd prime powers admit a partition into
at most five lists, each with consecutive entries X′=2^u X−1 for
positive integral u. Heads, exponents, costs and lengths are unrestricted.

Equivalently, count the odd full powers X for which the odd part
of X+1 is not exactly one full odd power of the same number. Count
odd part one as a failure. The theorem covers counts at most five,
by the canonical path partition in [FourPureGap](FourPureGap.md).
It does not classify the five-head cases. The known example
146361946186458562560000 has exactly five.

## The reduction

Suppose an infinite sequence exists. The binary exponent a tends
to infinity after extraction, by the elementary fixed-a argument in
[FixedPowerArms](FixedPowerArms.md). Take the canonical partition.
Exactly five paths are needed by the four-path classification. For
each head x the other four paths have abundance less than
2/(1+2^(−48)). Consequently

    2/(x−1) > (2^(−48)−2^(−a))/(1+2^(−48)).

Here the left side bounds the reciprocal sum along the path and the
right side is the outside-mass bound of FourPureGap. All five heads
are therefore bounded. Fix them on a subsequence.

We show below that for a≥128 at least **two distinct odd primes**
divide the product of the five head successors. Each is a top base,
since an internal row already receives its entire power from its
next row. Both bases are fixed. Every prime of 2^a+1 is also a top
base, so ω(2^a+1)≤5. For each fixed r the nested layers in
[ThreeArms](ThreeArms.md) give ν_r(a)≤6, hence bounded ν_r(2^a+1).
The only other possible inputs to a top come from the five fixed
heads. Both corresponding full top powers are bounded. The paths
ending there increase strictly, so these two whole paths may be
fixed on a subsequence.

Remove their bases. The other three paths have bounded heads and
only a fixed set of exceptions. This contradicts
[the three-head theorem](BoundedHeads.md), which uses the small
and large three-root residue certificates.

## Why two different odd recipients are necessary

The [finite search](check_five_relaxed.py) supposes there is at most
one such recipient. Apply the prefix rules of FourPureGap with five
heads and target 2/(1+2^(−128)), a lower bound for the odd abundance.
The head payment ledger can be empty or supported on a single prime q.
Before the first such payment try all odd prime powers through the
cutoff while heads remain available. Once q is known, each further
head must be 2^t q^d−1, t≥1 and d≥0. Try all these possibilities
as well as all pure extensions of the available tops. A row giving
a canonical extension always uses that extension.

No binary phase restriction or reverse-path test is used. Thus the
calculation also applies to a subset of a larger solution consisting
of up to five canonical paths whose heads pay at most one distinct
odd prime. In that case the subset abundance is strictly below
2/(1+2^(−128)), even if the paid prime is outside the subset.

Run with Python 3 and SymPy, assertions enabled, from this directory.

    python3 check_five_relaxed.py 5 50 29000000

The [run](five_relaxed.log) checks 958,028 prefixes. The largest
cutoff before the first payment, when direct enumeration is needed,
is 28,010,476. Later cutoffs use the geometric lists above. No depth
or size limit is reached, and no prefix below two reaches the target.
This proves the required two-recipient assertion.

The proof is a combination of written arguments and finite checks.
It is not a formal proof in Lean. Enumeration of the remaining
five-head numbers and the general case with more heads are open here.
