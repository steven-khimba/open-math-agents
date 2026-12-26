# Two pure paths of full prime powers with a fixed complement

**Computer-assisted finiteness.** Fix a finite collection F of odd full prime
powers. There are only finitely many unitary perfect numbers whose odd full
powers outside F form at most two paths, each with consecutive entries

    X' = 2^u X − 1,   u ≥ 1.

The elements of F present may vary. There is no restriction on the lengths,
the exponents on the paths or the odd parts of the successors of the first
entries. The full powers must be those of the number itself, so all their
bases are distinct.

The [odd-anchor theorem](../erdos1052-research/research/erdos1052/erdos1052-fixed-seed-odd-anchors.md)
and [uniform certificate](../erdos1052-research/research/erdos1052/erdos1052-fixed-seed-uniform.md)
treated **prime** vertices after the anchors. We use their reduction and
binary calculation with three changes. A shared prime base in a split of
the binary seed needs separate treatment. At a fixed reverse distance from
a growing root a vertex can be a large power of a small prime. We bound
such powers for non-Mersenne bases, omit 7 from the tests and allow one
exception at 3. The [replay](check_fixed_power_arms.py) adapts the earlier
[prefix](../erdos1052-research/research/erdos1052/erdos1052-fixed-seed-prefix.py)
and [uniform](../erdos1052-research/research/erdos1052/erdos1052-fixed-seed-uniform.py)
programmes. This does not treat arbitrary odd multipliers on internal edges.

## 1. Fixed bottoms and growing roots

Suppose there were an infinite sequence. Write a=ν₂(n). We may take
a tending to infinity. Indeed n is even by the binary valuation of
∏(X+1)=2n, and the number of odd rows is at most a+1. At fixed a and
a fixed number of rows their abundance must equal 2/(1+2^(−a)).
For any remaining target T>1 with j rows to choose, the least remaining
value y satisfies T≤(1+1/y)^j, giving finitely many choices recursively.

Fix the subset of F present. The [one-chain gap](ChainSeparation.md)
applied with that complement shows that two nonempty paths are needed
and the bottom of either is bounded. Indeed the reciprocal sum of a
path starting at y is at most 2/(y−1), since X'−1≥2(X−1).
If either top stayed bounded, put its entire path in a fixed complement
on a subsequence and apply the same gap. Thus the tops P,Q both grow.
Fix the two bottoms x,y on a subsequence. Use them as anchors, and
denote the total costs of the steps after them by S,T. Both costs grow.

Put Y(a)=2^a+1. Cancelling each internal output against the preceding
full power in the odd part of the unitary perfect identity gives

    Y(a) H = J P Q,

where H is the product of the odd parts of the successors of the fixed
complement and the two bottoms, and J is the product of the fixed
complement itself. In particular H,J are fixed.

Neither growing top can have a bounded base. Otherwise, say P=r^e with
r fixed, then ν_r(Y(a)) tends to infinity. Let t be the least positive
index with 2^t=−1 modulo r. Then a/t is odd and lifting the exponent
gives ν_r(Y(a))=ν_r(Y(t))+ν_r(a/t). Thus P=O(a) and eventually r divides
a. The two integers Y(a/r) and Y(a)/Y(a/r) are both exponentially large
in a and their gcd divides r, by the alternating quotient. Each must
contain the base of Q since all other factors of Y(a) divide JP.
This contradicts distinct bases. Therefore the top bases tend to infinity,
H divides J, and with fixed odd D=J/H we have

    D P Q = Y(a).                                                   (1)

## 2. Small bases on a pure path

For each fixed odd prime r that is not Mersenne, the powers r^e occurring
on the paths are bounded. For every fixed r, even exponents are bounded.
To see this, suppose r^e grows. It is not the fixed anchor. Write e=2^k f
with f odd and set z=r^(2^k). If z+1 has an odd prime divisor l, the odd
part of z^f+1 is a single prime power since it is the predecessor.
Consequently by lifting the exponent

    (z^f+1)/(z+1) = l^ν_l(f) ≤ f.

Here the quotient is odd. This is impossible for f≥3 since z≥3.
For k≥1 we have z+1≡2 modulo 8, so it has an odd divisor. For k=0
and non-Mersenne r the number z+1=r+1 also has an odd prime divisor.

It remains to exclude e=2^k with k growing. Then ν₂(r^e−1)≥k+2.
For each fixed j up to the order of 2 modulo r, the reverse vertices
are eventually

    1 + (r^e−1)/2^j.

Indeed the preceding vertex is forced to be (X+1)/2 whenever X≡1
modulo 4, and none of these large vertices can be the fixed anchor.
At that order a second vertex is divisible by r, impossible. In
particular any growing power of 3 has odd exponent and its reverse
step has cost exactly two.

## 3. The binary index

If D=1, odd a is impossible since a top base would be 3. For even a
each prime divisor of Y(a) is 1 modulo 4 by its order, and PQ≡2
modulo 3. The top which is 2 modulo 3 has final cost one and predecessor
divisible by 3. This predecessor grows, so by Section 2 it is an odd
power of 3. The top is therefore 5 modulo 8. If 4 divides a, every
prime divisor of Y(a) is 1 modulo 8 by its order, impossible. Otherwise
a≡2 modulo 4, forcing top base 5, also impossible.

If D>1, the order of 2 at any prime divisor of D has 2-part 2b where
b=2^ν₂(a). Hence b is fixed and a=bm for growing odd m.

We need the following one-root observation. For fixed odd E≥1, the
equation E P=2^w+1 is impossible at unbounded w on a path from a
fixed odd anchor x≥3 with pairwise coprime vertices. Write
P=2^S x−V. The one-bits of V/2^S occur at the positive forward
cumulative costs, including S. As x−1<P/2^S<x, pass to a fixed
c=w−S≥0 for large S. For E>1,

    2^S(x−2^c/E)=V+1/E.

The nondyadic rational on the left before scaling thus prescribes
the first S digits, and the infinite cost word is eventually periodic.
For E=1 we get V=2^S−1 and all costs one. In either case arbitrarily
many repeats of a fixed period are impossible. Starting at a vertex
in the periodic part, the period is an affine permutation modulo this
odd vertex, so within finitely many periods a later vertex shares its
base. This proves the observation.

If m is composite let l be its least prime divisor and d=m/l≥√m.
Both Y(bd) and Y(bm)/Y(bd) exceed D eventually. Any shared prime is
l. If l divides Y(bd), the order of 2 at l divides 2bd and l−1, so its
odd part is one since the prime factors of d are at least l. Thus
l divides Y(b) and is bounded. Neither growing top base can therefore
be shared. Each factor takes exactly one entire top power, giving
Y(bd)=E P or E Q with E dividing D. The one-root observation excludes
this. For unbounded prime m, each top base has order 2bm since order
2b would bound the base. Thus P,Q≡1 modulo 2bm. Reducing (1) modulo m
and applying Fermat gives D=2^b+1 for all sufficiently large m.

## 4. Reverse bits and the case b=1

Write P=2^S x−V and Q=2^T y−W. The one-bits of V are at zero and the
proper cumulative costs from the top in reverse order. Thus for any
fixed precision N, eventually

    (1+2^b) V W ≡ 1 modulo 2^N.                                    (2)

Every vertex at a marked bit j<N grows, since it is at least P/2^j
or Q/2^j. The anchor is outside the inspected segment.

For b=1, D=3 means neither path can contain a growing power of 3.
Indeed the binary row supplies 3, while each path vertex below its
top is supplied in full by the next row. The top bases grow. Exactly
one top is 3 modulo 4 by (1). Its base has the same residue and exponent
odd. A prime 7 modulo 8 cannot divide Y(a), since 2 is a square
and hence has odd order there. Thus this top is 3 modulo 8 and the final
cost is two. Its predecessor
is 2 modulo 3 since the top is four times that predecessor minus
one and neither is divisible by 3. The
vertex before that is divisible by 3, impossible here since both
bottoms belong to the paths and the predecessor grows. This excludes b=1.

## 5. Residue test for b≥2

At each marked bit track possible residues of the corresponding vertex
separately modulo 3,5,11,13,19,37,41, also using 17 for b≤32.
The tops have nonzero residues since their bases grow. Crossing a gap
g to the next marker replaces residue r by (r+1)2^(−g). Discard zero
for every tested prime other than 3 by Section 2. Only one path can
contain a power of 3. Label it first if it exists. In reverse order
on this path retain nonzero residues 1,2 before the possible zero,
encode zero by 3 and encode subsequent residues 1,2 by 4,5.
After a zero insist on gap two by Section 2 and never allow zero
again. Start the second path in codes 4,5. The masks overestimate
the possible paths since residues at different primes are independent
in the test.

The age of a path is the distance from the last marker to the bit
being decided. Store it modulo the lcm of the orders, 180 without 17
and 360 with it. When skipping the bit at age two remove code 3.
Hence a zero cannot wait for an entire period. A mask reduced to
the sole residue −1 at a prime other than 3 forbids any later marker
within the inspected segment. The programme allows arbitrary zeros
in this case. All these operations preserve every actual prefix.

Both V,W start with log₂(2b) low ones since P,Q≡1 modulo 2b.
For b=2,4,8,16,32 extend these initial words directly. Bit j of
((1+2^b)VW−1) on the current truncations is the required exclusive-or
of the next two bits. Both assignments are tested. The last pairs
disappear at precisions 48,107,64,61,85 respectively.

## 6. A uniform check for b≥64

Here the common low ones extend at least through h=b−8 bits.
Indeed, if the earliest zero is at L<h then L≥7, and both words
have a zero there by VW≡1 modulo 2^b. Write V=−1+2^L A,
W=−1+2^L B. The low bits of A−1,B−1 are the new word bits, starting
with both zeros. We need

    A+B ≡ 2^L AB modulo 2^(b−L).

The replay lifts this relation bitwise from A=B=1, applying the
same masks. For L=7 through 36, no pair survives seven bits. The
initial masks after 36 low ones are unchanged by a further unit
step, and 2^L vanishes at seven bits. Thus this covers every L≥7.
There are at least nine available bits if L<h, a contradiction.

Put X=2^h, C=256 and K=54. Use N=2h+K in (2), where h≥56. Write

    V=−1+X A+X 2^K U,    W=−1+X B+X 2^K Z,

with 0≤A−1,B−1<2^K. Expanding (2) first modulo X 2^K gives
A+B=C+c2^K where c=0 or 1. Thus the first two blocks A−1,B−1
sum to C−2 modulo 2^K. The next condition, after division by X 2^K,
is

    U+Z ≡ −c + 2^(h−K) (AB−C(A+B)) modulo 2^h.

Terms cubic in X vanish at the original precision, and terms
quadratic in X involving the new blocks also vanish. The target
has h−K low bits all c and then K bits of AB−C(A+B)−c. Start the
addition of U,Z with carry zero. The first c has already been
accounted for in the target.

The replay finds 76 initial pairs and 68 distinct states consisting
of both path states, addition carry, constant target bit and suffix.
Advancing each reachable set by one constant bit gives identical
sets at positions 316 and 496. The update is deterministic on sets,
so the period 180 is certified thereafter. The number of constant
bits is b−62. For b=2^j with j=6,7,8 the programme tests the suffix
directly. For j≥9 the count is in the periodic range, and j=9
through 20 cover every residue since 2^12≡1 modulo 45 and the
powers all vanish modulo 4. No state admits the required suffix
in any case. This contradicts (2) and proves finiteness.

## Reproduction and scope

Run `python3 -B check_fixed_power_arms.py` in this directory with
Python 3.10 or later. The [recorded output](fixed_power_arms.log)
is a finite computational check. The reductions and the coverage
argument are written proofs, without independent formal verification.
The result gives no useful size bound. It concerns finite unitary
perfect numbers and does not prove irrationality for two infinite
paths considered without the binary identity.
