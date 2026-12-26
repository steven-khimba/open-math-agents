# A fixed set of primes in the sixth head leaves two growing binary bases

**Later result.** [SmoothComposite](SmoothComposite.md) excludes the fixed-support case through six paths. The intermediate results below are retained for their proofs.

Assume an infinite sequence of distinct unitary perfect numbers with
at most six canonical pure paths. Let Y be the largest head and
C the odd part of Y+1. Suppose the support of C lies in a fixed
finite set. Call a base growing when it tends to infinity, passing
to subsequences so every base of a path top is fixed or growing.
Write a for the binary exponent. All logarithms are binary.

**Necessary form.** After extraction,

    a=bℓ,   b a fixed power of two ≥4,   ℓ a growing odd prime,
    2^a+1=(2^b+1) P Q.

Exactly two top bases grow. Their powers P,Q have base orders 2a
for 2. Here P ends the path of Y and Q ends a path from a fixed
head. For fixed A a power of two and fixed positive V,

    P=A C−V,       log P=o(ℓ),       log Q=a−o(a),
    log C / log a → ∞.

Every actual vertex of the Y path is eventually prime.

The other four tops have fixed bases. Exactly one of these has a
growing exponent. Its base r is Mersenne and at least 7, and its
exponent e is prime. In particular C=c r^e with c a fixed positive
rational number. These conclusions
use the usual Subspace Theorem through an S-unit gcd estimate and
the finite searches below. They do not exclude this two-base case.

## The first large binary factor

Use [SixMoving](SixMoving.md) throughout. The five smaller heads
are fixed below 2^52 after extraction and the path from the formal
anchor C through Y has bounded cost. Fix its word, giving P=A C−V.
Its base grows. Every growing base receives only binary input.
Every fixed base receives a bounded binary input by the layer bound
in [SixBounded](SixBounded.md). Write k for the number of growing
bases, at most four since the five smaller heads pay at least two
fixed primes. Some fixed top r has growing exponent from C, so r is
Mersenne, at least 7, and cannot divide the binary successor.

The binary exponent a is even and all growing tops are 1 modulo 3.
Since 2^a+1 is 2 modulo 3, at least one fixed base receives binary
input. Its order for 2 fixes b=2^ν₂(a). Write a=bm. The greatest
prime ℓ dividing m tends to infinity since every fixed prime has
bounded valuation in a. Put

    F=2^b+1,          L=2^(bℓ)+1.

Every prime of L outside F has order 2bℓ, hence exceeds ℓ.
It cannot divide m/ℓ, so its entire binary valuation occurs in L
by lifting. Each prime of F has the same valuation in L and F.
Thus L/F is a product of entire growing tops.

It includes P. Otherwise it consists of at most three growing tops
from fixed heads. Apply the binary index argument of
[BoundedHeads](BoundedHeads.md#the-binary-index) and
[FixedPowerArms](FixedPowerArms.md#3-the-binary-index) with exponent
bℓ. The factor L divides the actual binary successor, so all their
binary exclusion conditions hold. There is no growing singleton,
pair or triple of this kind.

Now apply [Grieve and Wang, Theorem 1.2](https://arxiv.org/pdf/1902.09109#page=2)
over the rationals with coordinates C and 2^(bℓ), and the fixed
coprime polynomials A X−V and Z+1. Include the primes supporting C
and 2 among the places. The gcd is P and avoids this finite set
eventually because its base grows. Also log C≤bℓ+O(1) since P
divides L. If log P≥δℓ along a subsequence for some δ>0, the
small-gcd alternative fails there for sufficiently small fixed
epsilon. The other alternative gives, after extraction, a nonzero
integer pair (u,v) with the height of C^u 2^(vbℓ) equal to o(ℓ).
This is impossible since C is odd and log C≥δℓ−O(1). Thus
log P=o(ℓ). In particular L/F needs at least one ordinary top.

## At most two growing bases and one growing fixed-base exponent

Suppose first b=2. The two relatively prime factors

    2^ℓ ± 2^((ℓ+1)/2) + 1

of L each need at least two growing tops. Indeed each has log
ℓ+o(1), so P cannot be the only growing top there. If a single
ordinary top occurs with no P, then its product with 1 or 5 divided
by 2^ℓ tends to one, excluded by the signed singleton argument
in [SixMoving](SixMoving.md#the-binary-index). This forces k=4.
The two fixed bases must then be 5 and r. Both are recipients from
the five smaller heads, giving r<2^52. The five-path replay below
excludes these pairs. Thus b≥4.

For b≥4 let R be the set of fixed bases with growing exponent.
Each is Mersenne and at least 7 by SixMoving, and none receives
binary input. We show k+|R|≤3, proving both k=2 and |R|=1.
Otherwise there are at most two fixed bases outside R. All prime
divisors of F lie among these, and all odd payments from the five
smaller heads go to fixed bases. Since there is at least one base
outside R and k≥2, we have |R|≤3. We allow two Mersenne recipients
in the replay. If |R|=3 there is only one other fixed base, so
F has to be prime. The next argument excludes that case before
a replay is needed.

**Two divisors of F.** In this case b≥32 and the only possible
recipients are at most two members of R and the two primes of F. Any such Fermat divisor
q satisfies 4b | q−1 by the order of 2 and its quadratic character.
The restricted ledger replay below rules out all these supports.
This argument does not require either Fermat divisor to be bounded
by 2^52 in advance.

**One divisor of F.** Then F=p is prime by the elementary
difference-of-powers argument in SixBounded. The top X=p^e has
even exponent since p≡2 modulo 3 and only 5 or 11 may have that
residue. Its path starts at a smaller head. The odd part
W=(X+1)/2 is a prime power. Indeed if X is a head it cannot pay
itself and cannot pay a member of R, since each is 3 modulo 4
and X is a square.
At most one other fixed base s is available. If X is not a head
then W is its actual predecessor. In either case W>1. Odd lifting
as in SixBounded gives e=2^j with j≥1.

If X>2^512 the first 24 reverse cost units cannot reach its head,
which is below 2^52. For b=4,8,16 use the large-exponent test
of [SixBounded](SixBounded.md#excluding-all-k7) when j≥7. The
only further possible prime F has b≥256, since 641, 274177 and
59649589127497217 respectively divide the cases 32,64,128.
For b≥256 use q=13. Indeed b is 4 or 8 modulo 12, and p is 4 or
10 modulo 13, each of order six. Thus X is not 1 modulo 13.
Since ν₂(X−1)=b+j, twelve unit steps are forced and one of these
vertices is divisible by 13, since 2 has order twelve. The same
12 further cost units and the even-power test of SixBounded give
a contradiction. This covers all b≥256 since then X>2^512.

For the remaining p=17,257,65537 and 1≤j≤6 the
[SixBounded replay](six_fermat.log) leaves just (17,2),(257,5),
(65537,4) as possibilities for W. In these cases (W+1)/2 has
at least three distinct odd prime factors and is prime to p, by
the checks below. Thus W cannot be a row. Its successor cannot
supply a single predecessor, so W would have to be a smaller head,
forcing W<2^52. Only W=41761 is this small, and (W+1)/2=7·19·157
would then need two non-Mersenne bases other than p, impossible.
Hence X is a head,
so X<2^52. Only p=17,j=2 remains and W=41761 must be paid to s.
The smaller heads can pay only 17,41761 and at most two members
of R. The replay excludes this.

## Removing the rest of the binary index

We now have exactly two growing bases, both already used in L/F.
If m>ℓ, the quotient (2^a+1)/L tends to infinity and has only
bounded binary inputs at fixed bases available, impossible. Thus
m=ℓ. The size estimate for Q follows from log P=o(ℓ).
The fixed base in R receives only from C and the five fixed heads,
so ν_r(C) differs from its growing prime exponent e by a constant.
All other valuations in C are bounded and can be fixed. This
gives C=c r^e.

Combining this with [HeadSupport, §§1 and 4](HeadSupport.md)
improves the count of distinct numbers with C≤X to

    O_S((1+log X)^0.239595)

for any fixed finite support S. Indeed the second largest valuation
in C is uniformly bounded, since failure gives a subsequence with
two such growing exponents. The unbounded coordinate has the
single-exponent count of HeadSupport with finitely many shifts
from the smaller heads. Its bounded multiplicity conclusion then
applies.

## Finite support replay

The five smaller paths have abundance tending to two, so must
eventually reach 2/(1+2^(−128)). Use the prefix rule of
[FourPureGap](FourPureGap.md), with five slots, that target and
the stated recipient set. For allowed primes R, every head has
the form 2^t z−1 with t≥1 and z supported on R. Generate every
such odd prime power up to the cutoff and all pure extensions of
free tops. Record the largest cutoff with a head slot available.
It bounds the first head paying a prime outside R if head payments
are later allowed to use more primes. Indeed the prefix before
that first payment was searched and the cutoff only uses the
remaining slots and current free tops.

Every member of R paid by a smaller head is below 2^52.
In the cases requiring the replay there are at most two such
members. Pad with arbitrary extra Mersenne primes to a pair if
needed. The replay uses all unordered pairs from the seven possibilities
7,31,127,8191,131071,524287,2147483647.

For the case of two Fermat divisors, first permit only this Mersenne pair. The
maximum head cutoff is 112629913. Thus the first other recipient
q is at most 56314957. Allow each such q in addition to that pair. The
maximum head cutoff is now 222400523, so a second Fermat recipient
is below 112000000. If two Fermat primes are paid for the first
time by the same head, both already satisfy the first bound.
Testing primes up to 112000000 congruent to 1 modulo 128, the
replay checks 2^b≡−1 modulo each prime at all powers of two b≥32
with 4b dividing the prime minus one. For each b it then tries
every pair of these divisors together with the Mersenne pair. There is no
surviving prefix and neither search limit is reached.

Run `python3 -B check_six_smooth.py` in this directory with SymPy.
The [run](six_smooth.log) records the groups, all pair choices,
prefix counts and cutoffs. The programme also checks the three
successor factorisations used above. This is a computer-assisted
argument and has not been formalised.

## The short path consists of primes

Every real vertex of the short path has the form X=A′ C−V′ with
fixed positive integers A′,V′, by fixing its finitely many steps.
We first recall a consequence of the
[S-unit equation theorem](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1).
For a fixed integer d≥2, X=z^d cannot occur infinitely often.
Over a splitting field take two distinct roots α,β of T^d+V′.
All factors z−α of z^d+V′ are algebraic integers supported above
a fixed finite set of primes. Enlarge the set for β−α and the
infinite places. Then (z−α)/(β−α) and (β−z)/(β−α) are S-units
summing to one. There are finitely many possibilities for z.
In particular no X can be a square eventually.

At X=Y, write Y=p^e. Here Y+1 is supported on a fixed set S
including 2. At 2 its valuation is bounded by the cost bound.
For each odd q in S dividing Y+1 let d be half the order of p
modulo q. Then d≤(q−1)/2, d divides e, and e/d is odd. By lifting,

    q^ν_q(Y+1) ≤ (p^d+1)e.

Multiplying gives e log p ≤ O_S(1+log p+log e) with the fixed
binary cost absorbed. Thus e is bounded. The preceding argument
excludes all e≥2.

At a later vertex X=p^e with odd e>1, the odd
part of X+1 is a single prime power. If p+1 has an odd factor,
lifting gives (p^e+1)/(p+1)≤e, impossible. Otherwise p+1=2^u
with u the step cost, hence p is fixed after extraction. Then
X=p^e and A′C are S-units for an enlarged fixed support. Their
fixed nonzero difference V′ contradicts the same S-unit theorem.
This also excludes every fixed base at a later growing vertex.

## A long missing binary word

We prove the lower bound log C / log a → ∞ by a digit obstruction.
Since P is prime and has order 2a for 2, the repeating 2a-digit
binary expansion of 1/(FP) is given by the integer

    (2^(2a)−1)/(FP) = (2^a−1) Q
                     = (Q−1) 2^a + (2^a−Q).

Use leading zeros to make two blocks of length a. The second block
is the bitwise complement of the first.

Write Q=2^T x−W for the ordinary fixed head x. The low T bits
of Q−1 are the complement of the T-bit word W of reverse markers.
Except at the bounded initial path vertices 3,5,11, every row is
1 modulo 3 by SixMoving. Thus every step between such rows has
odd cost. The bounded exceptional vertices occur within bounded
forward cost since X−1 at least doubles at each unit of cost.
Consequently W has only O(1) occurrences of 101, as every such
occurrence gives a gap of two. In the first half-period the low
T bits therefore contain only O(1) copies of 010. The higher bits
consist of the fixed word x−1 padded with leading zeros. In the
second half-period 101 likewise occurs only O(1) times. Thus the
word 010101 occurs O(1) times in the entire circular period,
including the two joins.

If P≤a^K along a subsequence for fixed K, the orbit of 1/(FP)
under doubling would instead be equidistributed. Indeed group
the powers by the exponent modulo 2b. Modulo F each class is
constant, and modulo P each traverses once a coset of the
subgroup generated by 2^(2b), of size ℓ. For any fixed nonzero
Fourier frequency, the Chinese remainder theorem reduces each
class mean up to a constant phase to an additive character mean
on that coset with nonzero frequency modulo P for all large P.
Since ℓ≥P^(1/(2K)) eventually, the
[prime-field subgroup exponential sum bound](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2007.01.019.pdf#page=3)
makes every such mean tend to zero. The Fourier criterion now
gives frequency 1/64 for 010101, a contradiction. Since P=A C−V,
the asserted bound follows.
