# A finite obstruction for four prime paths at odd exponents

**Result.** Let a be odd and positive. Suppose

    2^a+1 = D ∏_{i=1}^h P_i,     h≤4,

where D is a positive odd integer. Each P_i is the prime endpoint of a
path starting at a positive odd integer x_i with steps x ↦ 2^u x−1,
u≥1, and all vertices after the anchor prime. Empty paths at prime
anchors and repeated endpoints are allowed. Put T=max(1,D,x₁,…,x_h).
Then

    a ≤ 2^380 T².

In particular this proves finiteness for arbitrary fixed anchors and
multiplier at odd exponents. It resolves the remaining growing case of
the earlier [four paths at seed three](../erdos1052-research/research/erdos1052/erdos1052-four-pure-at-three.md)
and gives an explicit bound without the three-root classification.
The bound and proof here do not use abc.

For #1052, split off the part D of 2^a+1 paid directly to repeated odd
primes. If at most four simple prime roots remain, each follows a single
chain of simple primes and only the terminal of each chain may supply
repeated primes, the hypotheses hold. The anchor at a terminal x is
the odd part of x+1, possibly 1. Thus T can be replaced by the product
of all transfers to repeated primes from 2 and its simple forest.
This is the odd-exponent case of the [four-arm problem](../erdos1052-research/research/erdos1052/erdos1052-four-unary-seed-arms.md),
now allowing any fixed composite transfer. Bounded a bounds n since
there are at most a+1 odd prime factors and successive full powers in
increasing order are bounded by the prefix deficit argument in
[PowerPaths](PowerPaths.md#2-a-spacing-alternative-without-abc).

## 1. The obstruction at 185 bits

There is no factorisation

    3 P₁ ⋯ P_h = 2^a+1,   1≤h≤4,

in which every path has total cost S=∑u≥191. The same holds if only
a final segment has that cost. The positive odd anchor may vary freely.

After the first step to a prime y we have y−1≥2^(u−1). Indeed for
u=1 the anchor must be at least 3. At each subsequent step the excess
over 1 multiplies by at least 2^u. Thus P>2^190 and a>185.

Read a path backwards. Put markers at position 0 and the cumulative
reverse costs, excluding the full cost S. If V is the binary number
with these bits set below position 185, expansion of the steps gives

    P ≡ −V mod 2^185,    P = 2^j y_j − (V mod 2^j)

at every marked j<185, where y_j is a prime vertex >64. Thus for
each odd prime l≤61 the residues of V mod 2^j taken modulo l, over
marked positions j, must omit at least −P modulo l. This is the
endpoint form of the [earlier residue masks](../erdos1052-research/research/erdos1052/erdos1052-three-root-coupled.md).

Every endpoint has even order of 2, which excludes P≡7 modulo 8 by
the quadratic supplement for 2. Hence its last step costs one or two.
The number of cost-two endings is odd by reduction of the equation
modulo 4. For a cost-two ending P=4y−1, the prime y>61 must be 2
modulo 3. Another marker below 185 would give a prime predecessor
dividing y+1 as its entire odd part, hence equal to 3, impossible.
So this word is exactly 5.

Pad the list to four by inserting formal words −1 modulo 2^185,
corresponding to endpoint 1. They start with bits 0 and 1 set, and
their marked prefixes 2^j−1 omit −1 modulo every odd prime. Thus the
mask test remains valid. With three cost-two endings the last word
must solve 375V≡1. Modulo 4096 it is 2119, whose marked prefixes
0,1,3,7,71 cover all residues modulo 3. This is impossible.

With one cost-two ending we must have

    15 V₁ V₂ V₃ ≡ 1 mod 2^185,     V_i ≡ 3 mod 4.

No triple passes the mask test. The [first search](check_four_three.cpp)
starts with three words 3 at precision 2. The initial masks exclude
prefixes 0 and 1. At bit j the parity of the three new bits must be
bit j of the existing product times 15, since each factor is odd and
lower bits are correct. Every set bit removes the previous prefix
residue at each auxiliary prime. Empty masks are rejected. For equal
words use nondecreasing new bits to quotient permutations. Equal words
have identical masks. The [counts](four_three.log) give the precision,
states up to permutation, and states with all labels restored.

The [second search](replay_four_three.cpp) keeps the labels, tracks P
instead of −P and updates (15 V₁ V₂ V₃−1)/2^j by adding products of
the other factors before shifting right. It starts at (405−1)/4=101.
It uses 192-bit integers. Each step may lose one high bit, leaving
more than enough low bits at every parity test. The first calculation
uses direct multiplication modulo 2^512. The [second counts](replay_four_three.log)
match the restored counts at every precision.

| Precision | Up to permutation | Labelled |
|---|---:|---:|
| 71 (peak) | 283,705 | 1,702,230 |
| 184 | 2 | 12 |
| 185 | 0 | 0 |
| All levels | 15,287,704 | 91,725,421 |

## 2. Bounding the largest prime divisor

Put U=2^190 T. For a prime p>U dividing a, the integer
F=(2^p+1)/3 divides 2^a+1. The prime 3 is absent from F by lifting,
and every prime factor r of F has order 2p for base 2, hence r≥2p+1.
None can come from D. Each is an endpoint with r≤T·2^S, so S≥191.
Taking exactly the endpoint copies in F contradicts Section 1 with
exponent p. Hence every prime divisor of a is at most U.

More generally, without a cap on h, each prime p>U dividing a needs
at least five endpoint copies. Different such p use disjoint copies
by the exact order. This improves the first-layer count for odd indices.

## 3. Bounding composite exponents

Suppose a>U². For every divisor d>U of a, [Bang's primitive divisor
theorem, Theorem 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BB7919C8E1AE66878AE8D7BC7F0EBFA3/S0008414X0003385Xa.pdf#page=17)
applied at 2d gives an odd prime of order 2d for base 2. It divides
2^a+1 since a/d is odd. It exceeds D and uses a separate endpoint
for each d. At least half the divisors of a exceed U by pairing d
with a/d, including the middle divisor if a is square. Hence τ(a)≤8.

The largest prime L of a therefore satisfies L≥a^(1/7)>U^(2/7),
since Ω(a)≤7. In particular (2^L+1)/3>T, as U≥2^190 implies
U^(2/7)>2 log₂ U+2. Its factors have order 2L, so at least one
further endpoint is required, distinct from those counted at d>U.
It follows that τ(a)≤6.

We need one extra copy at each large prime-power index d=p^j>U
with p≥5 and j≥2. Write B=p^(j−1). All prime divisors of

    F=(2^(Bp)+1)/(2^B+1)

have order 2d. Indeed an old divisor would divide 2^B+1 and p
by evaluation of the alternating sum at −1, yet 2^B+1≡3 modulo p.
Thus all copies come from endpoints. If F were just one endpoint,
then F>2^((p−1)B−1). Its path must have cost greater than 2B+1,
and all vertices at markers up to 2B+1 exceed 3, because
(p−3)B≥2d/5 and d>U. Its reverse word satisfies

    −F ≡ (2^B−1) + 2^(2B)(2^B−1) mod 2^(3B).

Here the word is used only through position 2B+1. Its markers run
from 0 to B−1, then 2B and 2B+1. Modulo 3 each backwards unit step
must start and end at residue 1 to avoid a multiple of 3. The next
gap B+1 is even and takes residue 1 to 2, forcing zero at the next
unit step. Hence the index requires at least two endpoint copies.

Finally Ω(a)≥3 by Section 2 and a>U². With τ(a)≤6 the possibilities
are a=p^j for 3≤j≤5, or a=p²q for distinct primes p,q. In the first
case p≥5 and both a and a/p exceed U, requiring four copies besides
the one at L. In the second, a, pq and p² all exceed U by dividing
a by primes ≤U. Since p²>U we have p≥5. These three indices again
need four copies besides the one at L. Both cases are impossible.

## Reproduction

The first calculation uses Boost multiprecision. The independent
labelled calculation uses only the C++ standard library. From this
directory, with Boost on the header path, run

    clang++ -O3 -std=c++20 check_four_three.cpp -o /tmp/check43
    clang++ -O3 -std=c++20 replay_four_three.cpp -o /tmp/replay43
    /tmp/check43 > four_three.log
    /tmp/replay43 > replay_four_three.log
    awk '{print $1,$3}' four_three.log | diff -u replay_four_three.log -

The result is a computer-assisted written proof. There is no full Lean
formalisation. More arms, internal payments, branching and even binary
exponents are outside the bound.
