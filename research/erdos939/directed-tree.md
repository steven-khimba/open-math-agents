# A path test with no rank condition on the even valuations

Let a+b=c be a positive primitive identity with even term E divisible by 16. Let O be the odd primes of odd valuation in abc, and H those of valuation 2 modulo 4. Suppose

* O consists of a root a₀≡3 modulo 8 and a set P of primes 1 modulo 8.
* The graph on O joining quadratic nonresidues is a tree. Reciprocity makes it symmetric. A single root is allowed.
* Every prime in H is 3 modulo 8.

There is no bound on |H|. Write D=∏O. Split H into U and V according as D is a nonsquare or square at each prime. For q in H form a binary vector λ(q) indexed by tree edges. Take the symmetric difference of the root-to-p paths over all p in P at which q is a nonsquare. Denote the bit for a nonsquare x modulo p by bₚ(x).

Define a bipartite graph on U and V. Join u in U to v in V precisely when

    bᵤ(v) = λ(u) · λ(v)   modulo 2.

**Theorem.** The exponent of 2 in E is at least five. There must be a nonempty subset J of H such that

1. the sum of λ(q) over J vanishes modulo two, and
2. every vertex in the graph induced by J has odd degree.

In particular both U and V must occur. An edgeless graph excludes every placement at every height. This applies to 4-full solutions, and in fact only uses the divisibility by 16 and the stated residue conditions.

## From three terms to two square roots

Colour O by the three terms. At each p in P the other two terms agree up to sign, so their product is square modulo p. Since 2 is square there, an even number of tree edges at p join different colours. A nonempty subforest has at least two leaves, so all of O is in one term. It cannot be odd since the two odd terms would be 3 and 1 modulo 8. Thus the odd terms are coprime squares X²>Y² and E=X²−Y².

Choose σ=±1 so m=(X+σY)/2 is odd. Put n=(X−σY)/2=2ᵏh with h odd. Then E=4mn, m,n coprime, k≥2. The squarefree parts of X,Y are products of primes in H and the squarefree parts of m,h are complementary products from O. Hence X,Y,m are each 1 or 3 modulo 8. If k=2, X=m+n is 5 or 7 modulo 8, impossible. Therefore k≥3 and X≡σY≡m modulo 8. This forces σ=1.

Let J be the primes of odd valuation in XY. At q in J, E is a negative square if q divides X and a positive square if q divides Y. Since −1 and 2 are nonsquares at q, the two sets of odd-valuation primes in X,Y are J∩U and J∩V in some order, determined by the parity of k. Write i=1 if a₀ divides m and 0 otherwise. Reduction modulo 8 gives

    |J∩U| ≡ |J∩V| ≡ i modulo 2.

## The paths

Let zₚ indicate p dividing m for p in O. Write d for the binary edge vector marking changes in z across tree edges. At p in P the equalities X=m+n and Y=m−n show that X and Y have the same quadratic character. It is the character of h if p divides m and of m otherwise. Thus the degree of d at p modulo 2 equals both ∑_{q∈J∩U} bₚ(q) and ∑_{q∈J∩V} bₚ(q).

The path to p has odd degree only at the root and p. The prescribed parities off the root uniquely determine d by the subforest argument. Consequently

    d = ∑_{q∈J∩U} λ(q) = ∑_{q∈J∩V} λ(q).

This proves the first condition. For q in J, expand zₚ as i plus the changes on the path from the root to p. Reciprocity at every p in P gives

    b_q(m) = i b_q(D) + λ(q) · d.

At q dividing X, Y≡2m modulo q. At q dividing Y, X≡2m. Thus the sum of b_q over the bases on the opposite side of J is 1+b_q(m). For u in J∩U substitute the expression for d from V to get

    ∑_{v∈J∩V} (bᵤ(v) + λ(u) · λ(v)) = 1+i modulo 2.

The number of zero summands is odd since |J∩V| has parity i. For v in J∩V, bᵥ(D)=0. Using d from U and bᵥ(u)=1+bᵤ(v) by reciprocity gives the same odd-degree conclusion on V.

## Why J is nonempty

If J is empty the odd terms are fourth powers. Write E=x⁴−y⁴ and take the odd and even half-sum and half-difference M,N of x,y. Then E=8MNW with W=M²+N² and M,N,W pairwise coprime. Every prime of W is 1 modulo 4. At any p in P outside W, W is square modulo p. At p in P inside W, 2MN is square because (1+M/N)²=2M/N modulo p. Since 2 is square at every p in P, the cut separating W from the others has even degrees off the root. The root is outside W, so W contains no member of O. Nor can it contain H. Hence W=w⁴.

Write M=r²−s², N=2rs and w²=r²+s² by primitive Pythagorean parametrisation. Every odd prime of M has 2 square modulo it, so a₀ is outside M. At p in P dividing M we have N≡±2s². At p in P dividing N we have M square up to sign. Again the tree cut is empty. Hence M=t², giving w⁴−t⁴=N²>0 contrary to [Fermat's descent, Theorem A.1](https://kconrad.math.uconn.edu/ross2007/descent.pdf#page=9).

## Examples and scope

With only the root 3, all λ vanish. Take H={19,43,179,227}. Here U={19,43}, V={179,227}, and both V primes are nonsquares at both U primes. The bipartite graph is empty despite the previous matrix having zero rows. The example generalises to arbitrary positive sizes of U and V. First choose primes u≡3 modulo 8 with (3/u)=−1, then choose primes v≡3 modulo 8 with (3/v)=1 and (v/u)=−1 for each u. The conditions at 3 and 8 follow by choosing u≡19 and v≡11 modulo 24. Use the Chinese remainder theorem and Dirichlet's theorem.

For a nontrivial example take O={3,17,73,409}, a path in that order, and H={11,43,139,59,131,499}. With edge bits of weights 1,2,4, the path labels in that order on H are 5,4,2,4,2,1. The first three primes are U. The path correction removes all edges. For instance 59 is a square modulo 11 but the two paths have odd overlap. Thus the simpler test requiring all cross symbols to be nonsquares does not apply.

Run python3 directed.py for the earlier sufficient test and python3 directed_controls.py for the path test in directed_tree.py. The latter compares the subset criterion to direct modular checks at primes of O and J and modulo 8, enumerating all assignments of O to m,h. All 504 comparisons agreed, including 231 with surviving subsets. A separate check of 145 actual differences X²−Y² for odd coprime X>Y, X<1200 meeting the hypotheses retained the true J in every instance. These controls check intermediate arithmetic, not existence of a 4-full triple. The proof is on paper. Cases with different residue types or surviving subsets remain open.
