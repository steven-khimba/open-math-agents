# Experiment 03: local conservation and potential search

## Result

This experiment gives an exact obstruction, not a proof of Erdős 1052.
No strictly increasing vertex-local potential can work on all supplier
edges, even if it is allowed an arbitrary value at every concrete vertex
and even if the graph is restricted to odd edges of multiplicity at most
two. Receiver-local linear conservation laws built from exponent, residue,
size or similar features collapse to the already-known column identity.

The useful survivor is therefore **non-local cut information**: a successful
potential must depend on ancestry, a cut defect, exact order, or another
quantity not determined by one vertex or one receiver.

## Reproduction

From the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 ten/03_potential_search.py
```

The exact captured output is in `ten/03_potential_search.log`. The program
uses exact factorisation and rational arithmetic for the graph and
conservation checks; SciPy HiGHS solves the two small linear programmes.

## Optimisation 1: the enlarged potential class

For every odd vertex `v`, give the optimiser a free variable `phi(v)` in
`[-1,1]`, rather than prescribing an affine expression in local features.
It maximises a common margin `delta` subject to

```text
phi(target) - phi(source) >= delta
```

on every odd supplier edge. This class contains every vertex formula made
from local type (simple or repeated), dyadic cost, exponent, prime size and
residue. Thus a failure here is stronger than failure of any one engineered
formula using those features.

The exact known examples `90` and Wall's fifth unitary perfect number force
`delta = 0`. Their low-multiplicity subgraphs contain, respectively,

```text
3^2 -> 5 -> 3^2
5^4 -> 313 -> 157 -> 79 -> 5^4.
```

Every odd edge in both certificates has multiplicity one. Summing the
inequalities around a cycle of length `L` gives

```text
0 >= L * delta,
```

which is the analytical certificate `delta <= 0`. The optimiser's zero is
therefore exact rather than numerical evidence. The log also records every
cycle edge's simple/repeated type, `v_2(p^e+1)`, multiplicity, bit length and
residue modulo eight.

## Optimisation 2: can the repeated source pay for the cycle?

On an abstract directed cycle of length `L`, require unit increase on every
edge and allow a non-negative recharge `R` only on the edge leaving the sole
repeated source. The LP minimises `R`. It returns

```text
R = L
```

exactly for `L = 2,3,4,5,8,13,21,34`. Summing the edge constraints proves
`R >= L`; equality is attained by taking the potential values after the
repeated edge to be `-(L-1), ..., -1`. Consequently, merely assigning a
fixed bonus to a repeated source cannot control cycles of unbounded length.
This is a falsifiable abstract obstruction; it does not assert that every
such abstract cycle is arithmetically realisable.

## Conservation-law audit

Let `m_{p,q}=v_q(p^{e_p}+1)` and let `w(q)` be any receiver-local weight,
including any combination of exponent, size and residue. Exact column
conservation gives

```text
sum_p m_{p,q} = e_q       for odd q,
sum_p m_{p,2} = a + 1.
```

Therefore, identically,

```text
sum_(p,q) m_{p,q} w(q) - sum_q e_q w(q) = w(2).
```

The script tests a non-trivial rational weight combining `q mod 8`, `e_q`
and `floor(log_2 q)` on all five known examples. Each defect is exactly
`w(2)`. Changing receiver-local coefficients cannot turn this tautology
into a bound on the number of sources or on the repeated exponent mass.

## What this closes and what remains

This closes the proposed strategy class consisting of:

1. a strictly monotone potential determined at one vertex;
2. the same potential after discarding high-multiplicity edges;
3. an `L`-independent recharge attached only to a repeated source; and
4. receiver-local additive conservation weights.

It does not rule out an edge potential using exact multiplicative order or
a non-local potential. The next viable optimisation should add cut-level
features: boundary capacity defect, simple-root ancestry depth, cumulative
logarithmic height drop, and exact order labels. Those are capable of seeing
the cycle as a whole and therefore do not collapse under the certificates
above.
