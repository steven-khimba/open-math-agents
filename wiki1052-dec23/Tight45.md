# A quadratic count for Mersenne heads with arbitrary continuations

Use binary logs and assume the [base-two Artin density input](ArtinForest.md#inputs-and-provenance).
We use only that the number of primes up to u at which two is a
primitive root is ≫ u/log u for large u. No abc or geometric input
is used.

In a unitary perfect number n with a=ν₂(n)≥2 let b count the
non-Mersenne heads of maximal odd chains and M the Mersenne heads.
Then

    log a ≪ b+1 + √((b+1)M).                                      (1)

There is no bound assumed on n/8^a. A whole chain with head 2^t−1
counts once in M, even when it contains many non-Mersenne blocks.

There is also a [tight-limit](OpenBoundary.md) version. Along a
sequence with a tending to infinity stabilise the presence of
each fixed odd full prime power by diagonal selection. Suppose
the product of the abundance ratios of the fixed odd blocks
is two. Write b(T), M(T) for the corresponding counts of fixed
heads x with x+1≤2^T. If b(T)=O(log T) for all large T then

    log T ≪ b(T)+1 + √((b(T)+1)M(T)).                             (2)

In particular, if there are finitely many fixed active heads and
only finitely many primes that eventually have at least two
suppliers, then **M(T) ≫ (log T)²**. The second supplier can vary
and we include primes whose exponents diverge. Indeed a head
is active when (x+1)/2 is composite with an odd factor. Every
other non-Mersenne head is 2r−1 for an odd prime r. It supplies
one copy of r, and r cannot be simple since then it would be the
preceding block. Thus r has another supplier, possibly the binary block, and
different such heads give different primes. The same comparison
applies to b in (1).

The argument extends the [scale lemma](ScaleDensity.md) to
the positive geometric expansions of telescoped chain ratios.
The size of their coefficients matters in the integer shift
argument. We control it by the [index divisibility](Mass39.md)
at Mersenne heads.

## Chain ratios and lengths

Unitary perfection means that the product of X+1 over all full
prime-power blocks X of n is 2n. Partition the odd blocks into
[maximal chains of lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md)
under X ↦ 2X−1. For a chain with head x and h steps put

    z=log(x+1)−1,       y=1+2^h(x−1),       C=2^(h+1)−1.

The product of 1+1/X over its blocks telescopes to

    2^h(x+1)/y = (1−C 2^(−z−1−h))^(−1).

The loss in the reciprocal ratio is at most 2^(−z). We have
z≥1 and uniformly h≪z. Indeed for any odd prime ℓ≤h/2 with
two primitive modulo ℓ, if ℓ does not divide x−1 then at least
two of 1+2^j(x−1), 0≤j≤h, vanish modulo ℓ. This would repeat
a prime base. Thus all these primes divide x−1. Their product
has log ≫ h for large h by the density input, discarding primes
below √h.

At a Mersenne head x=2^t−1 the full block is prime. An even
proper power would be 1 modulo eight and an odd proper power
would give a nontrivial odd factor of x+1 by factorisation.
Also t is prime by geometric factorisation. Here z=t−1 is an
integer and h<t since the term at index t would repeat the base
of x. More importantly

    h+1 ≪ √z.                                                      (3)

Indeed every ℓ above has ℓ−1 dividing t−1, since ℓ divides
2(2^(t−1)−1). Hence h/log h ≪ τ(z) ≪ z^(1/4) for large h.
The last estimate follows by multiplying e+1≤p^(e/4) for primes
p≥16 and using a fixed constant for each smaller prime over all
exponents e. This proves (3).

These bounds also apply to fixed chains in the limit. In fact
each chain starting at a fixed head stabilises in its entirety,
since its length has a fixed bound. Whether a fixed block is a
head is settled by its unique possible predecessor, and following
predecessors strictly decreases the blocks. Thus the fixed blocks
are partitioned by these finite chains.

## Prefixes

For (1) use a final cutoff Z=a/2. For (2) use Z=T/2 with T
large. Process the chains with z<Z in increasing z, starting
from U/V=1/2 and multiplying by their ratios with no cancellation.
With the next z equal to the cutoff if all these chains are
processed, at every such prefix we have

    0 < 1−U/V ≤ K 2^(−z).                                         (4)

In the finite case the omitted binary block ensures strictness.
The total omitted loss is at most the sum of the individual
losses, and K=b+4 suffices by summing the geometric tail over
distinct Mersenne indices and adding 2^(−a) for the binary block.

In the limit a finite set of fixed blocks cannot attain two,
since they eventually occur together and the even block is
still absent. Tightness gives (4) by the same tail calculation.
For non-Mersenne heads in [z+j,z+j+1) in the log variable,
j≥0 integral, the count is O(log(3+z+j)) by hypothesis.
Summing against 2^(−z−j) allows K=O(log(3+T)), taken at least
one and common to all these prefixes. This uses the growth
hypothesis also beyond T.

Keep this K throughout and set

    J=ceil(log U)+ceil(log(2K))+2.

We always have z≤J, since the integer gap V−U≥1 in (4) gives
this for V≤2U and the deficit exceeds 1/2 otherwise. Processing
one non-Mersenne head increases log J by O(1), since its numerator
satisfies log(2^h(x+1))=z+1+h=O(z).

## A run of Mersenne heads

Fix the starting U₀,V₀,J of a nonempty consecutive run of l
Mersenne heads. Let d be an integer above a sufficiently large
absolute constant, B=J 2^d, λ=d/B. Suppose B is at most the last
z in the run. Taking exactly the entries z_i<B in the run gives

    0 < 1−W/V₀ ≤ K 2^(−B),
    W=U₀ ∏_{z_i<B} (1−C_i 2^(−t_i−h_i))^(−1),                    (5)

by (4). Put f(x)=x for 0<x<1 and f(x)=2^(−x) for x≥1. We claim

    Σ_{z_i<B} f(λ z_i) ≥ d/128.                                    (6)

Suppose otherwise. Absorb the entries with λ z_i<1 by multiplying
U₀,V₀ by their numerators and denominators respectively. Write
U,V for the results and W' for U times the remaining product.
Then (5) holds for W',V. Since t_i+h_i≤3z_i, we have

    log U ≤ J+3B/128,       U=2^s H with H odd,       log H≤J.

The last inequality uses that the absorbed numerators are powers
of two. For the remaining entries indexed by i, expand W' as

    U Σ_v (∏ C_i^v_i) 2^(−Σ v_i(t_i+h_i)),

over nonnegative integer vectors v. Each summand after removing
U is at most 2^(−v·z). Since −log(1−x)≤2x for 0≤x≤1/2,

    Σ_v 2^(−λ v·z) ≤ 2^(d/64).

Thus at most 2^(17d/64) vectors have v·z≤B/4. Each such vector
has Σ v_i≤d/4 since λ z_i≥1. By (3), for some absolute c,

    log(H ∏ C_i^v_i) ≤ J+c d √B.

For an integer shift 0≤j≤B/8 forbid, for each such vector,

    0 < Σ v_i(t_i+h_i)−s−j ≤ J+c d √B+d+3.

There is a permitted shift. The number forbidden divided by B
is at most

    2^(17d/64) (J+c d √B+d+4)/B = o(1)

uniformly for J≥1 as d grows. With this shift each of these
terms in 2^j W' is integral or at most 2^(−d−3), so the small
nonintegral terms sum to less than 1/8. All terms with v·z>B/4
together cost at most

    2^(J+3B/128+B/8−(1−λ)B/4+d/64) < 1/8

for sufficiently large d. Thus 2^j W' is an integer plus a
remainder in [0,1/4). It is strictly below the integer 2^j V.
But (5) gives V≤2W' and W'≤U 2^(d/64), so

    0 < 2^j(V−W') ≤ 2^(1+log K+B/8+J+3B/128+d/64−B) < 1/2.

This contradiction proves (6).

## Summing and iterating

For a fixed z_i the arguments d z_i/(J 2^d) shrink by a factor
at most 2/3 at each step from d≥3. Below one the sum of f over
these arguments is at most three. At or above one use f(x)≤1/x
and sum backwards for at most another three. Summing (6) up to
floor(log(z_last/J)), and allowing the bounded initial range,
gives

    z_last ≤ J 2^O(1+√l).

Across this run J increases by at most 3l z_last+1. Hence log J
increases by O(1+√l). With b' non-Mersenne heads and M' Mersenne
heads processed, there are at most b'+1 runs. Cauchy–Schwarz
and the final Z≤J give

    log Z ≤ log J_initial + O(b'+1+√((b'+1)M')).

Initially J=ceil(log(2K))+2. In (1) its log is O(b+1).
In (2) its log is o(log T), and b'≤b(T), M'≤M(T).
This proves both bounds. The argument permits many fixed split
primes, many active heads or a sufficiently dense sequence of
Mersenne primes. It does not exclude tight abundance.
