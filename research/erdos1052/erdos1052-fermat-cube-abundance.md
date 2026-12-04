# Excluding odd multiples of a Fermat cube exponent

Let $p=2^a+1$ be one of $3,5,17,257,65537$.
There is no unitary perfect number with binary exponent
$a$ and full odd row $p^E$ for any $E\equiv3\pmod6$.
The row need not be the largest. No assumption on
suppliers or overlap is needed.

Since $E/3$ is odd, $p^3+1$ divides $p^E+1$, and the
quotient is odd. Thus the row $p^E$ pays the fixed
dyadic cost $v_2(p^3+1)$, has abundance at most
$1+1/p^3$, and forces an odd row with exponent at
least $m_q=v_q(p^3+1)$ at every odd prime $q$ of its
successor. These bases are distinct from $p$.

For each such $q$, there are at most two costs to
consider. If $q\equiv1\pmod4$, every exponent has
cost one, so the abundance is bounded by the value
at $m_q$. The same single bound suffices if $m_q$
is even, since its cost is one. Otherwise, odd
exponents have cost $v_2(q+1)$ and abundance at
most $1+q^{-m_q}$. Even exponents have cost one
and abundance at most $1+q^{-(m_q+1)}$.

For each sum of compulsory costs, take the largest
product of their permitted factors. If $b$ units of
the total $a+1$ remain, there are at most $b$ other
rows. An upper bound for their product is obtained
by taking the $b$ smallest odd primes outside the
compulsory bases, including $p$ among the exclusions,
and giving each exponent one. Indeed, the actual
bases are distinct and their sorted values are
coordinatewise at least those used for the bound.
The actual exponents and dyadic costs can only
lower their contribution.

The [exact rational replay](erdos1052-fermat-cube-abundance.py)
verifies the successor factorizations and maximises
over the possible compulsory costs. For $p=65537$,
the required odd bases of $p^3+1$ are
$3^3,7,11,13,97,241,331,673$. The largest permitted
upper bound is
$$
 \frac{1380070895526488309760}{692178370700845417847}
 < \frac{131072}{65537}.
$$
The right side is the required odd abundance
$2(p-1)/p$. The same strict inequality holds at
the other four primes, with the replay rejecting
$p=3$ already for lack of dyadic units.

This supersedes the [finite two-supplier cube analysis](erdos1052-upward-supplier-height.md#reconstructing-the-upper-rows-with-two-terminal-suppliers)
at these five seeds. The descending replay in that
analysis remains applicable to other seed exponents.
