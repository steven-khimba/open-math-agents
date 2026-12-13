# A quadratic residue obstruction for arbitrary exceptional primes

Assume a least-height primitive 4-full solution with both odd terms fourth powers, in the sense of [the descent](descent.md). One may minimise within any restriction that confines exceptional odd primes to a fixed set, since the descent creates no new exceptional odd primes. The assertion below concerns the case in which this minimum has odd fourth powers.

Let S consist of the odd primes whose valuations in the product of the three terms are not multiples of four. Write e(p) for each such valuation reduced modulo four. Let O be the subset with e(p) odd.

**Necessary partition.** There is a disjoint union S = A ∪ B with both parts nonempty, such that

* All primes in A are 1 modulo 4 and the product of p^e(p) over A is 5 modulo 8.
* For every prime in either part, the product of the primes belonging to O in the opposite part is a quadratic residue modulo that prime. The empty product is 1.

## Proof

Use E = 16mhW with W=m²+4h² and m,h odd. These three odd factors are pairwise coprime. First put the exceptional primes of W in A and those of mh in B. Then W is 5 modulo 8 and all its primes are 1 modulo 4. For q dividing mh, W is a nonzero square modulo q. For p dividing W, the ratio i=m/(2h) modulo p satisfies i²=−1. Thus (1+i)²=2i=m/h modulo p. Multiplying by h² proves that mh is a nonzero square modulo p. Removing even powers gives the stated conditions if B is nonempty.

If B is empty, both m and h are fourth powers. Write m=u², h=v² with u,v odd squares. Factor

    W = F₊ F₋,     F₊ = (u+v)² + v²,     F₋ = (u−v)² + v².

These coprime odd factors differ by 4uv, a square. Each is a square modulo every prime of the other, since all these primes are 1 modulo 4. Now take A from F₊ and B from F₋. The plus factor is 5 modulo 8. The minus factor cannot be a fourth power by the Fermat argument in [the descent](descent.md), including the excluded u=v case. Hence each part is nonempty and the conditions follow.

## Consequences

If S consists of just two primes they must be quadratic residues of each other. Indeed A is a singleton with odd exponent and quadratic reciprocity applies since it is 1 modulo 4.

More generally, suppose all distinct p,q in S with p congruent to 1 modulo 4 satisfy (q/p)=−1. Then both parts must contain an even number of members of O. Since A contains an odd number of members of O congruent to 5 modulo 8, it must also contain an odd number congruent to 1 modulo 8. In particular this rules out every such set S with no prime 1 modulo 8, regardless of cardinality. It also rules out all such cases with |O| odd.

For a second formulation suppose all exceptional valuations are odd and all primes in S are 1 modulo 4. Join two vertices when they are quadratic nonresidues of one another. Each vertex must have even degree across the cut A,B. Equivalently the binary indicator of A lies in the kernel of the graph Laplacian modulo two. If the graph has an odd number of spanning trees, a principal cofactor is odd by the matrix-tree theorem. The kernel then contains just the constant vectors, a contradiction. This includes every tree and every cycle of odd length.

These restrictions apply without a numerical bound on the exceptional primes. They do not force the odd terms of a minimum to be fourth powers.

## An unrestricted-height obstruction without assuming odd fourth powers

**Theorem.** In any primitive 4-full solution, suppose that every exceptional odd prime is 1 modulo 4 and has odd valuation, and that an odd number of these primes are 5 modulo 8. Form a graph on the exceptional odd primes, adjoining 2 exactly when the even term has odd valuation at 2. Join distinct odd vertices when one is a quadratic nonresidue modulo the other. Join 2, when present, to exactly the primes 5 modulo 8. Then the graph cannot be a tree.

This statement requires neither a height minimum nor any initial placement of the primes. Quadratic reciprocity makes the graph undirected. Throughout the proof, a partition into any number of colours with even degree across colours at each vertex must be monochromatic on a tree. The crossing edges alone would otherwise form a nonempty forest with a leaf.

**First partition.** Colour the vertices by the terms in which they occur. At each odd vertex the other two terms agree up to sign modulo that prime. Their product is a nonzero square, because −1 is a square. Thus the number of neighbours of other colours is even. Each odd term is 1 modulo 4, so their sum cannot be the even term E, which is divisible by 16. Their difference is E and they agree modulo 8. Each odd term modulo 8 equals 5 raised to the number of its vertices that are 5 modulo 8. Hence the number of those vertices in the two odd terms combined is even. This gives even crossing degree also at 2 when present. On a tree all vertices therefore have the same colour, necessarily E since the total number of vertices 5 modulo 8 is odd.

Now the odd terms are fourth powers. Write E = 8mnW, W = m²+n², n = 2ᵏh with m,h odd and k ≥ 1 as in the descent. Vertex 2 is present precisely for even k.

**Second partition.** Separate the odd vertices of W from the remaining vertices, placing 2 outside W. At every odd prime q dividing mh, W is a square modulo q. At p dividing W, i=m/n satisfies i²=−1, hence 2i=(1+i)² is a square. It follows that 2mn is a square modulo p. This gives even crossing degree because the parity of k+1 is the indicator that vertex 2 is present. If 2 is present, k is even and W is 1 modulo 8, giving even crossing degree there too. Thus either W contains all vertices or it contains none.

If W contains all vertices, there is no vertex 2. The odd number of primes 5 modulo 8 gives W ≡ 5 modulo 8, forcing k=1. Both m and h are fourth powers. The Sophie Germain split into F₊ and F₋ above gives a nontrivial partition with even crossing degree everywhere, a contradiction.

If W contains no vertices, it is w⁴. Parameterise the primitive Pythagorean triple (m,n,w²) as

    m = r²−s²,     n = 2rs,     w² = r²+s²

with coprime r>s>0 of opposite parity. For each odd prime q dividing m, r ≡ ±s modulo q and w² ≡ 2s², so 2 is a square modulo q. In particular every vertex 5 modulo 8 occurs in h. Now separate the vertices of m from all others. Each vertex of m is 1 modulo 8, so n ≡ ±2s² and 2ᵏ are squares there, and so is h. Vertex 2, when present, therefore has zero crossing degree. At an odd vertex of h, either r or s vanishes, so m is a square up to sign, hence a square. The cut again has even degrees. Since h contains a vertex, m contains none and is a fourth power, say a⁴. Then w⁴−(a²)⁴ = n² contradicts Fermat's right triangle theorem. This exhausts the two possibilities.

The restriction allows arbitrarily large prime divisors with valuations divisible by four. It leaves graphs with cycles or several components, and many other exponent patterns, unresolved.
