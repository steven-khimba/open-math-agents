# A strict lower bound on the number of odd prime factors

**Proposed theorem.** Assuming the rational-point case of
[OpenAI's truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249),
there exists an absolute c>0 such that every unitary perfect
number with sufficiently large a=ν₂(n) has

    m = ω(n)−1 ≥ (1+c) log₂ a.

No assumption on a, the odd part or the number of suppliers
is required. The constant here is ineffective. The argument
does not need the finite-cover theorem or the path analysis.

## The odd prefix

Write the m odd full powers X_i=q_i^e_i in increasing order,
H_i=log X_i and y_i=log q_i. All logs are binary. Before row i put

    B_i = 2 ∏_{j<i} X_j,    N_i = ∏_{j<i}(X_j+1),    D_i=B_i−N_i.

Then D_i is a positive integer since N_i/B_i is the reciprocal
abundance of the remaining rows including 2. At i=m+1 we have
D_{m+1}=B_{m+1}/(2^a+1)≥1. Put b_i=log B_i, c₀=log(m+1)
and S_i=b_i+c₀. For i≤m,

    1 ≤ D_i ≤ (m+1) B_i 2^(−min(H_i,a)).

This follows by bounding one minus a product of numbers 1−u_j,
0≤u_j≤1, by ∑ u_j. Let r be the number of H_i<a. Then
S_{r+1}≥a, also if r=m, and for i≤r,

    H_i ≤ S_i,    S_{i+1}=S_i+H_i≤2S_i,   log D_i≤S_i−H_i.           (1)

## A consequence of small radicals

Let x,z be positive integers varying along a sequence, with
log x comparable to R→∞, log z=O(R), and

    log rad x + log rad z = o(R).

Suppose z=P(x), where P has fixed degree and rational coefficients
of logarithmic height o(R). Then P must be a monomial eventually.
Here rad is the product of distinct prime factors.

Indeed, pass to any nonprincipal ultrafilter witnessing failure.
Work with rational sequences modulo this ultrafilter. Write k for
the field of sequences of logarithmic height o(R). The rational
root bound shows that x is transcendental over k. Take a
transcendence basis s for the field generated over ℚ by the
coefficients of P. On a smooth projective model of this field
with x adjoined, take the reduced boundary of zeros and poles of
s,x,z, resolving to normal crossings. As in the first section of
[PrefixTorus](PrefixTorus.md), the points are generic, all fixed
ample heights are O(R), and the truncated count is o(R). Thus
Theorem A gives h(K+D)≤o(R) for this boundary D.

Wedge the dlog forms of s with dlog x and separately with dlog z.
These are log canonical sections, the first nonzero. Their ratio
(second over first) is xP′(x)/P(x), since differentials of the
coefficients lie in the span of ds. The section height inequality
puts this ratio in k. Since x is transcendental, comparison of
coefficients implies that all nonzero terms of P have the same
degree. This proves the claim. It is the only geometric step.

## Near equality forces exponents to stay bounded on most rows

If no absolute c works, take c=1/k and successively larger
counterexamples as k→∞. This gives a sequence a→∞ with
m≤(1+o(1))L, L=log a. By (1), a≤2^r S₁. Thus r∼m∼L and

    ∑_{i≤r} (1−log(S_{i+1}/S_i)) ≤ r−L+log S₁ = o(L).

The terms are nonnegative. Off an exceptional set of o(L) rows,
including all rows beyond r and the endpoints, we therefore have
uniformly

    H_i/S_i → 1,   S_{i+1}/S_i → 2,   log D_i/S_i → 0.             (2)

Use a threshold tending to zero sufficiently slowly. Call these
rows good. We can discard a growing neighbourhood of the exceptional
set and still lose only o(L) rows, by growing it sufficiently slowly.
Inside any fixed window around any retained row i, all S_{i+d}/S_i
tend to 2^d and S_i→∞.

From D_{i+1}=D_i X_i−N_i and N_{i+1}=N_i(X_i+1) we get

    D_{i+1} X_{i+1}
      = D_i X_i² + (D_i−D_{i+1}) X_i + D_{i+2}−D_{i+1}.           (3)

For fixed d≥1, iteration expresses X_{i+d} as a polynomial of
degree 2^d in X_i with coefficient heights o(S_i). If e_i and
e_{i+d} both tend to infinity, both powers have log radical o(S_i).
The polynomial must be a monomial by the preceding argument.
But X_{i+d}/X_i^(2^d) has height at least 2^d H_i by coprimality.
This is impossible.

Consequently, along this sequence

    lim_{M→∞} limsup #{j : e_j>M}/L = 0.                           (4)

Otherwise for some η>0 and increasing cutoffs tending to infinity
we could find at least ηL such indices along a subsequence.
Discarding the growing neighbourhood leaves at least ηL/2. Two
have distance at most 4/η since m∼L. Pass to a fixed distance d,
contradicting (3).

## The shifts have small radical on most rows

Write T_i=X_i+1. Every odd prime dividing T_i occurs among the q_j
by the unitary perfect identity. Fix 0<τ<1 and a fixed integer M.
On retained rows i no q_j with y_j≥τ S_i and e_j≤M can divide T_i
once a is sufficiently large. Indeed this would give

    τ S_i ≤ H_j ≤ 2M S_i.

The ordering and (2) put j in a fixed window around i. To see this,
choose J with 2^(−J)<τ and 2^J>2M and compare H_{i±J} to S_i.
Then q_j divides both B and N at index max(i,j)+1, and hence D
there, contrary to (2).

Each q_j with e_j>M can satisfy q_j | T_i and y_j≥τ S_i on at
most O(1+log(1/τ)) good rows. Indeed y_j/2≤S_i≤y_j/τ and each
good row increases S by a factor at least 3/2. Let M increase
after taking the limsup and use (4). For fixed τ, only o(L)
retained rows have any such large prime divisor.

For each j the sum of y_j/S_i over good i with y_j<τ S_i is
at most 3τ by the same growth estimate. Summing over j bounds
the total normalised contribution of the smaller primes by 3τm.
The contribution from 2 is O(1) in total. The discarded o(L)
rows among i≤r cost o(L), since log T_i≤S_i+1 there. Letting
τ tend to zero proves

    ∑_{i≤r} log rad(T_i)/S_i = o(L).

In particular we can select a retained triple i,i+1,i+2
with the first two log radicals o(S_i). Substituting T_i=X_i+1 in (3)
gives

    D_{i+1} T_{i+1}
      = D_i T_i² − (D_i+D_{i+1}) T_i + D_{i+1}+D_{i+2}.          (5)

All coefficients after division by D_{i+1} have height o(S_i),
and log T_i∼S_i. The polynomial must be a monomial. All three
coefficients are nonzero since the D's are positive. This
contradiction proves the proposed bound conditional on Theorem A.

The conclusion leaves open arbitrarily large m, including m of
order log a with a larger coefficient. It gives no upper bound
on a and is compatible with infinitely many unitary perfect numbers.
