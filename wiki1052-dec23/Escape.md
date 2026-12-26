# A finite list of steps that four long paths must use

Let Y(a)=2^a+1, a=bm, b≥4 a power of two, m odd. Suppose

    Y(a)=D ∏ P_i,     T=max(1,D,all x_i).

Here D is a positive integer. Every P_i is the prime endpoint of a
path from a positive odd anchor x_i by steps y ↦ 2^g y−1, g≥1.
All values after the anchor are primes. Empty paths at prime anchors
and repetitions are allowed. There is **no maximum step size**.
Define

    N=max(110,2b+18),     U=max(2^1200,2^(N+6)) T.

**Result.** With at most four paths we have b≤6T. If m>U², some
path contains a pair of successive primes y, 2^g y−1 with

    9 ≤ g ≤ N−5,     g ≡ 1 modulo 4,     y ≡ 1 modulo 15,

such that the preceding vertex below y is also a prime above 61.
Both primes of the pair exceed 61. The total cost down from the
endpoint through that preceding vertex is less than N. In particular
the step is at least the third in upward order. The first two steps
may be arbitrarily large. For fixed T the excluded list of sizes is
finite since b≤6T. For b=4 or 8 it is 9,13,…,105.

More locally, with any number of paths, each prime p>U dividing m
either needs five endpoint copies of order 2bp for base 2 or forces
such a pair on one of its own paths. Thus the restriction is local
even when all other parts of the factorisation are left free.

This extends the four-path case of [FiveSteps](FiveSteps.md) in
the allowed step sizes, with a larger dependence on b. For the
unrestricted problem the pair can still occur and the number of
paths and T can grow.

## From the quotient to four words

Suppose p>U is a prime dividing m. Every prime of F=Y(bp)/Y(b)
has order 2bp since p>Y(b) and a common prime of F and Y(b)
would divide p by the alternating sum. So each is 1 modulo p and
also 1 modulo 4b as shown in [RawFour](RawFour.md).
Allocate just the endpoint copies for F. This is possible since
F divides Y(a) and its primes exceed D. Assume at most four copies.
Each has cost S>N+6 by P≤T 2^S.

For each endpoint take the word V=−P modulo 2^N, using its least
nonnegative residue. A marker is a one bit, at a cumulative reverse
cost j<N. At a marker the corresponding vertex is a prime above 61 by
the excess bound of RawFour. For every odd prime q≤61 the prefixes
V mod 2^j at markers omit at least one residue modulo q. Pad with
all-ones words to four. The four words start with log₂(4b) low ones
and satisfy

    Y(b) ∏ V_i ≡ 1 modulo 2^N.                                (1)

The first four marked vertices on each actual path are 1 modulo
15 since their residues are 1+2^(−j)(P−1), 0≤j≤3, and 2 generates
the units at both 3 and 5. Descending a gap g from residue 1 gives
2^(1−g) modulo 15. When g is even the result is −1 modulo 3,
and when g≡3 modulo 4 it is −1 modulo 5. In either case a further
marker is impossible as it would give a multiple of that prime.
All gaps 1 modulo 4 preserve residue 1 modulo 15.

Consequently, if there is no pair as in the result, **every gap
except possibly the very last is 1 or 5**. Indeed the first gap
other than 1 or 5, if followed by a marker, must be 1 modulo 4
and at least 9. It starts at j≥3 and ends by N−2. This gives
g≤N−5 and all the stated conditions. This reasoning does not impose
any requirement on the unobserved high bits.

## Finite calculation

Test the four words with (1), the omission test and the gap rule.
For b=256 use 225 initial ones. This is valid because (1) gives
∏V_i≡1 modulo 2^256, and the word induction of RawFour implies
225 low ones. For b≤128 use log₂(4b) initial ones.

At each lift to position j a new marker deletes the old prefix
residue at each test prime. Reject an empty set. A gap other than
1 or 5 prevents any further marker on that word. With no marker
there is no change in the sets. Since all factors are odd and the
old product is 1 modulo 2^j, the new bits must sum modulo 2 to bit
j of the old product including Y(b). Order the new bits on tied
prefixes. Omission sets and last-gap restrictions depend only on
the word, so this retains a representative of every orbit.

| b | Initial precision | Last surviving precision | Target N | Prefix tuples across levels |
|---:|---:|---:|---:|---:|
| 4 | 4 | 102 | 110 | 13,003,675 |
| 8 | 5 | 109 | 110 | 101,235,971 |
| 16 | 6 | 81 | 110 | 2,613,646 |
| 32 | 7 | 81 | 110 | 693,041 |
| 64 | 8 | 145 | 146 | 854,642 |
| 128 | 9 | 273 | 274 | 1,361,560 |
| 256 | 225 | 529 | 530 | 1,671,891 |

The [direct test](check_escape.cpp) uses Boost unsigned 1024-bit
products. The [replay](replay_escape.cpp) uses schoolbook products
in 64-bit limbs, negated residues, the opposite ordering on ties
and a separate shift-and-add for Y(b). The [counts](check_escape.log)
and [replay](replay_escape.log) agree across all 1,133 checkpoints.
These are finite calculations on words. The next argument explains
why the final row suffices for every larger b.

## Deleting a common column

For this section let m₀=b−31 and allow **every integer** m₀≥225.
We prove impossibility at length 2m₀+80, with m₀ initial ones and
multiplier 1+2^(m₀+31). At the original powers of two the required
initial ones follow from RawFour at precision b, and the length is
exactly N. Intermediate lengths are just statements about words.

Write X=2^m₀, R=2^31, V_i=X c_i−1, c_i=1+w_i. Here w_i is the
relative word after the m₀ initial ones. Write s=∑c_i and
Q=∑_{i<j} c_i c_j−R s. Expanding (1) gives the equivalent test

    X(R−s)+X² Q ≡ 0 modulo X² 2^80,                            (2)

since X³ is divisible by this modulus. Thus s≡R modulo X.

In particular the first 225 relative bits obey the same conditions
for all m₀≥225. To see the omission condition, translate each marked
prefix z by z ↦ (z+1)/X modulo q. The initial m₀ prefixes now cover
exactly the subgroup generated by 2, because m₀≥q−1. Later marked
prefixes become 1+(w_i mod 2^j) at relative position j. The gap
rule also starts in the same state after the initial ones. Finally
the product test through 225 relative bits is just s≡R modulo 2^225.
Consequently these prefixes all occur at precision 450 of the
b=256 computation, up to permutations.

Both searches check the following for **every** one of those 5,063
prefix tuples. Set H=2^150. At relative bit 150 each word is of
one of two types.

* Bit one, with all relative bits 0 through 150 equal to one.
* Bit zero, with relative bits 90 through 150 all zero.

If k is the number of words of the first type, then

    ∑ (1+(w_i mod H)) = R + k H.                              (3)

The respective counts for k=0,1,2,3,4 are 4,047, 171, 147, 698, 0.
The direct test sums the prefixes. The replay calculates the carry
one column at a time.

Suppose m₀>225. Delete relative bit 150 from every word and reduce
the number of initial ones from m₀ to m₀−1. This shortens each
word by two bits as required. In the zero case, any gap crossing
the deletion remains longer than five. The relative marked prefix
at the next one is unchanged, and there can be no further one
because the gap is exceptional. In the one case, in the translated
coordinates above, all prefixes through the deleted bit belong to
the subgroup generated by 2. At every later marker the translated
prefix is exactly halved, since the low bits through 150 were all
ones. Multiplication by 1/2 preserves that subgroup and is bijective.
Thus omission survives in both cases. The ones case simply shortens
an initial unit run and also preserves the gap rule.

For the shortened quantities write X'=X/2, s', Q'. By (3),
s−R=2(s'−R). Indeed the sum of the low parts including the four
offsets is R+kH, the removed column contributes kH, and higher
parts halve. Also Q'≡Q modulo 2^80 because the first 80 relative
bits are unchanged. Dividing (2) by four now gives the required
test for X'. This constructs a shorter tuple whenever a longer
one exists. Iterating reaches the impossible case m₀=225.

[Lean checks](Escape.lean) cover the quadratic truncation, removal
of the column, preservation of Q and the divisibility step.
[Axiom report](Escape.log). Enumeration, word interpretation and
induction are not formalised end to end.

## From the largest prime to the entire odd part

The bound b≤6T is the same modulo-three argument as in
[FiveSteps](FiveSteps.md#bounding-the-composite-part), which needs
no step cap. Suppose there are at most four paths and no indicated
pair. The local result bounds every prime divisor of m by U.

If m>U², at least half the divisors of m exceed U. As in FiveSteps
each such divisor f requires an endpoint of order 2bf. Thus τ(m)≤8
and Ω(m)≤7. The size argument there implies that every f|m with
f≥U^(1/9) also needs its own order, even when f≤U.

First suppose a maximal prime power p^j in m exceeds U. Then j≥2
and p≥U^(1/7). All j τ(m/p^j) divisors involving p need their
own orders. If p divides Y(b), lifting gives at least j+1 copies
of p in Y(a), of which D absorbs at most j−1. This leaves at most
two paths for the divisors involving p, forcing j=2 and m=p²,
contrary to m>U².

Otherwise for every 2≤i≤j set d=bp^(i−1) and write
F_r(d)=Y(dr)/Y(d) for odd r. All prime factors of F_p(d) have order
2bp^i by the calculation in FiveSteps. For small i some copies might still
be absorbed by D.

It suffices to handle indices i with p^i>U, for which the order
does ensure that **all** copies are endpoints. Such an index needs
at least two. If there were only one it would equal F_p(d).
Descending from it through d−1 unit steps and a step of size d+1
gives F_(p−2)(d), by

    F_p(d) = 1−2^d+2^(2d) F_(p−2)(d).

These steps are forced by oddness. The destination exceeds T since
d≥√U and p≥11. It is composite, since F_(p−2)(d/p)>1 is a proper
divisor. For this divisibility use that for odd r coprime to p,
(1+z^r)/(1+z) divides (1+z^(pr))/(1+z^p) in ℤ[z], by the simple
roots of the two monic polynomials. Take r=p−2 and z=2^(d/p).
The value is strictly larger at z^p since the alternating polynomial
can be grouped as 1 plus terms z^(2k−1)(z−1). This contradicts
the prime path condition.

In particular the index j adds at least one copy to the earlier
count, so j τ(m/p^j)≤3. Thus m=p^j with j=3. But p²>U now, so
both i=2 and i=3 need two copies, giving at least five with i=1.

Finally, if every maximal prime power is ≤U, at least two exceed
U^(1/9) since Ω(m)≤7 and m>U². Write them p^i and q^j, leaving
a coprime factor w>1. The divisors involving p or q require at
least ((i+1)(j+1)−1)τ(w)≥6 endpoints. This finishes the proof.

## Reproduction

Compile the C++ files with C++20 and optimisation, adding the Boost
include path for the first. Save standard output and compare the logs
with `cmp check_escape.log replay_escape.log`. Both programs abort
if any target precision survives or the stated prefix test fails.

## Whole powers in an actual unitary perfect number

The local word argument needs only that the inspected vertices avoid
the primes through 61. This gives a consequence with no restrictions
on steps or on paths outside a single quotient. Let p be the largest
odd prime of m and suppose p>Y(b). Every prime q of F=Y(bp)/Y(b)
exceeds p. It has exactly the same exponent in Y(a) as in F. Indeed
Y(b) is coprime to F, and evaluating Y(a)/Y(bp) at 2^(bp)≡−1 modulo
q gives m/p, which is not divisible by q.

Write X_v=v^(v_v(n)) for the full power of a prime v in n. For each q
of F, either another row besides 2 supplies q, or X_q equals its
power in F by the unitary perfect identity. In the latter case descend
from X_q, at each visited row X writing X+1=2^g y with y odd.
Continue to y if y is an entire odd prime power in n whose base
exceeds 61. Otherwise use y as the final anchor, including that step
on the path. Descent terminates by strict decrease. Each vertex above
the anchor has base above 61, so even with S=N the omission test
holds at every marker. Each endpoint X_q is 1 modulo 4b.

Consequently at least one of the following must occur.

1. The quotient contains at least five distinct prime bases.
2. Some q of the quotient has another supplier.
3. Some final odd output y exceeds p/2^N.
4. Among the first N bits of one path there is the indicated pair
   of **full prime powers** with an earlier full power above 61.

Indeed otherwise F is a product of at most four such endpoints,
each greater than p. With anchors at most p/2^N the costs exceed
N, and the same finite calculation applies. If P in the pair
P=2^g y−1 is not prime, its base must be the Mersenne prime 2^g−1.
To see this write P=s^e. As P≡7 modulo 8, e is odd. If e>1 and
s+1 has an odd prime factor ℓ then (s^e+1)/(s+1) is a power of ℓ
since y is a prime power. Its ℓ-valuation is v_ℓ(e) by lifting, yet
the quotient exceeds e. Hence s+1 is a power of two and equals 2^g
by oddness of e. In particular g must then be prime. In cases 1–3
the large number of bases, extra supply or large output is still
possible, and case 4 is a necessary pattern only.

There is always a **prime immediately above P** in case 4 when we
take the first exceptional gap from the top. There are at least
three earlier markers towards the endpoint. The immediately higher
value Q is 2P−1 or 32P−1. In the first case Q≡5 modulo 8, hence
its exponent is odd. If nontrivial, the same lifting argument applied
to Q forces its base to equal 2^1−1, impossible. In the second case
Q≡31 modulo 32 so again the exponent is odd and a nontrivial power
would have base 31, excluded. Thus case 4 requires a consecutive
triple y, P, Q in which Q is prime and P is prime unless its base
is 2^g−1. Also P>2bp/2^(N−11), since its distance j from the root
obeys j+g+1≤N−1 and each downward step gives more than division
by the corresponding power of two.

[Finite controls](check_escape_controls.py) compare the two logs,
test the composite descents and multiplicity cases, and check examples
of deletion and the odd-power restriction. [Output](escape_controls.log).
