# Four factors congruent to one modulo sixteen

Use the paths of [QuotientPaths](QuotientPaths.md). An odd positive
anchor x is followed by steps y ↦ 2^u y−1, u≥1, of total cost S.
Each path either consists of primes after the anchor, or of odd
prime powers with distinct bases above 61 after the anchor.

**Four-factor lemma.** Take one to four such paths with endpoints P_i
all 1 modulo 16. If N≥200, S_i≥N+6 and ∏P_i≡1 modulo 2^N, then

    P_i ≡ 1 modulo 2^(N−31)   for every i.

The steps can have arbitrary size. For the prime power paths S_i≥N
suffices. The hypothesis on the endpoints holds for any factors of
Y(a)=2^a+1 when 4 divides a. Indeed if b is the exact power of two
dividing a, each prime s of Y(a) has order of 2 with 2-part 2b.
Then s≡1 modulo 8, making 2 a square modulo s. The order divides
(s−1)/2, giving s≡1 modulo 4b.

## Finite calculation

Write V=−P modulo 2^N in [0,2^N). As in [RawTriple](RawTriple.md),
the set bits j are the cumulative costs from the endpoint back down
the path, including 0 and stopping before N. For each such j,

    P + (V mod 2^j) = 2^j y_j,

where y_j is a vertex after the anchor. Its prime base exceeds 61.
For a prime path the first step of size u produces excess over 1
at least 2^(u−1), and each later step of size v multiplies the excess
by at least 2^v. Thus y_j>2^(S−j−1)≥64. For every odd prime q≤61
the prefixes V mod 2^j at set bits therefore omit at least one
residue modulo q, namely −P. Pad to four words with all ones if
needed, as the prefixes 2^j−1 always omit −1.

At N=200 the following test suffices. Start all four words at 15,
remove 0,1,3,7 from each set of possible residues, and lift one bit
at a time. At precision j the sum of the four new bits has parity
equal to bit j of the old product, since the product must remain
1 modulo 2^(j+1). Each new one removes the current prefix residue
from every set for its own word. Discard if a set empties.

| Precision | Up to permutations | Labelled |
|---:|---:|---:|
| 4 | 1 | 1 |
| 200 | 5,787 | 136,882 |
| Total across levels | 26,606,403 | 638,163,647 |

Every surviving word has at least 169 low ones. The [first run](check_raw_four.cpp)
uses Boost products and orders new bits on tied words. The [replay](replay_raw_four.cpp)
uses all labels, negated residues and schoolbook multiplication on
64-bit limbs. It also checks that the minimum is exactly 169. The
[labelled counts](replay_raw_four.log) match the [orbit sums](check_raw_four.log)
at every precision. These are counts of prefixes, not candidate integers.

## Induction

Prove the assertion about words at every N≥200. Given words at n+1,
truncate to n. By induction put −V_i=1+2x_i with 2^(n−32) dividing
each x_i. Thus 2^n divides every pair product x_i x_j. Expanding
∏(1+2x_i)≡1 modulo 2^(n+1) gives ∑x_i≡0 modulo 2^n and hence
∏(1+x_i)≡1 modulo 2^n. Now 1+x_i=−(V_i−1)/2. The shifted words
still start with four ones. Their marked prefixes map to old marked
prefixes by z ↦ 2z+1, a bijection modulo each test prime. They
therefore still satisfy omission. Applying the induction hypothesis
again gives 2^(n−31) dividing x_i, as required at n+1.

[Lean](RawFour.lean) checks local algebra, precision, prefix and
anchor lemmas. [Axiom output](RawFour.log). The enumeration and
the induction as a whole are separate written and computational work.

## Consequences for seed quotients

In [QuotientPaths](QuotientPaths.md) take 4|d and r odd, r≥3. For
Y(dr)/Y(d)=∏P_i one can now take **four** paths. Set
N=min(d,min_i(S_i−6)). When N≥200 each path ends in at least N−32
unit steps. With X=⌊(N−32)/2⌋ this gives the same divisibility

    lcm {q−1 : q≤X prime, ord_q(2)=q−1} | d(r−1).

Indeed if P_i is not 1 modulo q the consecutive vertices
1+2^(−j)(P_i−1), 0≤j≤N−32, include two multiples of q, impossible
by distinct bases. Multiply the resulting quotient congruence by
Y(d) and cancel 2^d. This finite consequence needs no density input.

Using the growth estimate and external inputs in QuotientPaths gives
min(d,min_i S_i) ≪ (log(dr))^1.793. If r≤d^C with C fixed and d
sufficiently large, N cannot equal d. Suppose also that the odd
integer B divides every P_i−1. Some anchor then exceeds B/2^206.
Indeed S_i<206 would suffice by P_i≤2^S_i x_i and P_i>B. Otherwise
N=S_i−6 at a minimiser, giving P_i≥1+B 2^(S_i−37).

Thus in the intact higher layers d=bp^(j−1), r=p, b≥4 a power of
two, j≥2 and p not dividing Y(b), at most four bases force a stop
above p^j/2^206 for large d. Here B=p^j by the order calculation
in QuotientPaths. With fixed b and bounded anchors and multiplier,
the count for distinct prime endpoints there increases to

    k ≥ τ(m)−1 + 3Ω(m) + Ω(m)−ω(m) − O_{b,T}(1).

Each higher index contributes one more endpoint, with the same
bounded exceptions. This still permits arbitrarily many endpoints.

## Reproduction

Compile both C++ sources with C++20 and optimisation, adding the
Boost include path for the first. Redirect standard output to the
corresponding logs and compare with

    awk '{print $1,$3}' check_raw_four.log | diff -u replay_raw_four.log -
