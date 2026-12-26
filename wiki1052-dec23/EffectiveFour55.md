# A finite cutoff for the four groups

For a=2m with m odd composite, the [176-seed argument](FourCost54.md)
works whenever b=m/ℓ≥42,000,001 where ℓ is the least prime of m.
In particular it works for m≥42,000,001². It retains the same
GIMPS input. Here are details removing all subsequence choices.

Assume VH≤2^175. Use the four actual groups of [Split54](Split54.md),
with their actual roots and leaves. Write g=(b−1)/2≥21,000,000,
x=2^(−g), K=20,996,011. Each normalisation f is either
1±x+x²/2 or (1+δ)/(1±x+x²/2) with |δ|≤2x³ since ℓ≥3.
In particular |1/f−1|≤2x. When f<1,

    1+x−2x² ≤ 1/f ≤ 1+x+0.6x².

Each group is nonempty since F/P≥2^(b−1)/5. Write A for its
abundance. We first exclude Af=1. It would imply PU=J, so P=1
by coprimality. Each vertex would be ≥1/(2x). If J>1, let p
be its smallest prime factor. This is a root with p≤5V<2^178.
At even exponent, every leaf on this root is 1 modulo four,
so its odd output (q+1)/2 exceeds U≤2^350. Without a leaf,
(X_p+1)/2 exceeds U instead. At odd exponent, the odd part
of p+1 is nontrivial as p≡1 modulo four. Its factors are
too small to be leaves and thus divide U=J below p, impossible.

If J=1 then U=1. All leaves are ordinary and every root has
a leaf. A leaf of index ≤g already costs too much since
1/(1−x)>1/f. At larger indices the sum of 2^(−j) is at most
(2/3−1/32)x by the multiple-of-three argument of Split54.
Pair each root with a distinct leaf q, so X_p≥2q−1. Thus

    ln A ≤ 1.51(2/3−1/32)x < 0.97x < ln(1/f),

using 1/q+1/(2q−1)≤1.51/(q+1) at these sizes. This proves
the initial exclusion. After removing any completed prefix,
equality for the remainder is excluded exactly by the removed
prime valuation in Split54.

Now suppose there are at most 40 exceptional leaves in total.
Use the capacities of FourCost54 with **all** vertices in
place of fixed vertices. At a prefix of group i with capacity
still below K let W be the reciprocal abundance of the prefix
including all completed roots, and W*=J/(2^t PU)=1/(Af).
The common denominator bound in FourCost54 still holds,
using t≤2+log J in place of 1+log J since Af≤2(1+2x).
In particular its log is at most

    log(PUJ) + 2 + b_i + Σ_previous(z_q+1) < K.

If W<W*, then W*−W≤2x since W*/W=1/(A_remaining f).
This violates integer spacing. Equality has already been
excluded. Hence W>W*. For z the next size capped at K,
or K if exhausted, we have

    W−W* ≤ (2r_i+4)2^(−z) + 2x ≤ (2r_i+5)2^(−z).

This follows by pairing each remaining root with one of its
remaining leaves as all completed roots were removed.
Use slightly enlarged initial capacities

    C_i=log(P_i U_i J_i)+b_i+3+log(2r_i+5).

Integer spacing now gives z+1≤C_i+Σ_previous(z_q+1). Thus
one cannot exhaust the leaves or reach a size ≥K while the
capacity is below K. All four capacities have to reach K.

The new constant terms sum to ≤12+4 log 25<31. For r≤39
the upper bound on Σ C_i is now 361+65+31=457<468.
For r=40 it is 236+36+31=303<307. Both contradict the same
integer balancing calculation as before. Thus at least 41
exceptional leaves occur, and [the payment calculation](costcalc54.py)
contradicts VH≤2^175. No limiting real product is required.
