# Large exact remainders in infinite ordinary forests

Let an infinite ordinary simple-prime forest have rational total gain R. Each ordinary prime occurs once and has at most one supplier; an ordinary child is strictly smaller than its parent. Suppose only finitely many ordinary labels supply repeated odd primes. This is automatic for an exact configuration with a fixed finite repeated part and no infinite-exponent phantom primes, because the total number of such odd receipts is bounded by the exponents in that part.

Take increasing finite prefixes, after all labels that supply an odd repeated copy have been included. Let Q be the product of the current ordinary frontier roots and S the sum of the binary valuations of the included shifts. Ordinary child factors cancel against the child labels. The product J of odd repeated receipts in the prefix is now fixed, so its ordinary gain is 2^S J/Q. If R=a/b in positive integers, put α=a and β=bJ. The exact positive integer remainder is

    d = αQ−β2^S.

It is positive because an infinite tail remains and every remaining gain factor exceeds 1. This definition does not require the entire limit to originate from one seed.

**The remainders of these prefixes cannot stay bounded.** There are two local estimates, covering new leaves and switches in an eventual collection of unary paths.

## A new neutral leaf

Suppose the next label is a new leaf 2^k−1 with no ordinary child. Write d and d′ for its adjacent remainders, and let S be the old binary span. Then

    d′ = 2^k d − αQ,
    2^k d − β2^S = d+d′ > 0.

Write D=max(d,d′). Since 2^k≥β2^S/d, the positive difference on the left is a multiple of 2^min(k,S) and has size at least 2^S min(1,β/D). Therefore

    2D ≥ 2^S min(1,β/D).

In particular D≥min(2^(S−1), sqrt(β·2^(S−1))). Every late neutral leaf therefore forces a large exact remainder on one side. This applies to Mersenne leaves irrespective of how many ordinary roots were open.

## A switch between different unary ancestries

Suppose two consecutive new vertices are neutral unary updates on different frontier roots. At the middle prefix let u be the newly updated root, v the root about to be updated, and T the product of all other roots. Put C=αT and x=min(u,v). Let k and ℓ be the first and second binary shift exponents, S the middle span, and d₀,d₁,d₂ the three remainders. Then

    2^k d₀ = C v+d₁,
    2^ℓ d₁ = C u+d₂,
    Cuv = β2^S+d₁.

Multiplying and substituting gives the exact identity

    2^(k+ℓ)d₀d₁ − Cβ2^S
        = C d₁ + C v d₂ + C u d₁ + d₁d₂ > 0.

Let D=max(d₀,d₁,d₂). If D>x the lower bound below is immediate. Otherwise 2^(k+ℓ)≥C²uv/D² and 2^S≥Cuv/(2β). The positive left side is a multiple of 2^min(k+ℓ,S). The right side is at most 2CD(u+v). Consequently

    uv min(C/D²,1/(2β)) ≤ 2D(u+v),

and hence

    D ≥ min{ x/(8β), (Cx/4)^(1/3) }.

This remains valid with arbitrarily many other frontier roots; their product is retained in C. In particular at a switch between growing roots the three remainders cannot all stay bounded. Even for a fixed pair of rays, the assertion concerns the actual ordering of new labels, not independent truncations of the two products.

## Why these events suffice when only finitely many charges occur

If neutral leaves appear infinitely often, the leaf estimate already proves unbounded remainders. Otherwise there are only finitely many leaf births. Every subsequent merger with at least two children decreases the frontier count, so eventually there are only unary updates, on finitely many paths. If at least two paths continue indefinitely, there are infinitely many switches between growing paths, and the switch estimate applies.

For completeness a single continuing path cannot have rational total gain. All other roots then have fixed product T and C=αT is constant. At root q the remaining unary gain is at most q/(q−1), by telescoping the exact shifts and using q_next≥2q−1. Since β2^S=Cq−d, this bound implies

    d/(Cq−d) ≤ 1/(q−1), hence 1≤d≤C.

Along the path d_next=2^k d−C. The requirement 1≤d_next≤C determines k uniquely because C<2^k d≤2C. Thus the finite sequence of states is eventually periodic. A block of the eventual periodic shifts acts on the ordinary labels by an affine map with a power-of-two multiplier. Modulo the starting odd prime of the periodic block this map is a permutation. Iterating the block eventually returns to residue zero, so a larger subsequent label is divisible by the starting prime. This contradicts primality. The single-chain irrationality is also recorded in [Hargrave's work](https://doi.org/10.5281/zenodo.24709184); the new estimates above concern leaf births and switches among several chains.

This excludes models that keep the exact integer remainder bounded at every late prefix. It does not exclude arbitrarily large remainders between occasional small ones, or configurations with infinitely many labels supplying a phantom repeated base. In particular it does not assert that a sequence of finite unitary perfect numbers stabilizes its *final* cut remainders at all intermediate sorted prefixes.

## Extensions when phantom repeated bases receive infinitely many copies

Fix a finite set Π of possible repeated odd recipients, also allowing phantom recipients whose exponents tend to infinity. Now put W equal to the full binary-and-repeated numerator of the ordinary prefix gain, so the gain is W/Q and W is supported on {2}∪Π. Write R=α/β, and use d=αQ−βW even when odd charges have not stabilized. In a unary step the full multiplier M includes both its binary valuation and its repeated output, and W_next=M W.

**Leaf exclusion at bounded remainders.** For every fixed D, only finitely many leaf births can have d,d′≤D, even when the new leaf has odd repeated receipts. At such a birth q=M−1 and

    M d − β W = d+d′.

On an infinite subsequence with bounded remainders one can fix d,d′. This is a two-term S-unit equation in M and W, with nonzero fixed right side, so it has finitely many solutions by the [Evertse–Schlickewei–Schmidt unit-equation theorem](https://annals.math.princeton.edu/2002/155-3/p04). Both M=q+1 and W along a growing prefix tend to infinity. Thus a globally bounded remainder sequence again forces finitely many leaf births, and therefore finitely many subsequent merges and only unary updates from some point on.

**Two growing paths even with arbitrary odd charges.** Suppose precisely two paths continue indefinitely, with the other frontier roots' product eventually fixed. At a switch between these paths, retain the notation u,v,C,d₀,d₁,d₂ of the neutral argument and write M₁,M₂ for the full multipliers. Then

    M₁d₀=Cv+d₁,   M₂d₁=Cu+d₂,   Cuv=βW+d₁,

where W is the numerator at the middle prefix. Eliminating u,v gives

    M₁M₂ d₀d₁ − M₁d₀d₂ − M₂d₁² − CβW = d₁(C−d₂).

If all three remainders are bounded at infinitely many switches, fix them along a subsequence. The four terms on the left are constants times units supported on a fixed finite set. Every term tends to infinity in magnitude since u,v→∞. Denote the fixed right side by F.

If F>0, the positive first term exceeds the sum of all three negative magnitudes, so the inhomogeneous equation has no vanishing subsum. If F<0, a proper vanishing subsum would contain the sole positive term and leave at least one negative term summing to F. This is impossible once the negative magnitudes exceed |F|. In both cases the nondegenerate unit-equation theorem therefore rules out infinitely many solutions. If F=0, divide through by the positive term. The three resulting positive terms sum to 1, so there are finitely many such normalized solutions. But the ratio of the second term to the first is d₂/(M₂d₁), which tends to zero, also impossible.

Consequently any rational-gain configuration with a fixed recipient palette and exactly two eventually growing paths has unbounded remainders, even if it has infinitely many odd charges. More precisely, for each fixed D, only finitely many switches can have all three adjacent remainders ≤D. The proof does not cover three or more indefinitely growing paths with infinitely many charges, because C then need not stay fixed.

## One growing path cannot have rational gain, even with infinitely many charges

Suppose there is one continuing unary path and all other frontier labels eventually freeze, with fixed product T. Set C=αT. The telescoping tail bound still gives 1≤d≤C, since every full multiplier is an even integer at least 2. At a step of full multiplier M the recurrence is

    d_next = M d − C.

Allow M to contain the repeated target primes; it need not be a pure power of 2. Let S′ be the finite set of primes that divide infinitely many multipliers on this ray. Pass beyond the last occurrence of all other primes. For every p∈S′, the valuation v_p(W) tends to infinity. The ordinary frontier Q=Tq is coprime to p, because its labels are ordinary simple primes and p is either 2 or a repeated target. Hence, eventually,

    v_p(d)=v_p(αQ−βW)=v_p(α)=v_p(C).

Put g=∏_(p∈S′)p^v_p(α), e=d/g and c=C/g. All late e are positive, bounded and coprime to every prime of S′. Every late M is supported on S′ and

    M e = c+e_next.

This equation uniquely determines the **predecessor** e and the multiplier M from the successor e_next: M is the full S′-part of the fixed integer c+e_next, and e is its remaining part. There may be multiple possible successors, which does not affect the argument.

The finite directed graph of late states therefore has indegree at most one. Every infinite path in such a graph eventually runs around a cycle. For example, take any state visited infinitely often and follow its unique predecessor backwards; a repeated predecessor closes a cycle, and at most one incoming edge precludes an infinite path leaving that cycle and later entering another one. The multipliers on the actual ray are thus eventually periodic too. One period acts on ordinary labels by an affine map whose multiplier is a product of primes in S′. Modulo the ordinary prime that begins a sufficiently late block, this is a permutation, because that prime does not belong to S′. A later period endpoint therefore returns to residue zero and is a strictly larger label divisible by the starting prime. This contradicts primality.

This proves irrationality for an eventual single unary ray with arbitrary binary shifts and arbitrary odd deliveries to a fixed finite palette. It extends the uncharged single-ray theorem without requiring a bound on the total odd deliveries. Together with the leaf and two-path results it implies that a rational limiting forest with a fixed phantom palette and bounded remainders would have to contain at least three indefinitely growing unary paths.

## Several charged paths: small remainders require separated heights

Keep the fixed recipient palette, but allow arbitrarily many other frontier roots at a switch. Write Q=Tuv for the middle frontier product and x=min(u,v). For every fixed δ>0 and η>0 there are at most finitely many switches satisfying both

    x ≥ Q^δ,   D=max(d₀,d₁,d₂) ≤ x^(1/3−η).

Equivalently, on switches for which both moving labels have a positive fraction of the full frontier logarithmic height, at least one of the three defects is eventually larger than x^(1/3−η). The other roots and the number of earlier odd charges need not be bounded.

To prove this put C=αT and at the middle prefix let W be the ordinary numerator. Define

    X=M₁M₂ d₀d₁=(Cv+d₁)(Cu+d₂),   Y=Cβ W.

The exact switch identity gives

    0 < X−Y=C d₁+C v d₂+C u d₁+d₁d₂.

Since D≤x along the proposed subsequence, X is comparable to C²uv, hence X≪_α Q². In particular x≫_α X^(δ/2). Also (X−Y)/X≪D/(Cx), which tends to zero under the hypothesis.

Let Δ=gcd(X,Y) and take the primitive integer pair U=X/Δ, V=Y/Δ. At the real place use the independent forms U−V and V. At the finite places S′ consisting of 2 and the fixed odd recipient primes use the coordinate forms U,V. The S′-parts of X and Y are at least X/(d₀d₁) and Y/(Cβ), respectively, since both multipliers and W are S′-smooth. Thus

    |U−V| V · ∏_(p∈S′) |UV|_p
        ≤ Cβ d₀d₁ (X−Y)/X
        ≪_β D³/x.

This is ≪x^(−3η), hence on an infinite subsequence would be smaller than a fixed negative power of the primitive height max(U,V)≤X. The [p-adic Subspace Theorem](https://doi.org/10.1515/crll.1976.288.86) puts these pairs on finitely many rational lines, each having at most one positive primitive integer point. That contradicts U/V>1 and U/V→1. There is no need to assume that the defects themselves are smooth.

For fixed bounded defects, if infinitely many switches remain, this proves that the smaller of the two switching roots has vanishing logarithmic height relative to the full frontier along those late switches. It does not show that arbitrarily separated switches are impossible.

## A permanent ordinary frontier root rules out bounded remainders

In a rational-gain forest with a fixed phantom palette, suppose one ordinary frontier root r is never consumed after some cut, and r does not divide β (the denominator of the fixed rational target R=α/β, in lowest terms). Then the exact remainders cannot stay bounded, regardless of the number of continuing paths. In particular at target ordinary gain 2, any permanently unparented ordinary vertex gives this obstruction.

Assume to the contrary that every sufficiently late remainder is at most D. The fixed-palette leaf argument gives finitely many leaf births; consequently, after finitely many merges, all new vertices are unary on finitely many paths. One continuing ray was already excluded. Take at least two continuing rays. Consider a run of consecutive updates of the same ray. Its other frontier root product T is constant during the run, and C=αT tends to infinity as the runs move later because another indefinitely growing ray contributes a factor to T.

Any two steps in the run satisfy M_a d_a=C+e_a and M_b d_b=C+e_b, with all four remainders in [1,D]. If e_a≠e_b, subtraction gives a two-term inhomogeneous S-unit equation with fixed coefficients and nonzero difference. For each of the finitely many choices of these coefficients the equation has finitely many multiplier pairs. Thus once C is large all the successor remainders in a run equal a single value e. After its first step every multiplier in the run is therefore the same M=(C+e)/e.

The permanent root r divides C. Since r divides Q at all these cuts, r is ordinary and outside the support of W, and r∤β, the remainder e=αQ−βW is nonzero modulo r. Hence M≡1 modulo r. Repeated shifts with this multiplier act as x↦x−1 modulo r. If there are r such steps after the first step, one of their new large ordinary labels must be divisible by r, contradicting primality. Thus all late runs have length at most r.

At each unary step the updating label satisfies

    q_new = ((αT+d_next)/d) q_old − 1,

and with bounded remainders its logarithm is log Q+O_(α,D)(1), where Q=Tq_old is the pre-update frontier product. Since the late number of roots is fixed, the largest frontier logarithm can grow by at most a fixed factor per step. In any block of m+1 consecutive runs on m growing rays, some ray recurs. At the switch into its repeated run, that ray was updated within the previous (m+1)r steps. Its current log label is therefore comparable, by a fixed positive factor, with the current largest frontier log label. The departing ray has just been updated and its log label is also comparable. Hence the smaller switching root has a fixed positive fraction of the full frontier logarithmic height at infinitely many switches.

This contradicts the several-charged-paths estimate with fixed D. The permanent root condition is used to bound run lengths; if every ordinary root is eventually consumed, this proof does not give such a bound.

### The permanent root 3 can occur in the denominator once

For r=3 the same conclusion holds under v₃(β)≤1. Every late ordinary label is 1 modulo 3: it cannot be 0 modulo the earlier prime 3, and a label 2 modulo 3 would consume the permanent frontier root 3. Thus every late unary multiplier is 2 modulo 3.

If two steps in a late run have stabilized to the constant remainder e, then M e=C+e. Since M−1 is a unit modulo 3, this gives v₃(e)=v₃(C)=v₃(α)+1. But the unchanged root q before such a step satisfies

    (M−1)q−1 = (Cq−e)/e = βW/e.

The left side vanishes modulo 3, because q≡1 and M≡2, whereas the right side is either not integral or a 3-adic unit, as 3∤W and v₃(β)≤1≤v₃(e). This contradiction prevents all late same-ray runs of length two or more. The balanced-switch argument then applies as before.

This includes a mixed limit in which ordinary 3 is supplied exactly once by a stable repeated owner, hence occurs once in the denominator of the target ordinary gain, and has no ordinary parent.

## When the permanent-root obstruction applies to a stabilized UPN limit

Take an escaping subsequence of exact unitary perfect numbers in which the repeated palette stabilizes and v₂(a)=t is fixed for the binary exponent a. The fixed Fermat factor F_t=2^(2^t)+1 divides 2^a+1 in every member. If an odd prime r of F_t is ordinary along the subsequence, it survives as a permanent root of the limiting ordinary graph: the seed supplied its sole copy, so no finite ordinary parent can appear in the limit. No stable repeated owner's shift can supply r either. Consequently r does not divide the reduced denominator β of the limit's target ordinary gain, which is 2 divided by the gain of the stable finite repeated powers. The permanent-root argument therefore forces unbounded exact remainders for such a limit, with arbitrary phantom charges and any number of rays.

Likewise, if simple 3 is supplied directly by a stable repeated owner, it has no ordinary parent, and its incoming uniqueness makes v₃(β)≤1. This is the special permanent-3 hypothesis above. These applications concern the sequence of all sorted cuts of the limit; they do not justify a bound on that sequence from the bounded defects of the final cuts of the finite solutions.

The [Lean algebra check](DefectSwitchIdentity.lean) verifies the exact identities for leaf births and switches. Independent integer checks covered 7,581 neutral switch instances, 620 p-adic form-product instances, and 10,177 reverse-state transitions for the one-path argument.
