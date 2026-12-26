# Choosing expansion or cancellation separately on each subtree

All logs are binary. The improvement over [SeedExpansion](SeedExpansion.md) and [ForestDensity](ForestDensity.md) is a factor of log log D. No abc input is used.

For a unitary perfect n let a=v₂(n), m be the number of odd bases, E=max(0,log(n/8^a)) and D=log(a/(1+E)). As D tends to infinity,

    m ≫ D log D.                                                     (1)

There is an additional conclusion when m is appreciably smaller than D². Write X_p for a full odd prime power and z_p=log(X_p+1). For fixed 0<γ<1 and 0<β<γ, if m≤D^(2−γ), there are ≫_γ,β D distinct prime divisors p of 2^a+1 with z_p<a/2. Together they have ≫_γ,β D log D distinct assigned nonseed children q satisfying

    z_p / z_q ≥ 2^(D^β).                                          (2)

If the seed count is O(D), at least order D of the seeds each have order log D or more such children. In particular with E≤a^(1−δ) and fixed δ>0, either m>(log(a/(1+E)))^(2−γ) or at least order log a distinct seeds have such widely separated children. This is a restriction on a hypothetical sequence, not a proof of finiteness.

## A general lemma

Consider a finite forest of n₀ vertices. Each has positive integers x_v,c_v with y_v=c_v/(x_v+c_v)≤1/3 and z_v=log(1/y_v). Fix A>R≥1 and put D=log(A/R). We allow n₀≤D². Suppose for z_v<A we have

    x_v+c_v = (a_v/b_v) Z^h_v ∏_{children w} x_w,                 (3)

with positive integers a_v,b_v, an integer base Z≥2 and nonnegative integers h_v. Let U₀,W₀ be positive integers. Require

    log(U₀ W₀ Z) + Σ_v log c_v + Σ_{z_v<A} log(a_v b_v) ≤ P,
    P ≤ R D^C

for some fixed C. Suppose for every dyadic T in [R 2^(D/2),A/4] the product of abundance factors over z_v<T is at most 2 and

    0 < 1 − (U₀/W₀) ∏_{z_v<T} (1−y_v)^(−1) ≤ 2^(P−T).            (4)

Denote the number of descendants including v by n_v. Then

    Σ_v min(log D,n_v) ≫ D log D.                                 (5)

For the more precise version fix 0<β<σ<τ<1. Let r_v count descendants w with log(z_v/z_w)≥D^β. Then

    Σ_v min(log D,r_v) + D^(β−σ) (log D)² Σ_v n_v ≫ D log D.     (6)

Constants may depend on the fixed parameters. For (5) take σ=1/2, τ=3/4 and omit the distinction by distance.

## Two scales and a separate choice for each vertex

Use all T above and all powers of two g in [D^σ,D^τ]. There are order D log D pairs. Set b(w)=max(0,log(T/z_w)) and

    ω_w = (4+b(w))/g if b(w)≤g,   zero otherwise.

For each v with z_v<T charge the cheaper of

    z_v/T,            Σ_{w descendant of v} ω_w.                  (7)

These are the costs of absorbing the entire subtree and of expanding its relevant part, respectively. Crucially, they are compared before either averaging.

For fixed v the sum of the first costs over T,g is O(log D) by geometric summation over T. Alternatively bound the minimum by summing min(z_v/T,ω_w) over descendants w. Each pair costs O(1) over all T,g. Indeed fix T and write x=z_v/T<1. Starting with the first allowed g≥b(w), the nonzero weights halve at each successive g and start at most 5. Thus the sum of minima is at most x(2+ceil(log(5/x))). As T doubles, these bounds have bounded sum. This proves an upper bound by a constant times the left side of (5).

For (6) cap the long pairs together by the first cost. For each short pair, b(w)≤D^β+log(1/x). At fixed T the sum of weights is ≤2(4+D^β+log(1/x))/D^σ. Sum this over T with x≥D^(−2), using at most 2 log D+1 terms. Below that cutoff sum x for each g. The cost is O(D^(β−σ)(log D)²) per short pair. This proves the claimed upper bound.

If either conclusion fails along a sequence, there are T,g at which total charge is o(1). Absorb every vertex preferring the first cost and all its descendants. Also absorb the subtrees starting at z_v<T/D⁴, costing at most n₀/D⁴ extra. The maximal absorbed roots have total z=o(T). Every absorbed descendant is in the prefix since (3) implies z_w≤z_v+log c_v+log b_v on an edge. Along any path the increases are at most P=o(T), so this reasoning applies inductively.

## Cancellation and expansion

Multiply U₀/W₀ by the abundance of the absorbed vertices. Each nonroot x cancels exactly, giving U/W with

    U=U₀ ∏_{absorbed v} a_v Z^h_v,    W=W₀ ∏_{absorbed v} b_v ∏_{absorbed roots r} x_r.

Thus log W=o(T) and log U=o(T) by (4). The factor of U left after removing the displayed powers of Z has log ≤P. This cancellation avoids paying repeatedly for a long absorbed chain.

Call the other vertices of the prefix active. Starting at them, follow descendants while b(w)≤g, stopping before the first excluded children, called boundary vertices. The retained set includes all active vertices since 4 log D<g. No active vertex is below a boundary vertex by the bound on path increases and T 2^(−g)+P<T/D⁴. All retained vertices have z<T+P<A. By the second charge of (7),

    Σ_{retained w}(4+b(w))=o(g).

An absorbed descendant can be needed to evaluate an active ancestor. Its own abundance factor is not used twice.

For clarity the rest of the expansion is detailed here. The product F of active abundance factors satisfies 0<W−UF≤W 2^(P−T). At a retained vertex with incoming exponent r (zero at a root) and activity indicator i, use

    y_v^r (1−y_v)^(−r−i) = Σ_{j≥0} binom(r+i+j−1,j) y_v^(r+j).

If r+i=0 use just 1. Keep j≤floor(8T/z_v), then substitute

    y_v=(c_v b_v/a_v) Z^(−h_v) ∏_{boundary w child of v} 1/x_w
               · ∏_{retained w child of v} y_w/(c_w(1−y_w)).

Process parents before children, passing r+j to every retained child. Exponents are ≤M=ceil(8(n₀+1)2^max b(w))=2^o(g), using only retained w and maximum zero for an empty set. At a truncation the lost fraction is at most 2^(−4T)(1−√y_v)^(−r−i)≤2^(−4T+2(M+1)), by summing the series at √y_v and bounding the original series below by its constant term after extracting y_v^r. Positivity allows these relative losses to be added, so the resulting F₀ has 0≤F−F₀≤2^(−3T) eventually.

The number N of terms has log ≤Σ(4+b(w))=o(g). Clear denominators other than powers of Z with

    Q=(∏_{retained v} a_v c_v ∏_{boundary w} x_w)^M.

Then log Q≤M(2P+n₀T 2^(−g))=o(T 2^(−g/2)). Numerator factors apart from powers of Z cost at most P+2MP+n₀(M+1) additional bits, using the elementary binomial bound. Hence QUF₀ is a sum of N terms d_i Z^(−u_i) with signed integer u_i and positive integer d_i≤2^H for H=ceil(T 2^(−g/2)).

For integer shifts 0≤j≤T/(4 log Z) avoid 0<(u_i−j)log Z≤H+ceil(log N)+2 for every term. Such a shift exists since N(H+ceil(log N)+2+log Z)=o(T). Then QZ^j UF₀ is an integer plus a nonnegative remainder ≤1/4. The strictly larger integer QZ^j W gives

    3/4 ≤ Q Z^j(W−UF₀) ≤ Q 2^(T/4)(W 2^(P−T)+U 2^(−3T)) = o(1).

This proves (5) and (6).

## Restricting the origins and applying the result

In (5) and (6) only ancestors v with z_v<A/4 need be counted, since only these occur in (7). Moreover in (6) each fixed short pair costs O(D^(β−σ) log D) instead of the looser bound displayed, since D^β eventually dominates log D. Both bounds suffice.

For (1) and (2) use A=a, R=1+E. If m>D² there is nothing to prove. Otherwise let S be the primes dividing Y=2^a+1 and let T₀ be the other odd bases. Assign every q of T₀ to one odd supplier as in [SeedExpansion](SeedExpansion.md). Keep only assignments from S. The result is a forest of stars. Use x_v=X_v, c_v=1, Z=2, h_v=v₂(X_v+1). At seeds the coefficient a_v/b_v in (3) is the unassigned odd remainder u_v divided by the product of X_q/q over assigned children. At nonseeds it is the entire odd part of X_v+1. The accounting in SeedExpansion bounds the three log costs together by O(1+E+m), so P can also cover log(m+1). Use U₀/W₀=1/2. Every prefix in (4) omits at least the binary row, and the sum of omitted reciprocal losses is at most (m+1)2^(−T).

There are at most 2m ancestor pairs, proving (1). In (6) choose 1−γ+β<σ<τ<1. Then the short-pair term is o(D log D) if m≤D^(2−γ). Only seeds can have long pairs. This shows a total capped count ≫D log D. Each seed contributes at most log D, hence there are ≫D different origins and ≫D log D actual long edges. The children are distinct by assignment. If the seed count is ≤K D, origins contributing less than c log D/(2K) account for at most half the lower bound c D log D, giving the extra assertion.

This also gives the following alternative for any partition S,T₀ of the odd bases. Let E* sum the log weights of all odd payments within S from suppliers with z_p<A, plus the logs of the odd parts of all successors in T₀, for 1<A≤a. Assign one copy of each base in T₀ with any such supplier in S to one of them. The unassigned odd product at these S rows has log ≤E*+m by the local accounting in SeedExpansion. Hence the same two conclusions hold with a replaced by A, E by E*, and seed by member of S (the sharper origin threshold A/4 applies). The binary loss is still covered. Inverting (1) gives

    1+E* ≥ A 2^(−O(m/log(2+m))).

In particular, when m=o(log a log log a), the argument in the final section of SeedExpansion now forces two successive large payments at separated scales with F=O(m/log(2+m)) there.

## Other consequences

* In [ForestDensity](ForestDensity.md), if no large split occurs, take A=a/2, R=1+a^(1−ε). Use its forest after cycle deletion, x_v=X_v, c_v=1, Z=2, h_v=v₂(X_v+1), a_v=U_v and b_v the product of child cofactors. Its estimate (1) verifies the polynomial overhead here. Thus its capped ancestor count is ≫_ε (log a) log log a, and its path length lower bound improves to c_ε (log a) log log a / m. If m>D² the latter is trivial and for the unrestricted capped count all vertices contribute at least one.
* In [ReturnDensity](ReturnDensity.md) use the compressed forest, A=e log p, R=b log p, Z=p, and U₀/W₀=p^b/Λ in its notation. The overhead is O(R+log(2+m)) and (4) follows by omitting the origin and larger groups. Thus m d ≫ D log D, and at bounded compressed depth log(e/b)=O(1+m/log(2+m)). The same capped count conclusion applies. When the compressed count exceeds D², the original unrestricted count and product bounds are immediate.
* In [MixedPayments](MixedPayments.md) take its compressed forest, base Z and rational coefficients a_v N_v/D_v, using its x_v,c_v and z'_v. Its (3) and the compressed multiplier bound give polynomial overhead when the number k of marked vertices is ≤D². The factor M+2k in its deficit bound is affordable since log M≤B≤R. Consequently k d ≫ D log D and its exponent F in (4) there may be taken as O((a+1)d₀/log(4+(a+1)d₀)). The cases with more than D² vertices again follow by counting. This does not exclude long chains or independent payment vectors.

## Localisation and a consequence about Mersenne primes

The long edges counted above may be required to have both endpoints in **any fixed interior range of logarithmic sizes**. Specifically fix 0<l<u<1 and impose

    R 2^(lD) ≤ z_q < z_p ≤ R 2^(uD).

In the averaging step take only scales with R 2^(l'D)≤T≤R 2^(u'D), for l<l'<u'<u. The prefix hypothesis (4) holds throughout this new range for the star application, and there are still order D choices. In the proof all estimates using T≥R 2^(D/2) work with l' in place of 1/2, since τ<1. Only pairs with b(q)≤g contribute to the second cost, so z_q≥T 2^(−D^τ)≥R 2^(lD) eventually. Origins have z_p<T. This proves the claimed restriction on long pairs.

For instance suppose E=O(log a), the seed count is O(log a), and m≤(log a)^(2−γ) for fixed 0<γ<1. Use a slightly smaller γ in (6) to account for D/log a tending to 1. The [size identity](ScaleDensity.md) gives Σ_{q outside S} log oddpart(X_q+1)≤E+2|S|. Hence only O(log a) children can fail to be simple Mersenne primes. Indeed if X_q+1 is a power of two, an even exponent at least two gives 2 modulo 8, and an odd exponent greater than one gives an odd cofactor greater than one on division by q+1. Deleting these exceptions decreases the capped count by O(log a).

For every fixed 0<l<u<1 this family would therefore require ≫ (log a) log log a distinct **prime indices** t in [a^l,a^u] with 2^t−1 prime. Apply the previous range statement with endpoints strictly inside (l,u), since log R=o(log a). These primes divide n simply and can be assigned to ≫log a different seed suppliers, each with ≫log log a such children. This count is a necessary condition along that family, not a general assertion of abundance or scarcity of Mersenne primes.

## Checks

[Lean](AdaptiveForest.lean) checks subadditivity of the capped cost, a geometric telescoping identity and the final cutoff arithmetic. [Output](AdaptiveForest.log) lists the axioms. The [finite replay](check_adaptive.py) uses integral dyadic weights on synthetic forests and exact cancellation on the five known examples. [Counts](adaptive.log) include closures that need extra children. Neither check covers the full asymptotic proof.
