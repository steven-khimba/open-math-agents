# Counting new prime bases by quadratic characters

Use the four-simple-prime setting in [GlobalObstruction](GlobalObstruction.md).
Take a known set D of residual bases, and a source p in D whose
output cannot supply any of 3, 5, 7, 13 because their unique
suppliers are already specified. Write k=v₂(e_p) and set

    Y(p,k) = (p^(2^k)+1)/2,     R(p,k) = Y(p,k)/Y(p,k)_D,

where the subscript means the full part supported on D. Since
e_p/2^k is odd, all prime divisors of R occur outside D in n.
If k≥1 those divisors are 1 modulo 4, and if k≥2 they are
1 modulo 8, since their order for p is exactly 2^(k+1).

Choose odd prime moduli from D. Encode the Legendre symbols of R
as bits, with 1 for a nonresidue. Multiplication becomes addition
over the field of two elements. If at most b new primes occur, all
the vectors belong to the span of their b vectors. The same test
bounds the number of new primes in the union of the selected
outputs, whether or not they occur elsewhere in n.

For each source the [checker](check_four_simple.py) varies k over
the permitted range. For q in D, divisibility of Y by q requires
2^(k+1)≤q−1, so only finitely many indices need corrections.
At each such index remove all the known prime powers exactly by
lifting modulo successive powers of their bases. When q itself is
a character modulus, compute one further digit before division.
Beyond the corrections, the vector is determined by the residues
of p^(2^k) modulo the character moduli. Repeated squaring exhausts
the states once a state repeats after the last correction.

To test a rank cap, start with the zero space. If the current
space meets the next source's vector set, retain it. Otherwise
adjoin each possible vector of that set and discard extensions
exceeding the cap. A covering space contains a choice at each
step and a vector already present needs no extra dimension.

## Four new primes for every a

For s≥137 take D to be the forced square bases and the odd
prime divisors of their outputs, excluding the simple primes.
The binary row is omitted. Use sources

    17, 233, 1741, 1861, 2521, 3121, 8581, 181,

replacing 181 by 653 at s=197, where 181 is a required square.
Each source has even exponent since an odd exponent would pay
3, 5, 7 or 13 again. If its square would pay 5 or 13, k≥2.
The character moduli are

    11, 31, 37, 61, 71, 79, 131, 181, 2521, 3121, 1861, 1741.

No space of dimension three meets all eight sets. Thus at least
four distinct primes outside D divide these eight outputs for
every a. They are all 1 modulo 4. In particular at s=163 or
167 the 29 bases in D require at least 33 residual places.

## Exclusions with two, three and four spare bases

Now include all prime factors of 2^a+1 in D.

* At s=197 and a=44, D has size 36 and the budget is 38.
  The sources 17 and 353 have k≥2. Their two sets of 13
  vectors are disjoint and exclude zero. Both spare primes
  are needed and both are 1 modulo 8. Therefore 421 and
  5101 cannot have odd exponent since their successors
  would contain 211 and 2551, respectively. Neither is known
  or 1 modulo 8. Both exponents must be divisible by four
  because their squares pay 13. None of the 169 spans of
  the first two choices meets both additional sets. The
  moduli are 11, 19, 31, 37, 41, 61, 71, 79, 131, 181,
  2521 and 3121.

* At s=97 and a=32, the budget is 26 and D has 23 bases.
  The sources 17, 233, 941, 641 and 1741 already force rank
  three, with the last two allowed k≥1 and the first three
  k≥2. All three spare primes are then 1 modulo 4, excluding
  an odd exponent at 421 since 211 is absent. Adding 421
  with k≥2 rules out rank three. The moduli are 11, 19, 31,
  37, 41, 61, 71, 79, 181, 2521, 3121 and 1861.

* At s=163 or 167 and a=40, D has 31 bases in a budget of
  34. The four sources 17, 233, 653, 257 have k≥2 and
  force rank three. Again 421 and 5101 require k≥2. With
  moduli 11, 19, 31, 37, 61, 71, 79, 131, 181, 2521,
  3121, 89, 101 and 1861, no rank-three span meets all
  six sets.

* At s=103, 113 or 127 and a=36, D has 26 bases and the
  budget is 30. Use 17, 233, 433, 38737 and respectively
  1061, 1277 or 1613 with k≥2. Use 1741 with k≥1 and
  421, 5101 with k=0 or k≥2. The 18 moduli are all other
  members of D. The [C++ search](rank_four.cpp) branches on
  the first unmet set until dimension four. It visits
  68,279,659, 28,896,595 and 28,610,075 nodes respectively,
  with no covering space.

Run python3 check_four_simple.py with a C++17 compiler available
as c++. The Python driver builds the search in a temporary directory,
computes the vectors and checks the node counts and zero-solution results.

## Scope of the argument

With m fixed sources one can always span a choice of one vector per
source in dimension at most m. Increasing the number of character
moduli alone cannot overcome this ceiling. In fact every vector
in a chosen basis can be realised by infinitely many primes
1 modulo 8, by the Chinese remainder theorem and Dirichlet's
theorem. The actual factorisations impose further restrictions.
A uniform finiteness argument needs those restrictions or an
expansion argument for growing sets of sources.

## Two exponent restrictions at a=28, s=67

The forced support D is

    11, 17, 19, 29, 31, 37, 41, 59, 61, 67, 181, 421, 449,
    1741, 1861, 15790321.

There are at most six further bases. The [checker](check_28_support.py)
rules out k=2 at 421 and k=1 at 15790321. In each case the fixed
dyadic factor already forces three new primes. For 421 they are
97, 137, 1181969. For 15790321 they are 233, 257, 50778401.

The first test divides each of 17, 181, 449, 1741 and 1861
into its minimum permitted level or a higher level. For 37 and
the other of 421 and 15790321 it also allows odd exponent.
At a fixed level the checker uses the factorisation of Y after
removing D. Each listed block is coprime to every other block
and to D. A block costs at least one base, and its vector belongs
to the span of those bases even if the block is composite.
For odd exponent at 37 the test charges nothing. For the other
odd exponents it uses the odd part of p+1. For a higher level it
uses the full set of possible vectors.

The initial space is generated by the fixed blocks. If there are
j blocks with vector span of dimension d, the final dimension is
at most d+6−j. Indeed, each block supplies one independent formal
product of its distinct prime generators before applying the
character map, and these products use disjoint sets of primes.
For 421 only one pattern remains. For 15790321 two remain,
differing only at 37. In all survivors the five primary sources
and the other large source are above the first level.

Splitting these six sources at the next level leaves only the
all-higher choice. Including the three fixed new bases as sources
then gives nine groups of vectors after removing the enlarged D.
No space of dimension three meets all nine. This excludes the two
specified levels, leaving other exponent patterns at s=67 open.
