# Three pure paths at large Fermat factors, allowing full prime powers

**Computer-assisted bound.** Let b≥128 be a power of two and m a
positive odd integer. Set D=2^b+1. Consider three paths with steps
X ↦ 2^u X−1, u≥1. After each positive odd anchor every vertex is an
odd prime power and these vertices have distinct bases across all
three paths. If the endpoints satisfy

    D P₁P₂P₃ = 2^(bm)+1,

then at least one path has total cost **less than 7b+2300**. The
anchors need not be fixed. In particular at fixed b the three
endpoints cannot all grow with bounded anchors.

This extends the [three-prime calculation](../erdos1052-research/research/erdos1052/erdos1052-three-root-uniform.md).
The [programme](check_three_large_power.py) adapts its
[constant-block method](../erdos1052-research/research/erdos1052/erdos1052-three-root-uniform.py)
and uses the [two-power residue transitions](check_fixed_power_arms.py).
There are two issues with using the earlier test unchanged. A large
vertex can be a power of a small prime. In particular crossing a
multiple of 3 can invalidate the rule that all remaining gaps are
odd. Also the earlier obstruction at 7 requires a justification
when a power of 7 can occur.

## Which vertices are tested

Write Pᵢ=2^Sᵢ xᵢ−Vᵢ from anchor xᵢ with total cost Sᵢ. The one-bits,
or markers, of Vᵢ are the reverse cumulative costs, including zero and
omitting the anchor. Suppose all three costs Sᵢ are at least 7b+2300.
Set N₀=2b+118 and M=b+3N₀+2=7b+356. Each endpoint exceeds
2^(Sᵢ−1), since the first step of cost u gives excess over 1
at least 2^(u−1) and each later step of cost v multiplies that
excess by at least 2^v. Thus bm>M+2 and for N≤M+2

    (1+2^b) V₁V₂V₃ ≡ −1 modulo 2^N.                                 (1)

At any marker j<N the vertex is at least Pᵢ/2^j.
Consequently every inspected vertex exceeds 2^1920, and more
than 1,940 units of cost remain below it. Each endpoint base p
has order for 2 with 2-part 2b since p divides 2^(bm)+1. Thus
p>181 and p≡1 modulo 8, making 2 a quadratic residue. The order
divides (p−1)/2, giving Pᵢ≡1 modulo 4b. All words therefore begin
with at least log₂(4b)≥9 low ones.

We make [FixedPowerArms, Section 2](FixedPowerArms.md) quantitative.
For the tested bases

    q ∈ {3,5,7,11,13,19,37,41,61,181},

write the inspected vertex as q^e with e=2^k f, f odd. Put z=q^(2^k).
The binary valuation of the successor is at most three since for odd e
it equals ν₂(q+1) and otherwise it is one. Thus the preceding
vertex is a prime power. If z+1 has an odd prime divisor l,
lifting at l forces

    (z^f+1)/(z+1) = l^ν_l(f) ≤ f,

impossible for f≥3. This excludes every odd exponent at the tested
bases except 3 and 7, since exponent one gives a small vertex.

For even exponents we have z+1≡2 modulo 8, so e=2^k. Necessarily
k≥9 since 181^256<2^1920. Then ν₂(q^e−1)≥k+2 forces at least
ten reverse unit steps, with vertices 1+(q^e−1)/2^j at j=1,…,10.
If q=11 the tenth repeats base 11, impossible. In fact this same
argument excludes any 11-power exceeding 11^256 with at least
twenty units of cost below it, since 2 has order ten modulo 11.
All the other tested q are nonzero and different from ±1 modulo
11. Hence q^e is not 1 modulo 11, since the order of q modulo 11
has a factor five. Some 1≤j≤10 has 2^j≡1−q^e modulo 11. This gives
a reverse vertex divisible by 11, exceeding 2^1910>11^256 with
more than enough remaining cost, again impossible. This excludes
every tested even power.

An inspected power 3^e here has **prime** exponent. It is
odd by the preceding argument. If e=df with d,f>1, put z=3^d.
Then z+1>4 has binary valuation two and has an odd prime divisor l.
Since (z^f+1)/4 is a single prime power, lifting gives
(z^f+1)/(z+1)=l^ν_l(f)≤f, whereas z≥27 and f≥3 make the quotient
larger than f. In particular e>5 is coprime to 360. Its
reverse gap is two.

## Retaining 7 until the possible power of 3

All three endpoints are 1 modulo 3 and 5. On a run of reverse unit
steps the vertex at distance j is 1+(Pᵢ−1)/2^j. If Pᵢ is not 1
modulo either prime, this hits zero within four steps since 2
generates both groups of nonzero residues. A multiple of 5 is
impossible. A multiple of 3 would require a reverse gap of two
within the initial unit run.

Before the first multiple of 3 in reverse order, no vertex can
be a power of 7. Otherwise this vertex is 1 modulo 3. Every
preceding vertex up to it in reverse order is also 1 modulo 3,
since residue 2 forces the next vertex to be divisible by 3. All
these gaps are odd. Starting from residue 1 modulo 5 an odd gap
gives 1 or −1 there, and −1 cannot precede another marker because
that would give a multiple of 5. Thus the supposed power of 7 is
1 or −1 modulo 5. Its exponent is odd, giving 2 or 3 instead.
This proves the exclusion, including on the two paths that never
use a power of 3.

## Finite states and their meaning

At the last marker store separate masks of possible residues modulo
3,5,11,13,19,37,61,181,41 and an additional mask modulo 7 until
the possible power of 3. The latter mask starts with all nonzero
residues. For the other masks use the rules of
[FixedPowerArms, Section 5](FixedPowerArms.md). The initial unit
run forces residue 1 modulo 3. Label the path that may meet a power
of 3 first. On the other two paths forbid zero modulo 3. The mask
at 3 is a singleton throughout after the initial run. All tested
orders of 2 divide 180, so the distance to the next bit is stored
modulo 180. After a zero at 3 the next marker is required at exactly
two bits, without allowing a full period of waiting.

When entering a zero at 3, intersect the masks at the other primes
apart from 7 with the possible simultaneous tuples of residues of
3^e for e coprime to 360, then keep the projections. This suffices
since each corresponding p−1 divides 360. At 7 insist separately
on residue 3 or 5 since e is prime to 6, and then drop the test at 7.
If a future marker is impossible through precision M, a path
can be frozen, allowing only zero bits thereafter. The following
rules justify this operation.

* A singleton −1 at a prime other than 3 or 7 would force a zero
  there at the next marker. If this happens on entering a power
  of 3, discard the transition entirely since a marker is mandatory
  two bits later. This uses the same fixed-window argument two
  positions farther if necessary.
* Residue 2 modulo 3 without an available exception forbids every
  further marker. With the exception available, the current vertex
  would have to be 2^g 3^e−1 to permit the next marker within the
  available precision. The programme tests this necessary condition when the
  masks at 5,11,13,19,37,61,181 are singletons. It enumerates g
  modulo 180 and e modulo 360 prime to 360, keeping also the
  possible residues at 41. Failure permits freezing.

Three frozen paths within the first N₀ bits are impossible.
Indeed every frozen path must have all further bits zero up to
precision M. Each frozen word is below 2^N₀. Thus the positive
integer (1+2^b)V₁V₂V₃+1 formed with the frozen words would be
less than 2^M but divisible by 2^M by (1). The two extra bits
in the bound M+2 allow the mandatory gap-two test at the boundary.
All searches below use at most N₀ bits before this argument.
The first-zero test uses at most L+36 with L<b−11, the b=128
direct test uses 117+167 bits, and the general test uses 2b+118.

## The first zero

Let L be the earliest zero over all three words. We prove L≥b−11.
If L<b−11 put X=2^L and write Vᵢ=−1+X Aᵢ. The bits of Aᵢ−1
are exactly the new word bits. At least one of the first new bits
is zero. With s₁,s₂,s₃ the elementary symmetric sums in the Aᵢ,
equation (1) gives

    s₁−X s₂+X² s₃ ≡ 0 modulo 2^(b−L).                                (2)

The replay lifts (2) one bit at a time. At each bit j the existing
coefficient determines the parity of the three new bits, since X
is even. It tries all four choices with this parity and applies
the masks. For 9≤L<36 at least 36 bits are available. For L≥36
there are at least 12 bits. At length 180 all the initial masks
are stationary under a further unit step, and the term X vanishes
at 12 bits. Thus testing 9 through 180 covers every length.

## After the low ones

Take H=b−11, X=2^H, C=2^11. The three words have at least H low
ones and we write Vᵢ=−1+X Aᵢ again. For b=128 the direct test
now lifts the exact relation

    (1+2^b)(s₁−X s₂+X² s₃) ≡ C

one bit at a time, keeping each path state together with its
partially determined coefficient. Permuting these pairs is harmless.

For b≥256 use K=140 and N=2H+K. Since H>K, cubic terms vanish.
Write Aᵢ=aᵢ+2^K Uᵢ, where 0≤aᵢ−1<2^K. With s and t the first
and second elementary symmetric sums of the aᵢ, (1) becomes

    s = C+j2^K,     j∈{0,1,2},
    Σ Uᵢ ≡ −j + 2^(H−K)(t−Cs) modulo 2^H.                              (3)

The first sum is checked bitwise by retaining aᵢ together with its
path state. For the next sum start with ordinary carry zero. Its
target has first bit j modulo two, then H−K−1 copies of the
indicator c of j>0, then the low K bits of t−Cs−c. After the first
bit, keep the three path states as an unordered triple, the addition
carry, the constant target bit and the target suffix. Each step on
the constant block updates the set of such states deterministically.
Only the sum is needed from now on, so sorting the paths cannot
lose a possibility. At the end of the suffix any carry is allowed.

## Coverage and replay

Run `python3 -B check_three_large_power.py` from this directory with
Python 3.10 or later. The [replay log](three_large_power.log) gives
the first-zero rejection depths 18,24,18,15,13,13,13 for L=9 through
15 and 12 throughout L=16 through 180. For b=128 the last direct
possibility disappears after 167 bits beyond H=117.

There are 2,582 prefixes at K=140 and 1,995 distinct tagged states
after the first addition bit. The constant block has length b−152.
The check compares the exact reachable sets at lengths 429 and 609.
Equality gives period 180 from length 429 onwards. At b=256,512
the required lengths 104 and 360 are inspected directly. For b=2^j
with j≥10 the lengths are in the periodic range. The twelve values
j=10 through 21 cover all residues since 2^12≡1 modulo 45 and the
powers vanish modulo 4. Each length is reduced into [429,608].
At every required length the programme finds no tagged state
accepting its K-bit suffix. The largest reachable set has 16,999
states. This contradicts (1) and proves the bound.

This is a computer-assisted argument. The programme tests only
finite statements and the proof relating them to the three
paths is written separately. It does not settle the case of
unrestricted odd multipliers or arbitrary branching.
