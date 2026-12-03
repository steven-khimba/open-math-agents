# Modular lanes and low-dimensional mantissas in pure prime rays

Let \(p_0<p_1<\cdots\) be a pure unary prime ray, so \(p_{i+1}=2^{g_i}p_i-1\) with positive integer gaps. For every fixed odd prime \(r\), once \(p_i>r\) all subsequent labels are neither 0 nor \(-1\) modulo \(r\). The first exclusion is primality. The second follows because a pure shifted label has only the immediately previous prime as an odd factor, and that previous prime is larger than \(r\). Thus every sufficiently late gap is odd, by reduction modulo 3.

## Two eventual lanes modulo 5

For high labels the possible residues modulo 5 are 1, 2, and 3. A gap \(1\bmod4\) acts by \(x\mapsto2x-1\), and a gap \(3\bmod4\) by \(x\mapsto3x-1\). The permitted transitions are
\[
 1\xrightarrow{1\bmod4}1,\qquad
 1\xrightarrow{3\bmod4}2,\qquad
 2\xrightarrow{1\bmod4}3,\qquad
 3\xrightarrow{3\bmod4}3.
\]
Consequently every infinite ray eventually stays in residue 1 with gaps \(1\bmod4\), or in residue 3 with gaps \(3\bmod4\). Call the latter the trapped lane.

Any contiguous segment using only gaps 1 and 3, at labels above 7, contains at most five gaps of size 3. Indeed the only pre-trap occurrence of gap 3 is the transition from state 1 to 2. In the trap the gap 3 acts by \(x\mapsto x-1\bmod7\). The admissible residues modulo 7 are 1 through 5, so at most four such shifts can succeed in succession. Splitting any finite high segment at its gaps of size at least 5 gives
\[
 \#\{g_i=3\}\le5\bigl(1+\#\{g_i\ge5\}\bigr).
\]
Thus every infinite pure ray has infinitely many gaps at least 5. Otherwise it eventually has only unit gaps, but the ensuing recurrence \(p_j=1+2^j(p_0-1)\) returns to residue 0 modulo its first prime after \(\operatorname{ord}_{p_0}(2)\) steps.

## A uniform mean-gap penalty in the trapped lane

In this lane write \(x,y\in\{1,2,3,4,5\}\) for the adjacent label residues modulo 7. The reduced cost
\[
 c(x,y,g)=3g-13+4(x-y)
\]
is nonnegative. It suffices to check gaps \(g=3,7,11\) because these are the minimum representatives of the three gap classes modulo 12. Increasing the gap by 12 preserves the transition and increases the cost by 36. All positive costs are at least 4, and the zero-cost edges are
\[
 2\xrightarrow3 1,\quad 3\xrightarrow3 2,\quad 3\xrightarrow7 5,
 \quad4\xrightarrow3 3,\quad5\xrightarrow3 4.
\]
The sole recurrent cycle is \((7,3,3)\) from residue 3, with affine map \(x\mapsto8192x-73\). It acts as a nonzero translation modulo 8191. Thus it cannot repeat indefinitely when labels avoid 0 and \(-1\) modulo 8191. The exact product automaton of the five mod-7 states and the 8189 allowed mod-8191 residues has 40945 states, 40940 edges, and no directed cycle in the zero-cost subgraph. Its longest path has 13126 steps. The [exact replay](check_pure_ray_modular_lanes.py) verifies this by topological ordering.

Any trapped segment of \(N\) steps with all labels and their predecessors above 8191 therefore satisfies
\[
 \sum_i g_i\ge \frac{13N}{3}
   +\frac43\left\lfloor\frac{N}{13127}\right\rfloor-\frac{16}{3} .
\]
Indeed every consecutive block of 13127 edges must include positive reduced cost, and the potential terms telescope with total magnitude at most 16. The exact extra mean loss is small, but the argument identifies the unique minimum-cost itinerary and explicitly rules out its indefinite recurrence.

## Upper box dimension of trapped mantissas

For any fixed starting label \(p\) in the trapped lane, write its real mantissa as \(p-\sum_{j\ge1}2^{-T_j}\) with \(T_j\) the successive total gaps. Consider all possible infinite itineraries obeying just the stated mod-7 constraints and the trapped gap class. For each mod-7 state form the weighted transition matrix that assigns weight \(2^{-tg}\) to gap \(g\). At \(t=1/4\), the three sums of weights for gaps in classes \(3,7,11\bmod12\) are bounded respectively by \(17/25,17/50,17/100\). For example the first sum is \((8/7)2^{-3/4}<17/25\), an inequality verified by fourth powers. Each next sum is half the previous one.

With these rational upper weights, the positive vector \((5,9,14,12,15)\) has maximum row-action ratio \(663/700<1\). The ratios are checked exactly in the replay. By continuity the true weighted matrix has a strict positive-vector contraction for some \(t_0<1/4\). The sum of \(2^{-t_0 T}\) over all admissible finite words of total span \(T\) thus converges. Up through binary position \(n\), any itinerary contributes one word of total span at most \(n\); its remaining contributions have total magnitude \(O(2^{-n})\). There are \(O(2^{t_0 n})\) such words, giving upper box dimension at most \(t_0<1/4\).

The gain of a ray starting at \(p\) is \((p+1)/\lambda\) at mantissa \(\lambda\in[p-1,p]\). This map is Lipschitz on the allowed interval. For at most four trapped rays with fixed starts, use the product of their same-scale covers and then multiply the gains. The resulting set has upper box dimension at most \(4t_0<1\). Allowing countably many starting configurations and finite spectator forests preserves the Hausdorff dimension bound and keeps the set Lebesgue null. This does not exclude a specific rational target; it describes the size of the candidate gain sets before exact rational testing.

## The other lane, and sparsity along a normalized prime-power progression

The mod-5 residue-1 lane, with gaps \(1\bmod4\), has upper box dimension strictly less than \(1/3\). For this lane use the 495 states modulo \(7\cdot11\cdot13=1001\) that avoid both 0 and \(-1\) modulo each factor. A gap's action is periodic modulo 60. At \(t=1/3\) the weight of the entire class represented by \(g\in\{1,5,\ldots,57\}\) is \(2^{-g/3}/(1-2^{-20})\). For the final factor \(2^{-r/3}\), with \(r=g\bmod3\), use the rational upper bounds \(1,4/5,16/25\). The exact rational transition matrix with these upper weights has 4920 edges. Its fifteenth power has maximum row sum below \(243/250\), as the replay verifies by integer matrix-vector multiplication on the all-one vector. Continuity and the same span-cover proof give the strict dimension improvement.

Consequently the possible gains of up to three pure rays, with either eventual lane and fixed starting data, have upper box dimension strictly less than 1. In applying this statement, any finite initial segment before entering a lane can be included in the fixed spectator data. Allowing all choices of this finite data gives a countable union and retains the strict Hausdorff dimension bound, since the two uniform lane bounds are independent of the starting labels.

For fixed starting data and a fixed finite spectator configuration, the possible normalized target gains \(r^j/2^{\lfloor j\log_2 r\rfloor}\) with fixed odd prime \(r\) occur for a set of exponents \(j\) of natural density zero. Indeed the covering bounds give a compact null set containing the admissible gains, and after applying \(\log_2\) this remains a compact null set. The sequence \(\{j\log_2 r\}\) is equidistributed because \(\log_2 r\) is irrational. Cover the compact null set by finitely many intervals of arbitrarily small total length and apply equidistribution to that cover. This density conclusion is for each fixed configuration of starts and spectator data; the Hausdorff dimension conclusion allows their countable union.
