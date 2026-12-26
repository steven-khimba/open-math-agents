# A fixed branch improves the width bound from cubic to quadratic

Use binary logs. The signed expansion and repeated filling from
[ChainReuse](ChainReuse.md) force a chain to miss a central range of
heights. The denominator idea from [CarryDensity](CarryDensity.md) then
lets us bound that range in one step. The new ingredient is that the
missing chain leaves a full prime power in a denominator. The proof
below is elementary.

## Statements

* Let m count the odd primes dividing a unitary perfect number n, and H
  be the largest log of any full prime power in n. Let b count odd rows
  X for which the odd part of X+1 is not one full odd prime power of n
  (in particular count odd part one). With M=m+3 and k=b+1,

      H ≤ 4 M^((2k+1)(3k+16)).                                    (1)

  Thus m ≤ (log H)^C along a family with H growing requires
  b ≫_C √(log H / log log H). The same holds with a=ν₂(n) in place of H.

* In the general return forest of [ChainWidth](ChainWidth.md), let M
  be the number of forest vertices plus two. If the width in [L,U)
  is at most k≥1 and W≤L<U≤E, then

      log(U/L) ≤ 1 + 2k(3k+16) log M.                             (2)

  In particular for the selected forest from 2 with omitted inputs
  F≤a^(1−δ), width k on [a^α,a^β), 1−δ<α<β<1, requires
  k ≫_{α,β} √(log a / log(m+2)). The same substitution in Section 4
  of ChainReuse for an odd prime with E≥2^(δa) and F_p≤2^(δa/2)
  requires ≫_δ √(a/log a) incomparable marked vertices.

These improve the corresponding cube roots. They allow dense forests.

## Two tools

Use a band [l,u) with j≥1 mutually incomparable chains (entries on
different chains are incomparable). Put M≥3 with at most M−2 entries,
N=M^j and P=M^(j+6). Assume the signed relation of Section 1 of
ChainReuse, with one term per choice of at most one entry per chain,
including the empty choice, and d=16Ml. As proved there under
“Repetition”, either u≤P²l or some chain has no entry in

    [A,B) = [P l,u/P).

Indeed clusters separated by more than d below the final marker sum
to zero. Every full choice well below u is therefore within (N+1)d
of a proper choice. If all chains met the central range, filling
missing coordinates would repeatedly increase the proper height by
at most j u/P+(N+1)d, exhausting the at most N choices before reaching
the upper marker. We use only this first step of that proof.

Suppose the second case holds. We will obtain a rational target T which
is **not** in ℤ[1/p], the rationals with denominator dividing a power
of p. The approximation has the form

    |Σ c_i p^(−s_i) − T| ≤ 2^(D−B),   Σ |c_i| ≤ 2^D,

with integral coefficients, s_i nonnegative integers, at most N terms,
denominator of T at most 2^D and D=8MA. To see the consequence, cut
[0,B] at the distinct s_i log p in the interior. For consecutive cuts
x,y, the partial sum through x differs from T by at least 2^(−D−x)
by clearing denominators, and by at most 2^(D+1−y) by the tail.
Thus B≤(N+1)(2D+1). Since A=Pl and u=PB, we obtain

    u/l ≤ P² (N+1)(16M+1) ≤ M^(3j+16).                           (3)

When j=0 the signed relation alone gives u≤8Ml. Empty forests can
also be handled directly by the truncation bound below.

## Pure chains

Use the pure chain partition in Section 2 of ChainReuse, with the
binary power a separate singleton. The k lists have heads x_i and
normalised numerators x_i−Σ 2^(−s), with s the positive cumulative
costs. The product of list numerators divided by ∏(x_i+1) equals 1/2.
Let V be the maximum of the head logs and cumulative costs, so H≤2V.
Cut [2,V) at the head logs and final costs, using closed-left subintervals [l,u)
strictly inside the resulting pieces and taking limits. If V≤2 the
claim already holds.

Retain the lists with log x_i<l. All others have log x_i≥u.
The signed relation for their entries in [l,u) is precisely the one
proved in ChainReuse. For a chain missing [A,B), truncate all retained
lists at costs strictly below B. On the missing chain this leaves
w 2^(−t) with t<A (possibly zero), where w is an odd full power.
The chain has an entry in [l,u), so its final cost is at least u by
the extra cuts. Thus w has a successor 2^h w−1. This successor alone
supplies the entire valuation of the base of w in n. No head plus
one can contain that prime, since the successor is not a head.

Write G=∏(x_i+1) over retained heads. Deleting other lists and
truncating at B increases the normalised product by at most
(m+1)2^(−B), by the list identity and telescoping. Multiply by
G 2^t/w. The approximation on the left now expands just the other
retained numerators. The target G 2^t/(2w) is not in ℤ[1/2].
Its denominator is at most 2w≤2^(1+l+A). The error bound follows
from log G≤k(l+1). The absolute coefficient sum is bounded by
∏(x_i+f_i), where f_i counts the links on list i, hence its log
is at most kl+m+1. Group all costs below l in each remaining list
into the constant, multiplying the whole approximation by
2^(k floor(l)) to clear their denominators. This preserves the odd
factor in the target denominator and costs at most kl extra bits.
This gives the claimed bounds with D=8MA and at most N terms.
Applying (3) on at most 2k+1 pieces proves (1).

## Forests with incomplete payments and arbitrary returns

Here p is the prime at the origin, p^e its full power and E=e log p.
Use the notation and identities in Section 1 of ChainWidth. In particular
I and O are the products of extra inputs and unused outputs, C₀ the
unused factor at p, W=2+log(C₀ I O), and B_v=s_v log p the height
of a vertex, nonincreasing down the forest. For a subtree rooted at w,

    D_w = X_w (I_desc/O_sub) p^(−s_w) ≥ 1/2,

where I_desc omits w and O_sub includes w. The product over vertices
of height below B of X_v/(X_v+1) differs from

    R = p^(e−Σ h_v) I/(C₀ O)

by at most (1+2m₀ I)2^(−B) for B≤E, with m₀=M−2.
Both R and D_w lie in [1/2,1]. These statements include partial
selection of the returns h_v.

Discard [L,2L) at a cost of at most one in the log ratio. In the
forest induced on [2L,U), cut at the heights of leaves and branching
vertices. There are at most k leaves and k−1 branching vertices.
On any interior subinterval [l,u) of a piece the vertices form j≤k
mutually incomparable chains. Every such chain has a descendant below
l of height at least 2L, by following it down to an induced leaf.
The signed relation is Section 1 of ChainWidth.

For a chain absent from [A,B), start at its top in [l,u) and follow
that chain down to a leaf in the induced forest. If the path starts
below B its parent, if any, has height at least u by maximality of
the chain in the band. If it starts at or above B, take the first
vertex below B. Either way the first such vertex w has 2L≤B_w<A.
Its subtree is a whole component of the cutoff forest. In particular

    X_w ≥ 2^(B_w−1)/I > I O,

since L≥W. This is a power of a prime different from p.

Divide the truncated product and target by D_w and multiply by O.
The target becomes

    O R/D_w = p^(e−Σ h_v+s_w) I O_sub / (C₀ I_desc X_w).

It is not in ℤ[1/p] since I O_sub<X_w. This argument allows the
same prime to occur in the unused outputs. Its denominator is at
most 2^(W+A+2W), using X_w≤O 2^A and p^max(0,Σ h_v−e)≤2I
from R≥1/2. The remaining forest expands in antichains as before.
Multiplication by O clears all coefficient denominators. Grouping by
the choices in [l,B) and multiplying by p^floor(m₀ l/log p) clears
the lower powers as well. This cannot remove the non-p denominator.
There are at most N grouped terms, the absolute coefficient sum is
at most 2^(m₀+m₀ l) I O, and the error is at most
2^(1+m₀ l) O (1+2m₀ I) 2^(−B). These bounds suffice for D=8MA.
Applying (3) on the at most 2k pieces proves (2).

[Lean](FrozenBranch.lean) checks three local steps concerning the
surviving divisor, the size comparison and the gap inequality
([axioms](FrozenBranch.log)). [Exact replay](check_frozen_branch.py)
tests the identities on the five example numbers, including partial
return choices. Only one tested subtree reaches the sufficient height
threshold, so additional synthetic tests check the size comparison.
[Counts](frozen_branch.log). The full proof is a written argument.
