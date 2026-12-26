# Distinct exits at every high-exponent stop

Use [SupplierTrees](SupplierTrees.md) with six children and shorten
the depth to D=floor((log log h)/6). For every root covered by that
result after a further exceptional set of the same reciprocal bound,
the following stronger tree exists.

**Every early stop v other than the original root has one extra
child y**, a prime dividing v^k+1 with k=2^j_v. It satisfies
y≡1 mod 2k. All the extra children are distinct from each other
and from every vertex of the original tree. All vertices except
the original root can simultaneously avoid an arbitrary prescribed
set of at most 6^D primes, chosen even after the root is known.
A root which is itself a high-exponent stop is excluded from
this strengthened assertion. In particular every sufficiently
large simple or square root outside the exceptional set qualifies.

A stop is called high here if j_v>h_v^0.1. The proof makes no
assumption about the allocation of payments by other branches.
It uses the large-exponent detection argument of
[PowerPaths](PowerPaths.md#large-powers-of-two-by-detecting-the-exponent).
All logs are natural.

## Two labels for candidates with few exits

Work at a parent band of log endpoint H. Candidate children v
belong to [exp(H^0.15),exp(H^0.7)]. Put B=ceil(log H). A high
candidate with at most B distinct odd primes dividing v^k+1 is
given a deterministic ordered pair of labels (y,z) among these
primes, allowing equality. Every fixed pair has O(B log²(exp(H^0.7)))
preimages in that interval.

Here are the details. Work first with v in [W,2W). For large H
the high condition gives k≥4B. Set u=(v^k+1)/2. Choose y dividing
u with ν₂(y−1)≤ν₂(u−1). Such a prime exists by multiplying the
prime powers in u. Repeated difference of squares gives

    j_v+1 ≤ ν₂(y−1) ≤ j_v+ν₂(v−1)+ν₂(v+1)−2.

Thus y allows O(log W) choices of k. Since u>W^(k/2), choose
z with its power in u at least W^(k/(2B)). Resolve both choices
by smallest prime. Fix k,z and let M be the least z-power at
least W^(k/(2B)). Let d be the least power of two ≥4B, so d|k.
Then

    w=v^(k/d)<M,       w^d≡−1 mod M.

Indeed (2W)^(k/d)<W^(k/(2B)). At most d residues are possible
by cyclicity at odd prime powers. Each w recovers v uniquely.
This bounds the fibre in the band by O(B log W). Sum over the
dyadic bands meeting the interval to get the claimed bound.

## Siblings with the same labels are rare

In the recursive proof of SupplierTrees declare an additional
failure in the parent band if two distinct labelled candidates
v,w with the same ordered pair both divide p^a+1, for any
a=2^j with j≤H^0.1. The candidates and their labels are fixed by
n and the parent band before p is tested.

In a progression p≡1 mod M₀ with M₀ a power of two and
log M₀≤H^0.75, put N=exp(H)/M₀. For a fixed pair and a the
Chinese remainder theorem bounds the number of such parents
by a²(N/(vw)+1)≤2a²N/(vw) since vw≤exp(2H^0.7)<N for large H.
For each v there are only H^O(1) possible w and every w is
at least exp(H^0.15). Since Σ_v 1/v≤1+H^0.7, summing over all
v,w and j costs at most

    N H^O(1) exp(2(log 2) H^0.1−H^0.15) = o(N/H²).

This fits the induction (3) there by enlarging H₀ and the absolute
constant if necessary. Specifically, first fix C large enough for
the original list test, then choose H₀ for the omitted prime sum,
small groups and this new error. Only choose children from these
strengthened good vertices. The common-supplier grouping argument
is unchanged.

## Greedy construction

At a branching vertex take the list from SupplierTrees. For a
forbidden set F consisting of the prescribed primes and everything
used so far, reject list members in F. Also reject high candidates
whose odd exits are all in F. If |F|≤B the latter have both labels
in F, so there are at most |F|² of them by the collision test.
After choosing a high child, immediately reserve one of its exits
outside F and add both vertices to the used set. Such an exit
cannot equal that child. Recompute the rejections at each step.
Low children can be expanded later. At depth D no exits are needed.

Throughout, |F|≤5·6^D by counting the original tree, at most
one extra vertex per original vertex and the prescribed set.
The smallest log H in the construction is at least 0.14^D log h.
Since

    (36/0.14)^D ≤ (log h)^(log(36/0.14)/6) = o(log h),

we have |F|²+|F|+6<floor((log H)/8) and |F|≤B everywhere for
large h. Thus six choices always exist. The exit primes are actual
prime factors of n by the odd-quotient identity. No claim is made
that they can branch again or that they carry a large fraction
of their parent's output.
