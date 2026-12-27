# Three rigorous refinements of the finite budget search

This note records three compatible strengthenings of [Tree56](Tree56.md).
They do not change its conclusion, but they reduce the replay tree and expose
more of the divisibility information already present in the state.  A
temporary prototype, obtained by applying all three changes to `tree56.py`,
gave the following results.

| `min(2, v_2(a))` | Tree56 states | Refined states | Largest upper bound |
|---:|---:|---:|---:|
| 0 | 102,305 | 87,446 | 20,718 |
| 1 | 167,677 | 124,283 | 295,688 |
| 2 | 27,917 | 26,706 | 249,862 |

The maximum in the last row falls from 264,560 to 249,862.  The first two
maxima are unchanged.  These figures are experimental replay output pending
incorporation into the permanent script.

## Reserve the known multiplicity of a seed

For a seed prime `p`, put

    m_p = ord_p(2)/2,       c_p = v_p(2^{m_p}+1).

The order divides `p-1`, so `p` does not divide `m_p`.  If the current search
state has `L | a`, lifting the exponent gives

    v_p(2^a+1) = c_p + v_p(a/m_p) >= c_p + v_p(L).              (1)

Consequently a selected seed must retain at least

    rho_p(L) = c_p + v_p(L)

copies for the binary block.  Tree56 only reserves one copy.  Replacing that
one by `rho_p(L)` is safe in each of the following places.

1. When a selected successor pays a selected seed, reject if fewer than
   `rho_p(L)` copies remain.
2. When adjoining a seed and replacing `L` by `lcm(L,m_p)`, recheck the
   reserve at every selected seed.
3. In the pending-block parity test, regard a payment as excessive when it
   exceeds the remaining copies after this larger reserve.

The number `c_p` can be found without constructing `2^{m_p}`.  Test
`2^{m_p} == -1` successively modulo `p`, `p^2`, and so on.  The prototype
also looks one step ahead for a pending seed.  If adjoining its level would
force a selected nonseed to be a seed, or would violate (1) at a selected
seed, that pending base has no seed option.

## Use all blocked binary exponent classes

Tree56 tests whether `h(q)` overpays a selected recipient.  If it does, the
pending exponent at `q` cannot be odd.  The same observation iterates.  If
the payments from

    h(q), h(q^2), ..., h(q^{2^{j-1}})

each exceed the available copies at some selected recipient, then an allowed
exponent `e` must satisfy `2^j | e`.  Indeed, if `v_2(e)=i<j`, then
`q^{2^i}+1` divides `q^e+1`.

Every odd prime recipient of `q^e+1` is then `1 mod 2^{j+1}`.  Thus the
quantity called `A` in Tree56 may be restricted to unused selected nonseed
copies at primes in that residue class.  Excess can be tested directly by
modular powering modulo one more copy of each selected prime, so no
factorisation of the large number `q^{2^i}+1` is needed.

## Remove the exceptional three when `a` is even

The constant in (1) of Tree56 includes one possible seed block `X=3`.
For even `a`, however, `3` does not divide `2^a+1`.  The term is absent, and
the counting bound becomes

    1-N/D <= (k + 7r/2 + 5)/Z.                                  (2)

In the integer formula in `tree56.py`, the final constant `12` is therefore
`10` in cases 1 and 2.  This elementary saving is responsible for the drop
in the last-row maximum to 249,862.

## Audit status

The charging, pending-cost, abundance, and seed-level transitions in Tree56
were checked against the implementation during this refinement.  No
counterexample to those transitions was found.  The three changes above are
monotone prunings or smaller valid upper bounds, so they do not add a new
assumption about the unknown unitary perfect number.  They strengthen the
finite-search certificate, but they do not by themselves resolve Problem
1052 or improve the first-row and second-row exponent thresholds.
