# Fixed prime support on the successors of the heads

**Later result.** [SmoothComposite](SmoothComposite.md) excludes the fixed-support case through six paths. The intermediate results below are retained for their proofs.

Partition the odd full powers of a unitary perfect number into paths
with steps X ↦ 2^u X−1 for positive integral u. A head is the first
entry of a path. Fix a finite set S of odd primes and require that
the odd part of each head successor be supported on S. Unless
specified there is **no bound on the number of paths**.

For any fixed odd prime r the following hold.

* In any interval of length T≥2, the number of distinct possible
  exponents e=ν_r(n) is O_{r,S}(T^0.239595). In particular the
  positive exponents have convergent reciprocal sum.
* Unbounded e requires r to be Mersenne, and every sufficiently
  large e is prime. The head below r^e is at most (2+e)^O_{r,S}(1).

Both local conclusions apply to any path segment from a head to r^e.
They need distinct bases and no restriction on the other paths.
The second conclusion uses Matveev's theorem.

**Six-path consequence.** Consider numbers covered by at most six
canonical paths. Let Y be the largest head and C the odd part of
Y+1. If C is supported on a fixed finite set S, then

    #{distinct such n with C ≤ X} ≪_S (1+log X)^0.718785.             (1)

Here only C is initially restricted. In particular the sum of
1/log(2+C) over the numbers n converges, counting multiplicity in C.
This applies to the remaining fixed-support case of [SixMoving](SixMoving.md).
It does not prove finiteness or control varying support.

## 1. Sparse exponents in any interval

All logs below are binary. Write the head y as 2^t H−1 with H odd
and supported on S, and include this initial step in the word from H.
If s is its total cost to the chosen vertex, then

    r^e = 2^s H−V,       1 ≤ V < 2^s.

The s-bit word for V is the concatenation of the steps, each encoded
by u−1 zeros and a one. By the [uniform digit count](ThinTargets.md)
and its [full-power extension](ThreeArms.md#three-paths-and-the-dependence-on-the-binary-exponent),
there are O(poly(N) λ^N) possibilities for any N consecutive digits,
where λ=1.180661. The initial step from H costs at most an extra
polynomial factor since any portion of it has at most one final mark.

Let h=ν₂(r²−1) and choose N=ceil(log T)+h+2. If s≥N the last N digits
give −r^e modulo 2^N. They determine e uniquely within the interval.
Indeed for 1≤j≤T, ν₂(r^j−1) is ν₂(r−1) for odd j, and h+ν₂(j)−1
for even j, always less than N.

For s<N there are at most O(poly(N) λ^N) words of all such lengths.
For each fixed V there are only O_{r,S}(1) possible e in the interval.
To see this put B={2}∪S. For each q in B distinct from r and any
1≤j≤T, lifting from the order at q gives

    ν_q(r^j−1) ≤ O_{q,r}(1) + log T,

using the preceding binary formula at 2. At q=r the valuation is zero.
If e and e+j yield the same V then any common prime power of
r^e+V and r^(e+j)+V divides V(r^j−1). Its valuation is O_{r,S}(N)
since V<2^N. For e>K_{r,S} N with K sufficiently large, some
q in B must occur in r^e+V to a greater valuation than this bound
because the entire integer is supported on B. No two such exponents
can choose the same q. The O_{r,S}(N) smaller exponents in the whole
interval need only be counted once. This proves the claimed bound
since log λ=0.239594787… < 0.239595.

## 2. Location of the head and abundance of the paths

The full initial zero run gives V<2^(s−t+1). Consequently

    0 < 1−r^e/(2^s H) < 2/(y+1).

The ratio is at least 1/2 since y≥3. All exponents in this rational
product on the fixed bases {2,r}∪S are O_r(1+e). By
[Matveev's theorem in the form of Bravo and Herrera, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
the left difference is at least (2+e)^(−O_{r,S}(1)). Indeed the field
has degree one and the height product is bounded in terms of r,S.
This proves the bound on y.

Thus every fixed number of reverse steps of cost one forced by the
residues of r^e can be taken for large e. The argument in
[FixedPowerArms, §2](FixedPowerArms.md#2-small-bases-on-a-pure-path)
now applies even when the head varies. Explicitly write e=2^k f,
f odd, and put z=r^(2^k). If z+1 has an odd divisor q prime then
r^e+1 has no other odd prime divisor since its odd part is the
preceding full power. Lifting gives (z^f+1)/(z+1)=q^ν_q(f)≤f,
impossible for f≥3. For even e this forces e=2^k. Then
ν₂(r^e−1)≥k+2 forces the reverse vertices 1+(r^e−1)/2^j up to
j=ord_r(2) for large k. The last repeats the base r. For odd e
the only remaining possibility is r+1 a power of two. If e were
odd composite, replacing z by r^d for any proper divisor d>1 of e
gives the same lifting contradiction since (r^d+1)/(r+1)>1 is odd.

Let j count the Mersenne primes of S. All other primes of S have
bounded total exponent in n, hence bounded total valuation paid by
the heads. Each interval [U,2U), U≥2, therefore contains at most
O_S((1+log U)^j) heads. Indeed choose the j possibly unbounded odd
exponents and the bounded remaining ones in y+1. Only a bounded
number of dyadic multipliers fit. The paths starting at y≥U thus
have total log abundance O_S((1+log U)^j/U), by summing the bound
2/(y−1) on reciprocal mass over dyadic intervals. For all individual
rows ≥U the bound is O_S((1+log U)^(j+1)/U). Each earlier head
contributes at most 2/(U−1) from its first such row onwards.
This removes the non-Mersenne primes from the logarithmic exponent
in the general [chain-minimum estimate](FirstMissingPower.md).

## 3. Counting the possible values of C for six paths

Use [SixMoving](SixMoving.md) throughout this section. We may discard
finitely many exceptions and work with six paths. The five smaller
heads are bounded, so their odd outputs enlarge S by only a fixed
finite set. Their values can be fixed on a subsequence. The results
there give even a=ν₂(n), a simple 3, and every large row 1 modulo 3.
They also bound the cost including the initial step of the sixth path.
Its top P has growing base and

    P = A C−V,       A a power of two,    1≤V<A,                      (2)

with only finitely many possible pairs (A,V). In an infinite sequence
of distinct numbers C tends to infinity.

For the boundedness deductions below, pass to subsequences so each
of the six top bases is fixed or tends to infinity, and likewise for
their exponents. All growing bases receive their full powers solely
from the seed 2^a+1, since odd head payments have fixed support.
Every fixed base receives a bounded part of the seed by the layer
argument in [SixBounded](SixBounded.md). In more detail, writing
a=bm with b a power of two and m odd, every prime power l^i dividing
m gives a separate prime of order 2b l^i. The quotient

    (2^(b l^i)+1)/(2^(b l^(i−1))+1)

exceeds l for b≥2 and has l-valuation at most one by lifting.
A prime divisor different from l cannot divide the denominator,
by the alternating quotient at −1, so it has the stated order.
Only six top bases receive seed factors, hence Ω(m)≤6. Lifting
at any fixed odd prime now gives the claimed bounded seed input.

Write the seed as E times the product of the growing-base tops,
fixing E on the subsequence. Since the seed is 2 modulo 3 while
every growing top is 1 modulo 3, E>1. A prime of E fixes b by
the 2-part of its order. It is not Mersenne since a is even and
every Mersenne prime other than 3 has odd order for 2. Thus at
least one top has both bounded base and bounded exponent by §2.

There are at least two growing-base tops. Otherwise
2^a+1=E(AC−V). This gives a nonzero difference

    EAC/2^a−1 = (1+EV)2^(−a)

on fixed prime support with exponents O(a), contradicting the same
Matveev bound. Consequently at most three fixed bases can have
unbounded exponents. Only primes of S can have unbounded valuation
in C. Each such valuation differs from the corresponding exponent
in n by a bounded amount, coming from the five smaller heads and
the seed, since head recipients are tops. In particular the fourth
largest valuation in C is uniformly bounded. Failure of that bound
would give a subsequence with four growing valuations, just excluded.

The exponents in C≤X are at most log X. Apply §1 to the at most
three unbounded coordinates and allow all bounded shifts. There are
O_S((1+log X)^(3·0.239595)) possible C.

## 4. Bounding the number of solutions for each C

We show that the multiplicity is O_S(1). Use the same subsequence
conventions as in §3. Formally, if multiplicity were unbounded,
start with finite groups of arbitrarily many solutions sharing C in
each group. Keep groups of size tending to infinity. For each integer
parameter to be fixed or made divergent, if a fixed value occurs
with unbounded multiplicity retain it on a subsequence of groups.
Otherwise every finite initial range has bounded multiplicity, so
discard increasing initial ranges sufficiently slowly to make the
parameter tend to infinity uniformly while keeping unbounded group
sizes. Only finitely many such extractions are needed. In particular
fix E, b, the five smaller heads, A,V and the initial cost t of Y.
Then P is fixed within each group by (2).

For a large odd prime l dividing m, consider F=2^(bl)+1.
The growing-base tops other than P are on ordinary paths from the
fixed five heads. There are at most three such tops. Indeed at least
one fixed base grows in exponent since C grows, another is a bounded
base receiving seed input, and P takes one slot.

If F contains neither the base of P nor a growing base shared with
(2^a+1)/F, it equals a divisor of E times at most three entire
ordinary tops. This is impossible for unbounded l. To see the precise
input here, take a subsequence fixing the divisor and set of tops.
Their costs diverge since the heads are fixed. The divisor cannot
be one by reduction modulo 3. A singleton is excluded by
[FixedPowerArms, §3](FixedPowerArms.md#3-the-binary-index).
For two or three tops use the binary-index arguments of
[FixedPowerArms](FixedPowerArms.md) and [BoundedHeads](BoundedHeads.md)
at the prime index l. Each growing base has order 2bl, since order
2b would bound it, so the fixed divisor equals 2^b+1 by reduction
modulo l. The residue tests there apply unchanged to F since it
divides the seed, every internal vertex is fully supplied on its
own path and all these paths have fixed heads. In particular this
uses the factor arguments in those notes, not an assumption that
the smaller factor defines a separate unitary perfect number.

Thus above a fixed threshold L each prime l of m satisfies at
least one of the following alternatives.

* The base p of P divides F. Then l=ord_p(2)/(2b) as p grows.
* A growing prime r divides F and the complementary quotient.
  Substitution at −1 in that quotient gives r | m/l. Also
  ord_r(2)=2bl. Hence r>l and l=ord_r(2)/(2b).

The threshold is uniform on the retained groups by the preceding
subsequence contradiction. Start at the largest prime divisor
exceeding L. It must come from the first alternative. Every other
such prime is reached by iterating the single map r ↦ ord_r(2)/(2b)
from p, since following the second alternative backwards strictly
increases primes of m and must end at the first. There are at most
six of them by Ω(m)≤6. For fixed P this leaves only boundedly many
possible m, allowing primes ≤L and all multiplicities up to six.

Finally Y=2^t C−1 is fixed in each group. Given a and all six heads,
the product of the six tops is exactly the seed times all six odd
head outputs by cancellation. Its six distinct prime bases determine
the full top powers. Choose their assignment to the heads in at most
6! ways. From each current vertex X above its assigned head, the preceding
row is uniquely oddpart(X+1). This
bounds the number of solutions per group, a contradiction. Combined
with §3 this proves (1). The deductions are written proofs using the
earlier finite certificates, without a new numerical search.
