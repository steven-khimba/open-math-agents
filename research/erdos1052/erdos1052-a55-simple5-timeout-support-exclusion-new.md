# The timed exponent-55 simple-5 state is excluded

The first bounded continuation from the durable simple-5 frontier stopped
after 30 seconds while PARI was attempting to factor a 384-digit reduced
denominator. The state itself can be excluded without that factorisation.

The exact physical prefix has 21 rows, ending in `29^84`. The companion replay
reconstructs the residual abundance directly from this prefix and verifies
that the remaining dyadic budget is 17. Its denominator is exactly the integer
printed immediately before the wall-clock timeout.

Small-prime probes and gcds with the 21 prefix successors split that
denominator into 17 nontrivial pairwise-coprime blocks. Two of those blocks
are

\[
15910841603869390222570071509580353868204361488960344161899187
\]

and

\[
38557695222044763619470651584950821967566245715613503481602276867980339182661913405364919286222416046979121949171769441.
\]

PARI gives `ispseudoprime = 0` and `ispower = 0` for each. Thus both are
composite but not prime powers, and each contains at least two distinct prime
divisors. Every other nontrivial block contains at least one. Pairwise
coprimality makes all these supports distinct, so the residual denominator
requires at least `17+2=19` future physical bases. Every odd row costs at least
one dyadic unit, but only 17 units remain. This is a contradiction.

The certificate excludes this exact timed state. It does not by itself mark
the corresponding durable parent subtree complete, exclude every simple-5
branch, or exclude `a=55`; the search must incorporate the certificate and
continue or record the subtree as completed. The expensive 384-digit
factorisation need not be retried.

The separate
[`erdos1052-a55-simple5-timeout-provenance-replay.py`](erdos1052-a55-simple5-timeout-provenance-replay.py)
starts from the first state in the durable twelve-state frontier and follows
the actual scoped enumerator. It intercepts this exact denominator in the
support-prune callback, checks the 21-row prefix and budget 17, and raises
before denominator factorisation. A second guard rejects any attempted call to
the factor routine on the target. The replay has a 45-second alarm and does
not mutate the checkpoint.

[`erdos1052-a55-simple5-timeout-support-exclusion.py`](erdos1052-a55-simple5-timeout-support-exclusion.py)
checks the prefix primality and prime-power data, exact residual and budget,
gcd split, pairwise coprimality, compositeness/non-power certificates and final
support inequality.
