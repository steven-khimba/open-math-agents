# A uniform gap after deleting paths with odd composite payments

Use [the chain notation](Dynamic38.md) and direct the companion
arrows as in [Spine33](Spine33.md). A chain ending at p^e points
to the chain with head 2p−1 if present, in which case e≥2.
Call a head active here if (x+1)/2 is composite and has an odd
prime divisor. Delete every path starting at an active head.
The product of abundances of all remaining odd blocks is **less
than 1.993**, unconditionally.

## All repeated ends at Mersenne heads

A remaining path starts with x=2^t−1, t prime, or is a cycle.
At a Mersenne head a repeated end p^e requires h>0 since
a Mersenne number cannot be a proper prime power, by factoring
p^e+1 for odd e and reduction modulo eight for even e.

Then (p^e+1)/2 is a prime power, namely the previous block.
If e>1 is odd, this number is divisible by (p+1)/2>1 and
the odd integer F=(p^e+1)/(p+1). The common prime r must be
odd and divide p+1, so lifting gives ν_r(F)=ν_r(e). But
F>e for p≥3 and odd e≥3, impossible. Thus e is even.

Apply [László Szalay's classification, Theorem 2](https://real-d.mtak.hu/729/7/SzalayLaszlo_doktori_mu.pdf#page=45)
to

    (p^(e/2))² = 2^(t+h) − 2^(h+1) + 1.

The infinite nontrivial family requires t=h, excluded since at
step t the block would share the initial base. Thus the only
possibilities for (t,h,p^e) are

    (3,2,25), (5,2,121), (13,2,32761).

In particular this also gives an explicit replacement for the
Mersenne bound in [Unconditional36](Unconditional36.md).

## Enumeration and tail

The largest end base of a cycle is at most 100. Otherwise its
head would be strictly larger than its companion by the
[ordering lemma](Gaps32.md#ordering-the-companions), requiring
a still larger base in the cycle. Enumerate heads 2q−1 for all
odd primes q≤100. The [edge list](core39.log) records all pairs
(q,p) giving repeated ends p^e with p≤100. The only cycles are
loops at 3 and 7, with respective chains (5,9) and (13,25,49).

The [exact search](core39.py) allows both cycles and all initial
Mersenne exponents below 17. For every start follow X↦2X−1
until the first non-prime-power or repeated base. At each end
allow stopping and, for repeated ends, recursively allow a new
chain at the companion. Require distinct bases across all choices.
Every integer factored is below 2^64. A partial product at least
two can be discarded since the even block is still absent. The
largest retained product is 1073741824/538874105.

By the classification all larger exponents contribute single
chains with no companion. Their combined natural log abundance
is at most Σ_{t≥17} 2/(2^t−2) < 8/2^17. Multiplying the finite
maximum by 1/(1−8/2^17) gives less than 1.993 as claimed.

Consequently when a≥10, the paths starting at active heads
contribute more than 0.002 in natural log abundance, since
log(2/1.993)−2^(−10)>0.002.

## Exact classification with no active head

There are exactly four unitary perfect numbers with no active
head, namely 6, 60, 90 and 87360. Indeed for a≥9 the upper bound
1.993(1+2^(−9)) is below two. For 1≤a≤8 any Mersenne head has
t≤a+1 by the sum of binary valuations. The final loop of
[the search](core39.py) uses these exponents and the same two
possible cycles. It checks the full product with the binary
singleton by exact rational arithmetic. The four values in
[the output](core39.log) all occur. Every accepted list uses
powers of distinct bases so its product is a genuine solution.
