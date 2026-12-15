# Subexponential growth for runs of simple Mersenne primes

Let a=v₂(n)>0 for a unitary perfect n. Among odd full powers below
2^a, designate b arbitrary exceptions. Let m count the remaining
rows, called regular here, and let E be the ceiling of the base-two
log of the product of the odd parts of their successors. Then

    log₂ a ≤ log₂(1+E) + O(b+1 + √((b+1)m log₂(2+m/(b+1)))).

In particular take all simple Mersenne primes as regular and all
other rows as exceptions. Then E=0 and for fixed b one needs

    m ≫_b (log a)² / log log a

as a increases. This improves the [Fibonacci bound](erdos1052-h2-fibonacci-cuts-2026-12-13.md)
in this regime. It does not bound m. The argument works with any
odd successor parts, with a penalty for their total size.

## Prefix and terminal convention

Use base-two logs. Assume a≥6. Process odd full powers x in increasing
order until the next z=log(x+1) reaches a/2, using the binary power
as a final sentinel. Truncate that last z to a/2 and stop before
adding its row. At each prefix write U=∏(x+1), V=2∏x. Then

    0 < 1−U/V ≤ K 2^(−z),     K=b+m+2.

Indeed the omitted factors in the reciprocal abundance product
contribute at most their summed reciprocals 1/(x+1). The odd rows
above the binary power contribute at most (a+1)2^(−a)≤2^(−a/2)
by the sum of dyadic costs. This also proves z≤log U+log(2K)
since V is an integer greater than U. Put L=ceil(log(2K))+2.

## A block estimate

Fix an integer r≥1. Consider a run of consecutive regular rows,
starting with numerator U₀. Split the run into blocks of at most
r rows. For the entire run set

    J = ceil(log U₀)+E+L,    T = 2^(12r) J.

For a block starting at numerator U₁ put
B=max(T,ceil(log U₁)+L). We claim each z in the block is at most
4B. This is automatic for rows with z≤B/r. For any other row in
the block, include all preceding block rows of size z≤B/r in
the starting fraction, calling the resulting products U,V.
Thus log U≤2B. Write U=2^S H with H odd, so log H≤J since
all additions since the start of the run are regular.

Let the remaining preceding block rows have successors
D_i 2^t_i with D_i odd, z_i=log(D_i 2^t_i)>B/r. There are at most
r of them. Set Q=(∏ D_i)^(5r), so log Q≤5rJ. At the prefix just
before the row under consideration, the shortfall is (V−W)/V where

    W = U ∏ (1−2^(−z_i))^(−1) = U Σ_v 2^(−v·z),

the sum being over nonnegative integer vectors. In particular W<V.

We find an integer shift 0≤j≤B for which Q 2^j W is an integer
plus a nonnegative tail less than 1/2. For vectors with |v|₁≤5r,
terms with v·t≤S+j become integers since Q clears the odd
denominators. For each such vector forbid shifts satisfying

    0 < v·t−S−j ≤ (5r+1)J+6r+3.

There are at most binom(6r,r)≤2^(6r) vectors by stars and bars,
so fewer than B+1 shifts are forbidden, since
(5r+1)J+6r+3 ≤ (11r+4)J < 2^(6r)J. At any remaining shift the
small-degree nonintegral tail is at most 1/8 by log(QH)≤(5r+1)J.
For larger degrees v·z>5B. Their scaled sum is bounded by

    Q 2^j U 2^(−4B) ∏ (1−2^(−z_i/5))^(−1)
    ≤ 2^(5rJ−B+r) < 1/8,

since z_i≥5. This proves the shift claim even for an empty list.

As Q 2^j V is an integer strictly above the shifted sum, V−W is
at least 1/(2Q 2^j). If V>2W then z≤log(2K). Otherwise
V≤2W≤2^(1+2B+r), using z_i≥1. Consequently

    z ≤ log(2K)+log Q+j+log V ≤ 4B.

## Iteration

The next block's B is at most (1+4r)B, because log U grows
by the sum of z in the block. The quantity ceil(log U)+E+L
therefore grows across a run of length l by a factor at most
2 · 2^(12r) (1+4r)^ceil(l/r). Across each exception it at most
doubles by the elementary prefix bound. The terminal z=a/2
is bounded by the final quantity. Thus

    a ≤ 2 (E+L) 2^b 2^((12r+1)(b+1)) (1+4r)^(m/r+b+1).

Choose r=ceil(√(w log(2+w))) or 1 if larger is needed to ensure
r≥1, with w=m/(b+1). Taking logs gives the stated result, since
log L=O(1+log(b+1)+log(2+w)). No bound on a largest Mersenne
prime or assumption on their density is used.
