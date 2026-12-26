# The sixth head must have growing odd output

**Later result.** [SmoothComposite](SmoothComposite.md) excludes the fixed-support case through six paths. The intermediate results below are retained for their proofs.

Among unitary perfect numbers with at most six canonical pure paths,
let Y be the largest path head, C the odd part of Y+1. For each
fixed bound on C there are only finitely many such numbers.

In any infinite family of distinct examples, eventually there are
six paths. The five smaller heads stay below 2^52, while both Y
and C tend to infinity. Eventually a=ν₂(n) is even, 3 occurs to
exponent one and its sole supplier is 5 or 11.

## The five smaller heads

By [SixBounded](SixBounded.md), Y grows and we can fix the other
five heads on a subsequence. Their paths have combined abundance
tending to two because the missing reciprocal mass is at most
2/(Y−1) and a tends to infinity. The [profile checks](check_six_profiles.py)
use the unrestricted ledger of [FourPureGap](FourPureGap.md), with
five slots and target 2/(1+2^(−128)). Every test rejects its profile.

| Mode | Additional restrictions on the five paths | Prefixes |
|---|---|---:|
| 0 | Omit 3, allow higher powers of 3 | 3,767 |
| 1 | At most one row 2 modulo 3, and if present at least 13 | 203,772 |
| 2 | Only 11 allowed at 2 modulo 3, omit 7 | 397 |
| 3 | Only 11 allowed at 2 modulo 3, omit 13 | 993 |
| 4 | Only 5 allowed at 2 modulo 3, omit 7 and 13 | 432 |
| 5 | Only 5 allowed at 2 modulo 3, omit 7 and 19 | 1,451 |

Mode 0 forces the full power 3. Thus higher powers on that base
are excluded in all subsequent modes. There can be at most one
row congruent to 2 modulo 3 in the entire solution, counting 2^a.
Mode 1 forces such a row on the five paths, either 5 or 11, and
its payment uses the unique copy of 3. Thus a is even and every
other odd row except 3 is 1 modulo 3. In the 11 case, 7 and 13
are both present. In the 5 case, if 7 is absent then 13 and 19
are present, so 19 supplies 5 and 13 supplies a copy of 7.

## Fixed odd output

Suppose C is fixed along a subsequence. Then Y=2^t C−1 with
t tending to infinity. All head payments are fixed, so as in
SixBounded every fixed top base has bounded exponent. The
five-path one-recipient gap forces at least two fixed recipient
bases on the five smaller heads. After extraction we have one to
four growing tops with growing bases, and their product times a
fixed odd D equals 2^a+1. The Y path is one of them.

Prepend C as a formal anchor to the Y path. The total costs now
diverge on all growing paths. At every fixed reverse precision all
inspected vertices grow and are 1 modulo 3. A fixed base r cannot
occur at Y itself since ν₂(r^e+1)≤ν₂(r+1). The small-base bounds of
[FixedPowerArms](FixedPowerArms.md) at the other markers still
hold. A power of a fixed prime has bounded reverse step cost and
cannot reach the formal initial value within any fixed additional
cost. We must allow a terminal marker at Y even if its predecessor
would be divisible by a binary recipient.

## The binary index

Consider any identity

    E ∏ Pᵢ = 2^w+1 dividing 2^a+1

with fixed odd E, growing w and one to four of the growing tops.
We argue by induction on the count, beginning with the full identity
at w=a. Since w is even and the tops are 1 modulo 3, E cannot be
one. For a single ordinary path use [FixedPowerArms, §3](FixedPowerArms.md).
For the path with formal anchor C, writing S for total cost gives
P/2^S tending to C from below. Indeed the total subtracted after
normalisation is at most 2^(1−t). Thus 2^(w−S) tends to EC, an odd
integer greater than one, impossible.

A divisor of E fixes b, the power of two exactly dividing w. Write
w=bm. For composite m split off 2^(w/l)+1 for the least prime divisor
l of m as in [SixBounded](SixBounded.md). Both factors grow, any
common prime is bounded, and the first factor gives a smaller instance
after fixing its multiplier on a subsequence. For prime m the order
argument there gives E=2^b+1.

For two tops use the masks of FixedPowerArms, §§5–6. Their only
tests at a last marker concern the current vertex. In particular
residue −1 at a tested prime other than 3 permits arbitrary subsequent
zero bits. For three tops and b≥4 use [VirtualThree](VirtualThree.md)
through b=64 and [ThreeLargePower](ThreeLargePower.md) thereafter.
Both allow arbitrary positive odd anchors.

For b=2 split into the coprime signed factors of
[FourAtFivePower](FourAtFivePower.md). If a factor is a singleton,
write it as FP with F either 5 or 1. Then FP/2^m tends to one.
For an ordinary path from x, fix m−S on a subsequence by the bounds
x−1<P/2^S<x. The normalised subtraction tends to x−2^(m−S)/F.
For F=5 this is nondyadic, so each fixed prefix eventually agrees
with the expansion of an eventually periodic rational. For F=1
the only power of two in [x−1,x] is necessarily x−1 if any, giving
an all-ones limit from below. Both contradict the affine return
argument of FixedPowerArms, §3. For the formal anchor the same limit
instead requires FC=1. In particular the factor containing 5 cannot
be a singleton. If it contains two tops the two-path test at b=2
needs only 5PQ≡1 modulo 2^48 and tops 1 modulo 4, valid here.
If it contains three, the other factor is a singleton on the formal
path. The first 132 reverse unit steps used in FourAtFivePower
are actual steps since every starting vertex in them is 1 modulo 4
whereas Y is 3 modulo 4. The other three paths are ordinary and
the three-top calculation there applies unchanged.

Finally four tops at b≥4 can arise only in the initial identity.
The two remaining bases are exactly the recipients of the first five
heads. Both are below 2^52 and one is at most 16,806,286 by the
first-payment bound in SixBounded. No other base can divide C since
all four growing bases escape. Use the Fermat-factor and pair tests
of SixBounded. In the repeated-prime argument a fixed top cannot
lie above Y, so its path head is below 2^52 and the first 24 units
for k≥7 again cannot reach it. This completes the proof.

## What a fixed set of output primes would require

Even without assuming C fixed, suppose the valuation of C at a fixed
odd prime r tends to infinity along a subsequence. The top X=r^e
receives only bounded additional input from the five smaller heads
and the binary row, by the layer bound in SixBounded. Thus X divides
K C for a fixed integer K. If X were above or equal to Y, write
X=2^s Y−V with 0≤V<2^s. Since X≤K(Y+1) and X≥2^s(Y−1)+1, s is
bounded. But the r-part of C divides 2^s+V, a contradiction.

Thus X ends one of the five ordinary paths. By FixedPowerArms, §2,
r must be a Mersenne prime and e eventually odd. In fact e must
eventually be prime. For e=df with d,f odd and greater than one,
r^d+1 has an odd divisor and lifting forces
(r^e+1)/(r^d+1)≤f, impossible. Since 3 is simple, r≥7. Such an r
is 7 modulo 8, so the order of 2 modulo r is odd and the binary
row contributes nothing.

Consequently, if the largest prime divisor of C stays bounded,
some fixed Mersenne prime at least 7 must occur to an unbounded
prime exponent on a different path after subsequence extraction.
If only that prime divides C, a smaller head must also supply it,
since otherwise C=X and Y would be a pure continuation. This leaves
both the varying-prime and Mersenne possibilities open.

## Stronger conclusion for a fixed set of output primes

Fix a finite set of primes containing the support of C. Then the
**entire cost from C through Y to its top is bounded**, including
t=ν₂(Y+1). The bound can depend on the set. Thus the top has the
form A C−V with only finitely many possible pairs (A,V).

Suppose instead this cost tends to infinity on a subsequence.
Separate tops by whether their bases are fixed or tend to infinity.
The preceding argument shows the Y path ends at a growing base.
Every growing base receives its full power solely from the binary
row. The fixed bases absorb only a bounded part D of that row by
the layer argument, even when their full powers grow. The first
five heads still require two fixed bases. Thus there are one to
four growing bases, and their full powers times D equal 2^a+1.
At fixed reverse precision the proof above still applies. If Y
itself is inspected then t must tend to infinity, precluding a
power of any fixed base there. Otherwise all inspected vertices
have actual predecessors until the inspection ends.

Two changes remove the dependence on C in the binary argument.

1. For a singleton on the formal path, first use the composite-index
   split if necessary. Both factors would need a growing base, so m
   is prime and E=2^b+1. For b=2 the coprime signed factors both
   require a growing base. For b≥4 put D=2^b+1 and
   P=(2^w+1)/D. The first b−1 unit steps reach
   X=(2^(w−b+1)+2^b−1)/D. The next step costs b+1 and reaches
   (2^(w−2b)+1)/D. This block repeats any fixed number of times
   since both w and the available cost diverge. At block boundaries
   the map is Z ↦ (Z+2^b−1)/2^(2b). Modulo any fixed prime q
   dividing D this adds −2. Within q boundaries a vertex must
   be divisible by q, impossible since the top base grows and
   internal vertices cannot receive binary input.
2. At b=2 a singleton on the factor containing 5 can be rejected
   even on the formal path. Its top P satisfies 5P≡1 to arbitrarily
   high binary precision. Thus P≡13 modulo 32 and two reverse
   steps cost one and three, giving Z=(P+3)/16. Since
   5Z−1=(5P−1)/16 this repeats for at least four pairs of steps.
   Modulo 5 each pair adds three. One of the five vertices at pair
   boundaries must be divisible by 5, impossible since the top
   base grows and internal bases cannot receive binary input.
   If instead the unscaled singleton lies on the formal path,
   the first 132 unit steps are actual by divergence of cost,
   so the same signed three-top calculation applies.

For four growing bases the other two bases must be exactly the
recipients of the five smaller heads. The repeated Fermat prime
has bounded exponent since it is not Mersenne, and its path cannot
contain Y. The pair searches allow arbitrary exponents at both
recipients. Hence no additional boundedness assumption is needed
there. This proves the claimed cost bound.

The remaining fixed-support case would have bounded cost on the
sixth path and an unbounded prime exponent on a different path.
The argument gives no bound on cost when the support varies.
