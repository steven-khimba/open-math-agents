# Affine residue obstructions in branching prime forests

An edge of the ordinary supplier forest has the exact identity \(x+1=M y\), where \(x\) is the parent, \(y\) is the chosen ordinary child, and \(M\) contains the power of 2, all charge at \(x\), and every other ordinary child of \(x\). Thus the identities below permit arbitrary side branches at every step of a selected path. Their restrictions are on the combined multipliers modulo an auxiliary prime.

## A uniform local obstruction

Let \(\ell\) be an odd prime. Suppose a path of \(\ell-3\) edges has all prime labels greater than \(\ell\) and each multiplier is congruent to the same primitive root \(A\) modulo \(\ell\). Also suppose the final label \(y\) has \(\ell\nmid y+1\). This last condition is automatic if it has another edge with a high ordinary child and with multiplier prime to \(\ell\), or if the unique supply of \(\ell\) is already known to occur elsewhere.

Then the first label of the path is
\[
x\equiv (A-1)^{-1}\pmod\ell .
\]
In fact the downward map is \(x\mapsto A^{-1}(x+1)\), with fixed point \(c=(A-1)^{-1}\). Any other orbit has length \(\ell-1\) and runs through all classes other than \(c\). The classes \(0,-1\) are distinct from \(c\). The \(\ell-2\) path labels avoid both classes, because the labels are high primes and the next edge or final hypothesis excludes \(-1\). An orbit of length \(\ell-1\) cannot omit two of its classes in \(\ell-2\) consecutive visits. Without the final condition, use \(\ell-2\) edges instead. The resulting \(\ell-1\) boundary labels already force the fixed residue by avoidance of 0 alone.

Now take a vertex \(r>\ell\) with
\[
r+1=2^b q^J D \prod_i p_i ,
\]
where the \(p_i\) are selected children and \(D\) is the product of the other children. Suppose that from each \(p_i\) a path as above exists, allowing a different primitive residue \(A_i\) on each path. The congruence
\[
2^b q^J D\equiv \prod_i(A_i-1)\pmod\ell
\]
is impossible. Indeed the fixed-point formulas for the \(p_i\) would give \(r\equiv0\pmod\ell\).

For a neutral unary path with gap \(g\), its multiplier is \(2^g\). If 2 is primitive modulo \(\ell\), the choice \(A_i=2\) allows every \(g\equiv1\pmod{\ell-1}\), with no size bound. More generally one can take \(A_i=2^h\) for any \(h\) coprime to \(\ell-1\). All odd side multipliers are permitted so long as the indicated combined residue holds.

## Late \(3^{11}\) Fermat roots

For \(t\ge94\), the established charge cut gives one charged Fermat root \(r\), with \(J=1\). Its shift has \(b=1\). The mandatory ordinary prime 19 already supplies 5. Take \(\ell=5\), \(D=1\), and select every immediate child. If all children exceed 19, some child has no two-step path above 19 with both combined multipliers congruent to 2 modulo 5. Every candidate endpoint above 19 satisfies the final guard because 19 is the unique supplier of 5. The root condition is \(2\cdot3\equiv1\pmod5\).

In particular, if every immediate child has two successive neutral unary edges above 19, some such arm has a gap outside \(1\bmod4\) among those first two edges. The large gaps here can be arbitrary. The previous restriction for the different alphabet \(\{1\}\cup(3+12\mathbb Z_{\ge0})\) follows from a separate dyadic test and can be imposed at the same time. [Fixed charges and mandatory suppliers](q3-charge-bounds.md) [Dyadic arm test](fermat-small-gap-arm-products.md)

## Other odd charges with repeated prime 3

For a Fermat seed root \(b=1\). With \(D=1\), an odd local charge \(J\le14\) has an explicit modulus for the \(A_i=2\) test:
\[
\begin{array}{c|rrrrrrr}
J&1&3&5&7&9&11&13\\ \hline
\ell&5&53&5&4373&5&19&5
\end{array}
\]
Each listed \(\ell\) divides \(2\cdot3^J-1\), is prime, and has \(\operatorname{ord}_{\ell}(2)=\ell-1\). For the nontrivial order checks the distinct divisors of \(\ell-1\) needed are \(2,13\) for 53, \(2,1093\) for 4373, and \(2,3\) for 19. Thus in the \(3^{13}\) and \(3^{19}\) Fermat lanes, any root of odd charge in this range requires an arm to depart from the prescribed congruence modulo its listed \(\ell\) within \(\ell-2\) high edges, or within \(\ell-3\) with the final guard. The bound also applies if each path consists of mixed edges with combined multiplier \(2\bmod\ell\).

For even \(J\), the choice \(A_i=2,D=1\) cannot work with a primitive-root modulus dividing \(2\cdot3^J-1\): modulo each such prime, \(2=(3^{-J/2})^2\) is a square. The general mixed-multiplier condition still allows primitive residues other than 2.

## Repeated affine blocks

There is a path version that allows variable multipliers within a block and across blocks. For successive upward identities \(x_{j-1}=M_j x_j-1\), a block has upward map \(x_0=P x_m-B\), where
\[
P=\prod_{j=1}^m M_j,\qquad
B=1+M_1+M_1 M_2+\cdots+M_1\cdots M_{m-1}.
\]
Suppose the same residues \(P,B\) modulo \(\ell\) occur on consecutive blocks, which may have different lengths and internal multipliers. All labels being tested exceed \(\ell\). If \(P\) is primitive modulo \(\ell\) and \(B\ne0\pmod\ell\), then after \(\ell-2\) such blocks the first boundary label must be \(B/(P-1)\) modulo \(\ell\). There are \(\ell-1\) successive block-boundary labels, so any nonfixed orbit would include 0. This argument uses primality at the block boundaries alone. For \(B=0\), the nonfixed orbit instead consists entirely of nonzero labels.

When \(P\equiv1\) and \(B\not\equiv0\pmod\ell\), \(\ell-1\) blocks already force a boundary label divisible by \(\ell\), since the boundary map is translation by \(B\). For general \(P\not\equiv0,1\), set \(c=B/(P-1)\) and \(d=\operatorname{ord}_{\ell}(P)\). If at least \(d-1\) blocks are supplied and \(c\ne0\), a nonfixed start must satisfy \(x_0-c\notin-c\langle P\rangle\). Otherwise the \(d\) successive boundary labels include 0. These statements also hold for actual branching paths because the map records all side factors through the combined multipliers.
