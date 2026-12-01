# No transfer 243 with at most eight binary terminals

Consider the three-residual-row core
\[
  3^5,\qquad 61,\qquad 31,
\]
with binary transfer \(D=3^5=243\).  Let \(a\ge1\) be the exponent
of 2 and suppose that the binary simple forest has at most eight terminal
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
For seven terminals, the specified residual core supplies an extra
safe restriction: 31 and 61 are already simple residual rows and cannot
also be binary-forest vertices. The `--exclude-residual` run discards
candidates divisible by these primes; this cannot discard a genuine
binary prime. The search visits 333,011 states, with largest horizon
118,991,028,711,475,026, and its exact gap gives \(a\le56\). Its
minimum gap is
\[
 \frac{11036861707965542440756053133442409008531726833857339805836374899799476831294764589654666534969}
 {676122016823721952511893312094039952878907529132445356081218254618783658884504990687737618678033337145278763392}.
\]
The same residual-filtered search with eight terminals visits 1,083,283
states, with largest horizon 1,324,722,487,473,013,031, and its exact
gap gives \(a\le62\). The gap is
\[
 \frac{172318260707684540513799528860479835789472834066945508498520529359902859440949037653712167229634341507446955852939491217}
 {744282853678701125485291650698683821005226974778076223163827791783983472661310035793369419910138694976769391380825404902889743035355313536}.
\]
The independently checked [Pratt-weight and supplier-collision
certificate](erdos1052-pratt-transfer.md) eliminates all \(a\le80\) for
this core. Hence there is **no unitary perfect number with this
residual core and at most eight binary terminals**. Any remaining member
of this branch has at least nine binary terminals.

The five-terminal run is also checked: 149,105 states, largest horizon
596,490,394,104,994, and \(a\le50\). It is subsumed by the eight-terminal
conclusion.

## Reproduction

```text
python3 erdos1052-transfer243-terminal-gap.py
python3 erdos1052-transfer243-terminal-gap.py --terminals 6 --state-limit 2000000
python3 erdos1052-transfer243-terminal-gap.py --terminals 7 --exclude-residual --state-limit 400000
python3 erdos1052-transfer243-terminal-gap.py --terminals 8 --exclude-residual --state-limit 1500000
python3 erdos1052-pratt-transfer-replay.py
```

The one-path and residual reductions used to reach this core are not
Lean-formalised by these scripts. This older certificate alone makes no conclusion for nine or more binary terminals. The later [uncapped certificate](erdos1052-uncapped-243-gap.md) excludes this specific core for every terminal count; other residual configurations and Erdős 1052 as a whole remain open.
