# The remaining odd semiprime exponent case

This note records a reduction and two concrete attacks on the exception
`Ω(a)=2` left by [Uniform56](Uniform56.md). It is work in progress and does
not prove the 60-bit bound.

Let `a=pq` with odd primes `p≤q`, allowing `p=q`. For an odd prime `r`, put

    d(r)=ord_r(2)/2

when the order is even, and put `d(r)=0` otherwise. The exact seed test is

    r | 2^a+1  iff  d(r)>0 and d(r)|a.

Consequently every seed level belongs to `{1,p,q,pq}` in the squarefree
case and to `{1,p,p²}` in the square case. The lcm `L` of the positive
levels of selected seeds therefore has `Ω(L)≤2`. As soon as `Ω(L)=2`, the
binary exponent is exactly `a=L`. Before that point all visible nontrivial
seed levels must equal the same prime. A selected nonseed at that level
rejects the branch.

This gives a strict refinement of the seed-status state in `tree56.py`.
The state retains `L` and rejects a proposed status when no odd semiprime
multiple of `L` realises all statuses. For the range

    a ≥ (20,996,011+100)^3,

it also rejects every state with `Ω(L)=2` and smaller `L`, since then
`a=L`. A [prototype](odd57.py) using the otherwise unchanged Tree56 search
gave the following exact control at the existing 20-bit budget:

| Search | Visited states | Largest next-block bound |
|---|---:|---:|
| Original odd Tree56 case | 102,305 | 20,718 |
| Odd semiprime refinement | 36,047 | 1,168 |

The prototype used the same integer comparisons and block enumeration as
Tree56. This is evidence that the order restriction is useful, although a
permanent replay script and independent audit are still required.

At a 60-bit budget the same direct enumeration did not close. After the
semiprime restrictions were applied, it reached a legitimate relaxed state
whose next-block upper bound was 39,510,110. At that state the only visible
seed was 3 and the pending list contained two copies of 11. Thus merely
raising the Tree56 budget requires the sparse candidate generation used by
`odd55.py`, or a new estimate. The run stopped at the preallocated sieve
boundary, so it is neither an exhaustive replay nor a counterexample.

## Exact cancellation between the two large factors

There is an additional relation not used by Uniform56. For distinct `p,q`,
write `x=2^(−q)` and split

    F₁=2^q+1,             F₂=(2^(pq)+1)/(2^q+1).

After removal of their leading powers of two, their normalised factors are

    f₁=1+x,               f₂=(1+x^p)/(1+x),
    f₁f₂=1+x^p=1+2^(−a).                                  (1)

Uniform56 applies the prefix-spacing argument to the two groups separately
at precision `q`. Multiplying their exact abundance identities cancels the
whole first-order discrepancy and leaves precision `a`. A strengthened
replay should therefore retain both individual prefix inequalities and the
joint inequality coming from (1). The existing capacity replay discards
this sign and cancellation information.

This suggests the next bounded attack. Replace the dense prime-power list
in the semiprime prototype by Odd55's sparse candidate generator, and add
a joint prefix state for (1). The exact seed-level rule handles branches in
which `p` becomes visible. Branches with only the seed 3 are the same local
configuration already treated asymptotically by Odd55 when `p` tends to
infinity. The unresolved part is the family with a fixed `p` and `q→∞`,
where the finite seed set dividing `2^p+1` must be included in the initial
state.

## What this closes and what remains

The exceptional regime has been reduced to a much smaller exact-order
state space, and the two large cyclotomic factors have an unused exact
cancellation. No new lower bound for `VH` is claimed yet. To turn this into
a theorem one still needs a complete 60-bit replay, a proof of coverage for
the sparse generator, and an audit showing that the joint prefix charge is
disjoint from the two individual charges.
