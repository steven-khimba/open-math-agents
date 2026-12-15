# Two-receiver supplier accounting audit

Status: partial. This note records an exact obstruction to adding the
single-receiver supplier counts. It does not bound the binary exponent.

For an actual repeated-origin group, let `C` be the sum of
`v₂(x+1)` over its physical rows. For distinct receiving primes `q,r`
and positive thresholds `h,k`, let `S_q` be the rows with
`v_q(x+1) ≥ h` and `S_r` those with `v_r(x+1) ≥ k`. Then

```
C ≥ |S_q ∪ S_r| = |S_q| + |S_r| − |S_q ∩ S_r|.
```

Each row has positive dyadic cost. A shared row is charged only once.
This elementary inequality applies equally to roots, internal rows and
leaves, with any ancestry overlap. It does not bound the intersection.
Moreover each one-receiver packet estimate includes the full payment to
the other receiver in its exterior term, so it need not give a growing
lower bound when both payments are large.

## An actual shared-payment component

The exact terminal component enumeration at cost 3 and input 7 contains
the rows `9, 49, 125`. Their successors are

```
9 + 1   = 2 · 5
49 + 1  = 2 · 5²
125 + 1 = 2 · 3² · 7
```

Thus `125` pays both distinct receivers 3 and 7, with thresholds 2 and
1, at dyadic cost one. The repeated group rooted at `5³` has no simple
descendants, so its two receiver-site sets coincide and have union size
one. The other rows and input balance the three prime powers exactly:
their abundance is `8/7`. This is a valid local strongly connected
ledger, with no assertion that it extends to a unitary perfect number.
It rules out any unconditional additive cost charge of one per distinct
receiver, even when both payments are internal to a terminal component.

## What remains

A useful uniform two-receiver lemma must use more than the number of
receivers. It must either control the common-site intersection using
successor arithmetic or show that shared sites incur a compensating
cost elsewhere in the component. For disjoint sites, the separate-face
terms can retain the other receiver's full payment. Existing joint
residue inequalities do not yet bound this contribution uniformly.
The existing one-receiver estimate and this union bound alone therefore
do not establish the proposed global cost contradiction.

## A simultaneous cutoff with an explicit imbalance term

The following conditional estimate uses the logarithmic-form bound and
the frozen-tree estimate in `erdos1052-packet-cutoff-padics.md`. It is
an informal consequence of those estimates and has not been Lean checked.
It applies to a repeated donor `p^e` and its full simple-descendant tree.
Let `q,r` be distinct repeated receivers. For each tree row `x`, set
`u_x = v_q(x+1) log q` and `v_x = v_r(x+1) log r`. Let `L` be the
total log payment to repeated receivers other than `q,r` and let `C` be
the tree's dyadic cost. Take the positive constants `A_q,A_r` from the
one-receiver logarithmic-form estimate, including the self-return case
when a receiver equals `p`.

Define the paired weight and imbalance by

```
t_x = min(u_x/A_q, v_x/A_r)
U = sum_x (u_x + v_x - (A_q+A_r)t_x).
```

Every term in `U` is nonnegative. List the positive paired weights as
`t_1 ≥ ... ≥ t_s`, let `T = sum_i t_i`, and put
`D = C log 3 + L + U` and `c = A_q+A_r`. Then

```
C ≥ s ≥ log(1 + c T / D) / log(1+c).
```

To see this, freeze the first `k` paired sites, keeping only those with
no selected ancestor, at `-1`. The frozen root value `F` is an odd
nonzero integer with `|F| < p^e`. Both `q^h` and `r^j` divide `p^e-F`,
where `h` and `j` are the minimum respective valuations among the
selected sites. Every selected row, including a selected descendant of
another selected row, is absent from the retained multipliers. The
frozen-tree estimate therefore gives

```
log |F| ≤ C log 3 + L + U + c sum_{i>k} t_i.
```

Apply the same single-prime logarithmic-form estimate separately at
`q` and `r` to this *same* `F`. This includes the power-of-`p` and
self-return cases in the cited proof. The result is
`t_k ≤ D + c sum_{i>k} t_i`. Iterating from the last site yields
`T ≤ D ((1+c)^s-1)/c`. The `s` sites are distinct physical rows, each
with positive dyadic cost. This proves the displayed bound.

The imbalance is essential to this estimate. A large payment to one
receiver at a site with no payment to the other contributes its whole
weight to `U`, as does the unmatched part at a shared site. Consequently
the estimate is useful only when the two payments are quantitatively
comparable at enough of the same rows and the total unmatched weight is
small. It gives no uniform contradiction for arbitrary two-receiver
trees. The numerical constants inherit the cited logarithmic-form bound.

Reproduce the component with
`python3 research/erdos1052/erdos1052-scc-cost-search.py --cost 3`.
The exact simultaneous-residue replay is
`python3 research/erdos1052/erdos1052-cross-transfer-residue.py`.
