# Five prime paths when four divides the exponent

Put Y(d)=2^d+1. Write a=bm with b≥4 a power of two and m odd.
Suppose

    Y(a)=D ∏ P_i,     T=max(1,D,all x_i),     U=2^1200 T.

Here D is a positive integer. Each P_i is the prime endpoint of a
path from a positive odd anchor x_i, using steps y ↦ 2^t y−1 with
1≤t≤6 and every vertex after the anchor prime. Empty paths at prime
anchors and repeated endpoint copies are allowed.

**Result.** With at most five paths,

    b ≤ 6T,     m ≤ U²,     a ≤ 6·2^2400 T³.

For arbitrary path count, each prime power p^j>U dividing m with
p not dividing Y(b) requires at least six endpoint copies of order
2bp^j for base 2. This statement includes j=1. It is an elementary
computer-assisted result. The constants are deliberately coarse.

Together with [FourThree](FourThree.md) and [RawTriple](RawTriple.md),
this gives a bound for **all** a in the four-prime-path case with
these step sizes and bounded T. For unitary perfection this applies
when, after the part D of the seed taken out at the start, the
remaining copies admit such paths. In particular one may follow
simple prime roots along single chains of simple primes and take
the odd part of the last row plus one, (v+1)/2^t, as anchor.
Branches, multiple suppliers, powers and steps above six can violate
the hypotheses or enlarge T. No uniform bound on T is claimed.

## The first 120 bits

Consider at most five endpoints each exceeding U, all 1 modulo 16.
Each cost S exceeds 1200 since P≤x 2^S. Use the words V=−P modulo
2^120 from [RawFour](RawFour.md), padded with formal all-ones words.
They pass the marked-prefix omission test at each odd prime through 61.

Read a path from the endpoint downwards by y ↦ (y+1)/2^t. The four
low ones give three consecutive unit steps. The first four primes
are all 1 modulo 15. Indeed they have residues 1+2^(−j)(P−1) for
0≤j≤3. At either 3 or 5 the powers of 2 cover all units, so any
other initial residue would force a zero. From residue 1 modulo 15
an even step yields −1 modulo 3 and a step 3 modulo 4 yields −1
modulo 5. The following step would yield zero at that prime.
Consequently only 1 and 5 are possible, both preserving residue 1
modulo 15. This reasoning applies to each step starting at a marker
below bit 120, since even two further steps cost at most 12 and
the visited primes still exceed 61. The gaps between markers are
therefore 1 or 5, allowing an unfinished gap at the cut.

For b=4,8,16,32,64 take the multiplier A=Y(b) and require each P_i
to be 1 modulo 4b. For A=1 require each P_i to be 1 modulo 16
and at least one to be 17 modulo 32. In **each** case it is
impossible that

    A ∏ P_i ≡ 1 modulo 2^120.                                    (1)

Here is the complete finite test. Use five words, initially all ones
to precision log₂(4b) for Y(b), or four bits for A=1. In the latter
case require a zero among the new bits at position 4. At each lift
a one is allowed after zero or four trailing zeros in the sequence
read from low to high. A zero is allowed after fewer than four.
On a one remove the previous prefix residue modulo each test prime,
rejecting an empty set. Require A∏V_i≡−1 at every precision, as
there are five words including padding. Order bits on tied words
to remove permutations. These rules include every possible path tuple.

| A | Last surviving precision | Prefix tuples across levels |
|---|---:|---:|
| Y(4) | 95 | 2,224,359 |
| Y(8) | 116 | 92,731,541 |
| Y(16) | 65 | 101,536 |
| Y(32) | 61 | 18,316 |
| Y(64) | 93 | 16,219 |
| 1 | 118 | 103,634,324 |

The [direct test](check_five_steps.cpp) uses parity of the appended
bits, tracks zeros and orders ones first. The [replay](replay_five_steps.cpp)
tests the extended product, reads the four most recent bits, reverses
the order on ties and uses negated residues. Both use unsigned
128-bit arithmetic, sufficient through bit 119. Compile with
`c++ -std=c++20 -O3` and compare standard outputs.
[Direct counts](check_five_steps.log) and [replay counts](replay_five_steps.log)
agree at all 692 checkpoints.

## Product one without the extra multiplier

Suppose ∏P_i≡1 modulo 2^120, still with each P_i>U and 1 modulo 16.
Let L_i=v₂(P_i−1), L=min L_i. The A=1 test rules out L=4.
In fact **L≥61**. Otherwise 5≤L≤60. For every L_i<L+5 there are
L_i−1 terminal unit steps preceded by a step of size five, by the
gap argument. Hence for odd y_i,

    P_i−1 = 2^L_i (16 y_i−1),     16 y_i−1 ≡ 15 modulo 32.

Cross terms vanish modulo 2^(L+5) since 2L≥L+5. Dividing by 2^L
and cancelling 15 gives

    ∑_{L_i<L+5} 2^(L_i−L) ≡ 0 modulo 32.

Remove one term 1. The remaining at most four powers of two must
sum to 31 modulo 32, which needs at least five ones in binary.
This contradiction proves the assertion.

If an odd B>U divides even one P_i−1, this is impossible. Indeed
let z be the input to the maximal final run of unit steps at that
endpoint. Its length is at least 60. Since P_i−1=2^h(z−1) and P_i>1,
z≥1+B. The remaining cost down from z is greater than 1200, since
z≤T times two to that cost. So 143 further steps, the first nonunit,
are available and every visited prime exceeds 61 by the excess
bound in RawFour. This contradicts the [143-step residue test](SixSteps.md#descending-from-the-end-of-the-run).
Only the no-small-prime case of that test is used here. Both its
[enumeration](six_steps.log) and [replay](replay_six_steps.log) end
with no admissible word at length 143.

## Applying the two tests

For p^j>U dividing m put d=bp^(j−1) and F=Y(dp)/Y(d). All prime
divisors of F have order 2bp^j except possibly p itself. Indeed
an order dividing 2dp but not dp has the form 2bp^k for 0≤k≤j.
Any lower order puts the prime in Y(d), where evaluating the
alternating sum for F gives p. Also Y(d)≡Y(b) modulo p.

If p does not divide Y(b), each prime of F exceeds U, is 1 modulo
4b by [RawFour](RawFour.md) and has p^j dividing its predecessor.
All copies are available as endpoints since F divides Y(a) and
D≤T. Suppose there are at most five copies. If d≥120 the product
is 1 modulo 2^120 and the preceding argument with B=p^j rules it
out. If d<120 then j=1 since otherwise p^(j−1)≥√(p^j)>120.
Now d=b and Y(b)F=Y(bp)≡1 modulo 2^120, contradicting (1).

In particular when there are at most five paths every prime p of m
is at most U. For the remaining possibility p>U dividing Y(b) use
j=1. Then b≥128 and p occurs exactly once in F by lifting. F>p,
so F has another prime exceeding p and congruent to 1 modulo p.
All primes including p are 1 modulo 4b. Apply the unscaled argument
to the whole of F, taking B=p at the other prime.

## Bounding the composite part

First b≤6T. If D>1 any prime of D is 1 modulo 4b. Otherwise
Y(a)≡2 modulo 3, so at least one endpoint P is 2 modulo 3.
Since P≡1 modulo 4 its predecessor (if present) is (P+1)/2
and is divisible by 3. It is an anchor or the prime 3, giving
P≤2 max(T,3). An empty path gives P≤T directly.

Suppose m>U². For each divisor f>U of m a distinct endpoint of
order 2bf is needed by [Bang's theorem](FourThree.md#3-bounding-composite-exponents).
At least half the divisors exceed U by pairing, hence τ(m)≤10 and
Ω(m)≤9. In fact **every f|m with f≥U^(1/9)** needs an endpoint
of its own order. Here is a size justification to handle f≤U too.

Put s=2bf. A prime ℓ of Φ_s(2) with order e<s must have s/e a
positive power of ℓ and occurs only once. Indeed in the Möbius
formula for its valuation only indices et with t|s/e contribute,
and v_ℓ(2^(et)−1)=v_ℓ(2^e−1)+v_ℓ(t). Summing with weights
μ((s/e)/t) leaves 1 exactly at positive ℓ-powers and 0 otherwise.
Thus all such primes together contribute at most s. Also

    Φ_s(2) ≥ 2^φ(s) ∏_{k≥1}(1−2^(−k)) ≥ 2^φ(s)/4.

The last product bound follows by separating k=1 and using the sum
of the remaining errors. As φ(s)≥√(s/2) by the prime-power formula,
s≥2^133 and T≤s^9, this exceeds sT. Hence some copy of exact order
2bf must occur outside D. Here Φ_s(2) divides Y(a) as m/f is odd.

If a maximal prime power p^j in m exceeds U, then p≥U^(1/9).
The six-copy conclusion forces p to divide Y(b). Lifting gives
v_p(Y(a))≥j+1. Since D<p^j at least two endpoint copies are p,
of order 2b. All j τ(m/p^j) divisors containing p need separate
endpoints by the size argument. Thus j τ(m/p^j)≤3. Since j≥2,
m=p^j, and since p≤U and m>U² we have j=3. But D≤T<p^(3/2)
now leaves at least three copies of p, besides three other orders.

Otherwise all maximal prime powers are ≤U. At least two of them
exceed U^(1/9), since there are at most nine and m>U².
Write them as p^i and q^j, and m=p^i q^j w with w coprime to pq.
Then w>1. The divisors involving p or q number
((i+1)(j+1)−1)τ(w)≥6, again impossible. This proves m≤U².
