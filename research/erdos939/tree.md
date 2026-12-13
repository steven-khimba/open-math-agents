# A tree obstruction with one prime 3 modulo 4 allowed

This strengthens the last theorem in [the residue argument](residue-cut.md). It is independent of the height searches and of abc.

In a primitive 4-full solution let E be the unique even term and let S consist of the odd primes whose valuations in abc are not divisible by four. Suppose each of these valuations is odd, and at most one member of S is 3 modulo 4. Set

    D₀ = ∏_{p in S} p^(vₚ(abc) mod 4).

Use S as vertices, adding 2 if v₂(E) is odd. Join distinct odd vertices if one is a quadratic nonresidue modulo the other. This is symmetric by quadratic reciprocity because at most one is 3 modulo 4. Join 2 when present to the odd vertices 3 or 5 modulo 8, precisely those at which 2 is a nonsquare.

**Theorem.** If the graph is a tree, then v₂(E) is even and D₀ ≡ ±1 modulo 16. The sign is positive if every member of S is 1 modulo 4 and negative otherwise.

A tree here is nonempty and connected with no cycles. In any colouring of a tree where each vertex has an even number of neighbours of other colours, the colouring is constant. Otherwise the edges between colours form a nonempty forest with a leaf.

## Locating the primes

Suppose either that vertex 2 is present or that D₀ is neither 1 nor −1 modulo 16. Colour vertices by the terms containing them. At each odd vertex p, the other two terms agree up to sign modulo p. If p is 1 modulo 4 their product is therefore a square. The possible exceptional prime ℓ that is 3 modulo 4 cannot divide c. If it did and c were odd, c would be 3 modulo 4 but the other odd term 1 modulo 4, impossible since 16 divides E. If c were even, both odd summands would be 1 modulo 4, again impossible. Thus at ℓ the other two terms agree modulo ℓ and their product is a square as well.

The odd valuations are exactly the graph vertices. Taking Legendre symbols gives even crossing degree at each odd vertex. Vertex 2, if present, must also have even crossing degree, since the total degree of the crossing edges is even. The tree is monochromatic. Its colour must be E if 2 is present. If all vertices lay in a single odd term, the odd terms would be D₀ and 1 modulo 16, forcing D₀ ≡ ±1, again contrary to the assumption when 2 is absent.

## Two further partitions

Thus the odd terms are fourth powers. Use [the factorisation](descent.md)

    E=8mnW,    W=m²+n²,    n=2ᵏh,

where m,h are odd and k ≥ 1. Vertex 2 is present precisely when k is even. Separate the vertices in W from the others. At odd primes of mh, W is a square modulo the prime. At p dividing W, i=m/n modulo p satisfies i²=−1, so 2i=(1+i)² is square. Thus 2mn is square there, accounting for 2 exactly when k+1 is odd. This gives even crossing degree at every odd vertex and hence at 2 if present. The tree forces W to contain all vertices or none.

**All vertices in W.** This rules out vertex 2 and ℓ. In particular k is odd, m and h are fourth powers and D₀ ≢ ±1 modulo 16 by assumption. If k ≥ 3 then W ≡ 1 modulo 16, so D₀ ≡ 1 since W is D₀ times an odd fourth power. Hence k=1. Write m=u², h=v² with u,v odd squares. The coprime factors (u±v)²+v² of W differ by the square 4uv. The plus factor is 5 modulo 8 and the minus factor cannot be a fourth power by the Fermat argument in [the descent](descent.md), including the special case u=v. Each factor therefore contains a vertex. Since −1 is a square at all vertices of W, this is a nontrivial cut with even crossing degree everywhere, impossible.

**No vertices in W.** Then W=w⁴. Write m=r²−s², n=2rs and w²=r²+s² by primitive Pythagorean parametrisation. Separate vertices of m from the others. At each odd prime p of m, the relation w² ≡ 2s² makes 2 a square, so vertex 2 has no edge to m. For p in m with p ≡ 1 modulo 4, n ≡ ±2s² is a square, as is h. At each vertex q of h with q ≡ 1 modulo 4, m is a square up to sign and hence a square. The only possible unchecked degree is at ℓ, which is even by the degree sum. Again m contains all vertices or none.

If none, m=a⁴, so w⁴−(a²)⁴=n² contradicts Fermat's right triangle theorem. If all, vertex 2 is absent, k is odd and h is a fourth power. Then rs=2^(k−1)h is a square. Coprimality makes r,s squares and w²=r²+s² contradicts Fermat's theorem that two positive fourth powers cannot sum to a square.

This proves both necessary conditions. The sign follows by reducing D₀ modulo 4.

## Infinite families

For v₂(E) odd, take any number of distinct primes 5 modulo 8 that are pairwise quadratic residues, and optionally one prime 3 modulo 8 that is a quadratic residue at each of the others. The resulting graph is a star centred at 2, so such exceptional support is excluded at every height. For any fixed number of vertices, infinitely many choices follow by prescribing each new odd prime to be 1 modulo the previous primes and choosing its class modulo 8, then using Dirichlet's theorem.

More generally, any prescribed finite tree on odd vertices can be realised while prescribing one odd vertex to be 3 modulo 8 and all others 1 modulo 8. Choose each new prime in a residue or nonresidue class modulo each earlier prime as needed, and prescribe its class modulo 8. The Chinese remainder theorem and Dirichlet's theorem apply at each stage. For even v₂(E) such a tree has D₀ ≡ 3 modulo 8 and is excluded for all odd valuations on those vertices. These examples do not assert local solubility of all other tests.

## Graphs with cycles

Under the same prime assumptions, suppose vertex 2 is present or D₀ is not ±1 modulo 16. If the graph has an **odd number of spanning trees**, every one of the three terms must contain a vertex.

Indeed, the matrix-tree theorem shows that the graph Laplacian modulo two has a nonzero principal cofactor. Its kernel therefore consists exactly of constant vectors. An indicator of a two-part cut with even crossing degree everywhere belongs to this kernel. Thus all the two-part cuts in the proof above still have to be trivial. If the initial colouring used at most two colours it too would be constant, and the rest of the same proof would give a contradiction. This argument makes no assertion that a three-colour partition is a binary cut.

For example, suppose the only exceptional odd primes are p,q both 5 modulo 8, both of odd valuations i,j, and v₂(E) is odd. Then necessarily

    (p/q) = −1     and     pⁱ ≡ qʲ modulo 16.

In fact the two spokes from 2 are present. Without the third edge this is a tree. With it the triangle has three spanning trees, so the two odd terms must contain one vertex each. Both terms are 1 modulo 4 and therefore differ by E, proving the displayed congruence. This excludes every such pair with pⁱ and qʲ distinct modulo 16, independently of their quadratic characters. For example take p ≡ 5 and q ≡ 13 modulo 16 with both exponents 1 modulo 4.
