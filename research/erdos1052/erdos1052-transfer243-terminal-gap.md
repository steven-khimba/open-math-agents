# No transfer 243 with at most six binary terminals

Consider the three-residual-row core
\[
  3^5,\qquad 61,\qquad 31,
\]
with binary transfer \(D=3^5=243\).  Let \(a\ge1\) be the exponent
of 2 and suppose that the binary simple forest has at most six terminal
vertices.  The binary group identity gives its abundance as
\[
 A=\frac{243/128}{1+2^{-a}}.
\]
This note excludes the whole terminal-limited case, not arbitrary
binary forests.

## Exact rational gap

The companion [Python verifier](erdos1052-transfer243-terminal-gap.py)
adapts the existing
[bounded-terminal search](erdos1052-bounded-terminal-transfer.py)
for target \(T=243/128\).  It enumerates simple-forest prefixes,
retaining an over-approximation of possible primes and every permitted
child subset and transfer charge.  At each visited prefix of abundance
\(w<T\), it records:

1. the gap \(T-w\), covering a forest that stops at that prefix;
2. the exact gap between \(T\) and the existing geometric path upper
   bound at the state's horizon, covering all next primes beyond it;
3. the exact gap at each earlier candidate-loop break, covering all
   larger next primes in that child/charge class.

All recorded quantities are positive rational numbers, and the finite
search is exhaustive for its relaxed forest model.  Thus their minimum
\(g>0\) satisfies \(A\le T-g\) for every genuine forest under the
terminal cap.  The base-2 Fermat test in the search is one-sided: it
may retain composites, but cannot reject a genuine prime.  Python
optimisation is rejected because the exact assertions are part of the
certificate.

The six-terminal run visits 1,693,734 states and gives
\[
 g=\frac{309696343321589995922746601614699466961978840232130145005625811853360633290783799535}
 {118473107876543676579242609371414142043960018670783204472490490767796120623902912166192280161656998528}.
\]
Its largest next-prime search horizon is 12,361,767,433,361,896; this
horizon is **not** a bound on \(a\).  From
\[
 T-A=\frac{T}{2^a+1}\ge g
\]
it follows by exact integer arithmetic that
\[
 a\le \left\lfloor\log_2\left(\left\lfloor T/g\right\rfloor-1\right)\right\rfloor=59.
\]
The independently checked [Pratt-weight and supplier-collision
certificate](erdos1052-pratt-transfer.md) eliminates all \(a\le80\) for
this core.  Hence there is **no unitary perfect number with this
residual core and at most six binary terminals**.  Any remaining member
of this branch has at least seven binary terminals.

The five-terminal run is also checked: 149,105 states, largest horizon
596,490,394,104,994, and \(a\le50\).  It is subsumed by the six-terminal
conclusion.

## Reproduction

```text
python3 erdos1052-transfer243-terminal-gap.py
python3 erdos1052-transfer243-terminal-gap.py --terminals 6 --state-limit 2000000
python3 erdos1052-pratt-transfer-replay.py
```

The one-path and residual reductions used to reach this core are not
Lean-formalised by these scripts.  No conclusion is made for seven or
more binary terminals, other residual configurations, or Erdős 1052 as
a whole.
