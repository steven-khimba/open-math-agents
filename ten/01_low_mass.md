# Experiment 01: weighted low-multiplicity mass with shared capacity

## Result

The multi-generation low-multiplicity flow does **not** amplify an
independent resource.  Once every receiver prime is charged against its one
physical exponent, all descendant log mass is exactly a redistribution of
existing column capacity.

It does, however, give a useful exact boundary invariant.  In each of the 12
tested H2 cascades (the 11 saved survivors through exponent 18 and `3^19`),
every odd edge in the complete cascade has valuation 1 or 2.  After charging
all of those edges, the only unpaid odd capacity is a power of the repeated
prime.  That power must be supplied by rows outside the cascade.

The strongest tested instance is `3^19`: the internal cascade supplies only
five of the 19 required 3-adic units, so

```text
3^14 divides the product of successor values of rows outside the cascade.
```

This is a genuine strengthening of the unweighted source-count cut, but it
does not close H2: one outside simple row can have arbitrarily large
`v_3(r + 1)`.

## Exact lemma

### Shared weighted-capacity and boundary-deficit lemma

Let

```text
N = 2^a * product(q^e_q)
```

be unitary perfect.  Select any collection `L` of odd successor edges.  If an
edge from the component `p^e_p` to `q` is selected with multiplicity
`m = v_q(p^e_p + 1)`, put

```text
l_q = sum of the selected multiplicities entering q.
d_q = e_q - l_q.
```

Then, simultaneously for all odd component primes `q`,

```text
0 <= l_q <= e_q,
product(q^l_q) * product(q^d_q) = product(q^e_q),
sum(l_q log q) + sum(d_q log q) = sum(e_q log q).
```

Now suppose `S` is a set of component rows and `L` contains **every** odd
edge out of every row in `S`.  For any set `Q` of odd component primes,

```text
D_Q = product over q in Q of q^(e_q - l_q)
```

divides

```text
product over component rows r^e_r outside S of (r^e_r + 1).
```

#### Proof

The unitary-perfect identity is

```text
product over all component rows r^e_r of (r^e_r + 1) = 2N.
```

Taking the `q`-adic valuation for odd `q` gives exact column conservation:

```text
sum over all rows r of v_q(r^e_r + 1) = e_q.
```

Selected incoming valuations are non-negative terms in this sum, so
`l_q <= e_q`.  The multiplicative and logarithmic identities follow
prime-by-prime.  If all odd edges from `S` were selected, the remaining
valuation `d_q` can only come from rows outside `S`.  Multiplying this
statement over `q in Q` proves the divisibility claim.  No numerical
approximation is used in the proof.

### Two conditional consequences

If the outside complement contains `B` component rows and `D_Q > 1`, at least
one outside successor obeys

```text
r^e_r + 1 >= D_Q^(1/B).
```

If, more strongly, every outside edge entering one repeated prime `z` has
valuation at most 2, then at least `ceil(d_z / 2)` outside rows must enter
`z`.  The new OpenAI theorem does **not** supply this target-specific premise:
it gives each high-exponent row some low-multiplicity target, which need not
be `z`.

## Exact experimental results

`mass ratio` is total selected descendant log mass divided by generation-zero
log mass.  Ratios above 1 are not contradictions; the exact shared-capacity
identity accounts for them.

| cascade | generations | mass ratio | exact external deficit |
| --- | ---: | ---: | ---: |
| `3^3` | 1 | 1.000000 | `3^3` |
| `7^3` | 3 | 1.929626 | `7^3` |
| `13^3` | 4 | 2.010760 | `13^3` |
| `3^4` | 2 | 1.819837 | `3^3` |
| `5^4` | 3 | 2.920421 | `5^3` |
| `7^4` | 5 | 3.200312 | `7^3` |
| `11^4` | 4 | 2.862920 | `11^3` |
| `3^5` | 2 | 1.835342 | `3^5` |
| `3^7` | 3 | 2.626264 | `3^5` |
| `3^11` | 4 | 2.710147 | `3^8` |
| `3^13` | 5 | 3.121022 | `3^9` |
| `3^19` | 4 | 2.612304 | `3^14` |

The full-successor theorem directly certifies the root in every row of this
table except `7^3` and `13^3`; those two are exact arithmetic tests only.
The `3^3` root is covered by the theorem's explicit exceptional case.

As a consistency check, propagation from the high-power roots in the two
larger known unitary-perfect graphs reaches every component and leaves
deficit 1:

| known graph | generations | mass ratio | deficit |
| --- | ---: | ---: | ---: |
| `87360` | 2 | 1.729334 | `1` |
| `146361946186458562560000` | 3 | 2.242443 | `1` |

Thus the accounting neither falsely excludes a known example nor silently
duplicates capacity at a shared receiver.

## Obstruction exposed

The experiment isolates the precise missing input.  Low multiplicity gives
small *edge valuations*, while the weighted deficit needs control of either:

1. the number of rows outside the cascade; or
2. the valuation into the particular repeated receiver on every boundary
   edge; or
3. the size/abundance cost of a boundary row that repays a large deficit.

None follows from the present full-successor theorem.  In particular, a
single simple prime `r` with `r == -1 (mod z^d)` can repay all `d` missing
units.  Any successful continuation of this line therefore has to combine
the exact deficit `z^d` with an independent cap on boundary sources or with a
quantitative abundance penalty for such a large supplier.

## Reproduction

From the repository root:

```bash
python3 -m py_compile ten/01_low_mass.py
python3 -B ten/01_low_mass.py
```

The second command prints the concise table followed by the full deterministic
JSON record: every edge, source generation, shared load, capacity, deficit,
and the exact integer identity

```text
selected_product * deficit_product = receiver_capacity_product.
```

The checked run summary is in `ten/01_low_mass.log`.
