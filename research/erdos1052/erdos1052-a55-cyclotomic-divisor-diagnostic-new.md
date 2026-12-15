# Certified divisor diagnostic for the 196 a55 successors

The uniform multilayer sieve leaves 196 records with one missing primitive
order.  The exact factor target for `(s,e,d)` is the missing cyclotomic
component

\[
 \Phi_{2d}(s),
\]

not the whole `s^d+1`.  Any completing smooth1 row `y=b^f` uses a new prime
base `b` of exact order `2d` modulo `s`, so `b` divides this component.

A bounded exact diagnostic eliminates six records outright and fifteen shared
factors.  It does not mutate or continue the saved search.

## Finite factor problem

All 196 `(s,d)` pairs are distinct.  Their components range from 32 to 894
bits:

- 6 have at most 256 bits;
- 72 have at most 512 bits; and
- all 196 have at most 894 bits.

After removing 2 and unavailable fixed prefix/support bases, no component is
fully resolved.  Replacing full successors by stripped cyclotomic components
alone reduces the safe aggregate prime-base bound from 122,287 to 116,313.

This makes a staged certificate run plausible but not predictably cheap.  The
next tranche contains 66 unresolved components of 257--512 bits.  A 190-way
unbounded factorisation job is not justified.

## Six exact factor certificates

The replay contains complete factor certificates for all six components at
most 256 bits.  It proof-certifies every factor with PARI/GP, multiplies the
factors back to the component, checks exact order, and tests the unique
possible power in the parent interval.

None supplies a parent-interval prime power.  This eliminates:

- all five records whose unique missing layer is below the top exponent; and
- the top-layer record `(s,e,d)=(5393,33,33)`.

All 190 remaining records therefore have `d=e`.  The exponent-one prime-row
bound improves from 382 to 380.  Their stripped cyclotomic components give a
safe prime-base and prime-power-row bound of 115,497 before batch gcd.

## Pairwise batch gcd

Pairwise gcd over the 190 stripped cofactors gives 19 nontrivial pairs and
exactly 15 distinct shared primes:

```text
97, 113, 149, 257, 277, 373, 409, 509, 557, 593,
641, 733, 761, 1217, 5153
```

All are proof-certified.  Twelve have no power in the parent interval.  The
three interval powers are

```text
409^46, 733^42, 1217^39.
```

For each, `(b^f+1)/2` retains a nontrivial factor outside the exact 31 allowed
smooth bases, so it is not a smooth1 cursor row.  Removing all fifteen factors
leaves every component unresolved but lowers the aggregate bound to
**115,219** prime bases/prime-power rows.

## Exact next filter

A bounded continuation should operate component by component:

1. retain the exact component and certified factor/cofactor split;
2. accept a factor only with proof-grade primality and exact multiplication
   back to the component;
3. require `ord_b(s)=2d`;
4. find the unique exponent `f`, if any, with `y_min <= b^f <= y_max`;
5. require `(b^f+1)/2` to factor completely over the exact allowed smooth
   bases, then run ordinary gcd and acceptance checks; and
6. leave an unfactored cofactor unresolved unless a certified size,
   primality or factor-bound argument excludes every possible `b`.

Uniqueness in step 4 follows from `y_max < 3*y_min` and `b>=3`.

The evidence-based first larger tranche is the remaining 66 components at
most 512 bits, with independent per-component time and memory caps and
append-only factor certificates.  A timeout remains `unknown`, never a branch
closure.

## Replay and scope

[`erdos1052-a55-cyclotomic-divisor-diagnostic.py`](erdos1052-a55-cyclotomic-divisor-diagnostic.py)
pins the audited uniform sieve and saved head, reconstructs all 196 records,
checks the size distribution, verifies the six complete factorisations,
performs the exact pairwise-gcd pass, proof-certifies every used prime,
reproduces the 115,219 and 380 bounds, and snapshots the saved bundle before
and after calculation.

This closes six records in the closest saved parent only.  It leaves 190
cyclotomic components, the other pending a55 work, and the general Erdős 1052
uniform-bound target open.
