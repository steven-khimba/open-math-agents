# Two non-Mersenne heads must grow when the binary exponent has large two-part

Let n be unitary perfect, a=ν₂(n) and v=ν₂(a). Use the
[maximal odd chains of lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
A Mersenne head is a chain head of the form 2^t−1. Other heads
include both active heads and free heads 2r−1 with r an odd prime.

**Claim under the [base-two Artin density input](ArtinForest.md#inputs-and-provenance).**
For every fixed bound B, when v is sufficiently large in terms
of B there are at least two distinct non-Mersenne heads greater
than B. In particular this applies when a tends to infinity
through powers of two. There is no bound on n/8^a and no abc
or geometric input.

The key is a congruence for a product of ends of long Mersenne
chains. It transfers each fixed prime in one moving payment to
an entire divisor of the form 2^d+1 in the same payment. We use
the uniformity in d of [Mass39](Mass39.md) twice. All logs below
are binary.

## Transferring the Artin input to a fixed odd progression

We need a prime ℓ≡1 modulo m with two primitive, for each fixed
odd positive m. Here are details deriving this from the ordinary
density, without assuming uniform estimates in progressions.

For a prime r let K_r be the splitting field of X^r−2 over the
rationals. Away from the finitely many ramified primes, an odd
prime ℓ splits completely in K_r exactly when r divides ℓ−1
and two is an rth power modulo ℓ. Thus the primes at which two
is primitive pass the finite test of avoiding complete splitting
in all K_r for r≤z, apart from finitely many primes.

For squarefree j the compositum of the K_r for r dividing j
and the cyclotomic field of conductor m is

    Q(ζ_lcm(j,m), 2^(1/j)).

Indeed the integers j/r for r dividing j have gcd one when j>1,
so the positive radicals generate the indicated radical. The
degree is j φ(lcm(j,m)). The cyclotomic field has odd conductor
after dropping a possible single factor two. Hence two is
unramified there, and X^j−2 is Eisenstein at any prime above two.

By the [Chebotarev density theorem](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=149)
for these fixed finite Galois extensions and inclusion-exclusion,
the finite test restricted to ℓ≡1 modulo m has density among all
primes

    δ_m(z) = 1/φ(m) · ∏_{r≤z, r|m} (1−1/r)
                     · ∏_{r≤z, r∤m} (1−1/(r(r−1))).

Here the progression means complete splitting in the cyclotomic
field of conductor m. For m=1 the density tends to Artin's
constant 𝔄. By the assumed density 𝔄 for two, the set passing the
finite test without being primitive has density δ_1(z)−𝔄.
Its intersection with any progression has upper density at most
this. Consequently the desired lower density is at least

    δ_m(z) − (δ_1(z)−𝔄),

positive for sufficiently large fixed z since δ_m(z) has a positive
limit. One can equivalently use Dirichlet densities throughout
this paragraph, since the assumed ordinary density implies the
same Dirichlet density.

## Long Mersenne chains tend to one at every fixed odd modulus

A chain of h steps from x has distinct prime bases and blocks
1+2^j(x−1) for 0≤j≤h. Suppose x=2^t−1. We claim that for any
fixed positive integer m,

    m | t−1    whenever h is sufficiently large in terms of m.      (1)

For odd m take ℓ as above. If ℓ does not divide x−1, then two
indices in the chain give multiples of ℓ as soon as h≥2ℓ,
by periodicity and primitivity. This repeats a prime base.
Thus ℓ divides x−1=2(2^(t−1)−1), giving ℓ−1 | t−1.

For the two-part suppose j=ν₂(t−1) is bounded. Take any prime
ℓ dividing 2^(2^j)+1. Modulo ℓ we have 2^(t−1)≡−1 and x−1≡−4.
The chain therefore hits zero whenever the block index plus
two is a multiple of 2^(j+1). For long enough chains this again
repeats a base, uniformly for bounded j. This proves (1).

In particular, for any fixed odd N>1 apply (1) with m=ord_N(2).
Every block of every sufficiently long Mersenne chain is then
one modulo N. Any product of their ends is also one modulo N,
regardless of the number of such chains.

## The exceptional chain and its fixed payments

Suppose there is a sequence with v tending to infinity and at
most one non-Mersenne head above B. Write Y=2^a+1. Telescoping
the unitary identity gives

    Y ∏_{heads x} oddpart(x+1) = ∏_{chains} y,                     (2)

where y is the last full block of its chain. End bases are
distinct. A bounded head has bounded end, since the block at
index ord_x(2) would be divisible by the head and repeat its
prime base. Thus all non-Mersenne heads at most B together have
bounded product of ends and bounded product of successors.

Write P for the product of the Mersenne chain ends. We use the
following consequence of [Mass39](Mass39.md) uniformly in n,

    log gcd(P,2^d+1) = o(d)    as d tends to infinity.              (3)

Every prime q dividing Y has order of two with two-part 2^(v+1),
so q≥2^(v+1)+1. By (2) and (3) at d=a there must be a remaining
chain with head x>B and end y=q^e, with q dividing Y. Both x
and q tend to infinity. Denote the number of steps by h.

Pass to a diagonal subsequence stabilising the occurrence of
each fixed head and its chain, possible by the bounded-end
observation. Infinitely many fixed Mersenne heads must occur.
Indeed a chain with head z contributes

    2^h(z+1)/(1+2^h(z−1)) < (z+1)/(z−1)

to the product of abundance ratios, using its own length h.
The log contributions of Mersenne heads 2^t−1 have a uniform
summable majorant O(2^(−t)). The exceptional chain and binary
block have ratios tending to one. Thus the fixed chains have
abundance product two. A finite set attaining two is impossible
since it eventually occurs together with the binary block.

It follows that there are infinitely many distinct fixed end
primes p each dividing x+1 eventually, with a threshold depending
on p. Indeed the fixed end bases are distinct, none divides Y
eventually, and only boundedly many can be paid by the heads
at most B. All other Mersenne heads have no odd output in (2).

Choose one such p. Since x≡−1 modulo p, the term at index
ord_p(2)−1 is divisible by p. This would conflict with its
fixed end in a different chain. Hence h is bounded. Now q
cannot divide x+1 for large sequence indices, since it would
divide 2^(h+1)−1 by y=1+2^h(x−1). No other odd head can pay q
either. Thus (2) gives

    y=q^ν_q(Y),          D=Y/y ∈ Z.

## Recovering whole binary divisors

All prime factors of D come from Mersenne ends. They tend to
infinity uniformly since they divide Y. By the [classification
of repeated Mersenne ends](Core39.md#all-repeated-ends-at-mersenne-heads)
these ends are simple for large sequence indices. Thus D is a
product of entire Mersenne ends. A contributing chain of length
s from 2^t−1 has end r with ν₂(r−1)=s+1. As r divides Y we have
2^(v+1) | r−1, so s≥v. The congruence from (1) therefore gives

    D ≡ 1 mod N eventually for every fixed odd N>1.                 (4)

Using yD=Y and the chain identity, for each such N we obtain

    (x+1)/2 = 1+(y−1)/2^(h+1) ≡ 1+2^(a−h−1) mod N                 (5)

eventually. The exponent is positive eventually. No simultaneous
threshold over all N is used.

For any of the infinitely many fixed primes p paid by x, take
N=p in (5). The order of two modulo p is even, say 2d, and
a−h−1 is an odd multiple of d eventually. Now take the second
**fixed** modulus N=2^d+1 in (5). We obtain

    2^d+1 | (x+1)/2    eventually.

By (2) this entire odd number divides the product of ends.
The exceptional end q^e is coprime to this fixed number eventually,
and the product of ends at the bounded non-Mersenne heads is
bounded by a constant depending only on B. Hence

    d ≤ O_B(1) + log gcd(P,2^d+1).

The indices d are unbounded since a bounded list of integers
2^d+1 has only finitely many prime divisors. Choosing d large
and then a sufficiently late sequence index contradicts the
uniform estimate (3). This proves the claim. It leaves open
several moving non-Mersenne heads and bounded two-parts of a.
