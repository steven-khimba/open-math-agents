# Four paths of full powers at seed five

**Computer-assisted theorem.** In a unitary perfect number with binary
exponent a, take k disjoint paths of odd full prime powers with steps
X′ = 2^u X − 1, u≥1. Each base occurs only once, and P_i denotes the
top of path i. The cost of a path is the sum of its step exponents.
For 1≤k≤4 and any positive odd m, suppose

    5 ∏ P_i = 4^m+1   and   4^m+1 divides 2^a+1.

Then some path has cost at most **246**. In particular with bounded
bottoms the tops cannot all tend to infinity. The result uses the
[signed factorisation](../erdos1052-research/research/erdos1052/erdos1052-twice-prime-five-terminals.md)
and extends the [seed-five prime-vertex analysis](../erdos1052-research/research/erdos1052/erdos1052-four-pure-at-five.md)
using the tests of [ThreeSmallPower](ThreeSmallPower.md).

There is also a short bound at seed three for **any** k. If

    3 ∏ P_i = 2^m+1   and   2^m+1 divides 2^a+1

for positive odd m, some cost is at most **two**. Indeed 3 cannot
divide any vertex. A nontop is already supplied in full by the next
row, and a top of base 3 would receive more than its entire valuation
from the binary row alone. For m=1 the product is impossible.
Otherwise the top product is 3 modulo 4. A top P that is 3 modulo 4
is an odd power of a prime 3 modulo 4. That prime cannot be 7 modulo 8,
as 2 would have odd order there. Thus P is 3 modulo 8. If its cost
exceeds two, the last step has cost two, giving P=4X−1 with a further
predecessor below X. Since neither P nor X is divisible by 3, X must
be 2 modulo 3. Its predecessor would be divisible by 3. This is the
[three-top argument](BoundedHeads.md) without a restriction on k.

## Removing small index primes

For the seed-five assertion suppose all costs are at least 247.
Then every top exceeds 2^247 because a step multiplies X−1 by at
least 2^u. As above, 5 cannot divide any vertex. We have m>1.

For any odd t write

    4^t+1 = (2^t−2^((t+1)/2)+1)(2^t+2^((t+1)/2)+1).

The two factors are coprime since their difference is a power of
two and both are odd. Exactly one is divisible by 5.

Suppose a prime r≤43 divides m. Choose a prime q in the factor
coprime to 5 at t=r. That factor exceeds one and is below 2^44.
The order of 2 modulo q is 4r, since it divides 4r without dividing
2r and order four would give q=5. Thus q>r, and q occurs in exactly
one top. Put d=ν_q(m). At each j from 1 to d the quotient

    (4^(r q^j)+1)/(4^(r q^(j−1))+1)

has q-adic valuation one by lifting the exponent. The quotient is
greater than q, and its gcd with its denominator divides q by
evaluating the alternating quotient at −1. Hence it introduces a new
prime other than q and 5, distinct for every j. These primes must all
be top bases, so d≤k−1≤3. The full top of base q is therefore

    q^ν_q(4^m+1) = q^ν_q(4^r+1) q^d < 2^176,

since the initial q-power divides the single signed factor below
2^44. This contradicts the cost assumption.

Consequently every prime divisor of m exceeds 43. No top base can
be at most 43. Indeed for any odd prime p≤43 dividing 4^m+1, the
order of 4 divides 2m and p−1 and must equal two, giving p=5.
Every top is 1 modulo 4 by the order of 2 at its base. Each is
also 1 modulo 3. Their product is 1 modulo 3, and two tops of
residue 2 would need distinct predecessors both divisible by 3.

## The two signed factors

Write h=(m−1)/2. Denote the signed factor divisible by 5 by S
and the other by R. We now have m≥47, so both S/5 and R exceed
one. By coprimality each entire top belongs to one factor. Write

    S = 5 ∏_{i=1}^s P_i,     R = ∏_{i=s+1}^k P_i.

Thus 1≤s≤3 and k≥2. The size of two tops gives m>247.
For s=1,2 we shall use only S≡1 modulo 2^25, immediate from
the signed formula. If s=3 then k=4, so R is a single top and
the product of the four tops gives m>494. In this case S≡1
modulo 2^205.

In the last case the single path ending at R forces additional
residues. Since 2^(h+1) divides R−1 and h≥247, the first 132
reverse steps have cost one. The successive vertices are

    1 + (R−1)/2^j,      0≤j≤132.

For each q in 3,5,11,13,19,29,67 the order of 2 is q−1. If
R were not 1 modulo q, these vertices would include two multiples
of q since the interval contains two complete periods. This would
repeat a base. Thus R≡1 modulo every such q. As

    R−1 = 2^(h+1) (2^h ± 1),

the plus sign would make h odd modulo the order at 3 and even
modulo the order at 5. Thus R has the minus sign and h is divisible
by L=lcm(q−1)=13860. The replay verifies 2^L≡1 modulo 25 and
each of 7,11,13,19,23,29,31,37,41,43. Consequently

    S = 2^(2h+1) + 2^(h+1) + 1 ≡ 5

at these moduli. Dividing by 5 gives product residue one for the
three tops at every tested prime other than 17, using modulus 25
to obtain the residue at 5. No product test is applied at 17.

## Reverse search on the scaled factor

Use the [marker and mask proof](ThreeSmallPower.md) for the s paths
in S. Its small-base exclusions are local. At every inspected marker
j≤204, at least 247−204=43 units of cost remain, exactly the allowance
there. This gives the same 494 exclusions of even powers and the
same odd-power rules at 3,7,31. The binary row already supplies 5.
Hence every marked vertex avoids −1 modulo 5, since its predecessor
cannot be divisible by 5. Every top starts with residue 1 modulo 3,
and at most one path can require a power of 3.

With shift V_i defined by P_i=2^(cost) x_i−V_i for bottom x_i,
the low two bits are ones since each top is 1 modulo 4. The
congruence to extend is

    5 ∏_{i=1}^s V_i ≡ (−1)^s modulo 2^N.

The available precision N is 25 for s≤2 and 205 for s=3.
Each new position has 2^(s−1) possible assignments of the
required parity. We impose the extra top product residues only
at s=3. Sorting identifies permutations of the selected paths.
The [replay](check_four_at_five_power.py) finds no survivor.

| Tops in S | First empty precision | Peak states |
| ---: | ---: | ---: |
| 1 | 9 | 1 |
| 2 | 25 | 13 |
| 3 | 205 | 5,692 |

Run `python3 -B check_four_at_five_power.py` from this directory
using Python 3.10 or later. The programme imports the even-power
check and mask helpers from `check_three_small_power.py`.
The [output](four_at_five_power.log) records the finite computation.
The reduction to these tests is a written proof. Other seeds and
larger numbers of paths are outside the assertion at five.
