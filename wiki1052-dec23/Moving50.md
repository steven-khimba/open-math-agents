# The cost of every active seed payment outside simple Mersenne primes

Let a=ν₂(n) be positive and even, Y=2^a+1, R=n/8^a. Use
[Active50](Active50.md) notation, counting **all** simple Mersenne
primes paid by seeds in M here, even 3 and 7. Suppose every prime
dividing the successor of any active head, apart from two, is
at least Q≥32. This is automatic at Q=10^8 under the small
reciprocal sum hypothesis of [Paths40](Paths40.md). Write

    L=(log₂ Q−1)/2.

Let b_T count nonseed active heads. Among active seed heads let
g count those paying only simple Mersenne primes in their odd
parts, z the rest. Let r count all copies sent by these z heads
to primes other than simple Mersenne primes. Then

    L b_T + L r − z ≤ log₂ R + g + M₀,                         (1)

where M₀ counts the nonactive seed blocks paying only simple
Mersenne primes. In particular with b=b_T+g+z,

    (L−1)b ≤ log₂ R + L M/2.                                   (2)

Thus as the minimum paid prime grows, if log₂ R is bounded above
and b tends to infinity, M≥(2−o(1))b. More precisely (1) shows
that if also M=O(b), all but o(b) active heads are seed blocks
paying only simple Mersenne primes. These are primes by
[UnitExponent](UnitExponent.md), since a is even.

## Proof

Use log(VH)≤log R+|S| of Active50, since each seed has t=1.
Allocate log(VH) by recipient q. A seed q has budget log q
per copy received from odd blocks. A nonseed q of exponent e
has budget log h_q. Each active nonseed needs L for itself.
Each of the r payments needs L at its recipient. Each nonactive
seed outside M₀ needs one bit at one recipient other than a
simple Mersenne prime. Indeed its odd output cannot be one,
since t=1. These last requests use one copy apiece.

At a seed recipient this is immediate since each copy requiring L
has q≥Q. At a nonseed q≥Q with e≥2 the budget covers (e+1)L.
For even e use log h_q≥e log q−1, and for odd e≥3 use
log h_q≥(e−1)log q−1. For a simple q≥Q which is not Mersenne,
an active q has h_q≥Q, enough for two requests. Otherwise
t_q=1, since t_q≥2 with h_q>1 would make the block an active
head (a block with predecessor always has t=1). Thus h_q≥Q/2.

At a nonseed q<Q no r payment occurs. At most one nonactive
seed can send to q. Indeed its odd output is either a prime,
in which case the block must equal 2q−1, or its entire
predecessor q^e, which supplies every copy at once. These
possibilities cannot occur together. If q itself is active,
h_q≥Q covers L+1. Otherwise one bit suffices, available unless
h_q=1. In that case q^e is a Mersenne prime by the elementary
factorisation and square test, excluded from these requests.

Writing w for the number of one-bit requests gives
L(b_T+r)+w≤log R+g+z+M₀+w. This proves (1). Finally r≥z
and M≥2g+M₀ since an active seed has composite odd output,
and simple Mersenne primes are disjoint between rows.
As L≥2 this proves (2). There are no asymptotic error terms
in either inequality.
