# Four pure paths at large Fermat factors

Let b≥256 be a power of two and m a positive odd integer. Put
Y(d)=2^d+1. Consider four paths of odd prime powers, **including
their starting vertices**, with all bases distinct across and within
the paths. The steps are X ↦ 2^u X−1 with u≥1. Let Pᵢ be their tops
and Sᵢ the sums of the costs u. Suppose

    Y(b) ∏ Pᵢ = Y(bm),       min Sᵢ ≥ max(8b+1, 5b+1950).

**Computer-assisted conclusion.** Put H=b−54. Then all four tops
are 1 modulo 2^H and the paths end with at least H−1 unit steps.

Furthermore, let T be the odd primes p≤H with 2 a primitive root
modulo p. For some subset E of T with **at most one element**,

    lcm {p−1 : p∈T outside E} divides b(m−1).                       (1)

An exception p must exceed H/2 and satisfy ∏_{q∈T, q≠p} q | p⁴−1.
In particular the full lcm applies whenever ∏_{q∈T} q > H⁵.
These conclusions restrict m at a fixed b but do not bound it.

The calculation adapts [RawFour](RawFour.md), which assumes prime
vertices or excludes small bases, and the large three-path
[prime-power test](ThreeLargePower.md). The [replay](check_four_large_power.py)
uses the path states in [check_three_large_power.py](check_three_large_power.py).
A later marker means an earlier vertex on the forward path.

## Precision and small bases

Write Pᵢ=2^Sᵢ xᵢ−Vᵢ, where xᵢ is the starting vertex. The set bits of
Vᵢ are the proper reverse cumulative costs, starting at zero.
At a marker j the vertex is

    X = (Pᵢ + (Vᵢ mod 2^j))/2^j.

At two consecutive markers a gap g replaces X by (X+1)/2^g. Each
top exceeds 2^Sᵢ since X′−1≥2^u(X−1). Set M=5b+2. The seed relation
gives bm>M+2 and

    (1+2^b) ∏ Vᵢ ≡ 1 modulo 2^(M+2).                               (2)

Every marker below M+2 has more than 1,940 cost units still to
go and its vertex exceeds 2^1940. The order of 2 at every top base
has 2-part 2b. As the base is 1 modulo 8, the order divides half
the base minus one, in the sense of (p−1)/2. Hence Pᵢ≡1 modulo
4b. Each Vᵢ starts with at least log₂(4b)≥10 low ones.

Use the small-base proof in [ThreeLargePower](ThreeLargePower.md#which-vertices-are-tested)
for 3,5,7,11,13,19,37,41,61,181. It excludes all these bases in
the inspected vertices except odd powers of 3 or 7. A power of 3
has prime exponent e>5, hence gcd(e,720)=1. The test also uses

    17,23,29,43,47,53,59,67,71,73,79,83,89,97.

None is Mersenne. An odd exponent is excluded by the same lifting
argument. For an even exponent at base q the only possibility is
2^k with k≥9, forcing at least ten reverse unit steps. Unless
q≡±1 modulo 11, one of these hits a multiple of 11 as before.
For q=23,43,67,89 use 13 instead. Their 2^k-th powers modulo
13 are 3 or 9, since each has order divisible by three modulo 13.
Both 1−3 and 1−9 are powers of 2 with exponents 7 and 9 respectively
modulo 13. Thus a reverse vertex exceeds 2^1930 and is divisible
by 13, impossible by the original small-base argument.

## Excluding all uses of 7

The initial unit run forces top residues 1 modulo 3 and 5, and
[the earlier argument](ThreeLargePower.md#retaining-7-until-the-possible-power-of-3)
excludes all 7-powers before any power of 3 in reverse order.
Continue after such a power. Its immediate predecessor is
Z=(3^e+1)/4. This is not a multiple of 7 because 3 has order six
modulo 7 and 3 does not divide e. Also Z≡1 modulo 3 and Z is 1
or 2 modulo 5. All subsequent inspected vertices that could lead
to a 7-power must be 1 modulo 3. Indeed residue 2 forces a second
multiple of 3 at the next marker and a 7-power itself is 1 modulo
3. The gaps up to any such power are therefore odd. From either 1
or 2 modulo 5 an odd gap takes Z to 1 or −1 there, and −1 cannot
continue. An odd power of 7 is neither residue. This excludes 7
throughout and allows the replay to retain the mask modulo 7
even after the possible power of 3.

## First zero and the four-path checks

Let L be the first bit position at which one of the four words is
zero. Assume L<b−54 and write Vᵢ=2^L Aᵢ−1. At least one word
Aᵢ−1 starts with a zero. At each new bit j in these four words the
parity of the new bits is fixed by bit L+j in the product of the
current four approximations to Vᵢ, as long as L+j<b. Indeed the
new terms are 2^(L+j) times odd coefficients and (2) forces the
product to be 1 at this precision. When j<L the required parity
is simply bit j of the current sum of the Aᵢ. The replay tries all
assignments of the four bits of the required parity. It sorts
complete path records together with their partial coefficients
and any assigned residue modulo 13.

The test uses the [three-path mask rules](ThreeLargePower.md#finite-states-and-their-meaning)
with a fourth path that cannot contain the exceptional power of 3.
They allow a frozen path only zero bits thereafter. If all four
freeze below position b then (1+2^b) times their truncated product
minus one is a positive integer less than 2^M but divisible by
2^M by (2). This is impossible. No test freezes a path for a
congruence that merely excludes a marker in a small range of gaps.
The freezing tests exclude the next marker through precision M.
The two extra bits cover the mandatory reverse step of a power of 3.

Three additional checks are useful.

**Distinct payments.** For p=3,5,11,13,19,37,61 with p−1≤L, the
top is 1 modulo p. This follows from the first p−1 consecutive
markers, since 2 generates the nonzero residues and no vertex
there is divisible by p. For 3 the only possible hit would force
a gap of two within the initial unit run. At a new marker L+j
let a denote the value of Aᵢ including this bit and ignoring all
higher bits. Then

    2^(L+j)(X+1) = Pᵢ−1 + 2^L a.

Consequently p divides X+1 precisely when p divides a. The odd
part of X+1 is an actual prime power, even if the next marker
is outside the inspected window. It cannot have two such prime
divisors, and distinct markers cannot pay the same prime. This
uses distinct bases down to and including the starting vertices.

**The exceptional power of 3.** Suppose a new marker is at L+j
and d=1+the part of Aᵢ−1 strictly below bit j. If 3 divides d,
its vertex is 3^e since Pᵢ≡1 modulo 3. Suppose w bits after
position L−1 have been specified, and let a=1+the current w-bit
word. Put V=2^L a−1 and v=2^L d−1. Then

    3^e ≡ (d−a)/2^j modulo 2^min(6,w−j),
    Pᵢ = 2^(L+j) 3^e − v.

For each q=7,11,5,41,17,13,19,37,61,73,181 and every known marker
k, the integer Pᵢ+(V mod 2^k) must be nonzero modulo q. Thus
each such pair excludes all e for which

    3^e ≡ (v−(V mod 2^k)) 2^(−L−j) modulo q.

All these tests, including the dyadic one, depend only on e modulo
720. The programme requires a single unit class satisfying them all.
For L<24 it also checks the ordinary [prefix omission](RawFour.md)
for every auxiliary prime from the extra list above. The known
prefixes at markers must omit −Pᵢ modulo each of these primes.

**Coupling at L=10.** Here b=256. We first prove 3 does not divide m.
Otherwise F=Y(3b)/Y(b)=2^(2b)−2^b+1 divides the product of the
four tops. Take a prime q dividing F. Since F≡1 modulo 3,
q is coprime to Y(b) by the alternating quotient. Its whole power
among the four tops is therefore

    q^(ν_q(F)+t),       t=ν_q(m/3),

by lifting. If t≥4, the four quotients
Y(3b q^j)/Y(3b q^(j−1)) for j=1,2,3,4 have q-valuation one and
exceed q. They divide the product of the tops and their pairwise
gcd divides q, by reduction of the later alternating quotient
modulo the earlier numerator. They require four other bases, a
contradiction. Thus this top is at most Fq³≤F⁴<2^(8b), impossible.

The first ten markers force the top residues modulo 13 to lie in
{1,4,7} by testing r−1+2^j for 0≤j<10. A residue 4 forces a
payment to 13 at marker nine, so it occurs at most once and that
path freezes. Since 2^256 has order three modulo 13, reduction
of (2) is not needed here. The original seed equation gives the
product of the four top residues modulo 13 by trying m=1,2
modulo three. There are five assignments up to permuting the
three paths without a possible power of 3. The programme starts
each mask at marker nine with residue 1+(r−1)2^(−9), remembers r
and checks the distinct-payment rule for 13 using
r−1+2^L a≡0 modulo 13.

## Finite coverage

Run `python3 -B check_four_large_power.py` from this directory.
The [log](four_large_power.log) gives the rejection depth and
peak count for each L. For 10≤L≤59 the available b−L bits exceed
190 and all branches die within 137 bits. For L≥60 retain just
the **last** 60 of the initial low ones, starting at the actual
vertex at reverse distance L−60. This does not change Aᵢ−1.
Those vertices are still prime powers on fresh bases with all
the required small-prime exclusions. Their residues at 3 and 5
are still 1. The test at length 60 uses only 55 more bits and
only the linear parity rule, which is unchanged for every L≥60.
The new initial markers and their corresponding payment and
exponent tests are actual markers of the original path. Freezing
all four is still checked using the original words. Since b−L≥55,
the rejection applies to the whole remaining range. This proves
L≥H. The replay is a computer-assisted proof, without independent
formal verification.

## At most one missing primitive prime

This part applies to any number of disjoint pure paths with these
size bounds and H consecutive low ones. For p in T with some
Pᵢ not 1 modulo p, the unit run 1+(Pᵢ−1)/2^j contains a multiple
of p for 0≤j≤p−2. Distinct bases imply p>H/2, since otherwise
j+p−1 would give another hit. The hit is a power p^e exceeding
2^H, so e>1. A prime with 2 primitive is 3 or 5 modulo 8, hence
this large p is not Mersenne. Its vertex has a prime-power
predecessor, and lifting as above gives e=2^k with k≥1. In
particular ν₂(p^(2^k)−1)=k+2.

Two different exceptional primes cannot occur in the same path.
For hits p^(2^k) and q^(2^l) separated by d>0 unit steps in
reverse order, the valuations give k=l+d. Thus

    q > p^(2^d) / 2^(d/2^l) ≥ p²/2 > H.

The middle inequality follows from 2^d≥d+1 and p>2.
For hits on different paths, the path containing p^(2^k)
must have top 1 modulo q since a second q-hit is forbidden.
Thus p^(2^k)≡1 modulo q. The 2-part of q−1 is at most four, so
p⁴≡1 modulo q. But p is not ±1 modulo q, since both odd primes
lie strictly between H/2 and the even integer H. This gives
q | p²+1, and by symmetry p | q²+1. Hence pq divides p²+q²+1,
impossible because the ratio is strictly between 2 and 3.

The same order argument at any nonexceptional q in T gives
q | p⁴−1 for a possible exception p. At every such q the seed
equation gives 2^(bm)≡2^b modulo q. Taking orders proves (1).

This result leaves a long initial unit run. It does not exclude
continued paths after that run or settle the four-path case.
