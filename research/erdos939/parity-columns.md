# A tree obstruction allowing valuations 2 modulo 4

Assume a positive primitive 4-full solution a+b=c. Write E for the even term, e=v₂(E), O for the odd primes of odd valuation in abc, and H for the odd primes of valuation 2 modulo 4. All other odd primes may occur to arbitrary multiples of four.

Suppose e is odd and at most one member of O is 3 modulo 4. Form the graph in [the tree argument](tree.md) on O together with 2. Join distinct odd vertices when one is a quadratic nonresidue at the other, and join 2 to each vertex 3 or 5 modulo 8. Suppose this graph is a tree.

Remove 2. Keep the connected components C containing only primes 1 modulo 4. For each q in H form a binary column with one entry per retained component

    b_C(q) = ∑_{p in C} [q is a nonsquare modulo p]   (mod 2).

When e≥7 include one more row b₂(q) equal to 1 for q congruent to 3 or 5 modulo 8 and zero otherwise.

**Theorem.** The columns cannot be linearly independent over the field of two elements. Equivalently some nonempty subset of H sums to zero in these rows. This excludes the empty H case as well. There is no height or prime bound.

## First use of independence

Assume independence. Colour the graph by the terms containing the vertices. At an odd vertex p, the other two terms agree up to sign modulo p. Their product is square modulo p when p is 1 modulo 4. The possible exception ℓ≡3 modulo 4 cannot divide c. If it did and c were odd, the other odd term would be 1 modulo 4 and c would be 3 modulo 4. If c were even, both odd summands would be 1 modulo 4. Both cases contradict 16 dividing E. Thus at ℓ the other terms agree without a sign change. Quadratic reciprocity gives even crossing degree at every odd vertex and the degree sum gives this at 2. A nonempty subforest has a leaf, so no edge crosses colours. Every vertex belongs to E.

The odd terms are squares X²>Y². Their sum cannot be E modulo 8, hence X²−Y²=E. Let J be the primes of odd valuation in XY. They lie in H. For p in a retained component, X≡±Y modulo p and −1 is square there. Thus XY is square modulo p. This gives zero in every component row for J. Also X²≡Y² modulo 16 implies X≡±Y modulo 8, so XY≡±1 modulo 8. This gives zero in the optional row at 2. Independence forces J empty. Since X and Y are coprime, the odd terms are fourth powers.

## Second use of independence

Write these powers as x⁴>y⁴. The half-sum and half-difference of x,y are coprime, one odd m and one even n=2ᵏh with h odd. Then

    E=8mnW,    W=m²+n²,    k=e−3 even and at least 2.

These three factors m,n,W are pairwise coprime. Separate the vertices in W from the others. At odd vertices in mh, W is square modulo the vertex. At p in W the ratio i=m/n satisfies i²=−1, so 2i=(1+i)² and 2mn is square there. The square class of 2mn includes 2 exactly once since k is even. This cut has even degrees at all odd vertices and therefore also at 2. It must be trivial, so no vertex lies in W. Hence W=w².

Parametrise the primitive Pythagorean triple by

    m=r²−s²,    n=2rs,    w=r²+s²

with coprime r>s of opposite parity. Let J now consist of the primes of odd valuation in w. Again J is contained in H, since W=w² occurs as a coprime odd factor in E. Split O between m and h. At each p in a retained component the following identities of quadratic characters hold.

* For p dividing m we have w≡2s² and n≡±2s² modulo p. Since k is even and −1 is square, w and h have equal character.
* For p dividing h one of r,s vanishes modulo p, so w≡±m and w and m have equal character.

Consequently the bit for w at each vertex equals its crossing degree in the graph on O split between m and h. Summing over a component gives zero because every crossing edge there is counted twice. This is precisely the sum of b_C(q) for q in J.

If e≥7, the even parameter among r,s has valuation k−1≥3, so w≡1 modulo 8. The extra row then sums to zero too. When e=5 that valuation is one and w≡5 modulo 8, so this row must be omitted. For example r=2,s=1 gives w=5. This is a check on the intermediate calculation only.

Independence gives J empty, so w=z².

## Final contradiction

For every odd p dividing m, z²≡2s² modulo p, so no such vertex is joined to 2. The same character identities just proved, now with w square, show that the cut between m and all other vertices has even crossing degree at every odd vertex 1 modulo 4. Vertex 2 has crossing degree zero. At most one other vertex remains and its crossing degree is even by the degree sum. The tree forces all vertices outside m. Thus m=u². Now

    z⁴−u⁴=n²>0,

contrary to [Fermat's descent, Theorem A.1](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=9).

## Infinite family and controls

For any t≥1 choose t distinct primes pᵢ≡5 modulo 8 that are pairwise quadratic residues. Take O to be these primes, so the graph is a star. Choose t further distinct primes qᵢ, each a nonsquare at pᵢ and a square at all other pⱼ. Such choices follow successively by the Chinese remainder theorem and Dirichlet's theorem. For H consisting of the qᵢ the component matrix is the identity. Thus the exclusion works with arbitrarily many primes of valuation 2 modulo 4, for all odd e≥5.

For a concrete example take O={3,13,277}, H={5,17}. The graph is a star. In rows 277 and 13 the columns are (1,1) and (1,0). This excludes every placement at all odd e. Both q in H nevertheless have 2·3·13·277 square modulo q. For the placement with all exceptional factors in E and reduced exponents 1 on O and 2, the quartic coefficients are (156103350,−1,1). The three elliptic quotient coefficients after removing fourth powers are −466819236, 156103350 and −156103350. PARI ellrank gives lower bounds 1,2,1, so none of these quotients alone gives a rank-zero exclusion.

Run python3 parity_columns.py. The independent small-parameter checks in parity_columns.log cover 11073 odd-square differences and 1399 Pythagorean parameters, including the change at e=5. They test the character identities and do not assume 4-fullness. The theorem is an argument on paper, without Lean formalisation. Dependence of the columns is only a necessary condition.
