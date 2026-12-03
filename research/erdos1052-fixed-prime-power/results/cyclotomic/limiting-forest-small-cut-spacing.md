# Bounded-remainder cuts are sparse in a rational ordinary forest

Let an infinite ordinary simple-prime forest have rational total gain R=α/β, with unique ordinary suppliers and with a fixed finite set of possible repeated odd recipients. For a finite downward-closed cut, let W be the product of its binary and repeated receipts, and Q the squarefree product of its ordinary frontier roots. Its gain is W/Q and its exact remainder is d=αQ−βW>0. The numerator W is supported on the fixed palette consisting of 2 and the repeat recipients. A new ordinary shift multiplies W by at least 2.

Suppose F₀⊊F₁⊊⋯ is an infinite nested sequence of finite cuts with d_i≤D for a fixed D. Then

    limsup_(i→∞) log W_(i+1) / log W_i ≥ 2.                  (1)

Intermediate remainders between these cuts may be arbitrary. The result allows a fixed phantom palette with unbounded odd deliveries and does not assume that there are finitely many Mersenne primes or branches in the original forest.

## A nearby endpoint can change only one ancestor path

Fix ε>0 and call an interval short if W′≤W^(2−ε), taking W large. Each newly added vertex q has gain 1+1/q smaller than the total remaining gain R/(W/Q)=1+d/(βW). In particular q≥βW/D.

A bottommost new vertex has no new ordinary children. Its old ordinary children are roots of the old cut. Different bottommost vertices have disjoint sets of these children because suppliers are unique. Their shifts q+1, multiplied together, therefore have product at most (W′/W)Q, which is O_(α,β,D)(W′). The bound q≥βW/D and W′≤W^(2−ε) imply that there can be only one bottommost new vertex. Every other new vertex is an ancestor of a bottommost new vertex, so the new vertices are a single ancestor path.

The bottommost new vertex must consume at least one old root. Otherwise it is a leaf with full multiplier q+1≥βW/D, so W′/W≥βW/D, contrary to shortness. A short interval therefore never increases the number of roots. If the root count is unchanged, exactly one old root is consumed, at the first new vertex. All subsequent new vertices are unary in this case, even if they have repeated odd deliveries.

## Two short unary intervals cannot switch paths

Suppose two consecutive short intervals of unchanged root count update different roots. At their middle cut let u be the new root of the first interval, v the old root to be changed in the second, and T the product of all other roots. Put C=αT and Q= Tuv. Within each interval a unary update has form q↦m q−1, where m is the even product of the binary and repeated outputs. The two whole intervals act by

    q ↦ M₁ q−A,    q ↦ M₂ q−B,

respectively, where A,B are positive integers and M₁=W₁/W₀ and M₂=W₂/W₁ are supported on the fixed palette. These formulas follow by composing the unary shifts, so no hypothesis is needed on the intervening cuts. The endpoint ledger gives

    M₁ d₀ = C v A + d₁,    M₂ d₁ = C u B + d₂,
    Cuv = βW₁+d₁.

Define X=M₁M₂d₀d₁ and Y=CABβW₁. Then

    X−Y = C A B d₁ + C v A d₂ + C u B d₁ + d₁d₂ > 0.

Write U=X/g, V=Y/g with g=gcd(X,Y). At the real place use the independent linear forms U−V and V. At the finite palette primes use the coordinate forms U,V. The palette parts of X,Y are at least X/(d₀d₁) and Y/(CABβ), respectively. Hence

    |U−V| V · ∏_(p in the palette) |UV|_p
      ≤ CABβ d₀d₁ (X−Y)/X
      ≪_(β,D) AB/(uv) + A/u + B/v + 1/(Cuv).

The endpoint equations give A/u≤D M₁/(Cuv) and B/v≤D M₂/(Cuv). At the middle cut Cuv=βW₁+O(D). Shortness of the first interval gives M₁≤W₁^(1−1/(2−ε)), and shortness of the next gives M₂≤W₁^(1−ε). The form product is therefore O_(α,β,D,ε)(W₁^(−c)) for some c>0. The primitive height max(U,V) is ≤X≪_D W₁², and X/Y tends to 1 from above (the displayed bound also bounds its relative difference).

By the [p-adic Subspace Theorem](https://doi.org/10.1515/crll.1976.288.86), only finitely many primitive rational lines can contain these pairs. Each line contains at most one positive primitive integer point, contradicting ratios strictly above 1 and tending to 1. Thus only finitely many such switches of short intervals can occur. Notice that the other roots in T can move between switches: there is no need to have a permanently frozen spectator.

## Conclusion

If (1) failed, every sufficiently late interval of the chosen sequence would be short for some fixed ε>0. Root counts, being positive integers and nonincreasing over these intervals, would eventually stabilize. Every late interval would then update only one root along a single unary path, and the switch bound would force all late intervals to update the same path.

The cuts are cofinal in the forest: if an ordinary label were omitted forever, its positive gain would keep their gains bounded strictly below R, whereas d_i≤D and W_i→∞ imply that W_i/Q_i→R. Consequently all late vertices would lie on a single growing unary ray. This is impossible by the [reverse-state theorem for a growing ray with a fixed palette](limiting-forest-defect-spikes.md#one-growing-path-cannot-have-rational-gain-even-with-infinitely-many-charges). This proves (1).

The fully ordinary hypotheses, particularly uniqueness of suppliers and primality of the ray labels, enter the path reconstruction and the final one-ray obstruction. The conclusion does not forbid sparse bounded-defect cuts or prove that the final cuts of finite exact UPNs stabilize in a nested family.

## The short-cut exclusion tolerates growing remainders

The same argument permits an absolute remainder that grows as a small power of the cut size. More precisely, for any fixed 0<ε<1 there is no cofinal nested sequence of cuts for which, at every sufficiently late step,

    W_(i+1) ≤ W_i^(2−ε),    d_i ≤ W_i^(ε/10).

The palette is still fixed, and intermediate defects between the chosen cuts remain unrestricted.

Write η=ε/10. The bottommost new labels are now larger than βW^(1−η). Two bottoms would require a product ≫W^(2−2η)>W^(2−ε), and a bare new leaf would require W′/W≫W^(1−η)>W^(1−ε). Thus the single-path and eventual unchanged-root-count reductions apply.

At a switch use D=max(d₀,d₁,d₂)≤W₁^((2−ε)η), which need not be bounded. In the p-adic product keep its explicit occurrence: the bound is

    ≪_β D³ (AB/(uv)+A/u+B/v)+D⁴/(Cuv).

This follows term by term from the positive identity for X−Y; the d₀d₁ factor accounts for prime factors of the defects outside the palette. The same endpoint inequalities bound this by

    ≪_β D⁴ (M₁+M₂)/W₁ + D⁵ M₁M₂/W₁² + D⁴/W₁.

Both multipliers are at most W₁^(1−ε). Since (2−ε)η≤ε/5, each displayed term is bounded by a fixed negative power of W₁. The primitive height is at most X≤M₁M₂D²≪W₁^(2+2ε/5). Therefore the Subspace Theorem again admits only finitely many such switches, and the same one-ray contradiction finishes the proof. In particular any nested low-remainder exhaustion with d_i=W_i^o(1) still has limsup log W_(i+1)/log W_i≥2.

## Related endpoint estimates and the primeness barrier

For finite total charges, the [elementary opposite-arm argument](bounded-endpoint-arm-switches.md) strengthens the limsup statement to infinitely many binary-span gaps Δ≥S−O(1) at fixed bounded defect, with direct gcd conditions that also apply to some charged switches. A [weighted refinement](limiting-forest-growing-defect-spacing.md) improves the allowable growth exponent for the defects by retaining the separate sizes of d₀,d₁,d₂.

A [formal two-ray construction](../marker-forest/small-endpoint-large-intermediate.md) has exact gain 2, indefinitely many bounded-defect endpoints and arbitrarily large intermediate remainders. Its later labels can be composite. In the actual prime setting the endpoint frontier labels are disjoint prime factors, so intersections give exact gcds. For neutral minimal endpoints this gives stronger phase-change restrictions, also recorded there.
