# Consecutive powerful progressions under rational rescaling

## An example without squares

The common difference is 4,458,456.

    15344450649475200 = 43795620² · 2³
    15344450653933656 =  8428471² · 6³
    15344450658392112 = 23839316² · 3³

The whole interval lies strictly between 123872719² and 123872720².
[ZeroSquares.lean](ZeroSquares.lean), theorem consecutive_no_squares, proves
that all three are powerful in the prime-divisor definition, that they
are in increasing arithmetic progression, that the interval contains no
square and that its only interior powerful integer is the middle term.
[Kernel audit](ZeroSquares.log). The untrusted [generator](make_zero.py)
supplies integer root hints. Since 1727⁵ exceeds the last term, every
interior product x²y³ has x or y at most 1726. For each fixed small
factor the certificate bounds the last product at or below the left
endpoint and checks the next product, skipping the middle term if needed.
This adapts the [wiki interval lemmas](wiki/README.md).

This establishes nonemptiness of A₀ in [van Doorn, §5](https://arxiv.org/pdf/2605.06697#page=8).
Conjecture 7 predicts logarithmic growth in each class. One example
does not establish that growth or decide [#938](https://www.erdosproblems.com/938).

## Reduction to primitive ratios

Call a triple clean if the only permitted powerful integer strictly
between its endpoints is its middle term. Write the middle and gap as
b=gu and d=gv, with g=gcd(b,d), u>v>0 and gcd(u,v)=1. Positive rational
rescalings that preserve integrality correspond exactly to positive
integer choices of g, by Bézout's identity.

Let T be the product of the distinct primes having exponent exactly one
in **at least one** of u−v, u, u+v, testing the three separately.
The three scaled terms are powerful precisely when g is powerful and T
divides g. Indeed, each prime misses at least one primitive entry, so
exponent one in g is impossible. Each deficient prime requires a factor
in g. Conversely these conditions leave no exponent one.

For a clean triple, d²<4b. If b=k² the preceding square forces
d≤2k−1. Otherwise k²<b<(k+1)², and both endpoints lie in the closed
square interval, so 2d≤2k+1 and d²<b. Hence

    g v² < 4u,   and even   g v² < u   when gu is nonsquare.

Thus each ratio has only finitely many possible scales. For example,
in the [D=23 example](exact23.md), u=(x−1)² and v=2x−3 are coprime
since v=2(x−1)−1. For x≥5 the upper bound 4u/v² is below 2,
so only the original scale is possible.

**Descent.** Take any successful g. Let S be the product of primes
dividing T whose exponent in g is exactly three. Then h=T²S is
successful too. Its terms are powerful by the criterion above.
The quotient q=g/h is powerful. At primes in T the residual exponent
is zero for exponents two and three, and at least two otherwise.
Outside T nothing changes. An extra powerful integer at scale h would
multiply by q to give an extra one at scale g, a contradiction.
This implication only goes downwards. [RayBound.lean](RayBound.lean)
checks the square bounds, cancellation and the interval implication
for powerful multipliers. The valuation argument is a written proof.
[Lean audit](RayBound.log).

Consequently #938 has infinitely many examples if and only if infinitely
many coprime pairs u>v>0 have a clean triple at some scale T²S with
S dividing T. It suffices to test pairs with Tv<2√u. Distinct ratios
give distinct triples, and any finite list of ratios accounts for only
finitely many triples. There is no bound here on the number of ratios.

## Finite checks

- [Full sweep](through-zero.log) of 268,837,189 positive powerful integers
  up to 123872720², including two more squares for boundary coverage,
  gave [35 triples](through-zero.csv) ordered by first term. The first
  34 have one square each. Minimality of the example above is computational.
  The sweep uses the unique representation x²y³ with squarefree y,
  determined by the odd prime exponents.
- The [31 triples](triples.csv) through 10¹⁶ give ten primitive ratios.
  Searching all their rational rescalings gave [385 triples](rays.csv),
  358 with one square and 27 with none. An [independent checker](verify_rays.cpp)
  scanned 3,138,588 scales, identified 1,090 powerful triples and
  checked the intervals from the opposite endpoint, confirming exactly
  the same set. [Search log](rays.log) and [verification log](verify_rays.log).
- [Descent](descent.log) leaves 14 representatives, each with one square.
  All 27 squareless cases have (u,v)=(71039123397841,20641), T=2.
  Thirteen descend to g=4 and fourteen to g=8. The displayed example
  has g=216 and is 54 times the g=4 triple. The descent need not preserve
  the number of squares.

Run from this directory with assertions enabled.

```sh
bash check.sh ZeroSquares
bash check.sh RayBound
clang++ -O3 -std=c++17 enumerate.cpp -o /tmp/e938_sweep
/tmp/e938_sweep 123872720 > through-zero.csv 2> through-zero.log
python3 rays.py > rays.log
clang++ -O3 -std=c++17 -Wall -Wextra verify_rays.cpp -o /tmp/e938_verify_rays
/tmp/e938_verify_rays > verify_rays.log
python3 descent.py > descent.log
```
