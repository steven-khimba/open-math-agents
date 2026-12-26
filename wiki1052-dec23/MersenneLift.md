# A uniform exponent test for products of distinct Mersenne primes

**Computer-assisted elementary result.** For every odd prime p and
every integer 1<e<2^128, the odd part of p^e+1 cannot be a product
of distinct Mersenne primes, with exactly one exception

    p=e=3,    3³+1 = 4·7.

There is no bound on p or on the number or size of the Mersenne
factors. This extends [OddExponent](OddExponent.md), which gave
the prime-exponent restriction and a longer search for three
particular base residues. It uses no Vojta or abc input. The
calculation is a finite integer proof with local Lean checks.

## Necessary conditions

Use the elementary results of [UnitExponent](UnitExponent.md)
and [OddExponent](OddExponent.md). The only case left is an
odd prime l=e with b=ν₂(p+1)=ν₂(l+1)≥2. Write

    p+1=2^b U,       F_l(p)=(p^l+1)/(p+1).

Here U and F_l(p) are coprime products of distinct Mersenne primes.
The latter exceeds one. If k is its least index, k is an odd prime,
k>b and

    ν₂(F_l(p)+1)=k,        l divides 2^(k−1)−1.

In particular l≤2^((k−1)/2)+1 by splitting the difference of
squares. The case l=3 forces b=2 and 3 cannot divide U, since
then 3 also divides F₃(p). Every Mersenne prime other than 3 is
1 modulo 3, hence p=4U−1 is divisible by 3. This gives exactly
the stated exception.

## Covering unbounded bases

For any precision j≤k with j>b we need U only modulo 2^(j−b).
Indeed choose any odd representative u of that residue and set
x=2^b u. Then x−1 agrees with p modulo 2^j. The polynomial F_l
takes equal values modulo 2^j on these arguments. Thus F_l(x−1)
is −1 modulo 2^j. Multiplying by x gives the necessary test

    (1−x)^l ≡ 1+x  (mod 2^(b+j)).                                  (1)

Using the polynomial before multiplying is important because p+1
is known to only j places. To enumerate possible u, every Mersenne
factor of index ≥j−b contributes just −1 modulo 2^(j−b). Allow
either sign, and enumerate subsets of possible indices below j−b.
This includes all U even if there are arbitrarily many large factors.

Through index 257 the possible indices are contained in

    2, 3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127.

The replay checks this list by trial division on the index and a
base-3 Fermat test on 2^i−1 for i>2. Only failures are used to
exclude indices. A pseudoprime could add candidates without
invalidating the bound.

## Recovering the only possible exponent

For a bit bound l<2^d, b≤d<j, start with a=2^b−1. This is forced
modulo 2^b. Since ν₂(x)=b≥2, successive squaring gives

    ν₂((1−x)^(2^i)−1)=b+i     for i≥0.

The initial exponent satisfies (1) modulo 2^(2b), since
(1−x)^(2^b)≡1 and (1−x)(1+x)≡1 there. At step i=b,...,d−1
the two possible lifts a and a+2^i differ in their powers by
exactly 2^(b+i) times an odd integer. Choose the unique lift
satisfying (1) through b+i+1 bits. Finally test all b+j bits,
and check the exact valuation b of a+1.

* For each possible k≤257 use j=k and d=(k+1)/2, also checking
  that the recovered exponent divides 2^(k−1)−1. These cases
  cover **all** exponent sizes for such k.
* For every k>257 use j=257 and d=128. The order test is omitted
  since k is unknown.

Besides 3 the only surviving tuple (j,b,l,u) is (7,3,7,5) in
the first case. Here U≡5 modulo 16. Without the factor 7 the
only possible residues are ±1 and ±3. Therefore 7 divides p+1,
and F₇(p)≡F₇(−1)=7 modulo 7. The square 7² divides p^7+1,
a contradiction. This completes the proof.

## A finite cost in the unitary perfect identity

Use the notation of [DiffuseBranches](DiffuseBranches.md). In a
unitary perfect number let D count **all odd nonseed bases** with
1<e_p<2^128 excluding (p,e_p)=(3,3). Set c=Σ_{q∈S}t_q. Then

    3^D ≤ 4 Z W,         n > 2^(3a+T_R−c−3) V 3^D.

Indeed each counted row sends at least one odd copy outside the
simple Mersenne primes of R, since a repeated factor cannot be a
simple recipient. Pick one such copy per row. All selected copies
outside R multiply to a divisor of Z, so Z pays at least three
per copy. For z in R which is not a simple Mersenne prime the odd
part of X_z+1 is at least 3^e_z for z≥5. This follows for e_z=1
by exclusion of Mersennes, for even exponents from z^e_z/2, and
for odd e_z≥3 from z^e_z/(z+1)≥3^e_z. For z=3 multiplying the
odd part by four suffices. Incoming copies at each z total e_z.
Multiplication proves the first inequality. The second follows
from the [exact identity](ThirdReturn.md#counting-every-prime-beyond-the-second-step)
using both abundance factors ≤2 and 2^a+1>2^a.

This charges one copy per row. It does not bound the combined
log sizes of those copies from below by a fixed fraction of the
source heights. Mixed successor products and much larger exponents
remain possible.

## Reproduction

Run [the integer replay](check_mersenne_lift.py) with Python 3 and
assertions enabled. [Output](mersenne_lift.log) records the cases.
[Lean](MersenneLift.lean) checks the bit flip, squaring step,
residue exclusion and squared divisor implication ([log](MersenneLift.log)).
The exhaustive search and the earlier written lemmas are not
formalised in that file.
