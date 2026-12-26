# Large divisor levels force distinct active heads

Write a=ν₂(n), u=oddpart(a), Y=2^a+1 and use binary logs.
Define E=max(0,log n−3a), W=E+√(a/log a). Use maximal chains
X↦2X−1 as in [Core39](Core39.md), following
[lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
A chain head x is active when (x+1)/2 is composite with an odd factor.
Let b count active heads.

**Without Artin, abc or a bound on b**, for every sufficiently
large a and every d|a with a/d odd, all but at most

    O(W + d/log d)

bits of Φ_{2d}(2) for d≥3 are supplied to chain ends with
active heads and base of order index d (meaning ord_p(2)=2d).
The W cost is shared across all levels. In particular

    E=o(√a/log log a)  implies  b ≥ ⌈τ(u)/2⌉                      (1)

eventually, and each required head belongs to a different
chain with a seed as its end base. More precisely every eligible
d≥√a works in (1). This cutoff can be reduced
to any diverging scale D with W log log D=o(D).
This does not require the odd part to grow. For bounded u
the count can be small.

## Charging the nonactive ends

Put U=n/(2^a Y), P={p prime : p|U}, R=U/rad U.
For p in P put X_p=p^ν_p(n), j_p=ν₂(X_p+1), c_p=(p+1)/2^j_p.
The elementary [Tall41 accounting](Tall41.md#more-precise-coefficient-costs)
gives

    |P| + Σ_P log c_p + log R ≪ W.                               (2)

In particular the U-parts of all blocks X_p with p in P and
j_p≤2 have total log O(W). Indeed log p≤2+log c_p and the copies
in U after the first cost at most log R. If p also divides Y,
there can be extra copies in X_p from Y, so **only the U-part**
is controlled by this reasoning. For the use below, a full
block with a follower divides U in its entirety, since the
follower's successor is twice the block. We only invoke the
full-block estimate for these blocks.

First take free heads x=2r−1 with r an odd prime. That prime
divides U, and r cannot itself be a full block since it would
precede x. If r divides Y then j_r≤2 by the order of two,
so log r≤2+log c_r. Otherwise r² divides U and log r is
charged to log R. Each r occurs once. This pays for all
singleton free chains.

On every chain the block after the head is 1 mod 4, since
the head is odd. Thus every penultimate block on a chain of
length at least two steps has j=1. The same holds for
penultimate blocks of one-step chains starting at free heads,
since 2r−1 is 1 mod 4. All these blocks have followers so
their full log is controlled by (2). The end has log at most
one bit more, costing O(W) in total. This part also bounds
the active chains of at least two steps.

It remains to consider heads 2^t−1, necessarily prime with
t prime by the usual factorisation and square test. A singleton
can divide Y only at 3. At one step the end p=2^(t+1)−3
is prime, since it is 5 mod 8 and an odd proper power would
make (p+1)/2 composite. Hence any binary contribution has
multiplicity one. For fixed order 2d each such p has
log p ≪ √d by the [one-step estimate](Mass39.md#a-sparse-congruence-and-an-index-progression):
among multiples of t+1 modulo 2d find 1≤j≤⌈√d⌉ and a signed
remainder r with |r|≤2√d. Then 3^j≡2^r mod p yields a
nonzero integer multiple of p after clearing powers of two.
Thus t≪√d. The prime counting upper bound gives O(√d/log d)
possible t, costing O(d/log d) bits. These ends require
ν₂(d)=1 by the quadratic character of two.

## Divisor count

As in [SeedLayers](SeedLayers.md#every-large-layer-requires-a-kept-seed),
Φ_{2d}(2) has log φ(2d)+O(1). Its primes of order other
than 2d cost O(log d) by lifting. Each prime dividing Y
is a chain end base, since a block with a follower already
receives its entire power from that follower. The estimates
above leave (1−o(1))φ(2d) bits on active chains uniformly
for eligible d≥√a under (1), by φ(2d)≫d/log log(3d).
No two different levels can use the same end at exact order.
At least half the indices have d≥√a by pairing 2^ν₂(a) v
with 2^ν₂(a) u/v over v|u. This proves (1).

More generally the number of eligible d≥D lacking an active
end of exact order is O(W log log(3D)/D) for large D by
summing only the shared costs. In particular in the stated
size range, bounded b forces τ(u)≤2b. If a has odd part
a prime power l^j then j≤2b−1.
