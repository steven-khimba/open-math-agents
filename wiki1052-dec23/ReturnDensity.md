# Many payments back to one repeated prime

Let p^e be the full power of an odd prime of a unitary perfect number. Use any selection of returns from its simple descendants as in [ReturnRecurrence](ReturnRecurrence.md). At m distinct marked vertices select h_v≥1 copies of p from the successor. Retain the marked vertices and their simple ancestors back to p^e. Set

    b=e−Σ h_v,     E=e log p,     B=b log p,     D=log(e/b).

Logs are binary. Contract unmarked vertices with one retained child, as detailed below. Let d be the maximum number of remaining vertices on a downward path. For D→∞ the following necessary condition holds:

    m d ≫ D log D / log log D.                                   (1)

More precisely, if n_v is the number of compressed descendants including v, then

    Σ_v min(log D,n_v) ≫ D log D / log log D.                     (2)

Thus if the compressed depth stays bounded, then

    log(e/b) = O(1 + m log log(4+m)/log(2+m)).

This improves the exponential-in-m recurrence in that regime. It applies even if the original unary paths have unbounded length. For fixed compressed depth and E tending to infinity one has B ≫ (log E)(log log E)/log log log E: either B≥√E or D≥(log E)/2, and B>m. This is a lower bound on the amount supplied from outside the selected returns. It need not be supplied by a single source. Conversely, m=O(D) forces compressed depth at least of order log D/log log D.

## Compressing the forest

Write the original identities as x_v+1=a_v p^h_v ∏ x_w over retained children, with h_v=0 at unmarked sites and a_v even. Write C=(p^e+1)/∏ x_root. All these multipliers are positive integers and C is even. By [abundance cancellation](ReturnRecurrence.md),

    Λ = C ∏ a_v = p^b (1+p^(−e)) ∏ (1+1/x_v) < 2 p^b.

Hence b≥1, the original number of vertices is <B and log p≤B. Group each marked or branching vertex together with the uninterrupted string of unmarked unary vertices immediately above it, stopping before the next marked or branching vertex. Call the value of the top of such a group x_v in the compressed forest. Composing the affine recursions gives

    x_v + c_v = A_v p^h_v ∏ x_w,    1≤c_v<A_v,

where A_v is the product of multipliers in the group. Indeed initially c=1<A=a, and prepending an unmarked step with multiplier a sends (A,c) to (aA,ac+1). The group abundance telescopes to (x_v+c_v)/x_v. Every leaf is marked, so fewer than 2m vertices remain. Also each bottom product p^h_v ∏ x_w is at least 3. Therefore

    y_v=c_v/(x_v+c_v) < 1/3,    z_v=log(1/y_v)>1,
    Λ=p^b (1+p^(−e)) ∏ (1−y_v)^(−1).

A descendant w has x_w≤x_v, whence z_w≤log(x_v+1)≤z_v+B+1 by c_v≤A_v<2^(B+1). The overhead here does not grow with path length.

## Choosing the scale

Suppose (2) fails along a sequence, with L=log D and Σ min(L,n_v)=o(D L/log L). Denote the compressed count by n, so n≤D² eventually. Choose a power of two T in [B 2^(D/2), E/4]. There are order D possibilities. The same averaging as in [ForestDensity](ForestDensity.md) yields a choice with

    Σ_{z_v<2T/L} z_v=o(T),    Σ_{T/L≤z_v<T} n_v=o(L).

Indeed each vertex contributes at most 4/L in total to the first sum after division by T, and each capped descendant count occurs at most 1+log L times in the second. A band with capped sum o(L) has no capped term reaching L, so the caps can be dropped.

Start with p^b/Λ and include the abundance factors of all vertices with z_v<T. The resulting fraction is strictly below 1 with deficit at most (n+1)2^(−T), using the p^e factor and the omitted rows. Absorb into the starting fraction all vertices of z_v<T/L and all their descendants. These have z_v<2T/L. Write the new reduced fraction as U/W. We have

    log U, log W=o(T),     U=p^s H,     log H≤B+1.

For the first bound, the sum of log(x_v+c_v) over absorbed vertices is at most their z sum plus Σ log c_v ≤ o(T)+B+1. For the second, all x_w in the absorbed numerators cancel by closure, leaving only powers of p and the multipliers A_v. Dividing by a gcd cannot increase the part prime to p.

## Expanding the other factors

The active vertices are the other vertices of z_v<T. Their subtrees contain altogether o(L) vertices. Write β_v=max(0,log(T/z_v)). Choose √D≤g≤D^(3/4) so that Σ_{β_v≤g} β_v=o(g) on this union: integrate the quotient of that sum by g against dg/g, as in ForestDensity. Starting at the active vertices follow all children until the first vertex with β_v>g. Such a boundary vertex cannot have an active descendant since T 2^(−g)+B+1<T/L. Each component of the kept forest thus starts at an active vertex.

Put F=∏_{active v}(1−y_v)^(−1). Then F≤2 and 0<W−UF≤W(n+1)2^(−T). The exact substitution now reads

    y_v = (c_v/A_v) p^(−h_v) ∏_{boundary w} 1/x_w
                    · ∏_{kept children w} y_w/(c_w(1−y_w)).

For incoming exponent r, expand y_v^r (1−y_v)^(−r−i) where i indicates activity. Keep terms binom(r+i+j−1,j)y_v^(r+j) for 0≤j≤floor(8T/z_v), taking only j=0 with coefficient 1 if r+i=0. Substitute and pass r+j to every kept child. Roots start at r=0. The number of terms has log at most Σ(4+β_v)=o(g). Every passed exponent is at most M=ceil(8n 2^(max kept β_v))=2^o(g), using zero as the maximum for an empty list.

At each step the fractional loss on a positive summand is at most

    2^(−4T) (1−2^(−z_v/2))^(−r−i) ≤ 2^(−4T+2(M+1)),

by evaluating the omitted series with half the exponent, since y_v<1/3. Summing these relative losses over n vertices gives a finite approximation F₀ with 0≤F−F₀≤2^(−3T) eventually.

Clear denominators except powers of p by taking

    Q = (∏_{kept v} A_v c_v · ∏_{boundary w} x_w)^M.

Here log Q ≤ M(2B+2+nT 2^(−g)+B+1)=o(T 2^(−g/2)). The boundary bound uses log x_w≤z_w+log c_w. The numerator products of c_v powers cost at most M(B+1) bits, and the binomial products at most n(M+1). Thus QUF₀ is a sum of N=2^o(g) terms k_i p^(−u_i) with positive integer k_i of log at most R=ceil(T 2^(−g/2)), and signed integer u_i.

## Integer gap in base p

Choose an integer shift 0≤j≤T/(4 log p). Each term forbids the shifts with

    0 < (u_i−j) log p ≤ R+ceil(log N)+2.

The forbidden fraction tends to zero since N(R+ceil(log N)+2+log p)=o(T), using log p≤B. At an allowed shift Q p^j U F₀ is an integer plus a remainder in [0,1/4]. Comparing to the strictly larger integer Q p^j W gives

    3/4 ≤ Q p^j (W−UF₀)
        ≤ Q 2^(T/4) (W(n+1)2^(−T)+U 2^(−3T)) = o(1).

This proves (2). The number of ancestor pairs is at most 2md, proving (1). Inverting (1) at fixed d gives the stated bound by the same two ranges D≤√m and D>√m as in [SeedExpansion](SeedExpansion.md). The argument does not cover payments routed through other repeated primes as if those primes were simple descendants.
