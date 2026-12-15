# Partial-support pruning at the exponent-55 frontier

This note records a sound but negative pruning result for the remaining
`a=55`, simple-3 phase.  It prevents the same unresolved denominator from
being sent repeatedly to an unbounded factorisation call.

The companion replay
[`erdos1052-a55-partial-support-checkpoint.py`](erdos1052-a55-partial-support-checkpoint.py)
reconstructs the frontier directly from its accepted row prefix.  It does not
rerun the search and does not attempt to factor the unresolved cofactor.

## Exact checkpoint

The prefix contains the fixed simple row 3 and sixteen accepted tail rows,
ending at

\[
11181882972658848000914380884284498316034300263674898664324775983528590631598032304437164160256928246835405513.
\]

PARI proves every prefix row prime except `25=5^2`; the replay checks that
these prime-power bases are distinct and coprime to the residual denominator.
Direct exact arithmetic then gives remaining dyadic budget

\[
55+1-\sum_{x\text{ in the prefix}}v_2(x+1)=30
\]

and reproduces the 242-digit residual denominator `N_242` recorded in
[`erdos1052-a55-pari-certified-frontier-new.md`](erdos1052-a55-pari-certified-frontier-new.md).
Thus the prefix is a direct checkpoint for this branch: later work can start
from the displayed residual rather than replaying the earlier search.

## A general sound count prune

Suppose a reduced residual denominator has certified factorisation

\[
D=\prod_{i=1}^{k}p_i^{f_i}\,C,
\]

where the displayed `p_i` are distinct proved primes, `C` is coprime to their
product, and `C` is proved composite but not a perfect power.  Then `C` has at
least two distinct prime divisors: a composite integer with only one distinct
prime divisor would be a prime power.  Therefore the denominator forces at
least `k+2` distinct future physical bases.  Any still-missing phase minimum
whose base is outside this support adds another compulsory base.  Since every
odd row costs at least one dyadic unit, the branch may be discarded whenever
this distinct-base lower bound, adjusted for any proved row-count parity,
exceeds the remaining budget.

This criterion uses only certified statements.  It neither treats `C` as a
prime nor invents its unknown prime factors.

## Application to the current cofactor

The first FactorDB decomposition left a 205-digit composite cofactor.  The
checkpoint gives the stronger exact identity

\[
N_{242}=N_{133}\frac{R+1}{2},
\]

where `R` is the final prefix row.  Moreover

\[
\frac{R+1}{2}=2459\,Q_{106},
\]

with

\[
Q_{106}=
2273664695538602684203818805263216412369723518437352310761442859603210783163487658486613290007508793581823.
\]

Consequently the stronger certified partial factorisation is

\[
\begin{split}
N_{242}={}&11^6\cdot683\cdot997\cdot2459\cdot2971\cdot9787\cdot15683
\cdot47017\cdot81031\cdot48912491\\
&\cdot171485959\cdot1226304887\cdot43839548142520315511
\cdot403311806328660760983941\\
&\cdot19574715158164317950614181186239\cdot Q_{106}.
\end{split}
\]

Exact recomposition and the gcd with `Q_106` are checked by the replay.  PARI
proves every displayed base prime and gives

```text
ispseudoprime(Q_106) = 0
ispower(Q_106) = 0
```

so the denominator has at least `15+2=17` distinct prime bases.  All phase
minimum bases are already discharged or occur in this support.  The saturated
3-column requires an even number of remaining rows, raising the compulsory-row
lower bound to 18.

The exact conclusion is therefore only

\[
18\le 30.
\]

The certified partial support does **not** prune this branch by row count or
minimum dyadic cost.

The replay also checks a relaxed abundance bound.  It keeps all fifteen known
bases compulsory with their denominator valuations and phase minima, but treats
the two or more unknown factors of `Q_106` merely as unrestricted optional
rows.  It also drops unavailable-base collision and unpaid-supplier
restrictions, and retains only the small saturated forbidden product
`3*5*7*13`.  These relaxations can only increase the upper bound.  Exact
rational comparison gives

\[
B\ge T,
\qquad
\frac{B-1}{T-1}
=16.47566358842347\ldots,
\]

where `T` is the exact residual target.  Thus this safe abundance relaxation
also cannot prune the branch.

Factoring `Q_106` might raise the support lower bound or sharpen the abundance
calculation, but no such factorisation is claimed here.  A continuation needs
either more certified prime support, a genuinely stronger structural bound, or
a search representation that can defer an unresolved composite denominator.
There is no exclusion of the simple-3 phase, no exclusion of `a=55`, and no UPN
solution claim.
