# Long split chains or a progression filled with large dyadic exponents

Let n be unitary perfect. Write e_q=ν_q(n), j_q=ν₂(e_q) when
q divides n, d_q=ν₂(q−1), and t(q)=log log q using natural logs.
Say p pays q when q divides p^e_p+1. A prime is split if at least
two distinct bases pay it. This argument uses the progression
estimate and all-roots upper sieve of [Order5](Order5.md).
It does not assume abc or Vojta.

Assume that h=log log X tends to infinity and [X,2X) contains
at least X/((log X)h²) simple primes of n. Such bands with X≥T
exist whenever a fixed positive log abundance escapes above T,
by [CommonSupply](CommonSupply.md). One may equally use bands
starting at T·2^j in that argument.

Let D≥1 be any integer with D=o(h), and set

    H=h/(4D),          V=floor(exp(√H)).

At least one of the following holds.

1. There is a strictly descending path of D payments starting at a
   simple prime of this band. Every later vertex is split and has
   at least exp((log X)^(1/2)) distinct suppliers.
2. There are an interval I of length at least H in [h/2,h], an
   integer 0≤u≤DV, and a single band [Z,2Z) above the primes in
   this interval, Z≤X, with the following property. Of the primes

       t(q) in I,        q ≡ 1 mod 2^(u+1),

   all except a fraction O(1/√H) by reciprocal weight are split
   primes of n satisfying

       j_q − d_q ≥ V/2.

   Each has at least Z^(1−o(1)) distinct suppliers in [Z,2Z)
   with j_p=u. Each is reachable by a descending path from a
   simple prime of the original band, with all vertices after
   the start split and admitting the supplier bound of case 1.
   In particular **every** odd payment out of such a q ends at
   an r with d_r ≥ d_q+V/2+1.

In either case one can choose floor(exp(√(log X)/2)) mutually
vertex-disjoint paths as described, in case 2 to distinct primes
with the displayed gap. The paths in case 2 can be shorter than D.

The fraction is relative to the entire progression in the interval,
including primes absent from n. Its total reciprocal weight is
(1+o(1)) |I|/2^u, which may be small. For fixed D the threshold
V can be replaced throughout by floor(exp(H/f(H))) for any
f(H)→∞ with f(H)≤√H, with error O(1/f(H)). This replacement
also works for growing D.

The conclusion strengthens an individual high-exponent stop to
coverage of a progression, with a large increase over the incoming
dyadic threshold. The progression itself can vary with n. The
result does not exclude alternative 2.

## From many sources to almost every eligible recipient

Use the more general V, and write F=H/f(H) so √H≤F=o(H).
Suppose a set P of distinct prime sources from n in [Z,2Z) satisfies

    p ≡ 1 mod M,       j_p=u,       |P| ≥ exp(−3F−b) Z/(M log Z),

where M is a power of two, log M and u both ≤O(DV+1).
Here 0≤b≤D is a parameter. Take an interval I of t-length
H+b f(H) below t(Z)−√H, with lower
endpoint ≥h/2. For each q in its progression 1 mod 2^(u+1)
count the p in P with q dividing p^(2^u)+1. Every such p pays q
because e_p/2^u is odd. Put

    ε=exp(−√H/2).

The exceptional q with count below Z^(1−ε) have reciprocal weight

    O((F+b)/2^u).                                                     (1)

Indeed q≤Z^(exp(−√H)), so deleting all p with any hit on the
exceptional set costs at most Z^(1−ε+exp(−√H))=o(|P|). To
check uniformity, log Z≥exp(h/2) and log(DV+1)=o(h), while
√H=o(h). If W is the exceptional reciprocal weight, apply
[Order5, equation (5)](Order5.md#the-sieve-with-every-root)
to the surviving sources with B=1 and ρ=1/2. This gives

    |P|/2 ≪ Z/(M log Z) exp(−2^u W/2),

proving (1). All progression estimates are in range since even at
the lowest endpoint log M and log(2^(u+1)) are at most exp(o(h)),
whereas log q≥exp(h/2). By Order5 (4) the full weight is
(1+o(1))|I|/2^u. Thus the loss is O(F/H) in relative terms.

For the initial sources use Z=X, M=2, u=0 and the stated density
h^(−2) instead of exp(−3F). Use an interval of length

    H₁=max(H,(log h)²)

with the same gap √H. The proof gives exceptional weight O(log h)
and hence relative loss O(1/√H), since log h/H₁≤1/√H.
If the initial band is itself sparser than exp(−3F), the deletion
estimate is unchanged since 2 log h=o(ε log X).

## Iteration with the actual reachable vertices

Place up to D intervals I₁,…,I_D with lengths chosen as we go
in decreasing order below h, leaving gaps √H+2 above each.
The first length is H₁. The remaining lengths H+b f(H) use
the parameter determined below. We check the space bound
at the end. In each interval use
the primes surviving the preceding step, meaning the ones with
at least Z^(1−ε) paying sources. All are reachable since all
chosen sources were reachable, beginning with the simple primes.
Every later vertex is split. In fact log Z≥exp(h/2+√H)
at each application, proving the claimed uniform supplier bound.

Suppose that an interval has been reached with progression
1 mod 2^(u+1). If the reciprocal weight of its surviving q
with j_q≤u+V is less than exp(−F)|I|/2^u, stop. The primes with
d_q>u+V/2 have weight O(2^(−V/2)|I|/2^u) by the same uniform
progression estimate. After these two exclusions and (1), we
have case 2. For its last assertion, r divides q^e_q+1 only if
ν₂(ord_r(q))=j_q+1, so d_r≥j_q+1.

Otherwise some value u'≤u+V of j_q occurs on surviving primes
of weight at least

    exp(−F−b)|I| / (4V·2^u),     b=max(0,u−u')/V.

Indeed summing the factors exp(−b) over u' from 0 to u+V
costs at most V+1+Σ_(j≥1) exp(−j/V)≤2V+1. Divide the
selected primes among the dyadic bands meeting I. Since
Σ 1/log Z ≪ |I| over those bands, one band supplies a set P
of size at least

    exp(−3F−b) Z/(2^(u+1) log Z)

for large H. Use just its selected primes as next sources,
with modulus M=2^(u+1), exponent label u' and parameter b.
The two units of extra gap allow for the band extending below
the endpoint of I. All its sources are reachable split vertices.
If D intervals are reached, any surviving prime in the last
gives case 1 by following the choices of sources backwards.

Finally the exponent labels begin at zero, stay nonnegative
and rise by at most V at each transition. Their total downward
variation is at most their total upward variation, at most DV.
Hence Σ b≤D, including at every partial stage. The length used
including all gaps is at most

    DH + (log h)² + D f(H) + D(√H+2) = h/4+o(h).

Thus the intervals fit as asserted, and all labels are at most
DV. Charging the downward changes in this way avoids a loss
depending on log D in each sieve application.

For disjointness the final interval in either construction has
qualifying prime weight ≫ H/2^u. Its smallest possible prime
is exp(√(log X)), and u≤DV=exp(o(h)), so there are at least
exp((1−o(1))√(log X)) choices of endpoint. Each such vertex
has at least exp(√(log X)) choices of predecessor from the
actual reachable set at the previous level, and the same holds
recursively until the simple root. Greedy choice backwards
avoiding all previously used vertices proves the assertion.

## A linear depth version at fixed precision

For any fixed ε₀>0 and A>0 one may instead take H a sufficiently
large constant, V=floor(exp(√H)), D=floor(h/(4H)), and keep
this H in all the constructions. The same proof gives either
D steps or case 2 with relative omission at most ε₀ and gap
at least A. The supplier bound Z^(1−o(1)) is replaced here
by Z^(1−ε₀), or better if ε₀ is large. Indeed ε=exp(−√H/2)
is now fixed, the relative loss in (1) is at most C/√H with
absolute C, and the total length used is ≤h/4+O(h/√H)+o(h).
The upper sieve needs a fixed minimum gap, covered by √H.
All progression moduli still satisfy the estimates above.
This proves linear depth if the progression alternative can
be ruled out even at one fixed precision and gap. No such
exclusion is known from this argument.
