# A lower bound in each layer using only payments outside a chosen forest

All logs are binary. Let n be unitary perfect, a=v₂(n), Y=2^a+1, and m the number of odd prime divisors. Use the notation of [LayerDensity](LayerDensity.md) for a=bc with c odd and d|c. Write X_q=q^v_q(n) and z_q=log(X_q+1) for odd q. The payments entering q are the q-parts of Y and of each odd X_p+1. Their product is X_q. Let M_q be the largest such payment and put

    B = Σ_q log(X_q/M_q).

For any fixed 0<δ<1, if B≤a^(1−δ), then as a grows,

    m ≫_δ τ(c) log a                 whenever b≥a^(1−δ/2).        (1)

This has no upper bound hypothesis on n or on the length of a chain of simple prime factors. In particular for a a power of a fixed odd prime this gives m ≫ (log a)² by taking c with exponent floor(δ log_p(a)/2). When all odd prime powers have a single supplier, B=0. Large split payments can still defeat this estimate.

There is also a size version with a stronger conclusion. If E=max(0,log(n/8^a))≤a^(1−δ) and b≥a^(1−δ/2), then

    m ≫_δ τ(c) log a log log a.                                   (2)

The important change from LayerDensity is that E no longer appears as an additive term on the left. Both follow from a local bound and an obstruction to exact equality on forests of arbitrary depth. No abc input is used.

## A local statement

Take any forest on a subset G of odd rows with actual payments along edges and

    X_v+1 = 2^t_v (A_v/B_v) ∏_{children w} X_w,

with positive integer coefficients and nonnegative integral exponents. Put F=Φ_{2d}(2^b), N=bφ(d), g=bd/rad(d), and let H be the product of X_r at roots. Define

    C = 1+log ht(H/F)+Σ_{v in G} log(A_v B_v),    D=log(g/C),

where ht multiplies the reduced numerator and denominator. For D tending to infinity, if n_v counts the descendants including v, then

    Σ_{v in G} min(log D,n_v) ≫ D log D.                           (3)

In particular |G|≫D, improving to |G|≫D log D for bounded depth. The bound (6) in [AdaptiveForest](AdaptiveForest.md) with its distance parameters also holds when |G|≤D². All constants in (3) are absolute. No term in C counts the number of rows.

## Exact products cannot occur cheaply

Write x=2^(−g), Λ=2^N/F. From the Möbius product in LayerDensity, either Λ<1 or

    Λ = 1+x+O(x³),                                                (4)

uniformly, since the first exponent in the reciprocal product is then +1 and all other indices are at least 3. Suppose |G|≤D². We exclude any O contained in G with ∏_{v in O}(1+1/X_v)=Λ. Necessarily (4) holds. The reduced numerator is a power of two, so no odd payments leave O, by cancellation at destination primes. In particular O contains the children of all its vertices. Set y_v=1/(X_v+1) and S=Σ_O y_v. The positive product expansion gives

    1+S+S²/2 ≤ ∏_O (1−y_v)^(−1) = Λ,

hence S<x for all sufficiently large g. Conversely ∏(1−y_v)≥1−S gives S≥1−1/Λ≥x−O(x²).

Define l_v=y_v at leaves, l_v=0 at branching vertices, and at unary vertices with child w put

    l_v = (B_v/A_v) 2^(−t_v) l_w.

Then 0≤l_v≤y_v because the exact recursion at a unary vertex has y_w/(1−y_w) in place of l_w. More precisely, for a path from v through unary vertices to a leaf, l_v/y_v equals the product of 1−y_w along the path below v. Thus y_v−l_v≤y_v S. If the path ends at a branching vertex r, then

    y_r ≤ B_r (2x)²,

using any two children and 1/X_w=y_w/(1−y_w)≤2x. Going back up the unary path multiplies by at most the product of the B factors above r times 1/(1−S), since ∏(1−y_w)≥1−S. Consequently, with L=Σ l_v,

    0 < x−L ≤ O((1+|G|)2^C x²).                                  (5)

The strict sign is essential. For Q=∏_{G} A_v the positive terms l_v have the form h_i 2^(−e_i)/Q with integer e_i≥0 and 1≤h_i≤2^C. Indeed a path uses each denominator only once and the complementary A factors times the path B factors cost at most 2^C.

Sort these terms by increasing e_i. Put T_i=max(g,e_1,…,e_i), starting at T₀=g. Every prefix leaves a strictly positive gap at least 1/(Q 2^T_i) by integrality. Put K=2C+log(2+|G|)+10. If T_i≤3g/2, (5) is less than half that gap for large D, since C/g=2^(−D) and |G|≤D². There must be a next term, and the remaining sum at most |G|2^C 2^(−e_{i+1})/Q forces T_{i+1}≤T_i+K. But |G|K=o(g) since g=C 2^D. Starting at g we can never leave this range or finish the finite list. This contradiction proves the exclusion.

## Applying the adaptive estimate

For |G|>D², (3) is immediate. Otherwise cancellation gives the full abundance Λ 2^(Σt_v−N) R with R=(F/H)∏(A_v/B_v) of log height ≤C. The abundance lies in [1,2], so |Σt_v−N|=O(C). Normalise by U₀/W₀=2^(N−Σt_v)/R in lowest terms, of log height O(C). The resulting product equals Λ.

Use AdaptiveForest with upper scale g, lower scale C, base 2 and row variables X_v, c_v=1. The overhead P can be O(C+log(2+|G|)). For dyadic scales √(Cg)≤T≤g/32 the normalised prefix on z_v<T differs from 1 by at most 2^(P−T) by summing omitted y_v, and exceeds 1 by at most 2^(1−g) if at all. Equality would give the excluded exact product on the complement. As in the final comparison of LayerDensity, the adaptive averaging loses only three top scales. After absorption a prefix with no active vertices has denominator 2^o(T), ruling out a positive excess. With active vertices the omitted term at a retained active root has size at least 2^(−9T) and the absorbed multiplier is at least 1/4. Truncation therefore puts the approximation strictly below 1. Its upper error and the integer shift contradiction are unchanged. This proves (3) and the stated distance refinement.

## Disjoint forests and global costs

At each q choose one supplier attaining M_q, including 2 as a possible supplier. Follow chosen parents backwards. Keep only the vertices reaching 2 and separate them according to the index ord_r(2^b)/2 of the last odd prime r before 2. These form disjoint forests G_d rooted at those r. Components that run into cycles are ignored. Every chosen child of a kept odd vertex is kept in its group.

For each kept vertex let A_v be the odd part of X_v+1 left after dividing out chosen payments to its children, and B_v=∏_{children q} X_q/M_q. These give exactly the required recursion. The products of all A_v and of all B_v each have log ≤B. Comparing H_d with P_d from LayerDensity, the extra factors at retained roots are X_r/M_r. Missing seed powers at other primes are unused payments from 2. Together their log is at most B since they are at disjoint destinations. Thus

    Σ_d (C_d−1) ≤ 3B+2 log c,

using the variation bound (3) of LayerDensity. In particular under (1)'s hypotheses every D_d≥(δ/2) log a−O(1). Summing |G_d|≫D_d proves (1).

For (2) take m≤a^(1−δ), since otherwise (2) is automatic by τ(c)≤a^o(1). Here the elementary divisor estimate follows for every ε>0 from e+1≤2^e≤p^(εe) at p≥2^(1/ε), absorbing a fixed constant for each smaller prime. Use the stars of LayerDensity. The height of H_d/F_d is bounded by V_d ht(P_d/F_d), and the sum of all nonconstant costs is O(m+E+log c) there. Again D_d≥(δ/2) log a−O(1). Each star forest has at most twice as many ancestor pairs as vertices, so (3) proves (2).

The proof gives a further alternative. If b≥a^η for fixed η>0 and m=o(τ(c) log a), nearly every layer must have C_d≥b^(1−ε) for each fixed 0<ε<1, since each cheaper layer requires ≫_{η,ε} log a rows. Thus B ≫ τ(c) b^(1−ε) for the largest-payment choice. Large B elsewhere cannot subsidise a layer with small local cost.

## Verification scope

[Lean](LayerForest.lean) checks the product induction inequality, the strict first-order deficit, a unary error identity and the integer gap for a rational prefix ([axioms](LayerForest.log)). The [finite replay](check_layer_forest.py) enumerates all ties for the largest incoming payments on the five known examples, checks the forest cost bound and checks closure for every subset giving the exact ratio. It also exercises the linear approximation on 300 synthetic trees with rational coefficients, including chains up to 18 vertices. These trees need not be prime-power systems. The [counts](layer_forest.log) include repeated visits to unary vertices. The asymptotic proof is not formalised.
