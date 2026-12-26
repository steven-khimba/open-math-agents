# Removing repeated powers from large returns by square spacing

Let n be unitary perfect. Start at any prime p with full power p^e,
N=e log p, using binary logs. Take any paths from p back to p with
nonempty odd interiors, distinct bases within and across interiors
and no internal p. Every edge carries the entire part of the parent's
successor supported at the child. At every interior vertex divide its
full power by the incoming edge and sum the logs of these quotients
to obtain J. On each path write p^h for its last edge and H=h log p.
Set

    B=N+1_{p=2}−ΣH+2J.

**Result.** Uniformly as N grows, the sum of H on paths containing
even one interior prime of exponent greater than one is

    ≪ B √(N/log N).                                               (1)

More precisely, outside a family of at most this total weight, every
path consists entirely of primes occurring once in n, and all their
log sizes lie between H−1 and H+(log N)/16, with H≥√(N/log N).
This statement makes no assumption on path lengths, n's size or
the number of split primes. The proof uses elementary arithmetic.

Thus if B=o(√(N log N)), the all-simple paths carry (1−o(1))N
bits. If a positive fraction of N returns along paths containing
repeated powers, then B ≫ √(N log N). There is no contradiction
if the all-simple paths carry almost all the weight.

## Small coefficients along a complete path

Use [PathSpacing](PathSpacing.md) with v=log(4AC), where C is
the product of the extra input ratios along the path and A is
the product of all remaining output factors after removing the
outgoing path edge at each vertex. Then Σv≤3B+O(1). For H>4v
the local collision gives H²≤14Nv. Put L=(log N)/16 and
R=√(14N/L). Discard H≤Rv at a total cost O((B+1)√(N/log N)).
The rest have v<L, 2R≤H<√(14NL). Discard paths meeting a base
≤8·2^L. There are at most 8·2^L by disjointness. All inputs on
surviving paths are now whole, since C<2^L.

For a surviving path write Q_i for its successive full powers,
Q_i+1=o_i Q_(i+1) before the end and Q_s+1=o_s p^h.
Each o_i≤A<2^L, with o_i≥2 except possibly at the end.
Iteration on every suffix gives

    Q_i=A_i p^h−E_i,       1≤E_i≤2A_i−1,      A_i≤A.             (2)

Indeed the last E is one, and prepending o replaces (A',E')
by (oA',oE'+1). Also Q_i≥Q_s≥p^h−1 since whole powers decrease.

## Excluding odd factors of an interior exponent

Suppose Q_i=q^f with an odd prime l dividing f. Write w=q^(f/l)
and Q_i+1=o_i r^j, where r is the next base, possibly p. Since
w+1>o_i, the factor w+1 of Q_i+1 must contain r. If r is odd,
lifting gives ν_r((w^l+1)/(w+1))=ν_r(l). If r=2 this quotient
is odd. Thus the quotient is at most l o_i. But it is greater
than w^(l−1)/2, which exceeds l o_i since w>8o_i and l≥3.
Therefore every surviving exponent is a power of two. This
argument permits odd factors in o_i and works at the final row.

## Spacing for the squares

A nonsimple survivor has some Q_i=x². Pick one such vertex per
path. Group these choices by E=E_i alone. There is no need to
fix A_i. If x<y are two selected square roots in one group and
both H values are in [T,3T/2), then

    p^min(h₁,h₂) divides (y−x)(y+x).

Neither root is divisible by p. For odd p one factor therefore
contains the entire prime power. At 2 the roots are odd, and
exactly one of the two factors has valuation one. In either
case y+x≥2^(T−1). Yet (2) gives

    y+x < 2^(1+3T/4+L/2) < 2^(T−1)

for large N, since T≥2R. Distinct choices have different roots
by disjointness. Thus there is at most one per E per interval.
This adapts the gap between squares in [AllRuns](AllRuns.md)
to variable coefficients and an arbitrary starting prime.

Geometric intervals from 2R to √(14NL) and E<2^(L+1) give at
most O(2^L log N) discarded paths including the earlier small
bases. Their total H is O(2^L log N √(NL))=o(N/√log N).
The bound B≫√(N log log N) of PathSpacing absorbs this error
into (1). In applications just needing o(N) lost weight one
does not need that last global bound.

## Consequences at 2

The radical version of [PathDivisors](PathDivisors.md) now holds
**without abc**. In fact let P be the product of the odd primes
occurring exactly once in n. Then

    B² log(2+(log P)/a) ≫ a log log a log log log a,   a=ν₂(n).

To see this take m=ceil(32(1+(log P)/a)). If B≥√a (log a)^(1/4)
the inequality holds directly. Otherwise (1) leaves (1−o(1))a
bits on simple paths with every interior log at least H−1≥H/2.
Those with more than m vertices account for ≤2 log P/m bits.
Apply (2) of PathDivisors to the remaining paths. In particular
if B≤C√(a log log a), the product P has log at least
a (log log a)^δ for some δ>0 depending on C and large a.

In [InternalPairs](InternalPairs.md) the suppliers in the first
alternative may all be required to occur once in n. Delete the
nonsimple paths before testing the number of suppliers, at o(a)
lost weight by (1). The small-target deletion still costs o(a).
Every retained link now joins actual primes.

[Lean](SimplePaths.lean) checks square splitting at 2, the product
and gap implications and the suffix bound ([axioms](SimplePaths.log)).
[Integer checks](check_simple_paths.py) test local square congruences,
lifted factors and whole paths ([counts](simple_paths.log)).
The three repeated single-vertex loops are synthetic. None of the
16 whole paths in the five examples contained a repeated power.
The estimates and their combination remain written proofs.
