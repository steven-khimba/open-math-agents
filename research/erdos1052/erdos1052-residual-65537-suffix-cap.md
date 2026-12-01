# Dyadic cost in the direct transfer 65,537 branch

The direct branch with binary exponent 16 has odd abundance \(2^{17}/65537\) and odd dyadic cost 17. Its forced first four components \((3,5,7,13)\) have total cost seven. The two remaining fifth components, 73 and 109, each cost one. The [exact certificate](erdos1052-residual-65537-suffix-cap.py) bounds the continuation from either fifth component.

[Pull request #136643](https://github.com/lefttosolve2/open-math-agents/pull/136643) studies a repeated base 65,537 alongside a simple 63,487. Its exponent divisibility condition applies to that branch. The direct branch here has no room for a simple 63,487 because \(63487+1=2^{11}\cdot31\) already exceeds the cost left after the forced first four.

## Both fifth components

Every future component is 1 modulo 3 because the simple 3 has already received its one incoming factor. The remaining target is \(-1\) modulo 3 after either fifth component, so the number of future components is odd. The successor of 73 or 109 forces another repeated base, respectively 37 or 11, besides 65,537.

The exponent at 65,537 is even. If its valuation at 2 is one, its odd cyclotomic factor has new prime divisors 8,681 and 49,477. At higher valuations no known base can receive the cyclotomic factor, by the multiplicative orders of 65,537 at the known bases. Hence the factor always requires a new recipient. Such a recipient has base 1 modulo 4, since it divides a sum of two squares. A component of cost at least six has a separate base from those three required components. The remaining budget of nine can then only hold four components with costs \((6,1,1,1)\). This contradicts the odd component count. In particular a simple 3,967, of cost seven, is excluded.

## Continuation after 73

The certificate excludes costs five and four, and rules out any five-component continuation. A cost-five component requires exactly four other components, all with cost one, so there are at most two new recipients for the cyclotomic factor of 65,537. Valuations three, four and six each require at least three. At valuations one and two, the exact abundance band for the cost-five value allows only 607 and 799. The former would send to a base outside the available slots and the latter is composite with two different prime divisors. At the higher valuations at least one recipient component exceeds \(65537^{15}\). Exact rational bounds on the remaining pair, of costs five and one, give no pair of integers in the necessary residue classes.

A cost-four component would also force five future components. The three obligatory cost-one components leave a pair with costs four and two, so the entire cyclotomic factor must go to one new base. The same restriction applies to a pair of cost-three components in a five-component continuation. In these cases the sole recipient exceeds \(65537^{31}\), and the corresponding rational pair bands are empty. With all costs at most three, a five-component continuation would otherwise require more than two non-unit costs. Three components cannot spend the budget of nine because all three obligatory components have cost one. Thus there are seven or nine future components. Seven allows one cost-three component or two cost-two components. Nine requires every component to have cost one.

The bounds apply before any sixth-component choice. A prefix replay from fifth component 73 may reject future atoms with cost above three and branches that cannot accommodate at least seven future atoms. After fifth component 109, the general cost-five result holds even before choosing the sixth component. The separate [109/157 certificate](erdos1052-residual-65537-109-157-eight-11.py) applies to that live continuation, where the stronger eight-component, unit-cost condition is already available.

## Whole-prefix replay and the abundance bounds

In the segmented replay, the exact atom predicate is used to
enumerate candidates. The conservative abundance bounds use
only the periodic exclusions declared as reserved or saturated
successor primes, so they do not depend on any unstated period
of the atom predicate. Earlier runs with arbitrary residue
filters in the abundance bound did not certify their reported
state counts. The [regression check](erdos1052-prefix-mass-check.py)
includes the missed even-exponent class at 37. After 709
saturates the base 5, \(37^2\equiv-1\bmod5\) fails the successor
filter, but \(37^4\equiv1\bmod5\) is admissible at that column.

The [corrected replays](erdos1052-residual-65537-73-sixths.py)
exclude the entire sixth-component continuations at 613, 673,
709 and 877, in 1,018,791, 600,493, 200,321 and 3,765,821
states respectively. The [577 replay](erdos1052-residual-65537-73-577.py)
excludes its branch in 2,746,532 states. The [541 support sieve](erdos1052-residual-65537-73-541-closed.py)
excludes every possible exponent at 65,537, and the
[961 replay](erdos1052-residual-65537-73-961.py) excludes its
branch in 15,808,429 states. The [corrected frontier](erdos1052-residual-65537-73-frontier.py)
confirms these are all seven sixth components after 73.

After 109 and 157, the eight-future-component case
[forces \(128\mid v_{65537}(n)\)](erdos1052-residual-65537-109-157-eight-q5.py).
For this branch the [bounds at a later prefix](erdos1052-residual-65537-109-144961-3191737.py)
use the divisibility together with the exponent lower bounds at
11 and 79.

The [ordered abundance bound](erdos1052-residual-65537-109-157-exact-exponent.py)
forces that exponent to be exactly 128. The
[whole 109/157 certificate](erdos1052-residual-65537-109-157-closed.py)
then bounds the contribution from its required prime factors
and excludes both remaining abundance bands. The
[complete residual verifier](erdos1052-residual-65537-complete.py)
assembles all these cases with the 109/193 and 109/241 replays.
