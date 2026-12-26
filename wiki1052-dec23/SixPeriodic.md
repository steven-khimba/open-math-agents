# A periodic reverse argument removes three Fermat divisors

In the large-b branch of [MovingIndex](MovingIndex.md), the Fermat
number F=2^b+1 eventually has **exactly two** distinct prime divisors.
More generally, if exactly one growing top receives no binary input,
then some bounded top base receives nothing from the five small heads.

This computer-assisted deduction uses the published search of
[Dorais and Klyve, JIS 14 (2011), article 11.9.2](https://www.dorais.org/papers/2011-a-wieferich-prime-search-up-to-6-7-times-10-15.html).
Their reported bound 6.7·10^15 exceeds 2^52. We use that computation
as an external result and have not repeated it.

## A rational limit from a single remaining top

Pass to an extracted sequence as in MovingIndex. We have a=b tending
to infinity. The largest head Y has odd payment C=(Y+1)/2, which
is 1 modulo 3 and tends to 1 modulo every fixed power of 2. Every
binary recipient base is 1 modulo 4b. The top over Y is paid solely
by the binary row. Every growing top is 1 modulo 3.

Suppose exactly one growing top X receives no binary input. It lies
on a path from a fixed small head. Suppose further that every bounded
top base is paid by at least one of the five small heads. Let N be
the product of the parts of C on bounded tops. Then N is fixed after
extraction and its prime factors are less than 2^52. Write A for
the contribution to X from the five small heads. Either A=1 or
X is on a fixed Mersenne base at least 7 by [SixMoving](SixMoving.md).
In the latter case A is a power of this prime, is below 2^260 by
the head bound, and is 1 modulo 3. Thus A is fixed, coprime to N
and always 1 modulo 3.

Writing B for the product of the parts of C at binary recipients gives

    C = N (X/A) B.

We have B≡1 modulo 4b. Also B≡2 modulo 3, since B F is the product
of the full powers at binary recipients, all 1 modulo 3. Hence
N≡2 modulo 3 and X tends to A/N in the 2-adic sense.

## The numerator N is severely restricted

All fixed initial segments of the reverse path from X are prescribed
by starting with y=A and iterating

    j = ν₂(y+N),       y ← (y+N)/2^j.

Indeed with current limit y/N the reverse step has eventually
constant cost j, and its result has this updated limit. Every such
fixed step is available because the current value still grows
and its head is bounded. Every cost must be odd, since both
successive actual vertices are eventually 1 modulo 3.

After finitely many steps 0<y<N, by strict decrease above N and
coprimality with N>1. Write d=ord_N(2). From this point there is
a full block of total cost d returning to y. Indeed the integer

    V = y(2^d−1)/N

is odd and below 2^d. The identity y+N V=2^d y shows that the
one-bits of V are exactly the reverse markers before the endpoint.
To see this directly, remove the low bit of V. The valuation of
y+N equals the next bit position, or d if V=1, by the identity.
Divide by the corresponding power of two and continue with the
remaining shifted bits. The final quotient is y.

On actual vertices the block map is W ↦ (W+V)/2^d, so modulo
each q dividing N this adds V. The block occurs arbitrarily many
times and q is committed to a bounded top. No growing vertex on
this path can be divisible by q. Thus q divides V, giving

    ν_q(2^d−1) > ν_q(N)      for every q dividing N.                (1)

Let e_q=ν_q(N), w_q=ν_q(2^(q−1)−1). Lifting gives the left side
of (1) as w_q+ν_q(d). Since d is the least common multiple of
orders at prime powers dividing N, its q-valuation is the maximum
of zero, e_q−w_q, and ν_q(ord_p(2)) for larger primes p dividing N.
Thus if e_q≥w_q there must be a larger prime p dividing N with
ν_q(p−1)>e_q−w_q.

By Dorais and Klyve, the only possible primes here with w_q>1
are 1093 and 3511, both with w_q=2 by direct computation.
Descending from the largest prime gives the following restrictions.

* Each prime dividing N is one of these two primes or obtained by
  repeatedly taking odd factors of one less than a larger prime
  already in the list. We exclude 3 since N≡2 modulo 3.
* Since 1092=2²·3·7·13 and 3510=2·3³·5·13, the only further
  possibilities are 5,7,13. No prime in this list has a larger
  one in the list congruent to one modulo its square. Neither
  1093 nor 3511 divides another listed prime minus one. Hence
  all exponents are one.
* Only 5 is 2 modulo 3. Thus it occurs, and 3511 must occur too
  as the only possible larger prime that is 1 modulo 5.

This leaves N=5·3511 times any subset product of 7,13,1093. The
[short replay](check_six_periodic.py) tries every such N and A=1
or a power below 2^260 of a Mersenne prime between 7 and 2^52,
coprime to N. All 1,536 pairs require an even cost within eighteen
steps, a contradiction. Run `python3 -B check_six_periodic.py`
with SymPy and assertions enabled for [the log](six_periodic.log).

## Application to F

At least two bounded top bases must actually be paid by the small
heads. Otherwise the five small heads pay at most one arbitrary
prime and unseen Mersenne bases, excluded by the free-prime
ledger in [MovingIndex](MovingIndex.md). Three binary primes
would require three growing tops, plus the growing top receiving
no binary input forced there. This leaves exactly two bounded
tops, both paid by small heads and exactly one growing top outside
the binary recipients. The preceding argument excludes this case.
MovingIndex already excludes a single binary prime.

For two binary primes there are therefore either two growing tops
outside the binary recipients or one such top and a bounded top
paid solely by C. This argument leaves both cases open.
