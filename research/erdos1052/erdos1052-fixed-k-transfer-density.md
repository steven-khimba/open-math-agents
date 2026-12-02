# A fixed-width transfer bound beyond three rows

Let an odd binary transfer `T` have bit length `b`, and suppose its
residual group has at most `K>=3` rows.  Assume `b>=2K`.  Put

    t_K = 2^(-(K-2)),
    theta_K = (2 t_K + 1/K)/(1+t_K),
    alpha_K = min(3 t_K/(2K), theta_K t_K).

Then the number of such distinct transfers in the bit-length-`b`
block is

    O_K(b^3 2^(b(1-alpha_K))).                       (1)

For `3<=K<=6`, the first term in the minimum is the smaller one, so

    alpha_K = 3/(K 2^(K-1)).                         (2)

In particular the bounds for `K=3,4,5,6` have exponents

    3/4, 29/32, 77/80, 63/64.

In these four cases the inequality between the two candidate savings
is strict.  The terms carrying the polynomial factor therefore have a
strictly better exponential saving than (2), and the polynomial is
absorbed.  Consequently the clean bounds are

    O_K(2^(b(1-3/(K 2^(K-1)))))       for 3<=K<=6.   (2a)

For `K>=7`, the second term is smaller.  It is still strictly larger
than the saving in the paired-row cover:

    theta_K t_K
      = t_K(2t_K+1/K)/(1+t_K) > t_K/K
      = 2/(K 2^(K-1)).                               (3)

Thus (1) improves that cover for every fixed `K`, although only by a
small amount when `K` is large.

## The maximum-cost row

Let `c` be the largest dyadic cost of a residual row.  Then
`c>=ceil(b/K)>=2`.

If the maximum-cost row is repeated, its exponent is odd and at least
three.  Its row value is at least `(2^c-1)^3`, so its logarithmic
abundance is `O_K(2^(-3b/K))`.  Removing the row and covering the
other `K-1` rows by `E_(K-1)` gives a saving

    3/(K 2^(K-1)) = 3t_K/(2K).                       (4)

If a maximum-cost simple row `q` has a simple residual supplier `w`,
then `w>=2q-1`.  The simple row `w` has a third residual supplier `v`
with `v>=2w-1`.  Remove `q,w,v`.  Their combined logarithmic
abundance is `O_K(2^(-b/K))`, and the remaining `K-3` rows lie in
`E_(K-3)`.  This gives saving

    2^(-(K-3))/K = 2t_K/K,                           (5)

which is larger than both quantities in the definition of `alpha_K`.

It remains to consider a maximum-cost simple row `q` whose immediate
supplier is a repeated row `w=p^e`.  Here `e>=3` is odd.

## Tall repeated suppliers

If `w>q^3`, its logarithmic abundance is
`O_K(2^(-3b/K))`.  Remove only `w` and cover the other `K-1` rows by
`E_(K-1)`.  This again gives (4).  The boundary case `K=3` has cover
scale `O(2^-b)` and bounded transfer-grid occupancy; for `K>3` the
usual grid factor applies.

## Short repeated suppliers

Suppose `w=p^e<=q^3`.  Then `p<=q`, and distinctness makes `p<q`.
Let

    L=ceil(b/K),       Q=2^(theta_K b).

The definition of `theta_K` gives `theta_K>1/K`, so `Q` lies above
the minimum scale forced by the dyadic cost.

First take `q<Q`.  Since `v2(q+1)>=L`,

    q = -1 mod 2^L.

There are `O(2^((theta_K-1/K)b))` candidate integers `q`, before
primality is imposed.  For fixed prime `q` and exponent `e`, the base
`p<q` is a root of `X^e+1` over `F_q`, so there are at most `e`
choices.  Also `p^e<=q^3<Q^3` and `p>=3`, whence `e=O_K(b)`.
Summing the root bound over the possible odd exponents gives

    O_K(b^2 2^((theta_K-1/K)b))                      (6)

possible pairs `(q,p^e)`.

Outside the exact Mersenne-pair alternative, the local supplier
dichotomy determines, from each pair, an odd third residual base
`r` different from `p,q`.  Enumerate the exponent of its row down to
transfer-grid scale `2^-b`, at a cost `O(b)`, and leave the other
`K-3` rows in `E_(K-3)`.  Formula (6) and the standard grid-scale
cover give

    O_K(b^3 2^(b(1-2^(-(K-3))+theta_K-1/K))).        (7)

The saving in (7) is

    2^(-(K-3))+1/K-theta_K = theta_K t_K,            (8)

where (8) is exactly the defining equation for `theta_K`.

In the Mersenne alternative, the pair has only polynomial entropy:
below `q<Q` there are `O_K(b)` possible Mersenne indices for `p` and
`O_K(b)` possible exponents.  Leaving `K-2` rows in `E_(K-2)` gives
`O_K(b^2 2^(b(1-t_K)))`, which is stronger than (1).

Finally take `q>=Q`.  The pair contribution is `O(1/q)=O(2^(-theta_K
b))`.  Leave all other `K-2` rows in `E_(K-2)`.  The cover at this
scale gives saving

    theta_K 2^(-(K-2)) = theta_K t_K.                (9)

Equations (4)--(9) prove (1).  To check (2), the repeated-row saving
is the smaller one exactly when

    t_K(4K-3) >= 1,

which holds for `K<=6` and fails for `K>=7`.

## Uniformity and the remaining gap

The proof above is a fixed-`K` theorem; no uniform dependence of its
implied constant on `K` is claimed.  When `K` grows with `b` in the
range used by the general cardinality-density theorem, even the
visible polynomial cost from enumerating `(p,e)` and the forced
third-row exponent consumes the small gain in the exponential saving.
The hidden cover constants would also have to be tracked afresh.
Thus (1) does not currently improve the useful variable-`K` range;
that would require a sharper aggregate count and a separate uniform
constant audit.

More fundamentally, no estimate here is pointwise.  Even for fixed
`K`, (1) permits exponentially many transfers in every bit-length
block.  It does imply, for every fixed `K`, that the reciprocal sum of
the compatible transfers converges, since the contribution of block
`b` is `O_K(b^3 2^(-alpha_K b))`.  A convergent reciprocal sum can
still have infinite support.  Finiteness would require a new global
input that either bounds `b`, makes the transfer set finite, or links
different blocks so that all sufficiently large ones are empty.

The obstruction in the short branch is concrete.  Local supplier
equations force one third base but not enough additional distinct
bases to remove all of `E_(K-3)`.  The known primitive low-cost
constructions keep a named third base fixed while the high-cost
recipient grows, so a claim that every forced third base grows cannot
repair this gap.  For `K>=7`, this residual continuous cover is exactly
why the second term in `alpha_K` falls below the repeated-row limit.
