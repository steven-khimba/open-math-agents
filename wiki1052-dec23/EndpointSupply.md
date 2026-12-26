# Many small primes must share the large payments back to 2

Let n be unitary perfect, a=ν₂(n), and use binary logs. Take any
collection of paths starting and ending at 2 with disjoint, distinct
odd interior vertices, as in [PathSpacing](PathSpacing.md). For
each odd vertex q write Q=q^ν_q(n). Each path edge into q carries
the full q-part of the preceding full power plus one. Let J sum
log(Q / incoming edge) over all interior vertices. At the final odd
vertex of each path put Q+1=2^h u with u odd. Set

    B = a+1 − Σ h + 2J.

Thus one may retain the largest binary payment in each first
branch of any spanning tree, even if branches have arbitrary
size and receive extra inputs. There is no condition on the
factorisation of a.

**Alternative.** There are absolute positive constants c₀,c₁,c₂.
For large a and 1≤L≤c₀ log a, either B>c₁√(aL) or there are at
least c₂ log a / L² distinct odd integers u with 1<u≤2^L, each
occurring at the ends of at least

    m = 2^(−L) √(a/L) / 100                                      (1)

chosen paths. Every counted endpoint is a prime occurring once
in n, of the form q=2^h u−1 with

    √(a/L) < h < 4√(aL).

Thus every prime factor r of every counted u receives payments
from at least m distinct simple odd suppliers of this form. In
particular ν_r(n)≥m. The conclusion concerns actual suppliers,
even if many other vertices make no payments to these primes.

## Two consequences for individual exponents

Fix 0<δ<1/2. Count the odd primes r≤a^δ with at least a^(1/2−δ)
distinct simple odd suppliers. If this count is bounded by k≥1
fixed, then

    B ≫_{k,δ} √a (log a)^(1/(2k+4)).                              (2)

If the count is zero the stronger conclusion B ≫_δ √(a log a)
holds. In particular (2) applies with at most k split primes.
The earlier unrestricted bound was √(a log log a). For a prime
a there is no need to estimate any multiplicative order modulo a.

Indeed take L=c(log a)^(1/(k+2)) for sufficiently small fixed c.
Then m≥a^(1/2−δ) and 2^L≤a^δ eventually. At most (1+L)^k
integers up to 2^L are supported on these k primes, which is too
few by the alternative. For count zero use L=c log a with
0<c<min(c₀,δ). Even one nonunit u is then impossible.

More quantitatively, suppose B≤C√(a log log a) for fixed C>0.
Then there are η>0 and K>0 depending only on C such that

    at least (log log a)^(1+η) primes r≤(log a)^K

each receive payments from at least √a/(log a)^(K+1) distinct
simple odd suppliers. To see this take L=K log log a with K>1
large enough to force the second alternative. If there are s
eligible primes, then for 0<σ<1 the count of eligible products is
at most

    2^(σL) ∏_r (1−r^(−σ))^(−1) ≤ 2^(σL + O_σ(s^(1−σ))).

The last step bounds the sum over primes by the sum over integers
2 through s+1. Choose σ=1/(2K) and any η>0 with
(1+η)(1−σ)<1. If s≤(log log a)^(1+η), the product count is at
most (log a)^(1/2+o(1)), contradicting the lower bound in the
alternative. Formula (1) gives the asserted supplier count.

## Proof of the alternative

Use the compressed integers of PathSpacing, renamed to avoid
conflict with B. For each path X is its first edge and

    C X = A 2^h − E,     S=E+C,     v=log(4AC),     1≤S≤2^v.

Here C is the product of extra input ratios and A the product of
the remaining outputs after division by the outgoing path edge.
In particular u divides A. Multiplying the path abundance identities
gives Σ log(AC)≤B+1. At most one path has AC=1, since it must
have X=2^h−1 dividing 2^a+1 and hence X=3. Thus Σv≤3B+5.

Assume B≤√(aL)/100. Take R=√(14a/L). Paths with h≤Rv have
total h at most R(3B+5), so the others carry at least 3a/4 for
large a. On these remaining paths the collision estimate of
PathSpacing gives h²≤14av, whence

    v<L,    h<√(14aL),    h>Rv≥2R,    u≤2^L.

Since 2^h divides Q+1, parity and factorisation give 2^h≤q+1
for the endpoint base q. For large a we have 2u≤2^h. Thus
Q+1≤(q+1)²/2<q²+1, proving Q=q. Endpoints with u=1 have
prime exponent h since 2^h−1 is prime. These distinct h cost
O(aL/log a) in total by the elementary prime counting bound.
Choose c₀ small enough that this is ≤a/16 and c₀≤1/100.
Remove also the paths whose first base divides a, at most log a
paths and hence o(a) bits. Finally discard any u occurring fewer
than m times among the remaining paths. Their weight is at most
2^L m √(14aL)<a/16. At least a/2 bits survive.

### Capacity for a fixed u

The key difference from counting all compressed coefficient triples
is to use the actual terminal prime. For a surviving path write
2d for the order of 2 modulo its first base and c=a/d. As the
base does not divide a, lifting gives X dividing 2^d+1, and
X≡1 modulo d. The same collision now gives h²≤14dv, so

    d>av/L,          h<M_c=√(14aL)/c.

At fixed c, A 2^h≡S modulo d. Group paths by the rational
number A 2^h/S. If h₁≥h₂ then

    A₁ S₂ 2^(h₁−h₂) ≡ A₂ S₁ modulo d.

This follows by substituting S₂≡A₂ 2^h₂ and S₁≡A₁ 2^h₁.
If the classes differ, the two positive integers differ and the
second is ≤2^(2L)<d. The first is therefore ≥d. Hence the h
values are separated by at least log d−2L≥(log a)/2 eventually.
Within one class equality gives |h₁−h₂|≤2L. At fixed u each h
determines the terminal prime, which cannot occur twice. Thus
one class contains at most 1+2L paths with this u, regardless
of the number of intermediate vertices and the other coefficients.

Summing over all possible c, the weight at any one u is at most

    (1+2L) Σ_{1≤c≤a} M_c (1+2M_c/log a)
      ≪ L √(aL) log a + aL²/log a ≪ aL²/log a.

This proves the alternative since at least a/2 bits survived.
The proof gives no upper bound for the number of small primes
with very many suppliers. Large omitted payments are another
possibility, so finiteness remains open.

[Lean checks](EndpointSupply.lean) cover simplicity, endpoint
uniqueness, the within-class width and the last division
([axioms](EndpointSupply.log)). The [finite controls](check_endpoint_supply.py)
test actual paths and synthetic chains including coincident classes
with different h ([counts](endpoint_supply.log)). The asymptotic
argument and its use of PathSpacing remain written proofs.

The [endpoint interval](EndpointInterval.md) improves the cofactor
count to order (log a)/L and the log exponent in (2) to 1/(2k+2).
