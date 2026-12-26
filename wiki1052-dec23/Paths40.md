# Many active heads in the twice-odd case

Use [Even40](Even40.md) with a=ν₂(n)≡2 modulo four, a≥10.
Suppose the sum of 1/p over distinct odd primes p dividing x+1
for active heads x is less than 10^(−8). Write T for these primes.

## A lower bound on the contribution from large free heads

Take B=10^11. Use the forced chains (3,5) and (7,13) and
the estimates of [Even40](Even40.md#large-free-heads-when-9-does-not-divide-m).
They apply also when 9 divides a after removing the restriction
on powers of three from the small-prime test. The binary singleton
costs less than 0.000004 since a≥18. All remaining Mersenne
heads contribute less than 0.0004, and heads with nontrivial
odd output supported on T less than 0.000001, in natural log
abundance. Every other head is 2r−1 for r outside T dividing
Y=2^a+1, necessarily r≡1 modulo 12. Indeed r≡1 modulo four
by the order of two, and 2r−1 cannot use the base 3.

The [extended replay](front40.py) enlarges the proper-power
base range to floor(√(4B)) and the segmented sieve to B.
The smallest sieved candidate exceeds 10^6 and hence exceeds
the largest sieving prime. In the printed order charge front,
powers, both and half of single, divided by 10^16. Charge the
possible uncounted singleton primes in T another 2·10^(−8).
For r>B we retain all actual qualifying heads, including proper
powers, so no further subtraction is needed.

## A bound for one path

Call these remaining free heads counted. They must lie on active
paths by [Core39](Core39.md) and [the backwards growth bound](Small33.md#a-bounded-number-of-paths).
Indeed cycles and repeated ends from Mersenne starts have small
bases, whereas going backwards from a counted head only increases
the head until the start of the path.

Go backwards from 2r−1 to another free head 2s−1 ending at r^e,
e≥2, after h steps. Thus 2(s−1)=(r^e−1)/2^h. For e≥3 the
bound 2^h≤e(r+1) gives (s−1)/(r−1)>30 for r>B. For e=2 write
r=2^h t+σ with σ=±1 chosen so 4 divides r−σ. Then

    s−1=t(r+σ)/2.

Here t is even since s is odd. Also t≥3 by Small33, so every
backwards free step increases r−1 by a factor at least two,
including steps from uncounted large heads. For a counted r
we have σ=1 and 3 divides t. If s is itself counted then 4
divides t, giving ratio at least six. Otherwise the factor at
least three is followed by at least two before the next counted
head. Thus counted heads have geometric ratio at least six.

Consider the smallest counted r on the path. Its chain costs
at most 1/(r−1) by summing reciprocals, and at most 0.75/(r−1)
if it has at most two blocks. In the latter case the whole path's
counted cost is at most (0.75+1/5)/(r−1). Otherwise 2r−1, 4r−3
and 8r−7 all avoid the already used base 5. This excludes r≡3,2,4
respectively modulo five, so r≡1 modulo five. The first square
step then has 5 dividing t, improving the ratio to the next
counted head to at least 30, including when a head is skipped.
Thus the counted cost per path is at most

    (1+(6/5)/30)/(r−1) ≤ 1.04/B.

## Spacing the smallest counted bases

Let N count active paths. Put x=r−1 for the smallest counted r
on any path with one. If 2r−1 is a singleton chain its counted
path cost is at most 0.7/x by the geometric estimate, otherwise
it is at most 1.04/x. In the latter case 4r−3 is also a prime power.

Let α be 1/12 times the product of (1−2/p) over the first 14
primes starting at 5. Let β be 1/12 times the product of (1−3/p)
over the first 11 starting at 5. In B≤x<B+L, the total number
of such x is at most αL+3^14+14. Indeed require 12|x and avoid
the two distinct classes where x+1 or 2x+1 vanishes modulo p.
Inclusion-exclusion gives the main term by CRT, with error at
most one per term. The 14 extras allow 2x+1 a power of a small
prime since no base occurs twice. Similarly the nonsingletons
number at most βL+4^11+22 using also 4x+1.

Fix z>0. Give each path z/B, then charge only the positive
excess over this allowance. The excess at coefficient c has
integral over x from B to infinity

    I(c)=c log(c/z)−c+z when c>z, and zero otherwise.

Apply the counts first to the decreasing function (0.7/x−z/B)₊
and then to the decreasing difference (1.04/x−z/B)₊−(0.7/x−z/B)₊
on nonsingletons. Integrating their level sets, the required
contribution is at most

    Nz/B + α I(0.7) + β (I(1.04)−I(0.7))
       + 1.04 (3^14+4^11+28)/B.

For the last error bound use 0.7 and 0.34 as the respective
numerators of the maxima. The [rational calculation](pathbound40.py)
uses alternating log series with outward rounding. The required
contribution exceeds log(65/64) less the charges above, since
the two forced chains have product 128/65.

## Numerical conclusion

The [sieve log](front40.log) gives 74616860657007, 53757651852,
8336284659484 and 33438188628971. The required cost is greater
than 0.00512656. At z=53/100 the [outward-rounded bound](pathbound40.log)
gives **N > 750,000,000**. Reproduce in this directory with
`python3 front40.py > front40.log` followed by `python3 pathbound40.py`.

Therefore for *any* unitary perfect n with a≥10, if at most
750 million heads are active then Σ_{p∈T}1/p ≥ 10^(−8).
For odd a use [Odd38](Odd38.md), and for 4|a use
[Reciprocal37](Reciprocal37.md). For a twice odd use the above.
This is a computer-assisted paper argument. It does not bound
the number of heads from above or cover arbitrary reciprocal sums.
