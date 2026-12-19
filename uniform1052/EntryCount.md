# Counting exterior choices at arbitrary determinant

Use a nonunit strongly connected component of the compressed payment graph in [Shapes](Shapes.md). Let δ be its tree count, n its vertex count and S the set of vertices receiving at least one exterior copy. Write k_i for the exterior multiplicities, k for their sum, and s for the size of S. Multiple edges count separately.

## Subset bound

    δ ≥ ∏_{i∈S}(1+k_i) − 1 + [n>s] ∏_{i∈S} k_i.

For each nonempty subset of S choose one exterior edge at each of its members. Strong connectivity lets us grow a tree using only internal edges from that point, so these disjoint choices give the first term. If the full subset is chosen and n>s, some vertex outside S is a leaf. It has at least two internal parent choices by the net indegree lemma. Switching its parent preserves a tree and the exterior selection. This gives the last term.

Consequently any component with at least two vertices satisfies δ≥2k−1. For a single target one has δ≥2k. For at least two targets separate one positive multiplicity a from the others. Then ∏(1+k_i)≥(1+a)(1+k−a)≥2k. In particular a component with at least two vertices can receive at most floor((δ+1)/2) exterior copies.

## Two exterior targets with unique individual completions

Suppose S consists of A and B. Assume that after choosing just A as root the internal spanning tree is unique, and likewise for B. Then the component is a bidirectional path with endpoints A and B and exactly one edge per direction on each link.

Indeed a leaf in the A tree must be B, as every vertex other than the two endpoints has two internal parent choices. Hence this is a Hamiltonian path from A to B. The B tree is a Hamiltonian path in the other direction. Label vertices 1 through n in A order. Uniqueness forces every forward edge to be a single consecutive path edge. Any other forward edge could replace the destination's parent. In the B tree, if a suffix n,n−1,…,j+1 has already occurred in reverse order, vertex j (for j≥2) needs another internal incoming edge besides j−1 to j. This edge must come from the suffix. Uniqueness of the B tree forces that edge to be its next step from j+1 to j. Starting at n proves the reverse order, with the last vertex necessarily A. Applying uniqueness in both orders now forbids any remaining edges.

For trees using both exterior entries one chooses the link separating the two rooted subpaths. Thus

    δ = k_A + k_B + (n−1) k_A k_B.

## Application to local determinant four

A singleton takes four exterior copies. For at least two vertices and at least two exterior copies there are exactly three possibilities.

1. Both copies hit one target. Either choice of copy gives two internal trees. The determinant-two chain argument in [Shapes](Shapes.md) applies, because only nonentry vertices need two internal parents.
2. There are two targets and no other vertex. Each takes one exterior copy. The two directed internal multiplicities must be one and two in either order, since the total count is one plus their sum.
3. There are two targets and at least one other vertex. The full subset contributes at least two trees. Each individual entry therefore has a unique internal completion. The path formula gives n=3.

This leaves single-entry local determinant four and the possibility of two local determinant-two components when the global determinant is four. Local exterior payments may come from other components. Excluding global determinant two does not by itself exclude those components.

[Finite checks](entry_count.py) test labelled graphs with two to four vertices under the incoming degree caps stated in the [log](entry_count.log). The proof does not use a degree cap.
