# A size penalty from long chains in a narrow interval

For unitary perfect n write a=ν₂(n) and m for the number of distinct
odd prime divisors. Use binary logs. In the range m comparable to
a/log a we obtain

    log n ≥ 3a + m log a + Ω(m √(log a · log log a)).                (1)

The constants may depend on the comparison constants. This applies
with no restriction on the number of canonical paths. The proof uses
[GeneralPayment](GeneralPayment.md) and [Diffuse](Diffuse.md), and
no geometric input. It leaves the leading coefficient unchanged.

## Near equality gives long chains

Put B=log a, J=√(B log B). Suppose along a sequence that
log n ≤ 3a + m B + o(m J). In GeneralPayment notation H=B+O(log B).
Let S be the seed primes dividing 2^a+1, T the other odd primes of n,
s=|S|, and k the number of members of T supplied by at least one seed.
Write t_p=ν₂(p^e_p+1), h_p=(p^e_p+1)/2^t_p and b_p=(p+1)/2^t_p.

First, s+k=o(m J/B). Indeed the sum of log C_p over nonseeds in
[Diffuse](Diffuse.md) is at least (m−s)H−O(m) by the occupied
and empty row argument of GeneralPayment. Assign each of the k
targets to a seed. The seed sum is at least kH−O(m), and also

    2s B − O(s(log B + log D) + m),        D=τ(oddpart(a)).

For the latter bound use the deficit count at the end of Diffuse
with L=B+O(log B). Sum the minimum of s and O(D(1+L)m 2^(−i/2))
over i≥0, splitting at 2 log(D(1+L)m/s)+O(1). This costs
O(s(log B+log D)+m) since s log(m/s)=O(m). As log D=o(B)
by the elementary divisor bound, the second estimate first gives
s=o(m J/B), then the first gives k=o(m J/B).

From the exact formula preceding (4) in GeneralPayment and V≥1,

    Σ_T log h_p ≤ m B + o(m J).

By (3) there, Σ_T (B−log b_p)₊=O(m log B).
Since h_p≥b_p, it follows that

    Σ_T (log h_p−B)₊ = o(m J),
    Σ_T (e_p−1)log p = o(m J).

The latter uses h_p/b_p≥p^(e_p−1)/2. Thus only o(m J/B)
nonseeds are repeated, separating out p<2^(B/2) by counting integers.
Also Σ t_q=o(m J) over nonseeds with any nonseed supplier by (4).
All except at most k nonseeds have such a supplier.

Assign each of the m−s−k nonseeds outside the seed targets to
one nonseed supplier. If p has j≥2 assigned children, h_p is
divisible by their product. Therefore

    (j−1)B ≤ (log h_p−B)₊ + Σ_assigned (B−log q)₊.

Summing gives total excess o(m J/B) by the same deficit bound
(q≥b_q). Delete all but one assigned edge from each supplier.
Delete seeds, repeated nonseeds and their incident edges. This
leaves m−o(m J/B) edges on at most m simple odd primes with both
degrees at most one. Every edge p→q has p+1 divisible by 2q, so
the components are paths. There are o(m J/B) components.

On the remaining vertices the sum of |log p−B| is o(m J)
after omitting the k seed targets, by log p≤log h_p+t_p and
the deficit bound. Fix any constant δ>0. All but o(m) vertices
thus lie in [2^(B−δJ),2^(B+δJ)]. Each path meets the interval
in a contiguous segment by monotonicity. With d=⌊B/J⌋, all but
o(m) of these vertices begin a segment of d vertices in the
interval, since at most d starts are lost per component.

## Sieve for a growing number of affine forms

Reverse one such segment from its smallest prime x. Its entries
are forms F_i(x)=A_i x−C_i, starting at x and iterating

    F_{i+1}=u_i F_i−1,      u_i≥2 integral.

We have 0≤C_i<A_i and C_i/A_i strictly increases. The product
of the multipliers is at most 2^(2δJ+1) since the last form is
at least A_last(x−1). There are at most 2^(4δJ+o(J)) possible
lists. Indeed encode each u by its binary length rounded up
from log u (use ceil(log u) bits for u−1). The total length
is at most 2δJ+d+1, and marking all boundaries costs at most
that many more bits. Here d=o(J).

Fix a list. Sieve by primes l in [B^4,2^(B^(1/3))], excluding
divisors of the product of the slopes and the pairwise determinants
A_i C_j−A_j C_i. This product is nonzero with log size O(d² J),
so the excluded primes have reciprocal sum o(1). At each retained
prime there are d distinct forbidden roots, since all the desired
values exceed the sieve limit. By Mertens' estimate for primes,
using natural logarithms ln,

    μ = Σ_l d/l = (1/3+o(1)) d ln B = (ln 2 / 3 + o(1)) J.

Apply inclusion-exclusion up to the nearest even integer above
10μ. For a subset of j primes the Chinese remainder theorem gives
d^j residue classes, each contributing X divided by the product of
the primes with error at most one, where X=2^(B+δJ). The total
rounding error is at most

    (1+d 2^(B^(1/3)))^(10μ+2) = 2^o(B).

The main fraction is at most ∏(1−d/l) plus the absolute tail
Σ_{j>10μ} μ^j/j!, hence at most 2 exp(−μ) for large B by
j!≥(j/e)^j. Summing over the multiplier lists gives at most

    2^(B+(5δ−1/3+o(1))J) + 2^o(B)

segments. Taking δ=1/100 makes this o(2^B/B)=o(m), contradicting
the distinct starting vertices. This proves (1).

The argument counts arbitrary even multipliers, so it accommodates
extra small prime factors in the payments. It does not settle
finiteness even in this range of m.

[Finite controls](check_narrow_chains.py) check determinants, residue
counts and the two Bonferroni bounds for [340 lists](narrow_chains.log).
They do not verify the asymptotic argument.
