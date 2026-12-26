# A divisor recurrence for paths of large binary weight

Use the paths of [EndpointSupply](EndpointSupply.md). In a unitary
perfect n let a=ν₂(n). Select any paths from 2 back to 2 with
distinct odd interior vertices, disjoint across paths. At each odd
vertex the input is the full payment from the preceding vertex and
the extra input is its full power divided by that payment. Let J sum
the logs of all extra inputs. At each endpoint keep its full binary
payment 2^h. Put B=a+1−Σh+2J. Logs are binary.

**Result.** With b=log log a, for all sufficiently large a,

    B² log(2 + (log n)/a) ≫ a b log b.                              (1)

More locally, if at least a/4 of the retained bits lie on paths
with at most m odd vertices, then

    B² log(2+m) ≫ a b log b.                                       (2)

The fraction 1/4 can be replaced by any positive fixed fraction,
with a change in the constant. No restriction is needed on split
primes, on the number of paths, or on the factorisation of a.
These two bounds are elementary.

In particular log n=O(a) gives B ≫ √(a log log a log log log a).
Conversely B≤C√(a log log a) forces log n ≫ a (log log a)^δ
for some δ>0 depending only on C. In that case for a suitable δ
at least half the binary weight is on paths of more than
(log log a)^δ odd vertices. The [square spacing argument](SimplePaths.md) now proves the same
growth for the log product of simple primes alone without abc.

The previous [path bound](PathSpacing.md) alone gives B² ≫ a b.
The gain in (1) is useful only when log n/a grows slowly enough.
There is no general upper bound of that size proved here.

## Recovering the multipliers by divisibility

First take a path with no extra inputs. Let X be the first edge.
Write the full powers in order as Q₁=X,...,Q_s, so

    Q_i+1 = o_i Q_(i+1)     (i<s),      Q_s+1=u 2^h,

with every o_i even positive and u odd. Set P₀=1, R₀=2 and

    P_i=P_(i−1)o_i,     R_i=R_(i−1)+P_i.

Then R_i≤2P_i by induction. With A=P_(s−1)u and S=R_(s−1),

    X−1=A 2^h−S.

Fix h and the reduced ratio S/A=f/g. **Start at N₀=2g.
At each step choose an even divisor o_i of the present integer and set**

    N_i = g + N_(i−1)/o_i.                                        (3)

At the end u=N_(s−1)/f is forced. Indeed gS=fA. After any
prefix of length i, P_i divides both A and S−R_i. Thus P_i
divides gR_i. The integers N_i=gR_i/P_i satisfy (3), proving
the divisibility at every step. They never exceed 2g. This
restriction also applies when two consecutive multipliers have
common factors. No coprimality cancellation between them is used.

## Counting short paths in a class

Suppose 4A≤2^L and 1≤m≤L^(1/16). At fixed h and S/A, the
number of possible words with s≤m is at most

    2^(C₀ L log(2+m)/log L)                                       (4)

for an absolute C₀ and large L. Take σ=4 log(2+m)/log L.
For each state N≤2g≤2^(L+1),

    Σ_{o|N} o^(−σ) ≤ ∏_{r|N prime}(1−r^(−σ))^(−1).

Primes below √L contribute O(√L log log L) to the log of this
product since σ≫1/log L. The other primes number O(L/log L)
by their product, and each r^(−σ)≤(2+m)^(−2). Thus a uniform
log bound for one step is

    D=O(√L log log L + L/((2+m)² log L)).

At each depth j the sum of P_j^(−σ) is at most 2^(jD) by
induction on (3). Every retained word has P_j≤2^L, and its
terminal u is forced. Summing over depths gives at most
m 2^(σL+mD) words, proving (4). Each word fixes X, so disjoint
paths give distinct words at fixed h and ratio.

## Using the spacing between classes

Choose a small absolute c>0 and let

    L=c b log b / log(2+m),     R=√(14a/L).

If log(2+m)≥(log b)/32, (2) follows from PathSpacing. Otherwise
L≫b and m≤L^(1/16) eventually. Suppose B≤√(aL)/1000.
On a general path let A multiply the leftover outputs including u,
C multiply the extra inputs and v=log(4AC). As in EndpointSupply,
Σv≤3B+5. Paths with h≤Rv therefore carry less than a/32 bits
eventually. The remaining paths satisfy

    h<√(14aL),     v<L,     h>2R,

by the collision of PathSpacing. Any with C>1 contains a base
below 2^L. There are at most 2^L such paths by disjointness.
First bases dividing a cost at most another log a paths.
Together these deletions cost o(a) bits since L=O(b log b).
In particular, under the hypothesis of (2) at least a/8 bits
remain on whole paths of length at most m.

Group the surviving paths by c'=a/d where 2d is the order of 2
modulo the first base. Within each group use classes A 2^h/S.
By [the spacing argument](EndpointSupply.md#capacity-for-a-fixed-u),
h<M_(c')=√(14aL)/c', distinct classes have h separated by at
least (log a)/2 and h within one class varies by at most 2L.
At fixed h the class fixes S/A. By (4) the number of short paths
in a class is bounded by

    (1+2L) 2^(C₀ L log(2+m)/log L) ≤ (log a)^(1/2)

on choosing c small enough. Thus the sum of h on all such paths
is at most

    (log a)^(1/2) Σ_{c'≤a} M_(c') (1+2M_(c')/log a) = o(a),

contradicting a/8. This proves (2). For any other fixed positive
fraction reduce the constant 1/1000 if necessary.

For (1) take m=ceil(32(1+(log n)/a)). In the same contradiction
argument there are at least 3a/4 surviving bits before restricting
length. On every surviving path the whole powers decrease and the
last has log at least h−1. Thus paths longer than m contribute
at most 2 log n/m bits by disjointness, giving the required
short paths. The claim about half the weight follows by applying
(2) with m=floor(b^δ) and sufficiently small δ, since Σh≥a+1−B.

## Earlier alternative argument using rational abc

[SimplePaths](SimplePaths.md) removes this dependency and strengthens the conclusion.

One may replace log n in (1) by log rad(n) using the
[external rational abc inequality](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L459-L467)
in the form and with the provenance recorded in [Height](Height.md).
This is an implication of the statement, whose formal proof was
not rebuilt here.

Indeed at consecutive surviving powers Q_i=q_i^e and Q_(i+1)
the identity Q_i+1=o_i Q_(i+1) and the abc inequality with a
fixed loss of 1/4 give

    log q_i + log q_(i+1) ≥ (3/4) log(Q_i+1) − L − O(1) ≥ h/2

eventually, since h>2R and L=o(R). Pair consecutive vertices
disjointly. A path of length s≥2 therefore uses at least sh/6
bits of the radical. Take m=ceil(64(1+(log rad(n))/a)) in the
previous argument. Long paths now use at most 6 log rad(n)/m
bits of retained binary payment, which suffices.

[Lean](PathDivisors.lean) checks divisibility after reduction,
the state transition, prefix growth and terminal uniqueness
([axioms](PathDivisors.log)). The [integer test](check_path_divisors.py)
enumerates all multiplier strings with A≤384 and checks that
reconstruction gives exactly the original sets in all 1,680
classes ([counts](path_divisors.log)). The asymptotic proof
is written and the strings need not come from unitary perfect n.
