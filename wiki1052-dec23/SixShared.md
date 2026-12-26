# A growing prime must be shared in the six-path case

**Later results.** [SixDyadic](SixDyadic.md) eliminates the twice-odd branch. [SixPeriodic](SixPeriodic.md) leaves exactly two Fermat divisors. See [the combined argument](SixFermat.md).

Along any infinite sequence of distinct unitary perfect numbers with at
most six canonical pure paths, write a=ν₂(n), b=2^ν₂(a), Y for the
largest head and C for the odd part of Y+1. Then

* the largest prime divisor of gcd(C,2^a+1) tends to infinity,
* b eventually avoids every fixed finite set of values other than 2,
* at least two top bases tend to infinity, and when b=2 exactly three
  top bases tend to infinity. In this case a is twice a prime and
  one signed factor of 2^a+1 is five times a proper odd prime power.

The count refers to subsequences on which each base is fixed or tends
to infinity. This is a computer-assisted necessary condition. It leaves
open the possibilities b=2 and b tending to infinity with sharing.

## Counting slots independently of the support of C

Use [SixMoving](SixMoving.md) and [SixBounded](SixBounded.md). There
are eventually six paths. The five smaller heads are below 2^52 and
can be fixed by extraction. Their combined abundance is strictly below
two and tends to two. Their odd payments require at least two distinct
fixed bases by [FivePureFiniteness](FivePureFiniteness.md). Cancelling
each internal payment in the odd part of the perfect identity gives

    product of the six tops = (2^a+1) C H,

where H is the product of those five odd payments. All primes on the
right are top bases. Each fixed prime receives bounded binary input by
the layer argument of SixBounded, since 2^a+1 has at most six distinct
prime factors.

Pass to a subsequence so each top base is fixed or tends to infinity,
and each top is constant or tends to infinity. Write g for the number
of growing bases and R for the fixed bases with growing tops. By
[SixMoving, fixed valuations](SixMoving.md#what-a-fixed-set-of-output-primes-would-require),
each r in R is a Mersenne prime at least 7 with no binary input. Its
top cannot be on the Y path. This uses only the divergence of ν_r(C).
In particular the Y path ends at a growing base.

At least two of the five other tops must grow. Otherwise four whole
paths can be fixed and the abundance of the remaining path times
half their product of abundances tends to one from below. This
contradicts [ChainSeparation](ChainSeparation.md). Thus

    g + |R| ≥ 3,    1 ≤ g ≤ 4.

## One growing base is impossible

Suppose q is the only growing base. By [SmoothComposite](SmoothComposite.md)
the largest prime divisor of C tends to infinity. Thus we may write

    2^a+1 = E q^u,    C = c q^h,

where E is fixed after extraction, c has fixed finite prime support,
and u,h≥1. Starting with the formal value C, take the step to Y and
continue to the top, of total cost s≤a+1. As q does not divide H,

    q^(u+h) = 2^s c q^h − V,    1≤V<2^s.

Thus 2^s(c−1/q^h)≤q^u and 2^s≤(3/2)q^u. Consequently

    0 < E 2^s c − 2^a = 1 + EV/q^h.

After division by 2^a the right side is O(q^(−h)), since q^h divides
V<2^s. All exponents on the left after division are O(a), as
c≤q^u+1. [Matveev's bound](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
for the fixed set of primes therefore gives h log q = O(log a).
Apply the same bound to E q^u 2^(−a)−1 = 2^(−a), omitting E if one.
Only q has varying height and u≤a+1, so a ≪ (1+log q) log a.
This is a contradiction.

## Removing fixed b at least four

Suppose b≥4 is fixed. The primes of F=2^b+1 are fixed top bases
since F divides 2^a+1. None is in R. The five small heads can pay
at most **three ordinary fixed bases plus one optional Mersenne r**
with growing top. Indeed if g=2 choose r in R by the preceding count.
If g≥3 there are at most three fixed bases in total and we may omit r.
All paths ending at fixed bases start below 2^52. These are precisely
the slot restrictions needed in the following previous exclusions.
Here are details on applying them without fixed support for C.

* If F is prime, [SmoothPrime](SmoothPrime.md) applies from its
  paragraph beginning “Suppose p=2^b+1 is prime”. The exponent is
  even by the profile modulo 3 of SixMoving. At a head the odd part
  of the successor of this square can use at most two other bases,
  since r is 3 modulo 4. In the 41761 subcase its fixed-base path
  also starts below 2^52. The predecessor tests use only the head
  bound and the fixed prime. The recipient ledgers allow subsets,
  so an unused r can be included for free.
* Composite F cannot be a prime power by SixBounded. For three
  prime factors the entire support allowed to the five small heads
  is these three primes and possibly r. The successive cutoffs and
  triple test in [SmoothComposite](SmoothComposite.md#three-primes-in-f)
  again allow any subset of the listed recipients.
* For two prime factors there is at most one further ordinary base s.
  Before the first payment into F, the free-prime ledger in
  [SmoothComposite](SmoothComposite.md#forcing-a-small-fermat-divisor-when-f-has-two-primes)
  allows s and the as yet unvisited Mersenne candidates. If r is
  absent or too large to be paid, the actual support before that
  payment has size at most one and is still covered. The requirement
  of two recipients upon filling the last slot is valid for avoiding
  F altogether, and is never applied to a prefix before the first
  payment into F. Thus some p dividing F is paid, with p at most
  12,000,000,000,000. Its binary copy forces a repeated power.
  The remaining tests of SmoothComposite use only that repetition,
  the bound on its head, and at most one ordinary base outside F
  besides the optional r. In particular any ledger with an unused
  r can be enlarged by one of the tested Mersenne candidates.

This accounts for all fixed b≥4. The exponent a is eventually even
by SixMoving, leaving b=2 or an unbounded subsequence tending to infinity.

## At b=2 four growing bases are impossible

Suppose g=4. There are exactly two fixed bases 5 and s, since 5
divides 2^a+1 and both bases must be paid by the five smaller heads.
The full power X=5^e therefore has e≥2. The unique supplier of 3
must be 11, and 7 and 13 are mandatory by SixMoving. Only 3 and
11 can fail to be 1 modulo 3, so e is even.

The odd payment W=(X+1)/2 must be a prime power. It is either an
actual preceding row or, if X is a head, supported on s alone. If
X>2^52 it has a predecessor, so e=2^j by the lifting argument of
[FixedPowerArms, §2](FixedPowerArms.md). Then j≥5 and ν₂(X−1)=j+2.
Four reverse unit steps are forced, since the values before those
steps exceed 2^52. The fourth vertex 1+(X−1)/16 is divisible by 5,
impossible on a path already using 5.

Below 2^52 the [factorisations](six_shared.log) leave only e=2,4.
At e=4 consider the forced reverse values 313,157,79 from 625.
At the first missing predecessor the current row must be a head
and s must equal the missing prime. The fixed-support ledger of
[SixSmooth](check_six_smooth.py) with 5 and that prime dies after
9,009, 11,484 and 12,953 prefixes respectively. Otherwise all three
values occur on the ordinary paths.

The [new replay](check_six_shared.py) adapts the five-path search
of [FivePureFiniteness](check_five_relaxed.py). Start with one
binary copy of 5 already committed. Allow at most e copies in total,
ignoring further payments from outside the five paths. Require the
first four rows to be 3,7,11,13, the only possible rows up to 13
given the compulsory ones. Require 5^e and, at e=4, the three
preceding primes by rejecting a branch that skips any such row.

As in [FourPureGap](FourPureGap.md), for current abundance N/D,
B=2^128 and h vacant slots plus f free tips, the next row must be
at most

    1 + floor(4(h+f)DB / (2DB−N(B+1)))

to attain 2B/(B+1) while staying below two. While s is unknown
and a slot remains try every odd prime power up to this cutoff.
Once s is known, new heads have odd payment 5^i s^j, i,j≥0.
Also try all extensions of free tips. A full-power payment to a
previous row must be a pure extension, and a committed tip cannot
be extended. These are necessary tests even if other payments come
from C. With no slot left only pure extensions remain.

| X | Prefixes | Highest cutoff with s unknown and a slot left |
|---:|---:|---:|
| 25 | 152,657 | 2,982,461 |
| 625 | 12,648 | 134,437 |

No branch reaches the target below two or the depth cap. Run
`python3 -B check_six_shared.py` here with SymPy and assertions enabled
to reproduce [the log](six_shared.log). This proves g≤3 at b=2.

## A shared growing prime

If all common primes were bounded on a subsequence, every growing
binary base would receive its entire top solely from the binary row.
Some growing base must come from C by SmoothComposite. Thus at b=2
at most two growing bases could occur in the binary row. If instead
b tends to infinity, every binary base grows by the order of 2.
Their full tops are all 1 modulo 3, contradicting 2^a+1≡2 modulo 3.

For b=2 let ℓ be the largest prime factor of m=a/2. It tends to
infinity by the nested layer bound of SixBounded. Split

    4^ℓ+1 = (2^ℓ−2^((ℓ+1)/2)+1)(2^ℓ+2^((ℓ+1)/2)+1).

The factors are coprime since their difference is a power of two.
Exactly one contains 5, to valuation one for ℓ>5. All other primes
q have order 4ℓ for 2, so q>ℓ and q cannot divide m/ℓ. Lifting
therefore gives their entire binary valuations already in this
display. After removing 5, each factor needs a growing base. There
are only two available, so each is one entire top. At least one,
say P, lies on an ordinary path from a fixed odd head x≥3. Thus
E P/2^ℓ tends to one for E=1 or 5.

For clarity, the one-root argument of [FixedPowerArms, §3](FixedPowerArms.md)
works with this limit. If S is total cost after x, then
P/2^S=x−V/2^S with ones in V/2^S exactly at the forward cumulative
costs. Pass to constant d=ℓ−S≥0 since x−1<P/2^S<x. The digit
fractions tend to x−2^d/E. For E=5 this is a nondyadic rational in
(0,1), hence arbitrarily long initial segments of its eventually
periodic expansion occur. For E=1 the limit must be one since x
is odd and exceeds one, giving arbitrarily many initial ones.
In either case a repeating block of step costs occurs arbitrarily
many times starting from the same odd vertex. The block acts as
an affine permutation modulo this vertex, so some later vertex is
divisible by it, contradicting pairwise coprimality. This finishes
the exclusion of bounded common primes.

## Sharpening at b=2

In fact at b=2 we eventually have a=2ℓ for an odd prime ℓ. Of the
two signed factors of 4^ℓ+1 the one without 5 has exactly **two**
distinct prime factors. The other is five times a prime power.
All three growing top bases thus receive binary input.

First, if m≠ℓ take a prime t dividing m/ℓ, possibly ℓ itself.
For primes dividing 4^(ℓt)+1 the order of 2 is 4d with d dividing
ℓt. Primes of lower order than 4ℓt already occur in 4^ℓ+1 or
4^t+1. By lifting, their combined part at ℓt divides

    (4^ℓ+1)(4^t+1) ℓt.

Indeed assign each old prime to one of the two lower indices at
which it occurs. The extra valuation divides the index ratio.
Both signed factors at ℓt exceed this bound eventually, since
ℓt−2ℓ−2t≥ℓ−6 and t≤ℓ. They require two distinct new growing
bases in addition to the two already forced at ℓ. This contradicts
g≤3.

Put k=(ℓ−1)/2 and choose δ=±1 so that 5 does not divide Q, where

    Q = 2^(2k+1) + δ 2^(k+1) + 1,
    5R = 2^(2k+1) − δ 2^(k+1) + 1.

Suppose Q=q^u. As q≡1 modulo 4, lifting gives
ν₂(q−1)=k+1−ν₂(u). Since u=O(k), this gives log₂ q≥k−O(log k)
and u≤2 eventually. For u=2 we would have 2^k dividing q−1
whereas q/2^k tends to √2. Thus Q=q.

Write the top above Y as Z=z^(v+h), where v and h are the
valuations of z in the binary payment and C respectively. Then
C=c z^h and

    z^v=2^s c−V/z^h,     1≤V<2^s.

In particular v≥1 since Z≥Y>C. If this top has base other than q,
the ordinary top at q must receive q from C by the one-root limit
argument above. Thus c≥q, giving z^v>2(q−1), impossible since
z^v divides R and R/q tends to 1/5.

Hence z=q and v=1. If h≥1 then q^h divides V, so 2^s>q^h and
q≥2^s(1−1/q^h). Consequently 2^s≤q+1 for large q, forcing
q=2^s−1 against q≡1 modulo 4. Thus Z=Q and C shares some
prime r dividing R by the preceding section.

Since ν₂(Q−1)=k+1, the first k reverse steps are units as long
as the head has not yet been reached. The path cannot take all k
steps after Y. For δ=−1 the kth vertex is 2^(k+1)−1, whose odd
payment is one. It must be the head, contradicting C→∞. For δ=1,
if there were k steps the first twelve reverse vertices starting
with Q would be growing nonheads. None could be divisible by 11
or 13 since growing powers of either non-Mersenne base at a
nonhead are excluded by [FixedPowerArms, §2](FixedPowerArms.md).
As 2 has orders ten and twelve respectively, the vertices
1+(Q−1)/2^j for 0≤j≤11 therefore force Q≡1 modulo both primes.
This would give 2^k≡−1 modulo both, demanding k odd and even
at once.

Thus there are fewer than k steps after Y and Y≡1 modulo 4.
Including the formal step to Y gives s≤k and C=1+(Q−1)/2^s.
Reducing modulo r yields

    0 ≡ 2^s + Q−1 ≡ 2^s + δ 2^(k+2)   (mod r).

But 2 has order 4ℓ modulo r and 0<k+2−s<2ℓ. This contradiction
excludes Q a prime power. There are only three growing bases
available, so Q uses two and R uses one, proving the assertion.

## The remaining signed prime power is repeated

Write R=r^u. Since R≡5 modulo 8, u is odd and r≡5 modulo 8.
If the top at r lies on an ordinary path, it must be shared by
the one-root limit argument. If it lies on the Y path, suppose
it is unshared, giving Z=R. The following bounded-cost argument
uses [SixMoving](SixMoving.md) and a congruence suggested in the
joint investigation.

We have 5R≡1 modulo 2^(k+1). The first two reverse costs would
be one and three, with resulting vertex (R+3)/16. This restores
the same congruence with four fewer bits, and adds three modulo
5. Four complete pairs would thus hit a multiple of 5 among the
five boundary vertices. The base 5 is already a binary recipient
at a different top, so this is impossible. The next reverse cost
at each stage includes the option to reach C directly if the
current vertex is Y. Hence the cost through to C is bounded by
16, giving R+V=2^s C with V bounded. There is a growing prime
q dividing both C and Q by the sharing result. Put T=2^(k+1).
Then modulo q

    0 ≡ 5(R+V) ≡ −2δT+5V,      0 ≡ 2Q = T²+2δT+2.

This forces q to divide 25V²+20V+8, a bounded positive integer.
Thus in every case r divides C.

Let h=ν_r(C)>0. If Z is on base r then r^h divides V<2^s
and r^u≥2^s(1−r^(−h)), so h≤u. Equality would give
2^s=r^u+1, impossible modulo four. Thus h<u. If Z is on another
base then z^v divides Q with another growing prime left over,
giving z^v=o(R). But z^v>2(r^h−1), so again h<u. The full
exponent at r must be a power of two by the nonhead lifting
argument in FixedPowerArms. Indeed even on the Y path its top
cannot equal Y when r divides C. Consequently

    u≥3 odd,     u+h = the least power of two strictly above u.

In particular the remaining signed prime power must be a proper
odd power even when its top lies on the escaping path.
