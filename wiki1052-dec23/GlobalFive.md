# A global five-supplier inequality and expansion towards the suppliers

**Conditional written theorem.** Use the rational-point truncated
Vojta input of [HalfTransfer](HalfTransfer.md) and the local
inequalities in [FiveInputs](FiveInputs.md). The geometric arguments
and external proof have not been independently verified here.
All logs are binary.

Let n be any unitary perfect number. Set X_s=s^e_s for the exact
prime powers, H_s=log X_s and a=e₂. A supplier of r contributes
one individual payment of weight ν_r(X_v+1) log r. Call a prime
split if it has at least two suppliers. Take S to contain 2 and
every odd split prime, with any additional prime factors of n
allowed. At each r in S let T_r be the total weight of all but
the largest five payments from **all** suppliers. Put p=1001/1000.

Then with absolute, possibly ineffective constants

    ||(H_s)_{s∈S}||_p ≪ ||(log s)_{s∈S}||_p + ||(T_s)_{s∈S}||_p.    (1)

No path selection, size condition on S, or bound on P or n is
assumed. The price for this change is the prime-base term in (1).
One may take S to consist of 2 and just the split odd primes.

More precisely there is a fixed integer K such that the set

    Bad = {s∈S : e_s<K or T_s>H_s/200000000}

satisfies

    Σ_{s∈S} H_s^p ≤ 100000001 Σ_{s∈Bad} H_s^p.                        (2)

The fraction here is deliberately conservative. There is also
a local expansion statement below. In particular, even if a single
very large exponent at 2 dominates the other roots, the same
estimate applies. If all the T_s vanish then the split prime bases
together with 2 must have log p-norm at least a constant times a.

## Exact decomposition

At every prime outside S keep its unique incoming edge. Its full
power equals the payment. Following parents backwards must reach
S because every odd parent has strictly larger full power than
its odd child. The step from 2 can go to 2^a+1, and 2 is already
a root. Thus all rows partition into disjoint trees indexed by S.
At root s, summing all log outputs to S over its tree gives

    H_s + Σ_{v in tree} log(1+1/X_v) ≤ H_s+1.

These are precisely the exits, including returns to s. The total
input at r is H_r plus one if r=2, by the defining identity.
No outside supply appears. Every nonroot row is odd and sends at
least one bit to 2, so the tree has at most H_s+2 rows. This last
bound replaces the earlier global log(2a+2) error by a local one.

## High multiplicities replace the size assumption on S

There is a fixed integer m such that the following holds for
**any selection** of exit payments each of multiplicity at least m
in its receiving prime. At a source of exponent at least m let
R_s be H_s minus its largest selected exit if that exit returns
to s, and H_s otherwise. In the first case set that payment aside
at both ends. With ties resolved consistently, use the three
classes of FiveInputs. Write b_s,c_s for these rational bounds.

| Class | b_s | c_s |
|---|---:|---:|
| Leading payment to another root, or empty | 0.998390 | 0.998391 |
| Leading self payment, except next case | 0.998570 | 0.998614 |
| Leading self payment and second self payment ≥0.4 R_s | 0.998640 | 0.998668 |

At every such high-exponent source,

    R_s ≥ H_s/3,          Σ remaining selected exits w^p ≤ b_s R_s^p.   (3)

Here is the uniformity argument. Otherwise take a sequence with
both minimum multiplicity and source exponent tending to infinity
violating (3). The root log prime is o(H_s). Every selected
recipient has log prime ≤(H_s+1)/m=o(H_s), even if its own full
height is much larger. Extract a limit for the ordered fractions
and fix the class. In each application of the prefix or suffix
argument use **only the finitely many selected recipients being
tested** as the small set, together with the root. All other
outputs are charged at their full log size to the unexamined
remainder. In particular the prefix numerator radical is at most
the remaining budget up to o(H_s), and the combined zero weight
at the other marked bases is at least the reduced height minus
that budget. The one-path argument requires only the one receiving
prime and the starting prime. Full inputs give zero extra-input
cost and the log row count is o(H_s).

For clarity, the path and tree calculations also work at s=2.
They use multiplication, positive integral successors, and
abundance at most two. A parent has log height at least the
child's minus its log abundance, and those losses sum to at most
one. The small-prime local estimates use distinct places at the
root and the other marked bases, with no parity requirement.
When a positive limiting rank is used, every retained vertex has
height bounded below by a positive fraction of H_s, so the
abundance gap estimates on these unions are unchanged. The
possible extra bit of input to 2 never enters an internal edge.

Consequently [the power sum calculation](FiveInputs.md#power-sums-for-five-columns)
applies verbatim to the limit. The prefix rule gives R_s/H_s≥1/2
in the limit. The strict bounds in [the exact calculations](five_inputs.log)
contradict a violation of (3). In particular (3) does not require
an a priori bound on the number of selected exits. Only the
incoming comparison below needs the five-payment limit.

## Reverse expansion

Fix m as above. Choose K≥10^9 m. At each target retain the five
largest inputs, or all if fewer, then remove those with multiplicity
below m. Use this same selection throughout and set aside the
leading self payments as above. Write h_r for the sum of residual
retained inputs. At a good root r outside Bad,

    h_r ≥ R_r − T_r − 5m log r ≥ (1−3·10^(−8)) R_r.

This uses R_r≥H_r/3. At 2 the extra bit only helps. When h_r≤R_r, convexity gives
a lower bound c_r h_r^p for the incoming residual pth powers.
For the third class, if r=2 it is possible that h_r>R_r. In this
case first trim incoming weight down to R_r, keeping at least
0.4 R_r in the second self payment. Thus in all cases the lower
bound with c_r min(h_r,R_r)^p holds, which is all we use. The
class coefficients follow from Jensen with five or four slots,
or the reserved 40% in the third class.

Give each good root potential Φ_r=c_r R_r^p. For a set U of good
roots let Pred(U) be the sources of all residual retained inputs
to U. If all the predecessors are good, then

    Σ_{s∈Pred(U)} Φ_s ≥ (1+1/2500000) Σ_{r∈U} Φ_r.                    (4)

Indeed the actual edge pth powers total at least
(1−3·10^(−8))² Σ_U Φ, since p<2. At the sources they total at
most (1−1/2000000) Σ_{Pred(U)} Φ by (3) and the coefficient
margins. The displayed factor follows by arithmetic. Overlap of
the two sets causes no problem, and each predecessor is counted
once regardless of its number of edges. Starting from any good
vertex, iterating predecessors must therefore meet Bad in finitely
many steps. This also supplies a path back to the original vertex
through actual payment trees.

Taking U to be all good roots, write G=Σ_U Φ and B=Σ_Bad H_s^p.
Bad sources supply at most Σ_Bad(H_s+1)^p≤4B by the tree identity.
Hence

    (1−3·10^(−8))² G ≤ (1−1/2000000)G + 4B,     G ≤ 10^7 B.

Since H_s≤3R_s for good roots and c_s>0.9, their total H_s^p
is at most 10G. This proves (2). For each bad root either
H_s<K log s or H_s<2·10^8 T_s, proving (1).

## Consequences and limits

Write M=max_{s∈S} H_s and Z=Σ_{s∈S} H_s. There is a bad root
of height at least

    M ( M / (100000001 Z) )^1000,

since Σ_Bad H_s^p≤Z max_Bad H_s^(p−1). In particular for
log n=O(a) one needs a split base with log size Ω(a) or a root
(possibly 2) with T_s=Ω(a), along a sequence with a growing.
This is a qualitative statement with very weak constants.

The result does not exclude either mechanism. It gives no general
upper bound on the prime-base term or the tail, and hence no
finiteness proof.

[Lean](GlobalFive.lean) checks only the coefficient and summation
arithmetic ([axioms](GlobalFive.log)). [Finite checks](check_global_five.py)
verify the forest, products and trimming on the five known examples
for every allowed S ([counts](global_five.log)). They do not
estimate m or K or verify the geometric proof.
