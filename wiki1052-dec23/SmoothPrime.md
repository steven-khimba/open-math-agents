# The fixed Fermat factor must be composite

**Later result.** [SmoothComposite](SmoothComposite.md) excludes the fixed-support case through six paths. The intermediate results below are retained for their proofs.

Under the six-path and fixed-support hypotheses of
[SixSmooth](SixSmooth.md), any infinite sequence requires
**b ≥ 32 and 2^b+1 composite**. Here b is the power of two exactly
dividing the binary exponent. This excludes every Fermat prime,
including any beyond the known ones.

Use the subsequence there, with two growing top bases and four fixed
top bases. At least one of the latter is a Mersenne prime r ≥ 7
of unbounded exponent. Every odd payment of the five bounded heads
goes to one of the four fixed bases. Each of these heads is below
2^52. A path ending at a fixed base starts at a bounded head.

Suppose p=2^b+1 is prime. The full top X=p^e has even exponent,
since p is 2 modulo 3 and only 5 or 11 may have that residue as
full powers. First consider the case where X itself is a head.
Then X<2^52, so p is 17, 257 or 65537. Indeed the cases b=32,64,128
are composite by [SixSmooth](SixSmooth.md), and b≥256 is too large.

The odd payment W=(X+1)/2 cannot go to p or to r, since r is
3 modulo 4 and X is a square prime to r. Thus W has at most two
distinct prime factors. Enumerating all even e with X<2^52 gives
the following complete list. In the two-factor rows the remaining
two fixed bases are determined.

| p | e | Prime support of W | Five-path prefixes |
|---:|---:|---|---:|
| 17 | 2 | 5, 29 | 537,490 |
| 17 | 4 | 41761 | see below |
| 17 | 8 | 18913, 184417 | 89,965 |
| 257 | 2 | 5, 1321 | 103,180 |
| 257 | 4 | 17, 128307953 | 132,517 |

For every two-factor row use the five-path abundance ledger of
[SixSmooth](SixSmooth.md), allowing p, both displayed factors and
each possible r below 2^52. A larger r cannot receive anything
from a bounded head, so any of the runs covers that case too.
All branches die before the target. The counts sum over the seven
possible small Mersenne primes.

## A payment of 41761

Suppose X=17^4 is a head. Its odd payment is the prime q=41761,
so q^f is a fixed-base top. We must have f>1, since f=1 would
make X an extension of q in the canonical partition.

If q^f is a head then f≤3. For f=2 the odd payment is
13·293·228929. For f=3 the odd payment contains (q+1)/2=7·19·157.
In either case three different primes besides q and 17 must be
fixed top bases, impossible.

Otherwise the preceding row forces f=2^j, j≥1, by the lifting
argument in [FixedPowerArms, §2](FixedPowerArms.md). With Z=q^f we
have ν₂(Z−1)=5+j. For j=1 through 6 the vertex 1+(Z−1)/2^k has
the following proper prime divisor of valuation one.

| j | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| k | 1 | 1 | 2 | 1 | 3 | 2 |
| divisor | 13 | 17 | 37 | 97 | 113 | 61 |

The reverse steps are forced. For j=1 the first predecessor exists
by hypothesis, and for j≥2 all displayed vertices exceed 2^52.
For j≥7 the first ten reverse steps are units and Z>2^1900.
Modulo 11 the base q has order five so Z is not 1. Since 2 has
order ten there, a vertex must be divisible by 11. The
[large-exponent test](SixBounded.md#excluding-all-k7) applies
verbatim to this vertex. It exceeds 2^500 and has at least twelve
further units of reverse cost before the head. Its exponent must
be 2^i, and the step at the order of 2 or the finite even-power
test rules out all i.

## When X has a predecessor

Now W=(X+1)/2 must be a full prime power. The argument for a single
Fermat prime in [SixSmooth](SixSmooth.md) up to the test of (W+1)/2
uses only this condition and the bound on the head. In particular
it excludes b≥256 and leaves just (p,e)=(17,4),(257,32),(65537,16).
For the latter two W>2^52, so W cannot be a head, while (W+1)/2
has several prime factors and cannot be its predecessor.

For (17,4), W=41761 is a row. Its odd payment 7·19·157 makes it a
head, fixing the four bases as 17,7,19,157. The unrestricted ledger
on these four recipients dies after 100,906 prefixes. This completes
the exclusion.

Run [the checks](check_smooth_prime.py) with Python 3 and SymPy,
assertions enabled, from this directory. The [output](smooth_prime.log)
uses the ledger in [check_six_smooth.py](check_six_smooth.py).
The result is a computer-assisted consequence of the inputs in
SixSmooth. It leaves composite Fermat factors open.
