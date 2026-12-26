# Counting large jumps by congruences along the entire path

Let n be unitary perfect. Write e_q=ν_q(n) and τₒ(e) for the number
of divisors of the odd part. As in [AstraAbundanceNext](AstraAbundanceNext.md),
each simple prime p (odd, exponent one) determines a path

    q → r → … → p,      d=ord_r(q)/2,       C_q=q τₒ(e_q).

Here q is 2 or repeated, r through p are simple, d divides e_q with
odd quotient and r≡1 modulo 2d. Reverse the simple part starting at
p by the steps x↦m_i x−1, 1≤i≤j. The multipliers m_i are even and
r=p is allowed. Set

    A=∏ m_i,       r=A p−B,       U=oddpart(A),       g=gcd(A,2d).

Starting at B=0, update B↦m_i B+1 at each step. Thus 0≤B<A.

**Two consequences.** The exceptional sums below concern 1/p, even
for paths with a very large r. All bounds are unconditional.

* If r=2mp−1 and C_q=p^o(1), then outside a summable exception m
  cannot be drawn from p^(1−ε) prescribed residues modulo d, for
  any fixed ε>0. There is no upper bound on m. The lists may vary
  with q,d and the band. If m uses only s prescribed prime bases,
  s≥1 fixed, one needs log r≥p^(1/s−o(1)) outside the exception.
* If C_q, U and g are all p^o(1), outside a summable exception

      r ≥ p^(1+1/δ−o(1)),     δ=log₂(1.180661).

  The exponent exceeds 5.1737. It suffices that C_q, U and
  2^ν₂(e_q) are p^o(1), since g≤2 U·2^ν₂(e_q). There is no bound
  on the number of intermediate simple primes.

Here p^o(1) conditions mean fixed uniform envelopes with vanishing
logarithmic exponents, or the quantitative versions below. Each
fixed positive shortfall in the claimed exponent has exceptional
sum O(T^(−c)) over p≥T for some c>0. Constants may depend on the
shortfall and envelopes. A single vanishing shortfall with a tail
tending to zero follows by diagonal selection of cutoffs.

## A count with arbitrary lists

Fix X a large power of two and restrict to X≤p<2X. Fix also
0≤α<1, with C_q≤(2X)^α. For each q,d allow at most L residue
classes, possibly with different moduli, each modulus at least
d/G, for real L,G≥1. They may depend on n. The number of p in
their associated classes is at most

    O(X^α log log X · (√(L G X)+L)).                             (1)

At fixed q,d the possible r have product dividing q^d+1. Below
each r the simple children of a vertex x have product dividing
(x+1)/2<x. The terminals selected in [X,2X) form an antichain,
since from such a vertex its simple children are ≤X and an odd
prime cannot equal X. Thus the product of all selected p for
this q,d is ≤q^d+1, giving O(d) choices since q≤2X. The residue
classes separately give at most L(GX/d+1). Taking the smaller
gives O(√(LGX)+L). The number of q,d is bounded by

    Σ_{q≤(2X)^α, C_q≤(2X)^α} τₒ(e_q)
       ≤ (2X)^α Σ_{q≤2X} 1/q ≪ X^α log log X

by Mertens. This proves (1). In particular if L≤X^(ρ+o(1)) and
G≤X^(σ+o(1)), with

    2α+ρ+σ < 1,                                                  (2)

then dividing (1) by X and summing the geometric tail gives
O(T^(−c)) for any 0<c<(1−2α−ρ−σ)/2.

One affine pair A,B gives at most one class, since

    A p ≡ B+1 mod 2d

requires g|B+1 and then determines p modulo 2d/g. Thus a list
of L affine pairs with g≤2G suffices. For a single reverse step
r=2mp−1 the equation is mp≡1 modulo d, so a list of residues
of m suffices with G=1. In particular any subgroup of units
modulo d of size ≤X^ρ can be used, with no bound at all on r.
The assertion is for one system of lists, not for simultaneous
avoidance of all systems of lists.

For the support claim take any s prescribed primes per q,d,band.
With log r≤p^γ there are O_s(X^(sγ)) products m on that support,
by counting exponents. Thus 2α+sγ<1 gives the power saving.
The case of support varying freely with p is not claimed.

## Arbitrary lengths with small odd product

Suppose r≤p^K, K>1 fixed, and U≤X^o(1). There are at most

    X^(δ(K−1)+o(1))                                              (3)

possible affine pairs A,B in this band. We use the uniform
[ThinTargets digit-block estimate](ThinTargets.md#uniform-counts-of-digit-blocks).
It gives O(λ^b) possible strings for any stretch of steps x↦2^u x−1
through primes, of total cost b=Σ u, where λ=1.180661. The encoding
writes u−1 zeroes and one marker, so the complete stretch and
all multipliers are recovered from its string.

Indeed A≤r/(p−1)≤O_K(X^(K−1)). Write m_i=2^u_i v_i, v_i odd.
At most s≤log₃ U=o(log X) of the v_i are above one, and their
ordered list has at most O(Y²) choices for U≤Y. To see the latter,
sum the inverse squares of their products over all lists,
including the empty list. This is a geometric series with ratio
Σ_{v≥3 odd} v^(−2)<1. Take Y=X^o(1).

The list splits the path into s+1 binary stretches with s intervening
exceptional steps. Distribute b=ν₂(A) bits among these 2s+1 pieces.
There are at most binom(b+2s,2s)=X^o(1) choices by the binomial
bound, since b=O_K(log X) and s=o(log X). Each intervening step is
now determined. The stretches together have at most C^(s+1) λ^b
possibilities for an absolute C. Summing over b and s proves (3).

Consequently for fixed α,σ≥0 and K>1 the paths satisfying

    C_q≤p^α,     U≤p^o(1),     g≤p^σ,     r≤p^K

have a power-saving reciprocal tail whenever

    2α+σ+δ(K−1)<1.                                               (4)

This gives the stated exponent. It improves the quadratic threshold
in the previous note only for the indicated class of paths.

## What happens when the binary part of the order is large?

For pure binary paths U=1, let t count the consecutive multipliers
equal to 2 at the end of the reversed path, next to r. Then

    ν₂(B+1)=t+[t<j].

Indeed a final step m=2 doubles B+1. Immediately after any step
of cost at least two, B+1 is 2 modulo 4. At the empty path it is
one. Since g|B+1 and A is a power of two, g≤2^(t+1).

There is also a saving in the list count. At fixed t, the last t
steps are determined, so (3) becomes O_K((1+log X) λ^(b_max−t)),
where b_max=floor((K−1)log₂ X+O_K(1)) is an upper bound on b.
Use (1) with G=2^t and sum over O_K(log X) possible t. For fixed
θ≥0 and C_q≤p^α, r≤p^K, U=1 the cases with t≤θ log₂ p have
power-saving reciprocal tail whenever

    2α+δ(K−1)+(1−δ)θ < 1.                                       (5)

For example with C_q=p^o(1), even allowing arbitrary binary parts
of e_q, the pure paths with r≤p³ need t>0.68 log₂ p outside a
power-saving exception. Then the final t reverse steps have the
form x↦2x−1, with all intermediate values prime, and the same
estimate (4) also requires 2^ν₂(e_q)≥p^(1−2δ−o(1)).

## Checks and limitations

Recompiling and running check_thin_targets.cpp reproduced
[the two exact ratio windows](thin_targets.log) byte for byte.
The exponent comparison is the integer inequality
1180661^41737 < 2^10000 · 1000000^41737. For all 5,461 words of
length at most six on {2,4,6,8}, recursion agreed with the affine
formula at p=37. For 1≤d≤80 the 225,068 soluble congruences
agreed with the reduced class on every integer from 1 to 42.
The valuation formula passed for all 1,093 pure binary words.
These checks do not certify the asymptotic arguments.

The proof permits large odd factors with many possible residues,
large C_q, long final runs when the binary order allows them, and
jumps beyond the displayed scales. It does not show uniform
tightness of the full abundance tail or settle finiteness.
