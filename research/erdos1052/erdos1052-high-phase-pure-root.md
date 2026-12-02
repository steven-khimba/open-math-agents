# High-phase fixed-transfer pure-root normal form

Fix an odd binary transfer `D` and write the binary exponent as
`a=2^t m`, with `m` odd and `t>=1`. Let `m0` be the repeated-supported
part of `2^a+1`, let `R` be the simple seed roots, and let `mp` be the
repeated-supported part of `p+1` for each simple row. The compressed
identity is

`m0 * product_p mp = D`.

## Lemma

1. Every `q in R` is `1 mod 2^(t+1)`, hence `v2(q+1)=1`.
2. `m0=1 mod 2^(t+1)`. Therefore `m0=1` if `2^(t+1)>D-1`.
3. At most `Omega(D)` root components contain any row with `mp>1`.
   Every other root component is completely pure and cost-one-rooted.
4. If `m0=1` and `a>=4`, an even number of roots have exact phase
   `v2(q-1)=t+1`.
5. More generally, when `m0=1`, either the seed has the single root
   `q=2^a+1`, or the minimum of `v2(q-1)` over all roots is attained
   by an even number of roots (and hence by at least two).

For (1), `ord_q(2)` divides `2a` but not `a`, so its 2-adic valuation
is exactly `t+1`; it divides `q-1`. Actual seed balance is

`2^a+1 = m0 * product_(q in R) q`.

Reduction modulo `2^(t+1)` proves (2), and `m0<=D` proves the stated
cutoff. Every charged row consumes at least one prime factor counted
with multiplicity in `D`; disjoint impure components each contain one,
proving (3). For (4), write `q=1+2^(t+1)u_q` and reduce the seed balance
modulo `2^(t+2)`. The sum of the `u_q` is even; `u_q` is odd exactly at
the roots of minimal phase.

For (5), let `s=min_q v2(q-1)`. If `s<a`, reduce the root product
modulo `2^(s+1)`: only roots with exact phase `s` contribute after
division by `2^s`, and each contributes an odd coefficient. Their
number is therefore even. If `s>=a`, every root is at least `2^a+1`,
while their product is exactly `2^a+1`; there is exactly one root and
it equals the whole seed. Thus the non-Fermat-root branch always
supplies a pair of roots at the lowest 2-adic phase.

For a general fixed transfer `D>1`, the sharper effective cutoff is

`t > max_(d|D, d>1) (v2(d-1)-1)`.

Indeed `m0` is a divisor of `D`, and every nonunit choice must satisfy
`v2(m0-1)>=t+1`.  In the actual `D=243` core there is a stronger
immediate conclusion: every even `a` gives `2^a+1=2 mod 3`, so its
repeated-supported part is coprime to 3. Since `D=3^5`, this forces
`m0=1` for every `t>=1`, without any phase cutoff.

Thus high phase reduces the general problem to boundedly many impure
components plus a potentially unbounded collection of pure components.
It does not bound the pure components.

## Sharp local example

There are two disjoint branching prime stars

```
P = 233044237
P+1 = 2 * (2^3-1) * (2^7-1) * (2^17-1)

Q = 18444457085229875197
Q+1 = 2 * (2^13-1) * (2^19-1) * (2^31-1).
```

All eight nodes are distinct primes. The six children are Mersenne
terminals. The roots have exact orders `P-1` and `Q-1`. Put

```
hP = 116522118
hQ = 9222228542614937598
A  = lcm(hP,hQ) = 59699644581419210408710698.
```

The quotients `A/hP=512346030145274311` and `A/hQ=6473451` are odd,
so both roots divide `2^A+1`, each to exact valuation one. Also
`v2(A)=1` and both roots have `v2(root-1)=2`.

Their Pratt trees are disjoint and have zero 3-, 31- and 61-weight.
These local components contribute zero 3-, 31- and 61-weight; they do not supply the required total 3-weight of a complete `D=243` seed. This is not
a full candidate: the other seed factors, required transfer, abundance
and global balance are unassigned. It shows that phase, order,
primality, purity, cost-one roots and these forbidden weights do not
exclude two simultaneous branching pure components.

Replay: `python3 erdos1052-high-phase-pure-root-replay.py`.
