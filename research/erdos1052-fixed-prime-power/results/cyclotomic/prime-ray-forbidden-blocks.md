# Forbidden blocks in a pure prime ray

Let \(p_0,p_1,\ldots\) be an increasing sequence of odd primes with
\[
 p_{i+1}=2^{g_{i+1}}p_i-1,\qquad g_{i+1}\ge1.
\]
A gap block is a finite nonempty word of positive integers. A block acts on its starting value by successively performing the indicated affine updates.

## Two blocks force a forbidden concatenation

Let \(U,V\) be distinct blocks with the same total gap length \(s\). There is a concatenation \(W\) of copies of \(U,V\) and an odd prime \(\lambda\) such that \(W\) cannot start at any actual prime of the ray greater than \(\lambda\).

For a block \(G=(g_1,\ldots,g_m)\) with total \(s\), its exact affine map is
\[
 F_G(x)=2^s x-C_G,\qquad
 C_G=1+2^{g_m}+2^{g_{m-1}+g_m}+\cdots+2^{g_2+\cdots+g_m}.
\]
The exponents in \(C_G\) are precisely the proper trailing sums of the gap word, including zero. The binary expansion determines those sums, and they determine the word once the total \(s\) is fixed. Consequently \(C_U\ne C_V\). Choose any odd prime \(\lambda\nmid C_U-C_V\). Over \(\mathbb F_\lambda\),
\[
 F_U\circ F_V^{-1}(x)=x+C_V-C_U .
\]
This nonzero translation acts transitively on \(\mathbb F_\lambda\). Let \(d\) be the order of the permutation \(F_V\). An affine map over \(\mathbb F_\lambda\) either has multiplier 1 and order at most \(\lambda\), or is conjugate by a translation to its multiplier and has order at most \(\lambda-1\). Thus \(d\le\lambda\), and the word \(V^{d-1}U\) realizes the displayed translation. Starting at any nonzero residue, one of the first \(\lambda-1\) repetitions hits zero. We can take
\[
 W=(V^{d-1}U)^{\lambda-1},
\]
with at most \(\lambda(\lambda-1)\) copies of the original blocks. Starting above \(\lambda\) makes the endpoint divisible by \(\lambda\) composite, so \(W\) occurs only finitely often on any actual pure prime ray.

The same conclusion holds for any two blocks with \(UV\ne VU\). Apply the equal-total argument to \(UV\) and \(VU\), whose concatenations are also concatenations of \(U,V\). In particular it applies to any two distinct one-gap choices.

For a concrete example take gaps 1 and 13 and modulus 11. These gaps have the same shift multiplier modulo 5 and modulo 7. The word \(1,1,13,13,13,13,13,13,13,13\) eliminates every nonzero starting residue modulo 11. For the equal-total blocks \(U=(1,13)\), \(V=(13,1)\), the word \(U^5V\) does the same. The [exact replay](check_prime_ray_forbidden_blocks.py) verifies both statements, the affine translation identity for these blocks, and the complete trajectory of residue sets.

## Consequences for languages defined by finite automata

Assume the ray uses a finite alphabet of gaps. Its factor language consists of all finite contiguous words that occur on the ray. Its recurrent factor language consists of those that occur infinitely often. Both languages are prefix-closed and are closed under taking contiguous factors.

The full factor language is never regular. Suppose a deterministic finite automaton accepts it. Consider the reachable accepting states and directed edges between them. Every accepted path lies in this graph because the language is prefix-closed. If a strongly connected component contains a branching state, choose return walks \(U,V\) based at that state whose first labels are distinct. All concatenations of \(U,V\) are in the factor language. Indeed, prepend a word reaching that state and then use closure under taking factors. We have \(UV\ne VU\), so there is a concatenation \(W\) which cannot start above some fixed prime \(\lambda\). Nevertheless every \(W^m\) would be in the language. For \(m\) large enough, an occurrence of \(W^m\) must start at least one of its copies of \(W\) above \(\lambda\), a contradiction.

Without a branching state in a strongly connected component, every such component with a directed cycle is a simple directed cycle. The automaton path that reads the entire ray word must eventually stay in a single component and thus gives an eventually periodic word. This is impossible for a prime ray. To see it, start at a prime \(p\) on the periodic part and consider the fixed period map modulo \(p\). It is a permutation, so the residue zero returns to zero after finitely many periods. The corresponding future term is a larger multiple of \(p\).

If only the recurrent factor language is regular, its deterministic accepting graph still has no branching strongly connected component. The word \(W\) from a branching state would itself be recurrent, although it can occur only below a fixed prime. Hence a regular recurrent language here has at most polynomial word complexity, and in particular zero topological entropy. The polynomial bound follows by decomposing an accepting path into its finite sequence of strongly connected components and the number of turns in each simple cycle. This assertion concerns the recurrent language and does not assume that the full ray eventually lies in one periodic component of that graph.

## Binary marks remove the finite-gap assumption

The same conclusions hold for the binary factor languages of the mark word
\[
 1\,0^{g_1-1}1\,0^{g_2-1}1\,0^{g_3-1}1\cdots
\]
for arbitrary positive gaps. In a branching strongly connected component of the deterministic accepting graph, take return loops \(L_0,L_1\) at a branching state whose first bits differ. The component has a 1-edge. Choose a base state immediately after that edge. Choose a path \(A\) from this base to the branching state and a return path \(B\) from the branching state to the base that ends with the chosen 1-edge. Then \(A L_0L_1 B\) and \(A L_1L_0 B\) are distinct equal-length loops ending with a 1. Read immediately after a mark, they encode two distinct gap blocks with equal total gap length.

The forbidden block from these loops is a binary loop \(W\) ending with a 1. All repetitions \(W^m\) would be accepted. In any occurrence of \(W^m\), every copy after the first starts immediately after a 1, so it encodes the forbidden gap block at an actual prime. For the full language, sufficiently many repetitions force such an aligned copy above the killing modulus. For the recurrent language, \(W^2\) would occur infinitely often and its second copy supplies the same contradiction. Without a branching component, regularity of the full language would make the binary mark word eventually periodic. It contains infinitely many ones, so its associated gap word would then be eventually periodic as well.
