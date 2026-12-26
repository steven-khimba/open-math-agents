# Fixed support for the largest head gives finiteness through six paths

Fix a finite set S of odd primes. There are only finitely many unitary
perfect numbers with at most six canonical pure paths for which the
odd part of the successor of the largest head is supported on S.

In particular the largest odd prime paid by the largest head must
tend to infinity on any infinite sequence of distinct examples. This
does not exclude families with varying support. The argument uses
the reductions and finite checks in [SixSmooth](SixSmooth.md) and
[SmoothPrime](SmoothPrime.md).

## Shorter route through the first reduction

Only the count of growing bases from SixSmooth is needed here.
For that count one may bypass the S-unit gcd estimate, the later
primality argument and the exponential sum bound. The only two
uses of log P=o(ℓ) in obtaining the count are to rule out P as
the sole growing top on the first factor L or on one of the two
signed factors when b=2.

In either singleton case we would have, with fixed A,V from
P=AC−V and with fixed odd E,

    E A C − 2^w = 1+E V                 (w=bℓ, E=2^b+1),
    E A C − 2^w = 1+E V ± 2^((w+1)/2)  (w=ℓ, E=1 or 5).

The right side is eventually nonzero of size O(2^(w/2)).
Thus 0<|EAC/2^w−1|≪2^(−w/2). The rational on the left before
subtracting one has fixed prime support and all exponents O(w).
[Matveev’s bound](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
gives a lower bound w^(−O(1)), impossible. The remaining
finite reductions in SixSmooth need only k≥2, the exclusion at
b=2 and the fixed-base ledger. This proves the required input
independently of the supplementary size estimates there.

## Fixed recipients

Suppose an infinite sequence exists. After extraction we have six
paths. Write F=2^b+1 with b the power of two exactly dividing the
binary exponent. By SmoothPrime, b≥32 and F is composite. It cannot
be a prime power by the difference-of-powers argument of
[SixBounded](SixBounded.md). There are four fixed top bases.
They include every prime of F, and a Mersenne prime r≥7 whose
exponent tends to infinity. This prime does not divide F. The
five smaller heads are bounded by 2^52 and pay only fixed top
bases. Their paths have combined abundance tending to two. Their
odd payments involve at least two distinct primes by
[FivePureFiniteness](FivePureFiniteness.md).

Each prime p dividing F satisfies 4b | p−1, by the order of 2 and
its quadratic character. There are either two or three such primes.

## Three primes in F

In this case all payments of the five smaller heads use r or these
three primes. The [SixSmooth ledger](check_six_smooth.py) records
the largest cutoff at prefixes with a vacant head slot. That cutoff
bounds the first head paying outside the allowed set. For r alone,
or for r and one Fermat divisor already paid, the
[previous bounds](six_smooth.log) imply the first Fermat divisor is
at most 56,314,957 and the second at most 111,200,262. These bounds
also cover simultaneous first payments. The search there allows
an extra Mersenne prime, which can be ignored.

The previous scan through 112,000,000 lists all primes of F up
to that bound, grouped by b. For each of the five possible pairs
in a common group we now allow the pair and r. The
[additional checks](smooth_fixed.log) give cutoff at most
222,400,523 with a head slot available, so also the third prime
if paid is at most 111,200,262. The only possible triple is
114689, 26017793, 63766529. Its ledger with r dies after 6,739
prefixes summed over the seven choices of r. A larger r can be
omitted, since it receives no payment from the smaller heads. Thus
three primes are impossible.

## Forcing a small Fermat divisor when F has two primes

Call the fourth fixed base s. Until the first head paying any prime
of F, every head encountered pays only r and s. The base s is
arbitrary. Use [the free-prime ledger](check_smooth_free.py), with
target 2/(1+2^(−128)), five paths and the two profiles of
[SixMoving](SixMoving.md). Every value is 1 modulo 3 except 3
and either 5 or 11. As before the prefix rule uses only the number
of uncommitted tops and vacant slots to bound the next row.

The exceptional Mersenne base r cannot occur as the base of any
visited row on the extracted tail. Indeed the replay has a fixed
finite bound on all visited values, whereas the full power at r
diverges. At each prefix let R be the seven Mersenne primes from
7 through 2^52 minus the bases already visited. A larger r cannot
be paid. Keep only ledgers with at most two recipients, at most
one outside R. While none lies outside R and a head slot remains,
try all allowed prime powers through the cutoff. Otherwise a known
recipient outside R must be s, and a new head must have odd payment
supported on this prime and R. Generate every such product through
the cutoff, also trying all extensions of free tops.

On filling the last head slot require two recipients. In particular
if none is known just before that slot, a last head must pay a
member of R. The preliminary divisibility filter for values above
1,000 also retains every possible pure extension. These last-slot
rules apply to proving that the five paths cannot avoid paying F.
They have no effect on a prefix **before** the first payment into
F, since such a prefix has a slot left.

The [run](smooth_free.log) never reaches the target below two,
and every cutoff with a head slot is below 24,000,000,000,000.
Consequently a head must pay a prime p of F, and the first such
payment gives

    p ≤ 12,000,000,000,000.

Indeed its head is at least 2p−1 and the strict cutoff is integral.
If this head follows some pure extensions, take the prefix just
before it. If the abundance had already reached the target the
search would have detected that earlier crossing.

## All candidates for p

For b=32 and 64 the known products are verified directly. For 128
and 256 the [PARI check](check_smooth_large.gp) proves both factors
prime and above the bound. For 512, 1024, 2048 and 4096 the
[integer checks](check_smooth_fixed.py) give three pairwise coprime
nontrivial factors, already excluded.

For b≥8192 the [divisor scan](check_smooth_divisors.cpp) loops over
q=32768j+1 through the bound. It sieves out multiples of odd primes
below 20,000, all smaller than q. Repeated squaring tests
2^b≡−1 modulo q at every power of two b≥8192 with 4b | q−1.
Its [ten hits](smooth_divisors.log) together with 641, 6700417,
274177 are the only candidates. The integer checks verify the hits
are prime. A full factorisation of larger Fermat numbers is unnecessary.

## The second copy at p

The top X=p^e receives a copy from the binary row and at least one
from a smaller head, hence e≥2. It lies on a path starting below
2^52. Put W=(X+1)/2. Since p is 1 modulo 4, W is the odd payment.

If X<2^52, enumerate all possible e. Except at X=641², either W
is divisible by 3, already fully supplied by 5 or 11, or W has
two distinct prime divisors outside F and different from r. In
the second case W cannot be one full prime power. Hence X must
be a head and both of these divisors must be s, impossible.

At X=641², W=205441 is prime. If W is the preceding row its odd
payment 139·739 forces it to be a head and again needs two fixed
bases outside F and r. Otherwise X is a head, fixing s=205441.
Here F=641·6700417. The ledger on those two factors, 205441 and
r dies after 8,430 prefixes summed over the possible r.

For X>2^52 it is not a head, so W must be a full prime power.
As p+1 has an odd divisor, the lifting argument in
[FixedPowerArms, §2](FixedPowerArms.md) gives e=2^j with j≥1.
For j≤6 the [integer checks](smooth_fixed.log) list triples
(j,k,d). They verify that the first k reverse unit steps are
forced by ν₂(X−1)≥k+1 and all values before step k exceed 2^52.
The vertex 1+(X−1)/2^k has proper prime divisor d of valuation
one, impossible.

For j≥7 the scan checks that p has order divisible by an odd
prime modulo q=11 or 13. Thus X is not 1 modulo q. Since p is
1 modulo 128, ν₂(X−1)≥14, forcing at least twelve reverse unit
steps. One of the first q−1 hits a multiple of q because 2 has
order q−1. As p>512, X>2^1152. The hit exceeds 2^500 and has
at least twelve further units of cost to the head below 2^52.
The [large-exponent argument](SixBounded.md#excluding-all-k7)
rules this out, by a second occurrence of q or by the finite
even-power test. This exhausts the possibilities.

## Reproduction

Run in this directory with assertions enabled, Python 3 and SymPy,
a C++17 compiler supporting unsigned 128-bit integers, and PARI/GP.

    python3 -B check_smooth_prime.py
    python3 -B check_smooth_free.py
    c++ -std=c++17 -O3 check_smooth_divisors.cpp -o /tmp/check_smooth_divisors
    /tmp/check_smooth_divisors > smooth_divisors.log
    gp -q check_smooth_large.gp
    python3 -B check_smooth_fixed.py

The [PARI output](smooth_large.log) and the other linked logs are
numerical certificates. The reductions use written arguments and
the input results cited above. This is not a formal proof.
