# Many disjoint groups of common suppliers

Let n be unitary perfect, e_p=v_p(n), X_p=p^e_p and a=e₂.
A simple prime p has e_p=1. Use natural logarithms and write

    A(T) = ∑_{odd p dividing n, X_p ≥ T} log(1+1/X_p).

A path p → q → r below has p simple, q dividing p+1 and r dividing
X_q+1. The three primes are odd and distinct.

## Result

Fix δ>0, a positive integer m and 0<κ≤1/1000. There is c>0 such that
for sufficiently large T, if A(T)≥δ then in a **single** band [X,2X)
with X=T·2^j, j≥0, there are at least floor(T^c) vertex-disjoint groups
of the following form.

* Each group has m different primes q in [T^c,X^(κ/m)].
* It has m different final primes r≥T^c paired one-to-one with the q.
  Each r divides q^k+1 for k the largest power of 2 dividing e_q.
* It has at least floor(X^(1−3κ)) distinct simple primes p in the band.
  **Every** one of these p supplies **every** q in its group. In fact
  each tuple of q has at least X^(1−2κ) common simple suppliers in the band
  before choosing disjoint subsets.
* All vertices are distinct, including across roles and groups. Any
  prescribed set of at most T^c primes can be avoided.

Thus taking m=1 improves the order log T path bound of
[PellSupply](PellSupply.md) to a power of T, and the final primes also
reach that power. The common-supplier assertion for m>1 is simultaneous
with the disjointness. There is no assumption on the least split prime,
on the size of n or on the number of suppliers of a prime.

**Updated proof.** The [valuation argument below](#large-powers-of-two-by-detecting-the-exponent)
removes the previous rational abc input and the alternative size
hypothesis. The sieve arguments still use classical prime estimates.
This gives a necessary condition on a nonvanishing tail. It does
not exclude such groups or a limiting product concentrated at
fixed prime powers.

## 1. Restricting destinations at all powers of two

Here q ranges over arbitrary odd primes. For a finite set R of odd primes,
let B=max(16,|R|). Call q restricted if **for some** k=1,2,4,8,… every
odd prime divisor of q^k+1 lies in R. Uniformly for Y≥B^4 we have

    ∑_{q≥Y restricted} 1/q ≪ log B / log Y.                        (1)

This uses support only. No limit on the valuations at R is imposed.
It suffices to prove the estimate for Y above an absolute constant,
by the prime reciprocal sum on the omitted interval.

### Small powers of two

We first treat all k<D, where D is the least power of two ≥4B.
In a prime band [W,2W), remove q such that q^k+1 is divisible by some
r^i>√W with r in R or r=2. For each r use just the first such i in
the sequence of powers r^i above √W, regardless of q. There are at most
k roots modulo this power. For odd r the unit group is cyclic and
r does not divide k. At 2, k=1 gives a single residue and even k
gives none once the modulus is divisible by four. Thus the union
over r,k costs O(BD√W)=O(B²√W) primes. Its reciprocal cost above
Y is O(B²/√Y), absorbed by (1).

For each remaining restricted pair (q,k) count log r once for every
r^i dividing q^k+1. The total is at least k log W. Each r^i≤√W has
at most k reduced classes, each containing O(W/(φ(r^i) log W)) primes q
by [Brun–Titchmarsh](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem).
After dividing by k log W use ∑_{i≥1} 1/φ(r^i)=r/(r−1)². For odd r
the order of q modulo r must be 2k, so at most v₂(r−1) choices of k
contribute. At r=2 the term i=1 for all even k uses **one** class
instead of k, costing a bounded geometric sum after division by k.
For k=1 all powers of 2 together cost a bounded factor. Thus the number
of remaining restricted primes is at most

    O(W/log² W) · (1 + ∑_{r∈R} v₂(r−1) log r/r)
        ≪ W log B / log² W.                                        (2)

For the last inequality r>B² costs O(log² B/B) in total. For r≤B²
expand v₂(r−1) as the sum over d=2,4,… dividing r−1. For r≤d²
the integer progression 1+jd, j≤d, costs O(log²(2d)/d) per d.
For d²<r≤B² apply Brun–Titchmarsh modulo d on dyadic intervals
(or at their upper endpoints). Each interval contributes O(1/d)
since log(x/d)≥(log x)/2 for x≥d². There are O(log B) intervals
per d. Summing over powers of two proves (2). Summing (2) divided by
W over W=Y,2Y,4Y,… proves the small-k estimate.

### Large powers of two by detecting the exponent

In [W,2W) the number of restricted q admitting a witness k≥D is

    O(B³ log W),                                                   (L)

uniformly over all sizes of primes in R and all exponents. The key
is to use **two** odd primes in R, possibly equal. One restricts
the possible exponents. The other receives a large prime power.

Choose one such k=2^s per q and put u=(q^k+1)/2. This is odd and
greater than one. Writing v for the valuation at 2, we have

    v(u−1) = s + v(q−1) + v(q+1) − 2.

Indeed factor q^k−1 by repeated differences of squares. Every
q^(2^i)+1 for i≥1 contributes exactly one factor of 2. At least
one prime r dividing u has v(r−1)≤v(u−1), since otherwise their
product with multiplicities would be 1 modulo 2^(v(u−1)+1).
Every such prime has ord_r(q)=2k. Thus for this r

    s+1 ≤ v(r−1) ≤ s + v(q−1) + v(q+1) − 2 ≤ s + 2 log₂(2W).

For q≡3 or 5 mod 8 the lower bound is attained. In general each
r allows O(log W) consecutive values of s, so there are at most
O(B log W) possible k in the entire band.

For a fixed k the odd part u exceeds W^(k/2). Since there are
at most B prime factors without multiplicity, some prime t in R
has full power in u at least W^(k/(2B)). Let M be the least
positive power of this t reaching that threshold. For fixed k,t,W
it is the same modulus for every q assigned to t. Then D divides k,
and

    z=q^(k/D) < (2W)^(k/D) ≤ W^(k/(2B)) ≤ M,
    z^D ≡ −1 mod M.

There are at most D possible residues by cyclicity at odd prime
powers. Distinct q give distinct integers z below M. Hence at most
BD=O(B²) bases occur at each k, proving (L). This adapts the
[prime power collision argument](Capacity.md) without a lower bound
on the radical. Summing over doubling bands costs O(B³ log Y/Y)
in reciprocal weight. For Y≥B^4 this and the earlier O(B²/√Y)
are both O(log B/log Y), proving (1).

[Lean](SupportLift.lean) checks the valuation formula and the
existence of the detecting prime ([axioms](SupportLift.log)).
[Integer checks](check_support_lift.py) cover the valuation,
the order interval and the common modulus ([results](support_lift.log)).
Run `bash check_support_lift.sh` and `python3 check_support_lift.py`.

## 2. A spacing alternative without abc

The following independent comparison is no longer needed for (1).
If restricted witnesses are required to have k≤K, K≥1, the same proof
without abc yields

    ∑_{q≥Y restricted, k≤K} 1/q
        ≪ log B/log Y + B(1+log log(K+3))/Y.                        (3)

In this section alone reset D to the least power of two ≥(32B)^4.
The small-power error O(BD/√Y) now requires Y≥B^16, which we
assume throughout this comparison. For k≥D the factor at 2 in q^k+1 is exactly 2. Assign each q
one witness and one odd r∈R whose full payment r^f has logarithm at
least k log q/(2B). Fix r and the band [W,2W). Two distinct assigned
primes q,p with witnesses k≤l must satisfy l>k^(5/4).

Otherwise put M equal to the smaller of their two r-powers, x=q and
y=p^(l/k). Then x^k=y^k=−1 modulo M. For m₀=floor(√(2k)), consider
all products x^i y^j with 0≤i,j≤m₀. They are distinct by unique
factorisation and each has log size at most

    2 m₀ k^(1/4) log(2W) ≤ 8 k^(3/4) log W
        < k log W/(2B) ≤ log M,

using k≥(32B)^4. All give roots of u^(2k)=1 modulo the odd prime
power M, yet there are (m₀+1)²>2k of them. This contradicts cyclicity.
Thus each r is used at most O(1+log log(K+3)) times in the band by
geometric growth of log k. Summing the reciprocal costs proves (3).

For the application we may use K=max e_q over the odd bases, or 1
if empty. In particular log log(K+3)≪1+log(a+2). To see this, list
the odd full powers in increasing order and let N be their count,
at most a+1 by valuation at 2. After i<N powers the prefix abundance
including 2 divided by 2 is below 1 with denominator at most
2^(a+1)∏_{j≤i} X_j. The deficit is at most N/X_(i+1), by writing it
as the loss in the remaining reciprocal product. Thus each additional
log power is bounded by the previous log denominator plus log N.
Iterating gives log K=O(a+1), as asserted.

## 3. Assigning destinations with small total reciprocal weight

Fix a small c>0. We will choose it in terms of δ, m and κ. Write
B₀=T^c. Assume for contradiction that no band contains floor(B₀)
disjoint sets of m pairs q,r meeting the conditions above, including
the common supplier count but temporarily **without** selecting the
disjoint sets of p. In each band take a maximal collection of such
sets of pairs. For that band put

    t=log(log X/log T),  M=B₀(1+t)^4,  Y=M^32,  U=X^(κ/m).

Take c<κ/(64m). For large T, Y≤U uniformly. Indeed
log Y/log X ≤ 32(c+4t/log T)e^(−t). Let F consist of all primes
already in the pairs, the prescribed exceptions and all odd primes
at most M. Its size is O_m(M).

Process the primes q dividing n in [Y,U] outside F in any order.
Take k=2^v₂(e_q). Assign q to any odd prime r dividing q^k+1 outside
F whose current assigned load is below 1/M, adding weight 1/q to that
load. This is an actual edge since e_q/k is odd. If no such choice
exists, leave q unassigned. The total available weight is at most

    H=∑_{Y≤q≤U prime} 1/q ≤ t+log(1/c)+O(1),

by Mertens. Each final load is at most 1/M+1/Y≤2/M. At most MH
destinations are saturated, meaning load ≥1/M. All odd factors of
every failed q^k+1 therefore lie in the same set R consisting of the
odd primes in F and the finally saturated destinations. In particular
B=max(16,|R|)≤M² for T sufficiently large, uniformly in t. By (1)
the failed primes have reciprocal sum O(1). The q in F cost O_m(M/Y).

Let Q be the assigned middle primes. Absent primes in [Y,U] cannot
divide p+1 for any simple p by the unitary perfect identity. Include
these absent primes in an auxiliary sieve set Q' together with Q.
Consequently

    ∑_{q∈Q'} 1/q ≥ log(log U/log Y) − O(1).

## 4. Finding many simultaneous suppliers

First count simple p∈[X,2X) whose successor meets fewer than m
members of Q. These are precisely its hits on Q'. For the exact
subset hit write d for its product, so d≤U^m=X^κ. Sieve p=dz−1 for
primality, also forbidding z=0 modulo each member of Q' not dividing
d. The [two-residue upper sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
applies with truncation (2X/d)^(1/8) and sieving primes through
(2X/d)^(1/100), which includes all of Q'. Indeed the expected log
modulus is at most (2/100+o(1))log(2X/d), less than half the log
truncation. Primes of d are omitted at bounded cost since m is fixed
and q≥Y. The extra residue exclusions cost a multiplier at most
O(log Y/log U) by the preceding reciprocal estimate. Thus the count
per subset is at most

    O(X/(d log X) · log Y/log U + √X).

The sum of 1/d is ≤∑_{i<m} H^i/i!, and the products identify the
subsets uniquely. Dividing by X gives reciprocal cost at most

    O_{m,κ}((1+H)^(m−1) log Y/log² X + X^(κ−1/2)).                (5)

Second, discard p hitting two different assigned q whose pairs
overlap. The sum of 1/(q q') for such unordered pairs is O(H/M).
For equal destinations use half the sum of squared loads. For a
destination equal to another middle prime use ∑_{q∈Q} load(q)/q.
Since qq'≤X^(2κ), Brun–Titchmarsh in residue −1 modulo qq' bounds
the reciprocal cost by O(H/(M log X)).

Third, discard p hitting any m assigned primes whose product d has
fewer than X^(1−2κ) simultaneous simple suppliers in the band. There
are at most X^κ choices for d, so this costs O(X^(−κ)) in reciprocal
weight. Any survivor now supplies m disjoint pairs outside F with
the required common count, contradicting maximality.

Summing over X=T·2^j gives

    A(T) ≤ C_{m,κ} c (1+log(1/c))^(m−1) + o(1).                    (6)

Indeed log Y/log X ≪ c(1+t)e^(−t) once log T≥1/c. Bands with
l≤t<l+1 have ∑1/log X=O(1) by comparison with the integral, so
(5) sums as stated. The collision cost sums to O_c(T^(−c)) by
the fourth power in M. The power savings sum geometrically.
Full powers of exponent ≥2 contribute O(1/√T) by separating bases
at √T. All constants in the first term of (6) are independent of c
for c sufficiently small. Choose c to make it less than δ/2.

This proves existence of the disjoint sets of pairs. Finally assign
floor(X^(1−3κ)) common simple suppliers to each group, avoiding the
prescribed exceptions, all chosen q and r, and earlier suppliers.
There are O_m(T^c(1+X^(1−3κ))) forbidden vertices at each step,
which is o(X^(1−2κ)) since c<κ. This proves the claimed disjointness.

## Checks

[Lean checks](PowerPaths.lean) cover the load bounds, local inequalities, signs,
grid size and pigeonhole step ([axioms](PowerPaths.log)). The [integer tests](check_power_paths.py)
check root counts, collisions and synthetic networks built from actual
shifted primes with artificial middle exponents ([results](power_paths.log)).
The sieve estimates and the full asymptotic proof remain written arguments.

    python3 check_power_paths.py
