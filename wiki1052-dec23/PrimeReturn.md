# What prime exponents force outside 2 and 3

For a unitary perfect number n, put a=v₂(n), X_s=s^v_s(n) for each prime
s dividing n. The identity ∏(X_s+1)=2n makes each prime factor of
Y=2^a+1 a supplier in turn. Call such a prime a seed. An odd prime
is split when two or more different rows X_s+1 supply it, including
the row at 2. All logarithms are binary.

Take d dividing a with a/d odd. For the main estimate assume d is a
power of two, or a power of two times one odd prime power. Put

    Q = {q prime with ord_q(2)=2d},    L=log d,    M=L/log L,
    X_q+1=2^t_q 3^h_q H_q,            gcd(H_q,6)=1,
    E=Σ_{q in Q} log H_q,             P=#{q in Q with H_q=1}.

Every q in Q is a seed. In the case a=d=p prime ≥5, Q is exactly
the prime support of (2^p+1)/3.

From each q with H_q>1, follow one prime factor ≥5 of its successor.
Stop on entering a split prime. Otherwise keep following a factor ≥5
until reaching a split prime or a row with no such factor. Write Z
for the number of paths reaching split primes by this rule. Different
paths may finish at the same split prime, via different incoming edges.
The statements hold for **every** choice of paths.

## Main estimate

As d grows, without a lower bound on any multiplicative order modulo d,

    P + Z + O(1+E^(2/3)) ≥ (1−o(1)) M.                            (1)

For odd d≥5, P=0 whenever d has a prime factor 7, 11, 13 or 17
modulo 24. Also P=0 if 3 divides d or 8 divides d. In all these cases

    E + Z^(3/2) ≫ M^(3/2).                                       (2)

For example, if a=p is prime in those four classes and only 3 may
split, the product of the H_q exceeds every fixed power of p for
large p. It divides n/(2^a Y) by the unitary perfect identity. This
strengthens the prime case of [TerminalPacking](TerminalPacking.md)
by removing its order hypothesis in these classes.

Even with arbitrarily many split primes, if E≤C log p and
Z≤C(log p)^(2/3) for fixed C, the possible prime indices p≤A
number at most

    2^O_C((log A)^(2/3) log log A) = A^o(1).                     (3)

These are conditional restrictions on hypothetical solutions.
There is no general upper bound of that size on E or Z here.

## The two-prime successor

The [A220848 wiki lemma](https://wiki.lefttosolve.com/api/decl/3007741)
turns solubility at an unknown prime into a fixed residue test by
quadratic reciprocity. [A217835](https://wiki.lefttosolve.com/api/decl/618940)
records the order divisibility used below. On the [A005563 desk](https://lefttosolve.com/api/desk/board?problem=oeis-a005563),
kumoricc1222's note 1391237 explains a limitation of fixed-order character
tests for a different unitary factorisation. This motivated retaining
the full period after the square test. These are adaptations. None
of those entries asserts (1)–(3). See the [wiki hits](prime_return_search.json)
and [desk snapshot](prime_return_desks.json).

For this section any d≥5 works. We have q≥2d+1 and q cannot be
7 modulo 8, since then 2 has odd order. Thus t_q≤2. Write e=v_q(n).
For even e the 3-part of X_q+1 is 1. For odd e≥3 it is at most
(q+1)e by lifting. In either case H_q≥q²/16 and log X_q≪log H_q,
the latter by taking logs in H_q≥q^e/(4(q+1)e) for odd e≥3.
Thus H_q=1 implies e=1 and q=2^t 3^h−1 with h positive.

* For t=2, h must be odd by factoring a difference of squares.
  Then q≡3 modulo 8 and v₂(ord_q(2))=1.
* For t=1 and h odd, q≡5 modulo 8, so v₂(ord_q(2))=2.
* For t=1 and h even, q≡17 modulo 24. Now 3 is a nonsquare
  modulo q, so v₂(ord_q(3))=v₂(q−1)=3+v₂(h) by lifting.
  Since 3^h is the inverse of 2 modulo q, v₂(ord_q(2))=3.

This rules out 8|d. Also 3|d forces q≡1 modulo 3 and h_q=0.
For odd d only the first case survives. Then

    q=4·3^h−1,    h odd,    2·3^h≡1 (mod d),

since 2d divides q−1. Squaring 2·3^((h+1)/2) gives 6 modulo d.
Quadratic reciprocity gives exactly the four forbidden classes above.
With D=ord_d(3), the order of 2 modulo d must be D/gcd(D,h),
a divisor of D with odd quotient. All these h belong to a single
class modulo lcm(2,D).

For a further test take a prime ℓ with 5≤ℓ<2d+1, b=ord_ℓ(3)
dividing lcm(2,D), and i with 4·3^i≡1 modulo ℓ. Require i odd
when b is even. Set g=gcd(D,b). If

    (2·3^i)^(D/g) ≡ 1 (mod d),

then g divides i−h. When g<b we have b=2g with g odd, so parity
also gives b|i−h. Hence ℓ divides q, impossible since q>ℓ.

## Counting the paths

An unsplit child s of an odd vertex w receives its entire power
X_s from that row, so X_s≤(X_w+1)/2<X_w. It cannot itself be
a seed, since 2 would be a second supplier. Two paths cannot meet
at an unsplit vertex, by tracing unique suppliers backwards.
This proves termination and distinctness of the final edges into
split primes. In particular Z≤Σ v_s(n) over split s≥5.

For a path missing all split primes the first child has X_s≤H_q.
Its last vertex v has X_v+1=2^i 3^j≤2H_q. Distinct such paths
have distinct pairs (i,j) by unique factorisation. For T≥1 the
number with log H_q≤T is at most (⌊T⌋+2)². The others number
at most E/T. Taking T=max(1,E^(1/3)) gives

    |Q| ≤ P+Z+O(1+E^(2/3)).                                       (4)

The same argument applies to a union of disjoint exact-order groups.
It avoids the distinct-coefficient hypothesis of TerminalPacking
by separately counting direct returns and arrivals at split primes.

## A lower bound for the number of rows

We may assume E≤L², since otherwise (1) is immediate. The following
prefix argument from [OrderMatching](OrderMatching.md) does not need
a lower bound on ord_d(3). Let m(U) count q with log X_q<U.
For 1≤U≤d and an absolute constant c,

    log U ≤ 2 log L + (m(U)+2) log(1+cL).                          (5)

Indeed, if d has odd prime divisor p put b=d/p, F=(2^d+1)/(2^b+1).
Otherwise put b=0, F=2^d+1. Set N=d−b. Then F/u is the product
of q^v_q(2^d+1) over Q, where u is 1 or p (1 for b=0).
For b>0 any old factor divides 2^b+1 and the alternating quotient
forces it to be p, to exponent one by lifting. Every other factor
has order 2d by the shape of d. For b=0 this is immediate.

Let V=u∏X_q/F. This is integral since 2^d+1 divides Y and
log V≪E by the repeated-power estimate. Thus ∑log X_q=O(d)
and s=|Q|=O(d/L). Order the rows by increasing log X_q. Set

    R=u∏(X_q+1)/(V 2^N),       A_i=∏_{j≤i}(1+1/X_j).

Initially R/A_s=F/2^N. Insert a further event at height b when
b>0, multiplying R by 1+2^(−b) there. Process events of height
below U, with each row event adding its factor to A_i. At any
prefix, for the next height z capped at U,

    0 < |R/A_i−1| ≪ (s+1)2^(−z).

For nonvanishing use v₂(R)≤2s−N<0 for large d, while v₂(A_i)≥0.
For the upper bound, the remaining factors have total reciprocal
sum ≤s/(2d+1), each at most 2^(−z). The normalisation contributes
1+2^(−d) and, until processed, a denominator 1+2^(−b) if b>0.

Apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
to the bases 2, 3 and u∏H_q/(V A_i), multiplying the last base by
1+2^(−b) if that event has occurred. Omit unit bases and zero
exponents. The exponents are O(d), and the last rational has log
height O(L²+S), where S sums all processed event heights. Hence
z≤cL(L²+S). Every event multiplies L²+S by at most 1+cL.
There is at most one extra event and one final cutoff, proving (5).
Taking U=d gives m(d)≥(1−o(1))M. Combining with (4) proves (1).

## Exceptional indices

Under the cost and path assumptions in (3), (1) forces P>0 for
large p. Apply (5) with U=D=ord_p(3). At most one of the P rows
has log X_q<D, because then 0<h<D and all such exponents agree
modulo D. By (4) the number of other rows is O_C(L^(2/3)).
Thus log D=O_C(L^(2/3) log L). Every such prime p≤A divides
∏_{j≤B}(3^j−1) with B=2^O_C((log A)^(2/3) log log A).
The number of distinct prime factors is O(B²), proving (3).

There is also a version with no assumption on Z if at most k odd
primes split, k≥1 fixed. For log X_q<D the coefficients
B_q=2^(t_q−1)H_q are distinct, since B_q 3^h_q≡1 modulo p and
0≤h_q<D. For rows paying 3, which is then split since 3|Y,
apply the two tags of [TerminalPacking](TerminalPacking.md).
If H_q has only split factors, tag B_q. Otherwise descend through
unsplit children until none remain and tag the final successor.
Each tag is at most 2H_q, supported on 2 and the split primes,
and distinct within its type. Thus at most 2(⌊T⌋+2)^(k+1)
such rows have log H_q≤T. Rows missing 3 cost at least L−1
each. For E≤CL, taking T=L^(1/(k+2)) yields
m(D)≪_{C,k} L^((k+1)/(k+2)). The same proof gives (3) with
exponent (k+1)/(k+2) in place of 2/3 and constants depending
on C,k. This version does not require that a two-prime successor exists.

## Checks and limitations

[Exact tests](check_prime_return.py) and [output](prime_return.log)
give 9,590 primes from 5 through 100,000, of which 4,786 pass the
square test, 3,301 pass the order test and 3,094 survive the
auxiliary tests with ℓ<1,000. Independently enumerating odd h with
3(4·3^h−1)≤2^p+1 for all 1,227 primes from 5 through 10,000
gives exactly four triples (p,h,q) with q prime dividing 2^p+1.

    (5,1,11)   (53,3,107)   (97,5,971)   (4373,7,8747)

These are possible factors of Y, without imposing the rest of the
unitary perfect identity. No exponent is excluded from #1052 by
this computation alone. [Lean](PrimeReturn.lean) checks the square
identity, factorisation, two period implications and the abstract
pair count ([axioms](PrimeReturn.log)). The order classification,
path argument and asymptotic estimates are written proofs.

An [independent C++ check](check_prime_divisors.cpp) extends the
same list through **100,000**. For each prime p it runs through
all odd h<2p/3 (sufficient since 9>8), retaining only the necessary
condition p|2·3^h−1. It then tests divisibility by 4·3^h−1 using
GMP integers and trial-divides each successful divisor. It uses
none of the three sieves. The [run](prime_divisors.log) needed
2,913 exact divisibility tests, with four prime hits and no composite
hits. Consequently P≤1 for every prime index in that range, even
with extra copies in n. This last finite statement does not depend
on the implied constants in (1).
