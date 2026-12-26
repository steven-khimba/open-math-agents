# Three paths of full powers at small Fermat seeds

**Computer-assisted exclusion.** Consider three paths of odd full prime
powers in a unitary perfect number, disjoint in their bases, with steps
X′ = 2^u X − 1 for positive integers u. Let P₁,P₂,P₃ be their tops. Suppose

    (1+2^b) P₁ P₂ P₃ = 2^(bm)+1,    b ∈ {2,4,8,16,32,64},

where 2^(bm)+1 divides 2^a+1 for the binary exponent a, and m>1 has
least prime divisor greater than 43. Then **at least one path has
total cost at most 247**, summing its step exponents u. The bottom
powers need not be fixed. This excludes three growing tops with
bounded bottoms at these seeds as m tends to infinity through primes.

This is the small-seed step only. The starting point is the
[coupled certificate for prime vertices](../erdos1052-research/research/erdos1052/erdos1052-three-root-coupled.md).
The [full-power argument](FixedPowerArms.md#2-small-bases-on-a-pure-path)
requires additional possibilities for growing powers of 3, 7 and 31.
The test below allows these possibilities. It retains separate necessary
conditions at each auxiliary prime and relaxes the original coupling
between classes of m at different primes.

## A bounded reverse window

Suppose all three costs are at least 248 and put D = 1+2^b.
Every top exceeds 2^248 because each step at least doubles X−1,
so bm>206. No odd prime p≤43 divides a top. Indeed if p divides
2^(bm)+1, then 2^b has order dividing 2m and p−1 modulo p. The
order is two since m is coprime to p−1. Thus p divides D and lifting
the exponent gives exactly the same valuation in 2^(bm)+1 as in D.

For every top base the order of 2 has 2-part 2b, since the base
divides 2^(bm)+1. Thus each top is 1 modulo 2b.
For b≥4 each base is 1 modulo 8, making 2 a quadratic residue there.
The order therefore divides (p−1)/2 for base p, so the top is 1 modulo 4b.

Write P = 2^S x − V for a top with bottom x and total cost S.
The shift V has a one at 0 and a one at every further proper reverse
cumulative cost. These one-bits are called markers. Since S≥248, at
every precision N≤206 the shifts must satisfy

    D V₁ V₂ V₃ ≡ −1 modulo 2^N.

The first log₂(2b) low bits of each shift are ones, or log₂(4b) for b≥4.
At each new position the congruence fixes the parity of the three bits,
since all factors are odd and the position is positive.

At a marker j<N, let v be the shift strictly below j. The vertex there
is X = (P+v)/2^j. It exceeds 2^43 since at least 248−205 units
of cost remain, and it has a predecessor on the path. If a tested
prime p≤43 divides D, it cannot divide any vertex on the paths.
Indeed the binary row supplies a copy of that prime, but every nontop
vertex is already supplied in full by the next row and all tops are
coprime to p.
In particular X cannot be −1 modulo such a prime, as the predecessor
would be divisible by it.

## The exceptional bases

For every odd prime r≤43, a marked vertex X=r^e must have r Mersenne
and e odd. Here is an explicit version of the argument in
[FixedPowerArms](FixedPowerArms.md#2-small-bases-on-a-pure-path).
Write e=2^k f with f odd and put z=r^(2^k). If z+1 has any odd
prime divisor l, then the odd part of z^f+1 is a single prime power
because it equals the preceding vertex. The odd quotient
(z^f+1)/(z+1) must equal l^ν_l(f)≤f by lifting the exponent. This
is impossible for f≥3 since z≥3 and the quotient exceeds z^(f−1)/2.
For k=0 and r non-Mersenne this leaves only e=1, excluded by size.
For k≥1 we have z+1=2 modulo 8, so it remains to exclude e=2^k.

The cases k=1,2 are too small. For k≥3 we have ν₂(X−1)≥k+2.
Thus the ith reverse vertex for 1≤i≤min(k+1,42) is

    1 + (X−1)/2^i.

Indeed at each preceding step the vertex is 1 modulo 4, forcing
a gap of one. There is room for 42 such steps. For k≥41 take i
equal to the order of 2 modulo r, at most 42. The displayed vertex
is divisible by r, repeating a base. For 3≤k≤40 the replay checks
all 13·38=494 choices of r,k. In each it finds i≤k+1 and an odd
prime l≤139 such that X−1+2^i vanishes modulo l but not modulo l².
The displayed vertex exceeds 139 since 3^8>139·2^4 for k=3 and
2^k−k−1≥11 for k≥4. An odd prime factor of multiplicity one rules
out a full prime power of this size.

In particular for r=2^h−1 with h=2,3,5 the next reverse gap must
be h, by taking the binary valuation of the successor of r^e for
odd e.

In fact the exponent e of a marked power 3^e must be prime. Otherwise
take an odd proper divisor d>1 of e and set f=e/d. The number 3^d+1
has an odd prime divisor l because its binary valuation is two. Since
the odd part of 3^e+1 is the preceding full power, the odd quotient

    (3^e+1)/(3^d+1) = l^ν_l(f) ≤ f

by lifting the exponent. But with z=3^d≥27 that quotient exceeds
z^(f−1)/2>f for f≥3. Since 3^e>2^43, the prime e exceeds
21 and is coprime to every p−1 used in the test.

All three tops are 1 modulo 3. Their product is 1 modulo 3 by the
seed identity. A top 2 modulo 3 has a predecessor divisible by 3.
Two such tops would violate distinct bases, and none is divisible by 3.

The reverse residue update from a marker to one at gap g is
r ↦ (r+1)2^(−g). Modulo 3 the code starts at 1. Code 2 means residue
2, forcing the next vertex to be divisible by 3 even when it is
outside the inspected window. Code 3 means the current vertex is an
actual power of 3, and code 4 means residue 1 after crossing that
power. After code 3 the next marker is mandatory at gap two if that
position is inspected. After crossing the power a second residue 2
is impossible, since every inspected marker has a predecessor.
Therefore at most one path can have code greater than one at a time.
The replay keeps this restriction even for a code 2 waiting to see
its predecessor.

## Masks on top residues

For each p in 5,7,11,13,17,19,23,29,31,37,41,43 maintain a bit mask
of candidate residues of P, initially all nonzero residues, with −1
removed when p divides D. At a new marker j discard −v modulo p,
the top residue giving X = 0 modulo p, except at 7 and 31. When p
divides D also discard −v−2^j, the residue giving X = −1 modulo p.
At code 3 intersect with the possible values

    2^j 3^e − v modulo p,    gcd(e,p−1)=1.

At 7 and 31 keep a second mask of the candidate top residues that
have already produced a zero vertex on this path. Discard a residue
if it produces a second zero. When advancing from the previous
marker i to j with gap different from h, discard the candidate giving
zero at i. This candidate is 2^i−v modulo p because v includes the
bit at i. No extra condition is imposed at the end of the window,
and the exceptional primes 7 and 31 are tracked independently on
different paths. Both relaxations are safe.

For each auxiliary prime p, the product of the three top residues
must equal (2^(bm)+1)/D modulo p. To enumerate this target set use
the even period lcm(2,ord(2^b)), taking the order modulo p if p does
not divide D and modulo pD otherwise. In the latter case divide the
numerator residue by D before reducing modulo p. Enumerate all m
coprime to the period. The period divides p−1 in the first
case. In the second it divides 2p, since (2^b)^2=1 modulo D implies
(2^b)^(2p)=1 modulo pD by the binomial theorem. Hence m qualifies.
The test may skip an intersection when two sets of nonzero residues
have sizes summing to more than p−1. Their product is then the whole
group, since the first set meets any translate of the inverse of the
second. Skipping a test can only retain more states.

## Finite replay

The [Python replay](check_three_small_power.py) extends all four bit
assignments of the prescribed parity and sorts the paths to identify
permutations. The deductions above ensure every actual triple survives
through precision 206. The [run](three_small_power.log)
finds no surviving triple at the following precisions.

| b | First empty precision | Peak states |
| ---: | ---: | ---: |
| 2 | 206 | 25,802 |
| 4 | 111 | 3,212 |
| 8 | 116 | 7,047 |
| 16 | 84 | 1,104 |
| 32 | 121 | 2,296 |
| 64 | 160 | 2,310 |

Run `python3 -B check_three_small_power.py` in this directory with
Python 3.10 or later. This checks the finite exclusions. The reduction
to this configuration and the arguments establishing the necessary
conditions are separate written steps.
