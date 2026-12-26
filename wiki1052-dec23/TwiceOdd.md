# Six prime paths when the exponent is twice an odd number

Let m be odd and positive. Suppose

    4^m + 1 = D ∏ P_i

where D is a positive integer and the P_i are endpoints of prime paths.
Each path starts at an odd positive anchor x_i, takes steps x ↦ 2^u x−1
with u≥1, and has only prime vertices after its anchor. An empty path
must have prime anchor. Count copies with multiplicity. Write

    T = max(1,D,all x_i),     U = 2^240 T.

**Result.** Each prime p>U dividing m needs at least seven endpoints
of order 4p for base 2. Thus with at most six paths we have m≤U²,
or equivalently a=2m≤2^481 T².

In the unitary perfect number application D is the part of 2^a+1
supplied directly to repeated odd primes. This result applies when every
simple root follows a single chain of simple primes and only its last
vertex may supply repeated primes. Its anchor is the odd part of that
last vertex plus one, meaning (v+1)/2^v₂(v+1). The total product
transferred to repeated primes bounds all anchors and D. With this
product bounded and at most six roots, a is bounded in this congruence
class and [the prefix bound](PowerPaths.md#2-a-spacing-alternative-without-abc)
then bounds n. Neither the transfer nor the shape of the forest is
controlled here in general.

## The two factors

For odd d put

    F(d) = 4^d+1 = S₋(d) S₊(d),     S±(d) = 2^d ± 2^((d+1)/2) + 1.

The two odd factors are coprime since their difference is a power of
two. For a prime p>5 exactly one contains 5, to exponent one by
(4^p+1)/5 ≡ p mod 5 from the alternating sum. Divide that factor by
5 and call the result H. Call the other factor R. All prime divisors
of HR have order 4p for 2 since the only alternative is order 4,
which forces 5. They are all 1 modulo 4p. Also F(p) divides F(m)
for p dividing m.

Write t=(p−1)/2 and h=t+1. Both 5H and R are of the form

    1 + 2^h (2^t ± 1).

The idea is to test the two factors separately. This avoids a search
on four or more paths at once. The starting points are the
[earlier four-path problem at five](../erdos1052-research/research/erdos1052/erdos1052-four-pure-at-five.md)
and [the signed-factor argument](../erdos1052-research/research/erdos1052/erdos1052-twice-prime-five-terminals.md).

## Why H needs at least four paths

Write S for the sum of step exponents on a path. Then P≤T 2^S.
For p>U none of HR can come from D and each endpoint in it has
S>242. Read the path backwards as in [FourThree](FourThree.md#1-the-obstruction-at-185-bits).
At precision N≤S−6 mark the bit positions j<N given by cumulative
reverse costs, including zero. The resulting integer V satisfies

    P ≡ −V mod 2^N,    P + (V mod 2^j) = 2^j y_j  at each marker j.

Here y_j is a prime vertex greater than 61, since P>2^(S−1) by the
step inequality in FourThree. Thus the marked prefixes V mod 2^j
omit at least one residue modulo every odd prime up to 61, namely
−P. Bits 0 and 1 are set because P≡1 modulo 4.

If H uses at most three paths, take N=225 and pad to three with
formal endpoints 1. Their all-ones words pass the same omission
test since the prefixes 2^j−1 miss −1 at each odd prime. As h≥225
and 5H≡1, the three words must satisfy

    5 V₁ V₂ V₃ + 1 ≡ 0 mod 2^225.

Two exhaustive searches find no such triple. At precision j starting
with j=2 and (3,3,3), the parity of the next three bits is bit j
of 5 V₁ V₂ V₃ + 1. A set bit removes the previous prefix residue
from each mask. Reject empty masks. The [first enumeration](check_scaled_five.cpp)
uses direct multiplication and retains one representative per
permutation by ordering new bits on tied words. The [second](replay_scaled_five.cpp)
keeps all labels, excludes the negated prefixes, and tracks
(5 V₁ V₂ V₃ + 1)/2^j starting at 34. Each bit added to a word
adds five times the product of the other two words to the carry
before halving. The 256 low bits suffice since each step loses at
most one bit of precision.

| Precision | Up to permutations | Labelled |
|---|---:|---:|
| 2 | 1 | 1 |
| 224 | 1 | 6 |
| 225 | 0 | 0 |
| All levels combined | 17,277,875 | 103,666,619 |

The [direct counts](check_scaled_five.log) and [labelled counts](replay_scaled_five.log)
agree at every precision after restoring permutations. This argument
only needs h≥225 and S≥231 on every path allocated to H.

## Why R needs at least three paths

First suppose R itself is a single endpoint. We use only p>√U in
this paragraph, so 2^(t−2)>T. The vertices

    x_j = 1 + 2^j (2^t ± 1),    j=h,h−1,…,1

are all forced primes since each exceeds T and the preceding vertex
is the odd part of x_j+1. For the plus sign the next two vertices
are 2^(t−1)+1 and 2^(t−2)+1. One is a multiple of 3 larger than 3.
For the minus sign put B=2^v₂(t). If t≥3B, x_(2B−1) is a larger
multiple of 2^B+1 by substituting 2^B≡−1. Otherwise t=B=2^v.
Primality of p=2^(v+1)+1 forces v+1 to be a power of two, so v is
odd. Then 3 divides t+1 and 7 properly divides x₁=2^(t+1)−1.
This is the pure-path case of the earlier signed-factor argument.

Now let R=P₁P₂ and p>U. Use precision N=min(h,S₁−6,S₂−6).
Then V₁V₂≡1 modulo 2^N. At eight bits, testing only the omissions
modulo 3 and 5 gives the following complete list of unordered
inverse pairs among words equal to 3 modulo 4.

    (63,191), (95,159), (127,127), (255,255).

See the [64-word check](check_raw_pair.py) and [output](raw_pair.log).
In particular both words end in at least four ones.

If one word first has a zero at L<N, the other has its first zero
there too, by inversion modulo 2^(L+1). Suppose L+4≤N. Write

    V_i = −1 + 2^L A_i,    A_i odd.

At marker L−1 the vertex is 1 modulo both 3 and 5. Indeed the
first four vertices in the unit-step run have residues
1+(P_i−1)/2^j for j=0,1,2,3. Since 2 generates the nonzero
residues for each of 3 and 5, only P_i≡1 avoids zero throughout.
The unit steps preserve this residue up to marker L−1.

The next gap g is at least two. If g=2 or 4, the next vertex is
−1 modulo 3. If g=3, it is −1 modulo 5. In each case any further
marker below N would give a vertex divisible by that prime. Hence
A_i modulo 16 is one of 1,3,5,9, according as there is no further
bit through L+3 or just the bit from g=2,3,4. The product congruence
forces A₁+A₂≡2^L A₁A₂≡0 modulo 16, impossible for this list.

Consequently 2^(N−3) divides both P_i−1, even if neither word has
a zero. As p also divides P_i−1, both endpoints exceed p 2^(N−3).
If N=S_i−6 this contradicts P_i≤T 2^S_i since p>512T.
If N=h it contradicts R<2^(2h). This proves the claimed three
paths and, together with H, the seven at order 4p.

## Composite m

Assume at most six endpoints and m>U². All prime divisors are ≤U,
so m has at least three prime factors counted with multiplicity.
Along any divisor chain d | e | m with e>d one has F(d) | F(e).
Each of the two coprime signs at e contributes a separate factor
to F(e)/F(d), of size at least

    S±(e)/F(d) > 2^(e−1) / 2^(2d+1) ≥ 2^(d−2),

since e≥3d. More explicitly divide each sign by its gcd with F(d).
When d>√U the two remaining factors both exceed T, so each needs
an endpoint copy. Copies are allocated to successive quotients with
multiplicity, even if a prime repeats.

If m has at least four prime factors, remove the three smallest with
multiplicity to get d≥m^(1/4)>√U. At d both signs exceed T. Restoring
the three factors one at a time gives at least 2+2+2+2 endpoints.

If m has exactly three, start with its largest prime p≥m^(1/3)>√U.
At p both H and R exceed T. At most one of them can receive any
factor from D, as two prime factors would cost more than (4p)²>T.
The one receiving none needs at least two endpoints. For R this was
proved above. For H a single endpoint would exceed 2^(p−4)>T 2^231
and the three-word obstruction would apply. Thus F(p) alone needs
at least three copies. Restoring the two other primes needs four
more. This contradiction proves the bound.

## Reproduction

Run in this directory with C++20 and Boost headers on the include path.

```sh
c++ -O3 -std=c++20 -I/opt/homebrew/include check_scaled_five.cpp -o /tmp/check_scaled_five
c++ -O3 -std=c++20 replay_scaled_five.cpp -o /tmp/replay_scaled_five
/tmp/check_scaled_five > check_scaled_five.log
/tmp/replay_scaled_five > replay_scaled_five.log
awk '{print $1,$3}' check_scaled_five.log | diff -u replay_scaled_five.log -
python3 check_raw_pair.py
```
