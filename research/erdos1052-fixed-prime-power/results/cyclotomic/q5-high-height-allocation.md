# The \(q=5\) high-height allocation with inherited core labels

Let \(q=5\), \(t=v_2(a)\ge2\), and let \(w\) be the number of copies of \(5\) supplied by the binary packet. The order of 2 modulo 5 is 4, so the binary seed does not contain 5 in this range. The [exact core and binary normalization](high-height-gain-allocation.md) and deletion of the binary supplier of ordinary \(3\) apply. The arguments here allow arbitrary width, forks, and odd part of \(a\).

The [replay](check_q5_high_height_allocation.py) checks \(1\le w\le180\). Its [output](q5-high-height-allocation.out) lists 74 generic exclusions, 127 exclusions when \(v_2(e)=1\), and 82 when \(v_2(e)=2\). The near-one case \(w=146\) is excluded independently in all three modes. Thus the respective totals are 75, 128 and 83. Odd \(e\) and \(3\le v_2(e)\le7\) are impossible throughout this high-height binary branch.

## Allocation with compatible charge starts

As in the [two-packet allocation](high-height-gain-allocation.md), assign Mersenne leaves \(7,31,127\) to one packet or neither. Use the first six exact eligible charged starts rather than virtual progression labels. These starts are \(19,79,139,199,349,379\). Their eligibility follows from recursively factoring \(p+1\), discarding nonordinary factors \(2\) and \(5\), ruling out ordinary labels congruent to \(2\bmod3\), and checking disjoint child subtrees. A charged start assigned to a packet forces all its controlled ordinary descendants into that packet. Two declared subtrees with a common vertex must be nested, by uniqueness of the upward supplier path.

For each declared packet prefix, the product of individual gains over the union of its forced descendant sets is a lower bound. On the upper side use the six-level local path caps, including a generic factor starting at \(14p-1\) for any next neutral vertex beyond the two tested unary multipliers 2 and 8. Count a declared core label at its actual dyadic cost and a binary charged label at its actual 5-charge. The remaining eligible charged starts using one unit each are bounded by taking the smallest unused range for the available budget, even if the two tail projections overlap. The replay lists all needed eligible labels by trial division through \(10^6\) and verifies that the list is long enough. Neutral Mersenne leaves with exponent at least 13 use the same geometric upper cap as before.

## Inherited ownership

If \(v_2(e)=1\), the core seed inherits \(5^2+1=2\cdot13\), so the core contains \(13\to7\). If \(v_2(e)=2\), it inherits \(5^4+1=2\cdot313\), forcing \(313\to157\to79\). Each inheritance follows because an odd power of the displayed core base plus one is divisible by that base plus one. In either mode the assignment fixes the owner of the controlled vertex, and adds missing forced ancestors to the exact core gain floor and dyadic spend. Each added ancestor has dyadic shift 1. Possible additional cross-packet collisions involving those ancestors are ignored, which only adds states.

If \(e\) is odd, \(5^e+1\) is divisible by 3. This conflicts with the ordinary binary supplier of 3. At heights \(s=v_2(e)=3,4,5,6,7\), the inherited core paths from divisors of \(5^{2^s}+1\) are respectively
\[
 17,\qquad 2593\to1297\to11,\qquad 641,\qquad
 769\to11,\qquad 257.
\]
Every final label supplies ordinary 3, conflicting with the binary supplier. The replay checks each modular seed divisibility, primality, and the indicated shifts.

For \(w=146\) the normalized ratio is between \(1+2^{-12}\) and \(4/3\), so \(a\ge12\) would give a binary gain smaller than its ordinary 3 factor. At \(a=4\), seed 17 requires 3 twice. At \(a=8\), seed 257 supplies 3 directly and through \(257\to43\to11\to3\). These cover the near-one lane.

## Binary heights excluded by the inherited Fermat factor

For \(a=2^t m\) with \(m\) odd, \(2^{2^t}+1\mid2^a+1\). If its ordinary root already gives two copies of \(3\) in its complete descendant closure, every such exponent is impossible. The [exact height replay](check_q5_binary_fermat_heights.py) checks this for \(t=2,\ldots,12,18,23\), using trial division for small labels and full Pocklington certificates for the larger Fermat factors. For example, at height 7, \(59649589127497217\) supplies 3 directly and through \(13562889751591\to37967\); at height 8, \(1238926361552897\) supplies 3 directly and through \(206487726925483\to11621\). Every label in these two paths that supplies or receives 3 is ordinary for \(q=5\).

Thus a surviving high-height \(q=5\) witness has \(t\ge13\), with heights 18 and 23 also excluded. The isolated-3 binary gain lower bound may accordingly use
\[
  \rho'_B\ge \frac{R}{(1+2^{-8192})(1+1/32769)}
   >\frac{R}{1+2^{-14}} .
\]
This change alone does not increase the finite allocation counts above. The verified heights are listed in the [replay output](q5-binary-fermat-heights.out).

## The \(w=8\) lane forces ordinary 19 in both packets

The exact [dyadic path replay](check_q5_w8_dyadic_paths.py) closes \(w=8\) at every \(t\ge2\). The binary height exclusions above let us use \(t\ge13\). Put \(R=5^8/2^{18}\). After removing the escaping supplier of 3 and the isolated 3, the binary gain is at least \((3R/4)/(1+2^{-14})\). It is below \(3R/4<8/7\), so 7 cannot occur in that packet. If the binary packet also omits 19, discard every eligible charged start whose forced subtree contains 7 or 19. Take a knapsack over remaining charged starts below 10,000, paying their actual 5-charge and using the six-level path caps. For future charged starts allow the generic factor \(10002/10000\) per unit of charge. The allowed neutral leaves give the separate refined factors from 31, 127 and the high-exponent tail. The resulting exact cap is
\[
  \frac{6467822174810931200000}{5864222166073070736861}
    < \frac{3R/4}{1+2^{-14}} .
\]
Thus the binary packet contains 19.

For the other direction, the core has dyadic span 18 and gain at least \((2/R)/(1+5^{-8})\). Suppose it omits 19. Partition its ordinary vertices into disjoint upward path segments. Each charged vertex or neutral leaf starts a segment. At an uncharged vertex with children, choose one child segment to continue, and stop all other segments before the join. The sum of the segment costs is the total dyadic span, since every vertex belongs to just one segment.

The first label of each segment pays its actual local shift. At later positions an uncharged unary successor has odd shift. Test the multipliers \(2,8\) explicitly and charge their exact costs \(1,3\); all larger unary alternatives have multiplier at least 32. A fork has multiplier at least \(2M\), where \(M=7\) is a lower bound for another child. If the segment has 7 in its descendant closure, take \(M=31\), because the only positive ordinary labels below 31 are 7, 13 and 19; the first two would repeat 7 and 19 is assumed absent. A generic later step is therefore at least \(n=\min(32,2M)p-1\) from a current label \(p\). With \(d\) dyadic bits left on this segment, there are at most \(d\) further vertices, and the doubling-minus-one comparison bounds their product by
\[
  \frac{2^{d-1}(n+1)}{2^{d-1}(n-1)+1}
  \qquad(d\ge1).
\]
Using this generic finite path cap and the two explicit unary continuations, the replay finds every segment's upper cap by dyadic cost. A knapsack combines all possible starts below 10,000. For unused bits it allows factor \(10001/10000\) per vertex of any segment starting beyond the cutoff. The resulting exact core cap is
\[
  \frac{45875200}{34486777}<\frac{2/R}{1+5^{-8}}.
\]
Thus the core also contains 19, contradicting the disjoint packets. The method accounts for arbitrary forks without paying a shared ordinary shift twice. [Replay output](q5-w8-dyadic-paths.out)
