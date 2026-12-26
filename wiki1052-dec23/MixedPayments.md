# Two independent payment patterns or a large return forest

All logs are binary. Take any nonempty set G of odd rows of a unitary perfect n. Write X_p=p^v_p(n), z_p=log(X_p+1). For p,q in G write P_pq=q^v_q(X_p+1), which divides X_q by unitary perfection. Take any real cutoff 1<A≤max_{p in G} z_p. Call the rows with z_p<A low.

The product I of all copies entering G from outside includes the supplies from 2. Let J count the outgoing product including binary factors. Internal copies cancel, so

    J/I = ∏_{p in G}(1+1/X_p) ∈ (1,2),    B=log J ≥ |G|.

At each low supplier p separate its payments to G into whole payments P_pq=X_q and partial payments 1<P_pq<X_q. The latter necessarily target repeated primes. Record the vector

    w_p(q) = log P_pq for a partial payment and 0 otherwise.

The coordinate set includes every q in G, whether high or low. Put

    Δ = max_{p,r} Σ_{q<s} |w_p(q) w_r(s) − w_p(s) w_r(q)|,
    R = B+1+√Δ,    D=log(A/R),

with maximum zero if there is no pair of suppliers and targets. Draw edges for the whole payments from low rows. They form a forest since each child has just one supplier and X_q≤(X_p+1)/2<X_p. Mark the low rows with nonzero vectors. Keep the marks and their ancestors, and suppress unmarked unary vertices. Let k be the number of marks and d the maximum number of vertices on a compressed path.

**Theorem.** As D tends to infinity,

    k d ≫ D log D / log log D.                                      (1)

More precisely, if n_v counts the compressed descendants of v including itself, then

    Σ_v min(log D,n_v) ≫ D log D / log log D.                        (2)

The constants are absolute. No bound on the number, sizes or exponents of the repeated targets is assumed. The point of measuring determinants is that every vector may have arbitrarily many large coordinates even when Δ vanishes. It is the variation in their proportions that matters.

## Choosing an integer base from an actual supplier

Write M=|G|. For a low p write Z_p=∏_{partial q} P_pq and s_p=log Z_p. There is an integer Z≥2, log Z≤O((k+1)R), with representations

    Z_p = Z^h_p N_p / D_p,   h_p≥0 integral,   N_p,D_p positive integers,
    Σ_p log(N_p D_p) ≤ O(k(k+1) R).                                 (3)

Here D_p is a denominator, unrelated to the scale parameter D. If all s_p<R take Z=2 and h_p=0. Otherwise take the first low row u in increasing z with s_u≥R and set Z=Z_u, s=s_u. To bound s, consider the prefix of G strictly below u. The fraction I/J times its abundance has deficit at most M 2^(−z_u) and is strictly below one. Its reduced numerator is at most I times the product of the outgoing factors of the prefix to outside G and its partial Z_p factors, since all its whole children lie in the prefix. This is at most IJ 2^(kR). The integer gap gives

    R ≤ s ≤ z_u ≤ 2B+kR+log(2M).

Indeed a positive fraction U/W<1 has deficit ≥1/(2U) if W≤2U and greater than 1/2 otherwise.

Set h_p=floor(s_p/s). Summing the determinants over the other coordinate gives

    Σ_q |s w_p(q) − s_p w_u(q)| ≤ 2 Δ.
    Σ_q |w_p(q)−h_p w_u(q)| ≤ 2 Δ/s + s.

This sum is exactly log(N_p D_p) upon reducing Z_p/Z^h_p. Since only k rows are nonzero and s≥R≥√Δ, (3) follows. This choice avoids approximating an arbitrary real direction by an integer vector with uncontrolled prime sizes.

## Cutting and compressing

The equation on a low row is

    X_p+1 = a_p Z_p ∏_{whole children q} X_q,

where a_p is its even outgoing multiplier to outside G. Their product divides J. Remove all low vertices with no mark in their subtree. They form a downward closed set, and the product of their abundance factors has numerator before reduction ∏ a_p after internal cancellations, with denominator the product of their roots. Both are at most J. Absorb their abundance into I/J, obtaining an initial rational U₀/W₀ with numerator and denominator of log at most 2B. Any removed root attached to a retained parent now enters its parent's multiplier. The product of these enlarged multipliers is at most J by the same cancellation.

Compress exactly as in [ReturnDensity](ReturnDensity.md). Each remaining vertex v represents the chain above and including a branching or marked bottom row. Denote the top value by x_v. The exact relations are

    x_v+c_v = a_v Z_v ∏_{children w} x_w,    1≤c_v<a_v,
    y_v=c_v/(x_v+c_v),    z'_v=log(1/y_v),    ∏ a_v≤J.

Here Z_v is the bottom row's partial product. A prepended unary multiplier a changes (a_v,c_v) to (a a_v,a c_v+1). Each group has abundance 1/(1−y_v). The bottom product after a_v is at least 3, hence y_v<1/3. There are fewer than 2k vertices when k>0. Descendants w satisfy z'_w≤log(x_v+1)≤z'_v+B by monotonicity. For k=0 the same argument below uses the empty forest.

## Why the rounded rational factors are affordable

Suppose (2) fails along a sequence with D→∞. Write L=log D. Then k≤D² eventually since each mark contributes at least one. By (3) the total bit cost of the rational multipliers, log Z and the initial numerator and denominator is at most O(D⁴ R), independently of the total target count.

Select a dyadic scale T in [R 2^(D/2),A/4] for which

    Σ_{z'_v<2T/L} z'_v=o(T),    Σ_{T/L≤z'_v<T} n_v=o(L).

As in [the forest averaging argument](ForestDensity.md), a vertex contributes at most 4/L in total to the first sum after division by T, and a capped subtree count occurs at most 1+log L times in the second sum. Divide the second by L and average over order D choices. On the chosen scale the capped sum is o(L), so every occurring cap can be dropped.

Take U₀/W₀ times the abundance of groups with z'_v<T. Its positive deficit is at most (M+2k)2^(−T) since the omitted high rows have z_p≥A and at least one exists. Absorb the groups of z'_v<T/L and all descendants. The absorbed z'_v are below 2T/L. Their total log(x_v+c_v) is at most their z' sum plus B. Thus the new starting fraction U/W has both logs o(T). Moreover it can be written with U=Z^s₀ H, s₀≥0 integral, log H=O(D⁴R). To see this cancel the absorbed children against their denominators before substituting (3). Keep the Z powers in the numerator even when not coprime to W. The only possible increase in the log of either integer from using the unreduced rational factors is at most Σ log(N_p D_p).

## Expansion and shift

The remaining active groups have subtrees with altogether o(L) vertices. Apply the separation argument in [ReturnDensity](ReturnDensity.md) to β_v=max(0,log(T/z'_v)). Choose √D≤g≤D^(3/4) with Σ_{β_v≤g} β_v=o(g) on that union, by integrating this sum divided by g against dg/g. Stop each descent before the first β_w>g, calling w a boundary child. Such a vertex cannot have an active descendant since T 2^(−g)+B<T/L.

The precise substitution for a kept group is

    y_v = (c_v D_v/(a_v N_v)) Z^(−h_v) ∏_{boundary w} 1/x_w
                    · ∏_{kept children w} y_w/(c_w(1−y_w)).

Write F for the product of active abundances. As in ReturnDensity expand y_v^r (1−y_v)^(−r−i) at each vertex, where r is its inherited exponent and i its activity indicator. Retain the terms up to degree floor(8T/z'_v) in the negative binomial series, substituting for each resulting power of y_v. Use the same convention for exponent zero. Every passed exponent is at most P=ceil(8(2k+1)2^(max kept β_v))=2^o(g). Use zero for the empty maximum. The number of terms has log at most Σ_{kept v}(4+β_v)=o(g). At each vertex the relative loss is at most 2^(−4T+2(P+1)) since y_v<1/3. Hence the finite approximation F₀ has 0≤F−F₀≤2^(−3T) eventually.

Take Q=(∏_{kept v} a_v N_v c_v · ∏_{boundary w} x_w)^P. Then

    log Q ≤ P (O(D⁴R)+2kT 2^(−g)) = o(T 2^(−g/2)).

By (3) the new numerator factors D_v also cost at most P·O(D⁴R), as do the powers of c_v. The binomial coefficients contribute at most 2k(P+1) bits. Thus QUF₀ is a sum of N=2^o(g) terms l_i Z^(−u_i) with signed integer u_i and positive integer l_i of log at most R'=ceil(T 2^(−g/2)). This uses no primality of Z.

Each term forbids the integer shifts j with 0<(u_i−j)log Z≤R'+ceil(log N)+2. Since N(R'+ceil(log N)+2+log Z)=o(T), some 0≤j≤T/(4 log Z) is allowed. Then Q Z^j U F₀ is an integer plus a remainder in [0,1/4]. Comparing to the strictly larger integer Q Z^j W gives

    3/4 ≤ Q Z^j (W−UF₀)
        ≤ Q 2^(T/4) (W(M+2k)2^(−T)+U 2^(−3T)) = o(1).

Here log M≤B=o(T). This contradiction proves (2). The number of ancestor pairs is at most 2kd, proving (1).

## Consequence for the full problem

Take G to be all odd rows, so J=2^(a+1) and M≤a+1. Let H=max z_p. Let d₀≥1 bound the number of vertices on any path of whole payments among the odd rows, before any compression. Define

    F=c (a+1)d₀ log log(8+(a+1)d₀) / log(4+(a+1)d₀),

where c is a sufficiently large absolute constant. Uniformly for 1<A≤H,

    a+2+√Δ(A) ≥ A 2^(−F).                                       (4)

Indeed k≤a+1 and d≤d₀. Invert (1) by separating D≤√((a+1)d₀) from larger D, for which D=O((a+1)d₀) and log D≥(1/2)log((a+1)d₀). Bounded D is covered by increasing c.

Whenever A≥2^(2F) and a is large, √Δ(A)≥A 2^(−F−1). There must be two distinct low suppliers p,r and two distinct repeated targets q,s with

    |w_p(q)w_r(s)−w_p(s)w_r(q)| ≥ A² 2^(−2F−2)/(a+1)².          (5)

This follows by dividing the sum for the maximising pair by at most (a+1)². After interchanging columns if necessary both diagonal payments have size in bits at least A 2^(−3F), since each entry is less than A and 2^F≥4(a+1)² eventually. Both suppliers have z in [A 2^(−3F),A). The targets need not be outside that band.

In particular, suppose H≥2^(δa) for some fixed δ>0 along a sequence, while d₀=o(log a/log log a). Then F=o(a). Apply (5) at A=H 2^(−3Fj) down to A≥2^(2F). This forces order at least a/F *disjoint pairs of suppliers* in disjoint size intervals. At each interval the two patterns are linearly independent. The pairs of targets may recur across intervals. With bounded d₀ there are at least order log a / log log a such supplier pairs. Conversely if all partial payments across the odd rows are exactly proportional, (4) gives H≤(a+2)2^F.

These are restrictions on the growth of the largest log height. Slow growth of H, long paths of whole payments and multiple independent payment patterns are all still possible under the bound.

## Stronger consequence by changing G at each scale

For fixed δ>0 and fixed positive integer r, suppose H≥2^(δa). Then in at least c(δ,r) a disjoint intervals of z, all with z≥2^(δa/3) for sufficiently large a, there is either

* a path of at least r vertices on whole payments inside that interval, or
* a pair of suppliers inside the interval whose partial payments to two disjoint groups of repeated targets have a minor of absolute value at least c'(δ,r) times the square of the upper endpoint of the interval.

Both constants are strictly positive. In particular with bounded whole-payment depth, **linearly many disjoint pairs** are necessary, by taking r bigger than that depth. This improves the count from (4). It also gives a fixed relative separation independent of a for the two payment patterns.

Here is the proof. Choose a sufficiently large integer l depending only on δ,r. For a dyadic threshold T=2^j with δa/2≤j≤δa−l let A=2^l T and take G={p:z_p≥T}. The low group within G consists of rows with T≤z_p<A. At least order δa integer j are available. Across all j, each odd row occurs in at most l of these bands and contributes at most 2 in total to Σ_{z_p<T} z_p/T by geometric summation. Thus for at least half the choices both

    #{p:T≤z_p<A} ≤ C_δ l,   Σ_{z_p<T} z_p ≤ C_δ T

hold, with C_δ independent of l, by summing and using M_full≤a+1. Greedily select a subcollection with j spaced at least l apart, retaining at least order δa/l disjoint bands. There is a high row in every G because H≥A. The incoming log weight of G is at most log(2^a+1)+Σ_{z_p<T} z_p, so B≤(C_δ+2)T eventually.

If there is no whole-payment path of r vertices in the band, then d≤r, since every whole child of a low supplier that is in G is itself in the band. Also k≤C_δ l. If √Δ≤2^(l/2) T then D≥l/2−1 for sufficiently large l. By (1) this would give

    r C_δ l ≫ l log l / log log l,

impossible for our sufficiently large choice of l. Hence Δ>2^(−l) A².

To obtain a single minor one must account for the number of targets. The number of targets **in the band** is bounded by C_δ l, but higher targets could be arbitrarily numerous. In that case we use aggregate separation. For the maximising vectors x,y let s=Σ x_i and t=Σ y_i. Then

    Σ_{i<j}|x_i y_j−x_j y_i| ≤ Σ_i |t x_i−s y_i|,

by writing each determinant using the differences x_i−s y_i/t and summing. The right side has zero signed sum before absolute values. For the set of positive differences and its complement, the resulting two-column minor after grouping the targets is at least Δ/2. For individual targets the always valid lower bound is Δ/(a+1)². With at most h distinct repeated targets the individual lower bound improves to Δ/h².
