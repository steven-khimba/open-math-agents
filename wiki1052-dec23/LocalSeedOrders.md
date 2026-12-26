# Even powers force a drop in the order of two

Write i(q)=ord_q(2)/2 for a prime q dividing Y=2^a+1, 4|a.
Thus q divides 2^i(q)+1 and a/i(q) is odd. Use binary logs.
Assume the same [truncated Vojta input](VojtaTwoSteps.md) as
[SeedOverlap](SeedOverlap.md). The following is a written deduction.

Fix δ>0, K≥1 and a positive even integer b. For sufficiently large a,
if seeds q,r satisfy

    r | q^b+1,     n=i(r)>a^(2/3),      log r≥δ n,

then m=i(q)>K n. The 2/3 can be replaced by any fixed exponent
above 1/2. In particular a prime can be small compared with the
entire binary output and still qualify for the conclusion.

## Two different orders

Suppose otherwise along a sequence. We have m≤K n and
δ n≤b log q+1≤b(m+1)+1. Thus m,n and log q are comparable.
Set P=2^m, R=2^n, and work at scale n over the field k of
rational sequences of height o(n) as in VojtaTwoSteps. We may
pass to an ultrafilter. One useful feature of the index cutoff is

    gcd(m,n) ≥ mn/a → ∞.                                           (1)

### Independent powers

Suppose P,R are algebraically independent over k. If q is
transcendental over k(P,R), apply the product inequality with
coordinates P,R,q^b and their shifts. The prime support of q
is already counted by P+1. Thus the product of the three shifts
has log radical at least m+n+b log q−o(n), contradicting the
common prime r of R+1 and q^b+1.

If q is algebraic over k(P,R), the [logarithmic wedge argument](VojtaTwoSteps.md#comparing-logarithmic-forms)
with J={P}, comparing dlog P wedged with dlog R or dlog q,
gives q^u R^v algebraic over k(P), u>0 and v integral. The count
is at most m+o(n) since q divides P+1. Here the two powers have
the same base, so the distinct-prime argument needs modification.
Take a polynomial relation and expand it as a sum of nonzero terms

    c_ij P^i (q^u R^v)^j,       c_ij in k.

Their 2-orders are im+jvn+o(n), since q is odd. If v≠0 the
smallest order must occur twice, giving a nontrivial integer
relation Im+Jn=o(n). This puts P^I R^J in k, impossible.
Hence q is algebraic over k(P).

The [single-factor classification](SeedOverlap.md#proof-of-1)
now gives q=Φ_(2d)(X)/D, X=2^(m/g), with d|g, g fixed odd
dividing m, and D a positive integer of log o(n). The coordinates
X and R are independent over k. In the product of projective
lines with coordinates X,R and small parameters, add to 0 and ∞
the divisor R+1=0 and the reduced horizontal divisor of

    f(X)=Φ_(2d)(X)^b + D^b.

Since f has nonzero constant term, its squarefree part is
disjoint from 0 and ∞ in the generic fibre. The horizontal
divisor argument of [VojtaTwoSteps](VojtaTwoSteps.md#two-consequences-of-saturation-on-a-product-of-projective-lines)
gives log canonical height at least n+deg(rad f) log X−o(n).
Here rad f means the product of the distinct monic polynomial
factors. Its coefficients have height o(n), and evaluation has
the same prime support as f(X) outside primes of total log o(n),
by polynomial divisibility in both directions up to a fixed power.
The truncated count loses at least log r through the shared prime
with R+1, a contradiction.

### Dependent powers

The logarithmic wedge argument with empty J gives a nontrivial
monomial in k. Thus s n−t m=o(n) for fixed coprime positive
integers s,t. If this difference is zero, lcm(m,n)=O(n)
and [SeedOverlap (1)](SeedOverlap.md) at that common multiple
excludes r since both quotients are odd.

Otherwise (1) makes the absolute difference unbounded. If q
is transcendental over k(P), put Z=2^floor(m/s), so
P=c Z^s and R=e Z^t with c,e positive of small height.
The polynomials 1+cZ^s and 1+eZ^t have disjoint roots because
their root moduli differ. On the independent coordinates Z,q^b
take both horizontal divisors on the first coordinate and the
shift on the second, in addition to 0 and ∞. As above, the
log canonical height is at least (s+t)log Z+b log q−o(n).
The count is at most m+n+b log q−log r+o(n) since q|P+1.
This is impossible.

For algebraic q write q=Φ_(2d)(X)/D as above. Then R^s=c X^(gt)
where c=2^(sn−tm). The target prime divides both f(X) and
c X^(gt)−(−1)^s after clearing denominators. Their resultant
must vanish, since otherwise its log size is o(n). A common
complex root has form ρζ with ζ from a fixed finite set of roots
of unity and ρ=c^(−1/(gt)). We would have

    Φ_(2d)(ρζ) = D ξ,      ξ^b=−1.

As b is even, ξ is nonreal. The imaginary part of
ξ^(-1) Φ_(2d)(Tζ) is a real polynomial with nonzero constant
term, having only finitely many positive roots. This is impossible
as |sn−tm|→∞. This finishes the two-order argument.

## A height test at any moving threshold

Suppose n₀ is unitary perfect with exactly four simple odd primes,
a=ν₂(n₀)→∞, and assume rational abc as well. Write e_r=ν_r(n₀).
For arbitrary T≥a^(2/3) let D be the sum of (min(e_r,3)−1) log r
over seeds r with i(r)>T and log r≥δ i(r). Put S equal to the
sum of log q over seeds q of exponent two with i(q)>KT. Then

    log n₀ ≥ 19a/3 + max(0,D−2S)/3 − o(a).                          (2)

Use the notation of [ResidueFlow](ResidueFlow.md). We may assume
log n₀=O(a) since D≤2 log Y. The target primes require at least
D−o(a) bits from odd rows by rational abc at Y. The B rows and
odd-exponent U rows together have only J−a+o(a) bits available
after meeting B demand. Let W be the height of even nonseed U
rows and H the height of seeds with even exponent at least four.
By the two-order result with b=2 all remaining suppliers to the
targets have total height at most 2S. Thus

    D ≤ J−a + W + H + 2S + o(a).

In the original height bound W was not charged at all, and the
excess over two copies in H is at least H/2. Retaining those terms
gives log n₀≥6a+J/3+W+H/2−o(a). This proves (2). In particular
near 19a/3 every threshold requires D≤2S+o(a), even for T=o(a).
The cutoff itself loses only o(a) bits by the divisor bound below.

## Unconditional counting in the diffuse case

The following needs no unitary perfection or geometric input. Let
4|a tend to infinity and suppose the largest prime divisor of Y
has log o(a). Write u_r=log r/i(r). For every fixed 0<δ≤1,

    Σ_(r|Y prime, u_r≥δ) log r ≤ (1−δ+o(1))a,                       (3)
    Σ_(r|Y prime) u_r log r ≤ (1/4+o(1))a.                           (4)

These are bounds relative to a, without assuming squarefreeness.
With rational abc the total log weight is a+o(a), so at least
δa−o(a) bits must have u_r<δ. The joint estimate (4) is stronger
than integrating (3), which would give 1/2.

Write a=2^w c with c odd. Assign probability φ(d)/c to d|c.
The seeds with index m=2^w d divide Φ_(2m)(2), of log size
2^w φ(d)+O(1) by Möbius inversion, since the total absolute
correction is bounded by Σ_(j≥1) |log(1−2^(−j))|. Consequently
their total weight divided by a is at most that probability plus
O(1/a), and each has u_r≤φ(d)/d+O(1/m). Summed over the divisors
the weight error is o(1) by τ(c)=a^o(1). The total weight of
m≤a^(2/3) is o(a) by the same estimate, so we discard those m.

Fix L≥3 and write y=∏_(p|c,p>L)(1−1/p). The probability law
factors independently over prime powers p^v exactly dividing c,
with probability p^(−j) that p^j divides c/d for 0≤j≤v, by
Σ_(h|p^(v−j)) φ(h)=p^(v−j). With probability y no prime above
L divides c/d. Its contribution to the left sides of
(3) and (4) is o(a) for fixed L. Indeed the chance that any p≤L has exponent
at least J in c/d is at most Σ_(p≤L) p^(−J). Otherwise c/d is
bounded in terms of L,J, and u_r=o(1) by diffuseness. For (3)
this eliminates these primes and for (4) it makes their weighted
contribution negligible. Let J tend to infinity. Here only the
weight relevant to (3) and (4) is negligible, not necessarily
the unweighted sum of logs on that event.

On the remaining event, of probability 1−y, we have

    φ(d)/d ≤ y + Σ_(p|c,p>L,p∤d) 1/p.

The expected sum on the right is at most Σ_(p>L) 1/p²≤1/(L−1).
Hence the normalised left side of (4) is bounded by
y(1−y)+1/(L−1)+o(1), proving (4) as L grows. For (3) fix ε>0.
If y≥δ−ε use 1−y≤1−δ+ε. Otherwise the displayed sum must
exceed ε/2 for all sufficiently large a at every contributing
remaining index. Markov's inequality bounds the probability by
2/((L−1)ε). Let L grow and then ε decrease to zero.

This allows many primes with log r much smaller than i(r).
The local order exclusion does not control their incoming payments.

[Finite controls](check_local_orders.py) check the probability
identities, the moment comparison and the order bookkeeping
([output](local_orders.log)). These do not test the asymptotic
cutoffs or the geometric deduction.
