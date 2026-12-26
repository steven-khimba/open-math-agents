# One modulus for all retained clusters

Under the conditional hypotheses of [Binary24](Binary24.md), fix
the same parameters k,m,B,ε,δ. Use L=log₂ a, J=log* a and
L_m for the m-fold binary logarithm. Upon taking η,c sufficiently
small, failure of the fixed-power bound forces an **odd divisor
g of a common to the entire retained family** with

    a/g ≤ 2^O(J),         2^u d ≡ A_h mod g.                         (1)

Here the family still carries Ω(a) seed log before the selection
of p₀ in Binary23. The index bound uses no assumption on the
order of 2 at factors of a.

The simultaneous suppliers in Binary24 may be selected so that
there also exists G₁ | g with

    a/G₁ ≤ L_m,          V=ord_{G₁}(2) ≤ L^(C_ε J^ε),
    gcd(H,a) ≤ L_m.                                                (2)

The common divisor H is at least a^(c₁/√J) as there. The estimate
on a/G₁ improves the power of L in [Audit23](Audit23.md) to
**any prescribed fixed iterated logarithm**, at the cost of
choosing the threshold in terms of m. If the bounded prefix
before the long run is empty, the two L_m bounds in (2) can
both be replaced by 2^O(J), with G₁=g.

There is a further distinction for the selected clusters.
Use the factorisation d_i(u)=H e_u r_i of Binary24 and put
ρ=2^(−(L_{m+1})^δ). Then either

* all these clusters pay exactly the same ordered tuple of odd
  outputs, with V≪L L_m and at least √(a/L)/L_m occurrences
  of each output at distinct simple rows, or
* V≫L/ρ. Each distinct residual multiplier e_u corresponds to
  exactly one occupied position modulo V, and conversely.

The two numerical ranges can overlap. It is the equality of
the multipliers that distinguishes these alternatives.

## A cutoff on the index of the seed order

Use the reduction in [Packing22](Packing22.md) with W=ηL.
For each remaining path write 2M for the order of 2 modulo
its simple seed P. We have M|a, a/M odd and

    T,log₂ P ≪ √(M W)+W

by [SeedPathMass](SeedPathMass.md#2-a-bound-on-each-payment),
since h≤C₁W and the bounded words are fixed. Here
u=T−j, A_h=(α2^h−γ)/2^j with j=ν₂(γ) fixed as before.

Discard all entries with a/M>J. On these entries both T and
log₂ P are O(R₀) with R₀=√(aW/J), since W=o(a/J). Distinct u
are spaced by ≫L, and each supports O(J) entries. Their total
loss is therefore

    O(J R₀ (1+R₀/L)) = O(ηa)+o(a).

The bound is uniform for sufficiently small fixed η, so the
remaining family still carries Ω(a) bits. All subsequent
deletions and selections of Binary23 and Binary24 work on
this family with their original lower bounds.

Put l equal to the lcm of the surviving indices a/M and g
equal to the odd part of a/l. Since every index divides a,
a/l divides every M. Also ν₂(a) is bounded by the fixed j,
since 2M|P−1 and ν₂(P−1)=j. We have log₂ l=O(J) because
l divides lcm(1,…,⌊J⌋). For an elementary bound, prime powers
in (n,2n] contribute at most log₂ binom(2n,n)≤2n to the log
of this lcm over that interval, by the factorial valuation
formula. Sum over dyadic intervals up to the next power of two.
Now g|P−1 for every survivor and P−1=2^j(2^u d−A_h), proving
(1). In particular no accumulation of losses occurs when using
an arbitrary number of these congruences simultaneously.

## Removing the common coefficient

Freeze the tuple of first heights in Binary23 as in Binary24.
Request max(k,2) blocks and keep any k at the end, so the tuple
has at least four heights even when k=1.
Write G=gcd_i A_{h_i} over the **entire** frozen tuple, before
any of its entries are omitted. Write r_i=A_{h_i}/G. The same
u has d_i=D_u r_i throughout this tuple. By (1),

    g | r_i (2^u D_u−G)     for every i.

Since the r_i have gcd one, we have 2^u D_u≡G mod g for
every selected u. Put s=gcd(g,G). Then gcd(g,D_u)=s, and

    G₁=g/s,       2^u (D_u/s) ≡ G/s mod G₁.                       (3)

Both sides are units modulo G₁. In particular s divides H,
the gcd of the D_u, and gcd(H,g)=s.

The first height is ≤L_{m+2} by Binary23, so
G≤A_{h₀}≪L_{m+1}. Thus a/G₁≤2^O(J) O(L_{m+1})≤L_m for
large a. Also gcd(H,a)≤s(a/g)=a/G₁. This proves both
index assertions without any invertibility assumption on H
modulo a.

## Exact positions and a lower bound for the period

By (3), equal D_u give equal residues of u modulo V. Conversely
equal residues imply D_u/s agree modulo G₁, hence exactly
since D_u≤a^η and G₁≥a/L_m. The number of distinct D_u is
at most L^(O_ε(J^ε)) since their valuation vectors have rank
O_ε(1+J^ε) by Binary24, and projection to that many prime
coordinates can be made injective. Each coordinate has at
most 1+L possibilities. Thus some D_u occurs at least

    √(a/L) / (L_m L^(O_ε(J^ε)))

times. The selected positions are distinct integers in
[0,R] with R≪√(aL). Consecutive occurrences differ by a
positive multiple of V. This proves the period bound in (2)
and gives V≪L L_m if all D_u coincide.

If D_u≠D_v, cancel the unit H/s in (3) to obtain

    2^(u−v) e_u ≡ e_v mod G₁,       e_u,e_v ≤ 2^(ρL).

Take n=⌊1/(4ρ)⌋. Among the n+1 multiples of u−v from 0
through n modulo V, two fall in the same one of n equal
intervals. Thus for some 1≤b≤n we have b(u−v)≡z mod V,
|z|≤V/n. Were V/n<L/4, the congruence

    2^max(z,0) e_u^b ≡ 2^max(−z,0) e_v^b mod G₁

would be exact over the integers, since both sides are at
most 2^(L/2). Oddness gives z=0 and then e_u=e_v, impossible.
Hence V≥nL/4≫L/ρ.

## A prime obstruction to cancellation

Suppose q is a prime factor of s. It divides every D_u, hence
every output at the frozen tuple. The prefix takes a terminal
to 2^(t+f)d−C₂. In the fourth frozen run at the same u,
all vertices are therefore congruent modulo q to

    1−2^i(C₂+1),      0≤i≤h_last.

Here h_last is the fourth frozen height. Choose the fixed lower
height cutoff H₀ in Binary23 sufficiently large that
h_last>A_{h₀}≥q. Indeed three successive gaps in Binary19
from a sufficiently large h₀ give a height exceeding
2^(h₀+O(1)). Using a frozen height ensures D_u divides its
output even if it need not divide later unfrozen outputs.

The simple primes exceed all q under consideration since
q≤G≪L_{m+1}. Thus C₂+1 lies outside the subgroup of powers
of two modulo q by the zero test of [Binary22](Binary22.md).
If the prefix is empty, C₂+1=2, so no such q exists and s=1.
This proves the claimed improvement for empty prefixes.
For general prefixes the same test restricts the prime factors
of s, but does not force the multipliers to be identical.

## Finite check

For odd 101≤g≤599 and odd 1≤G≤19, form s,G₁,V as above.
For 0≤u<2V take the least nonnegative residue of G·2^(−u)
modulo g as D_u and keep odd D_u<G₁. Exact checks of the
gcd and (3), including the exact period between repetitions,
passed for 277,486 positions, of which 4,806 had s>1.
There were 2,339 pairs (g,G) with multiple distinct retained
multipliers. This tests the arithmetic after the path reduction.
