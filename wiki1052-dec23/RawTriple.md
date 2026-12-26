# Three factors close to one modulo a power of two

A prime path starts at any positive odd anchor x. Each step sends y
to 2^u y−1, u≥1, and all values after the anchor are prime. The
endpoint P must be prime even if there are no steps. Write S for the
sum of the u. Paths may overlap. The following strengthens the
[inverse pair test](TwiceOdd.md#why-r-needs-at-least-three-paths).

**Triple lemma.** Let 1≤k≤3 and take k prime paths with endpoints
P_i not congruent to 7 modulo 8. If N≥236, each S_i≥N+6, and

    ∏ P_i ≡ 1 mod 2^N,

then **every** P_i is 1 modulo 2^(N−11). In particular the top
N−12 steps of every path have size one. This includes all prime
endpoints dividing a common 2^a+1, since at a prime 7 modulo 8
the order of 2 is odd.

## Reduction to three binary words

As in [FourThree](FourThree.md#1-the-obstruction-at-185-bits), encode
each endpoint by V=−P mod 2^N, using the representative in [0,2^N).
Its set bits are precisely the reverse cumulative costs j<N, including
zero. At every such marker, P+(V mod 2^j)=2^j y_j for the prime at
that step. The first prime above the anchor has excess above 1 at least
2^(u−1). Every subsequent step multiplies that excess by at least 2^u.
Thus y_j>2^(S−j−1)≥64. For every odd prime q≤61 the marked prefixes
V mod 2^j omit −P modulo q. Call this the omission test.

If P≡3 mod 4 its last step costs two since P is not 7 mod 8.
The prime at marker 2 is then 2 modulo 3 since both it and P avoid
3. The next marker would have prime value divisible by 3. Thus
V=5. The number of these endpoints is even. Pad with formal endpoints
1 to get three factors. Their all-ones words pass the omission test
because 2^j−1 never equals −1 modulo an odd prime. With two words 5
the third is −1/25≡87 modulo 128. Its marked prefixes at positions
0,1,6 already cover 0,1,2 modulo 3. This leaves only triples whose
words all start with bits 0 and 1 set.

## Finite base case

For three N-bit words A,B,C equal to 3 modulo 4 passing the omission
test and satisfying ABC≡−1 modulo 2^N, the following holds at N=236.

    A ≡ B ≡ C ≡ −1 mod 2^225.                                  (1)

Two enumerations check this. At precision j extend by one bit per word.
The new bits must sum modulo two to bit j of ABC+1, since all three
words are odd. A new marker removes the old prefix residue for each
test prime. Reject the extension if no residue remains at any prime.
All three words start at 3 with 0 and 1 already removed.

The [direct search](check_raw_triple.cpp) multiplies the words modulo
2^512 and orders bits on tied prefixes to retain one representative
per permutation. The [labelled replay](replay_raw_triple.cpp) uses
all labels. It removes negated prefixes and tracks (ABC+1)/2^j,
initially 7. Adding bit j to A adds BC to this carry, and analogously
for B,C using already updated factors. Then halve. Only 236 bits of
precision are needed in the initial carry and 256 are kept. Both
programs check (1) on every surviving triple.

| Precision | Up to permutations | Labelled |
|---:|---:|---:|
| 2 | 1 | 1 |
| 235 | 44 | 235 |
| 236 | 43 | 229 |
| Total across levels | 27,269,758 | 163,611,610 |

[Direct counts](check_raw_triple.log) and [labelled counts](replay_raw_triple.log)
agree at every precision after restoring permutations. This is a finite
computer-assisted step. A separate local Lean check covers the algebra below.

## Passing to all higher precisions

Induct on N for the statement about words with 225 replaced by N−11.
Suppose it holds at n≥236. Take a triple at n+1 and truncate to n.
With endpoints P_i=−V_i as integers, induction gives P_i=1+2x_i
with 2^(n−12) dividing each x_i. Thus x_i x_j is zero modulo 2^n.
Consequently

    2 (∏(1+x_i)−1) ≡ ∏(1+2x_i)−1 ≡ 0 mod 2^(n+1).

Deleting the low bit from every word gives (V_i−1)/2=−(1+x_i).
These n-bit words still start with two ones. A marked prefix z in a
shortened word came from 2z+1 in the old word. This map permutes
residues modulo every test prime, so the omission test persists.
Apply induction a second time to obtain 2^(n−11) dividing each x_i.
This proves the assertion at n+1. Finally, 2^(N−11) dividing P−1
forces markers in positions 0 through N−12, as claimed.

The same word proof works on full odd prime powers with distinct
bases along each path if all inspected bases exceed 61 and each
endpoint avoids 7 modulo 8. In that case the omission test follows
from the bases directly and one needs only S_i≥N. An odd power
of a seed prime cannot be 7 modulo 8, and an even power is 1.

## Seven paths when a is twice an odd number

Under the [hypotheses of TwiceOdd](TwiceOdd.md), write
4^m+1=D ∏P_i for odd m, with T bounding D and all anchors, U=2^240 T.
Every prime p>U dividing m now requires **at least eight** endpoint
copies of order 4p. With at most seven paths we have m≤U², so

    a=2m ≤ 2^481 T².                                             (2)

Use F(d)=4^d+1 and S±(d)=1+2^d±2^((d+1)/2). At p>U remove the
single 5 from the sign containing it, calling the quotient H and
the opposite sign R. Each prime of HR is 1 modulo 4p, exceeds D,
and has path cost S>242 by P≤T 2^S. The [scaled search](TwiceOdd.md#why-h-needs-at-least-four-paths)
requires at least four endpoints in H. Suppose R uses at most three.
Put h=(p+1)/2 and N=min(h,min_i(S_i−6)) on R. Then N≥236 and
R≡1 modulo 2^N. Every endpoint in R is at least 1+p 2^(N−11).
If N=S_i−6 this contradicts P_i≤T 2^S_i since p>2^17 T. If N=h
and there are at least two endpoints, their product exceeds 2^(2h)>R.
The one-endpoint case is excluded by the [single-sign proof](TwiceOdd.md#why-r-needs-at-least-three-paths).
This proves the eight-copy assertion.

Suppose m>U² and all prime factors are at most U. With four or
more prime factors counted with multiplicity, the [existing sign
count](TwiceOdd.md#composite-m) already gives eight endpoints.
Otherwise m=pqr with p≥q≥r primes, p,q>√U. At p and also at q
the same existing count gives at least three endpoint copies in
F(p)/5 and F(q)/5 respectively. At most one sign can take a factor
from D, the other needs at least two, and each sign after removing
5 exceeds T.

If p≠q the two quotients are coprime. Each of the two signs at pq
still exceeds T after removing its gcd with F(p)F(q), since the
remainder is greater than 2^(pq−2p−2q−3). This gives at least eight.

If p=q, all prime factors of F(p²)/F(p) have order 4p². Indeed 5
has valuation one in both factors and the valuation of any prime of
order 4p is unchanged by lifting since it exceeds p. Thus no prime
of this quotient divides D. Each sign at p² contains a different
whole sign at p. To see it set z=2^p and w=2^((p+1)/2). Modulo F(p)
we have z²=−1 and the signs at p² reduce to

    1+z^p ± w z^((p−1)/2).

For p≡1 mod 4 these are the two signs at p in some order. For
p≡3 mod 4 they are the two signs multiplied by −z, in some order.
Hence each sign ratio has exact valuation h=(p+1)/2 on subtracting
1. If there are only two endpoints in F(p²)/F(p), one equals each
ratio. Apply the triple lemma with N=min(2p,min_i(S_i−6)). Again
N≥236 as p²>U. Now p² divides P_i−1 so the case N=S_i−6 is
impossible as before. But 2p−11>h, contradicting the exact valuation
of each ratio. We have at least three endpoints here. Restoring r
from p² to p²r adds at least two by the sign count, totalling eight.

## Reproduction

Run in this directory with Boost headers available.

```sh
clang++ -O3 -std=c++20 -I/opt/homebrew/include check_raw_triple.cpp -o /tmp/check_raw_triple
clang++ -O3 -std=c++20 replay_raw_triple.cpp -o /tmp/replay_raw_triple
/tmp/check_raw_triple > check_raw_triple.log
/tmp/replay_raw_triple > replay_raw_triple.log
awk '{print $1,$3}' check_raw_triple.log | diff -u replay_raw_triple.log -
```

[Lean](RawTriple.lean) checks local algebra including division of
the product congruence and the order implication in [the application
to arbitrary quotients](QuotientPaths.md). [Report](RawTriple.log).
The enumerations, number theory and assembly remain outside Lean.
