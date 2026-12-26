# Cubic descent and the binary cofactor

The [iterated argument](IteratedCubicDescent.md) now gives a
stronger unconditional bound in the five-simple seed case without
a cofactor condition. It uses the local divisibility estimate below.

All logarithms are binary. Let n be unitary perfect with a=v₂(n)
and exactly five simple odd primes. By [FiveSimple](FiveSimple.md),
for a≥10 these are 3,5,7,13,q. Suppose q divides 2^a+1 and put
K=log((2^a+1)/q), Δ=max(0,log n−5a). Then, unconditionally,

    a ≪ (1+Δ+K/log(2+K)) √(1+K+Δ).                           (1)

In particular,

    max(K, log n−5a) ≫ a^(2/3).

If Δ is bounded, this requires K≫(a log a)^(2/3).
The implicit constants are absolute. This improves the square-root
bound in [SimpleSize](SimpleSize.md). The argument allows arbitrary
splitting of odd prime powers among suppliers.

## An unrestricted version

For any unitary perfect n and any prime q dividing 2^a+1,
put K=log((2^a+1)/q) and let T₁ be the sum of ν₂(p+1)
over the simple odd primes p outside 2^a+1. Put

    Δ₁=max(0,log n−5a+2T₁),    M=a−T₁,
    E=1+Δ₁+K/log(2+K),        L=1+K+Δ₁.

Then, for a≥1,

    M ≪ E(√L+a^(1/3)).                                        (1a)

This has no restriction on the number of simple primes,
and q itself need not be simple. If T₁≤(1−ε)a for any
fixed ε>0, it follows that a≪_ε E√L. Indeed either
L≥a^(2/3), or (1a) gives E≫_ε a^(2/3) and L≥E.
This proves (1) since T₁ is bounded in the five-simple-prime
seed case. The proof below establishes (1a) directly.

## A local divisibility estimate

For odd primes p,r write

    p+1=2^v d,    r+1=2^u D,    b=log d,    B=log D,

with d,D odd. If r divides p²−p+1, then

    u ≪ 1+b+(1+v/u)B.                                         (2)

Write v=mu+j with 0≤j<u. Since 2^u D≡1 mod r, put
A=d, C=D^m. Multiplying the congruence by C² yields

    r | A² 2^(2j) − 3AC 2^j + 3C².

For j≤u/3 the positive quadratic has absolute value
at most 7 max(A,C)² 2^(2u/3). For j≥2u/3 multiply by
D² 2^(2(u−j)) and reduce instead to

    A² − 3ACD 2^(u−j) + 3C²D² 2^(2(u−j)).

This is positive and at most 7 max(A,CD)² 2^(2u/3).
Since r≥2^(u−1), both cases give (2).

In the middle third put l=max(0,u−2j). Multiplication by
D 2^l gives divisibility by r of

    Z = A² 2^(2j+l−u) − 3ACD 2^(j+l) + 3C²D 2^l.

The two positive terms have binary exponents at most u/3,
while the negative term has exponent between u/2 and 2u/3.
If u>100(1+log A+log(CD)), the negative term dominates,
and |Z|≤7 max(A,CD)² 2^(2u/3)<r. This is impossible,
proving (2) also in this range.

In particular, when d=D=1 the target index u is absolutely
bounded independently of v. The general estimate keeps track
of the odd multipliers and the number of complete periods m.

## The available excess

Suppose (1a) fails, so along a sequence with a→∞ we have

    E√L=o(M),    E a^(1/3)=o(M).

In particular M tends to infinity, M≤a and L=o(M)
since E≥L/log(2+L).

Write S for the primes dividing 2^a+1 and R for the repeated
odd primes outside S. For p in R put H_p=e_p log p,
v_p=ν₂(p^e_p+1), J_p=H_p−3v_p. The other
seeds have product at most 2^K, so there are O(K/log(2+K))
of them by the factorial bound. Each pays at most two binary
units. For every simple nonseed p put v_p=ν₂(p+1) and
J_p=log p−v_p. The binary budget and log n≤5a−2T₁+Δ₁ give

    Σ_R v_p=a−T₁+O(E),    Σ_(nonseeds) J_p≤O(E),

since the seed height is at least log(2^a+1). The negative
parts of J_p sum to O(1). Indeed these occur only at Mersenne
primes of exponent one or three and are bounded in magnitude
by −3 log(1−2^(−v_p)), with at most one such prime per v_p.
For a simple nonseed p the odd output has log size
J_p+log(1+1/p), so these outputs cost O(E) in total.
Here Σ log(1+1/p)≤1 over all simple odd primes follows
from unitary perfection. The combined seed height is at
most a+O(E), by the lower bound on the nonseed heights.
Since log q=a−K+O(1) and L=o(a), q must be simple in
this hypothetical sequence, and the other seeds have
total height O(L).

Let T consist of the cubic rows of R, those with e_p=3.
For even exponents J_p≥2 log 3−3>0 and H_p=J_p+3.
For odd e_p≥5, J_p≥(1−3/e_p)H_p−3, and H_p≪J_p
since p≥7. For p=3 or 5 the height is also O(1+max(J_p,0)).
Thus the rows of R outside T have total height O(E).
Let F consist of T and the simple nonseeds. For p in F put
d_p=(p+1)/2^v_p and b_p=log d_p. When d_p≥3 we have
J_p≥log d_p for cubic rows and J_p≥(1/2)log d_p for
simple rows, since d_p−2^(−v_p)≥√d_p. It follows that

    Σ_T v_p=M+O(E),    Σ_F v_p=a+O(E),    Σ_F b_p=O(E).       (3)

Each row in F pays d_p and each cubic row additionally
p²−p+1. The latter has log size at most 2v_p+2b_p.
All the d_p together cost O(E).

## Bounding the high tail

Put V=C₀(L+aE/M), U=√V for a sufficiently large fixed
constant C₀. We have V=o(M) and E√V=o(M) since
aE³=o(M³) and E≥1. Write W for the sum of v_p over
p in F with v_p>V. For such a p dividing q+1, write
a=mv_p+j, 0≤j<v_p. As in SimpleSize,

    p | 2^j+(k+1)d_p^m,    k=(2^a+1)/q,

so v_p≤K+O(1)+(a/v_p)b_p. Because V≥C₀(1+K), this gives

    Σ_(p in F, v_p>V, p|q+1) v_p ≪ a E/V.

These primes can receive at most three copies each, of
total log size O(a E/V+E). On the other hand a cubic row of index
v≤V sending a factor r of its cubic quotient to an index
u>V must by (2) have b_p+b_r ≫ V. This is impossible
by (3) and the choice of C₀. All other incoming payments to
the high tail except from high cubic rows cost O(L). Direct
binary payments are excluded by the definition of F. It follows that

    W+2W₃−O(1) ≤ 2W₃+O(a E/V+L),

where W₃ is the cubic part of W. The left side counts
required height and the right side counts incoming height.
Hence W≤M/4 for sufficiently large C₀ and a, since
aE/V≤M/C₀ and L=o(M). The implicit constants here
are independent of C₀.

## The middle indices

The rows of F with v_p<U have total index sum O(U²+UE)=o(M),
since there is at most one prime per index when d_p=1
and only O(E) primes with d_p≥3.

For U≤v_p≤V call a row exceptional if either

    b_p ≥ c U     or     b_p ≥ c v_p²/V,

where c>0 is a sufficiently small absolute constant
from (2). The first condition costs O(VE/U) in total
index sum. For the second, v_p≤√(V b_p/c), and
b_p>0 implies b_p≥log 3. Thus its total index sum
is O(√V E). Both bounds are o(M) since V=U².

For two nonexceptional rows of this middle range, (2)
excludes any factor of the cubic quotient of the first
at the second. Indeed with source index v and target
index u, the right side is at most a constant times

    1+c U+(1+v/u)c u²/V ≤ 1+3c u,

which is too small for small enough c and large a.

By (3), the nonexceptional middle rows have total index
a−W−o(M), of which at least M−W₃−o(M) is cubic.
They therefore require incoming log weight at least

    a−W+2M−2W₃−o(M).

All cubic quotients outside this set have total log size
at most 2W₃+o(M). The other inputs besides q+1 have
total size O(L), as above. But q+1 has log size at most
a+O(1), so

    2M ≤ W+4W₃+o(M) ≤ 5M/4+o(M).

This contradiction proves (1a).

## A bound using the largest seed row

The same argument also works when no seed dominates 2^a+1.
Write s for the number of distinct seed primes and put

    H=max_(p in S) log(p^e_p),     E₀=1+s+Δ₁.

Then

    a−T₁ ≪ E₀ √(H+E₀).                                       (4)

To see this, suppose E₀√(H+E₀)=o(M) along a sequence.
The excess estimate through (3) holds with E₀ in place of
E, using s directly in the binary budget. In particular
the total seed height is at most a+O(E₀), so all their
odd outputs together have log size at most a+O(E₀).
The excess estimate uses no assumption on their individual
exponents.

Now choose V=C₀(H+E₀), U=√V. The seed rows cannot pay
into the high tail because every such recipient has log
size at least V−1, whereas every seed output has log size
at most H+1. As before (2) excludes a cubic payment from
an index at most V into the high tail. Thus the high tail
comparison gives W+2W₃≤2W₃+O(E₀), hence W=o(M).

The middle range argument goes through with E₀, since
V=o(M) and E₀√V=o(M). Replacing q+1 by the entire
seed output in the last comparison gives 2M≤o(M).
This proves (4). In particular if M is a fixed positive
fraction of a and s+Δ₁=o(√a), then even H≤a+O(E₀)
is insufficient. More generally (4) requires a seed row
of log size at least order (M/E₀)² when E₀³=o(M²).
