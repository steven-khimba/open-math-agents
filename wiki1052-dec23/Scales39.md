# Separation of active head sizes and concentration of binary factors

Take the [companion paths](Core39.md) of a unitary perfect n,
a=ν₂(n), Y=2^a+1. A path is active when its initial head x
has (x+1)/2 composite with an odd factor. Fix B and let n tend
to infinity with at most B active paths, allowing an arbitrary
number of recipients at each such head.

**Conditional conclusions.** Under the density, truncated Vojta
and finite-cover inputs of [Spine33](Spine33.md) and their indicated
applications, with binary logs,

    max_active log x ≍_B a,       min_active log x = o(a).

In particular at least two active heads are needed. In addition
for each ε>0 there is N(B,ε) such that the N(B,ε) largest prime
factors of Y together have sum of logs at least (1−ε)a for all
sufficiently large n, counting each only once.
All results are provisional pending review of the geometric steps.
This extends [One39](One39.md) and gives an alternative proof of
its one-head conclusion.

## Choice of scale

Use H equal to the largest log end power among active path starts.
It tends to infinity by [Unconditional36](Unconditional36.md)
since otherwise the odd primes paid by paid heads would be bounded.
The total log end powers on active paths is O_B(H) by
[Spine33](Spine33.md#paths-and-their-total-size). The remaining
paths account for o(a) of the log of Y by [Mass39](Mass39.md)
and [Core39](Core39.md). Thus a=O_B(H). Here a tends to infinity
since bounded a bounds the number of blocks and hence all sizes
by successive abundance gaps.

Work at scale H along a nonprincipal ultrafilter. Label the at most
B active paths by initial size. Call an end large when its log
divided by H has positive limit, and its base visible when the
same is true of the prime itself. Large ends and large heads are
equivalent by the [length bound](Defect30.md). At depth i on a path,

    y_i=p_i^{e_i}=1+2^{k_i}(p_{i−1}−1),    k_i=h_i+1,  i≥1.         (1)

Hence after an invisible base all further ends together have
log o(H), by the path sum bound in Spine33.

## Only finitely many large positions

There is no active path with visible bases at every fixed depth.
Here we use the infinite path exclusion of [Spine33](Spine33.md#the-top-of-each-infinite-path-is-transcendental-over-k)
and specify why its exposure step still applies. Only the active
paths have to be listed. Every noncompanion payment to an end
comes from Y or one of the at most B initial active heads. Other path
starts have no odd output. All companion supplies of a path are
internal to that path.

In detail, paths reaching an invisible base at fixed depth have
their initial successor in K=k(U) by working backwards from
the end power in U. Infinite visible paths have independent top
coordinates chosen as in Spine33. To expose paths ending after
finitely many visible bases with no invisible base, take all the
unexposed paths of this last type together. They have a supplier
outside by the strict abundance cut, necessarily Y or a listed
initial successor. Adjoin a prime paid by that supplier and
recover its initial successor by (1). Thus the finite list and
the large prime test in Spine33 are unchanged. Each base along
an infinite visible path is repeated, receives just one companion
copy and divides some listed supplier. The distinct-zero argument
there excludes the path. This reasoning does not enumerate
inactive paths or require their total heights to be o(H).

Consequently there is a fixed finite set F of large positions on
active paths, consisting of initial segments. All other positions
on active paths together have log end powers o(H).

## No loss of visibility at a large position

This step uses [saturation at a small set of primes](SaturatedPaths.md)
with a different choice of places. Let S consist of the invisible
bases in F, a finite moving list with Σ_{q∈S} log q=o(H).
Start with small-height coordinates and powers of two of log O(H).
For each nonzero function f obtained so far we maintain

    Σ_{q∈S} |ν_q(f)| log q = o(H).                                (2)

The initial axes have negligible log radical and negligible local
weight on S since S is odd. The finite extension, resolution and
new divisor calculations in SaturatedPaths preserve (2). Adjoining
a visible prime dividing an exposed successor is allowed: it is
outside S and its sole prime has been counted. For a transcendental
adjunction take the product with the marked line as there. This is
the same construction as [Odd37](Odd37.md#an-odd-support-construction),
with S replacing the place two. Only finitely many entries are used.

Begin with Y. Repeatedly adjoin any visible base in F receiving
a copy from Y or an already adjoined row. Its exponent is fixed
along the ultrafilter by visibility. Its successor is available from
the end and the power of two defining its length. Stop at exhaustion.
If the remaining set G is nonempty, use the [cut inequality](Support37.md#exact-cuts)
on G. All incoming copies from Y and adjoined rows have log o(H)
by (2), since they can only go to invisible bases. Other incoming
copies come from active positions outside F, with total log o(H).
Indeed a free companion of a vertex in G belongs to the same
active path, and no inactive head has any other odd payment.
The cut instead requires log incoming product at least

    min_{i∈G} (log y_i−h_i) − log(4|G|) ≫ H,

since every head in G is large. This contradiction proves that
every member of F is visible. The same cut on F itself now gives
log Y ≫ H. Thus H≍a.

## Returning to the original scales

No further positions can follow the last large position on a
large path: its companion would have large head by visibility.
Hence all large paths have bounded length and negligible log
abundance. If all active starts were large, [Core39](Core39.md)
would give a contradiction. This proves the claimed separation
by applying the argument to any violating sequence.

Finally Y pays only o(a) in total outside F and its exponents on
F are fixed. The excess over its radical is o(a) by rational abc
(or the line case of truncated Vojta). This proves concentration
on a finite number of factors along the ultrafilter. For uniformity at any fixed ε>0, a violation would give a
sequence with loss at least εa even after taking the j largest
prime factors at the jth term. Taking j to infinity contradicts
the finite list along the ultrafilter. No single uniform list size
for every ε is asserted.
