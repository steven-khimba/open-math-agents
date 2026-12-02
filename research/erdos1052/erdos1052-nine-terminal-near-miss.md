# A nine-terminal local near miss at transfer 243

This example puts an upper bound on any universal abundance gap derived
from the listed local conditions alone.  It does **not** disprove a smaller
positive gap, and it is not a binary group or a solution of Erdos 1052.

The exact-budget uncapped search first found a forest of 36 distinct prime
rows.  The frozen certificate
`erdos1052-nine-terminal-near-miss-replay.py` checks it directly, without
rerunning that search.  Every successor identity is
of the form

\[
 p+1=2^{b_p}3^{c_p}\prod_{q\in C(p)}q,
\]

each simple child is used once, the five nonzero charges have `c_p=1`, and
the simple rows omit 3, 31 and 61.  PARI `isprime` proves all 36 rows prime.
The forest has nine terminals and eight seed roots

\[
6007,8191,97927,33673207,61520383,1073733343,
2147477503,4261412863.
\]

Its dyadic row cost is `U=179`.  Its exact abundance is

\[
A=
\frac{186198208215205496290539163798762565809676803345307664384}
{98079714615452879682088192461946826525774658109379444713},
\]

and

\[
\frac{243}{128}-A=
\frac{8746237558417802011470422124611092379824024107}
{12554203470777968599307288635129193795299156238000568923264}
\approx6.9667\cdot10^{-13}.
\]

Thus any universal gap based only on exact local transfer, primality and
unique supply is at most the displayed value.  A smaller positive gap can
still exist; indeed the independent uncapped search now tests precisely
that possibility.

The full binary seed equation fails.  Since all `3^5` charge is spent on
rows, the direct seed factor is one and the ledger forces

\[
a=U+7=186,
\qquad
R=2^{186}+1,
\]

where `R` is the product of the eight roots.  Instead

\[
R-(2^{186}+1)=
35992747153982724327038774175354289628905448.
\]

There is also a short certified reason that exponent 186 cannot work in the
transfer-243 core.  Since `186=3*62`,

\[
2^{62}+1\mid2^{186}+1.
\]

The existing order-spectrum replay gives

\[
W_3(2^{62}+1)=10>5
\]

(and in fact `W_5=4>1`), contradicting the required seed weights.  This is
the `q=31` case of the independently audited `v_2(a)=1` sieve.

The example therefore points to the exact seed/order/Pratt condition as the
effective obstruction beyond eight terminals.  It is globally excluded and
supplies no evidence for a surviving unitary perfect number.

Replay with `python3 erdos1052-nine-terminal-near-miss-replay.py`.

Replay the exact fixed-forest certificate with `python3 erdos1052-nine-terminal-near-miss-replay.py`.
