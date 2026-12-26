# A logarithmic row count outside a sparse set of exponents

Use the hypotheses, count s and constants κ,λ of
[OrdinaryRows](OrdinaryRows.md). In particular all transfers
to marked squares are free and one binary step per tree is free.
For A≥2 and S≥0 the number of exponents a∈[A,2A] for which
there is **any** unitary perfect n with ν₂(n)=a and s≤S is

    ≪ 2^(S/κ) (log(2A))^K,                                       (1)

for an absolute K. This counts each exponent just once, without
a size restriction on the odd part or a finiteness assumption.
In particular, for fixed 0<δ<1, outside O_δ(A^(1−δ)) exponents,

    s ≥ (1−δ)κ log a − O(log log a).                              (2)

The same proof for s* of OrdinaryRows (7) uses the larger constant
1/(2 log(1+λ)+log λ) in place of κ.

**A consequence for Mersenne primes.** If s=o(log a) along any
unbounded sequence of solutions, then along a sequence of x→∞
the count of primes of the form 2^t−1 with t≤x is at least
x^(1−o(1)). Thus the limsup of its log divided by log x is one.
This is only a necessary condition, not an upper bound on the
number of Mersenne primes.

## Counting the paths independently of n

For each a let P(a) be the product of **all distinct simple
candidate seed primes** dividing 2^a+1 obtainable as follows.
Start at a Mersenne prime 2^t−1 and apply any finite word of
steps y↦2^g y−1, 1≤g≤8, with all outputs prime powers of
distinct bases, also different from the starting prime. Require
the final top to be prime. Allow the empty
word. In the proof of OrdinaryRows every set-aside seed root
divides P(a). We claim

    ∑_{A≤a≤2A} log P(a) ≪ A (log(2A))^K.                           (3)

For clarity, these words do not have to occur in an actual n.
The [bounded nonunit count](EightSteps.md#counting-nonunit-steps)
is local to a single word of distinct prime powers. The gap
argument in [FreeStep](FreeStep.md#1-bounding-the-gaps-between-runs)
therefore bounds the total cost outside a longest unit run by
an absolute constant. This uses the run modulus on actual
prime powers, which likewise requires no unitary perfect number.
The input to the longest run minus one equals d 2^t−c, for
positive integers c,d of bounded size. For large t apply
[DenseDivisibility (4)](DenseDivisibility.md#application-to-chains-of-odd-prime-powers)
after removing dyadic factors, and for bounded t apply the run
modulus directly. Thus for some fixed B, at any t there are

    O((log(2t))^B) words,       total cost per word O((log(2t))^B).

Indeed only the longest run length is free after the two bounded
words either side have been specified. The corresponding top p
has log p between t−1 and t+O((log(2t))^B).

When p occurs for some a, let 2m be the order of 2 modulo p.
Then m divides a and 2^m≡−1 modulo p. The
[order estimate](SeedPathMass.md#2-a-bound-on-each-payment)
gives

    t ≪ √(m (log(2t))^B) + (log(2t))^B.

It applies to the whole prime p and follows just from its form
2^(t+g)−C, where g is the link cost and 2^g≤C<2^(g+1).
Absorbing the last term for large t and enlarging constants for
the finite exceptions gives m ≫ t²/(log(2t))^B. Thus for each
word the number of possible a in the interval is at most
2A/m ≪ A(log(2t))^B/t², by counting multiples up to 2A.
Also t≤2A+2 from p≤2^a+1. Counting duplicates only increases
the upper bound, so the left side of (3) is at most

    O(A ∑_{2≤t≤2A+2} (log(2t))^(2B)/t).

This proves (3). No conjecture about the distribution of
Mersenne primes was used in this summation.

## Application

The proof of OrdinaryRows (6), before estimating the initial
denominator, gives

    a ≤ H ≪ 2^(s/κ) [log P(a)+log(2a)].                            (4)

Sum over the exponents with s≤S, choosing one witness for
each. By (3) this gives (1). Taking S=(1−δ)κ log(2A)
minus a sufficiently large multiple of log log(2A) proves (2).

If s=o(log a), (4) gives log P(a)≥a^(1−o(1)). Every possible
t is at most a^(1/2+o(1)) by the order bound, so every top
accounts for at most a^(1/2+o(1)) bits. There must be at least
a^(1/2−o(1)) distinct indices since each has at most a
polylogarithmic number of words. The index assertion follows.
In fact the same argument with the actual set-aside product
shows the Mersenne primes may all be taken in n, with the
indices distinct by the disjoint path condition.

## Checks

The [finite replay](check_ordinary_rows.py) generates candidate
tops including paths through proper powers and compares direct
divisibility with order counts on 108 intervals.
[Transcript](ordinary_rows.log). These checks concern the local
order argument. The asymptotic estimates are written deductions
using the stated inputs.
