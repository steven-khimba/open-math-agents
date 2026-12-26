# What a small matching costs in powers of two

Logs are binary. Use the small-matching case and constants of [VirtualPairs](VirtualPairs.md), including the external rational abc input, log a,m=O(h) and a→∞. Denote maximum matching size by K=o(h). Write d_i for the power of two in the selected exponent e_i=d_i u_i and H_i=d_i log p_i.

## A quantitative alternative to imposing a Higgs condition

The [corrected bounded-box paper](https://certxiv.org/abs/certxiv:2611.00005) explicitly leaves the 3-Higgs hypothesis open. Its restriction v₂(r−1)≤3 suggests measuring the whole tail instead. No Higgs hypothesis is used below.

On the selected subsequence there are ≫h **distinct simple** primes r of n with

    v₂(r−1) ≫ h/K,       log r ≫ a^(1−ε).

In particular, writing P for the odd primes of n,

    K Σ_{r∈P, e_r=1} v₂(r−1) ≫ h².                              (1)

Proof. Retain the ≫h pairs (p_i,r_i) of VirtualPairs with log r_i ≫ H_i and ord_{r_i}(p_i)=2d_i. We can retain the same order of magnitude after requiring the trimmed tree to pay at least a fixed positive multiple of H_i in distinct prime logs to T. This follows from the concentration proof there, discarding o(h) exceptions if necessary. Thus K>0 eventually and at most O(K) dyadic intervals contain the retained H_i, by summing over one representative per interval.

In one such interval [X,2X), roots with d_i≤2^L have X/2^(L+1)≤A_i≤2X/c. Consequently there are O_c(1+L) of them by threefold spacing. Across all intervals this costs O_c(K(1+L)). Taking L a sufficiently small fixed multiple of h/K leaves ≫h pairs with log d_i>L. The order divides r_i−1, proving both claims. In particular a bounded mean v₂(r−1) even just over simple odd primes forces a matching of order h under these growth assumptions. This last assertion follows by contradiction along any subsequence with K/h→0.

## A larger range of odd divisors

In (3) of [DivisorPacking](DivisorPacking.md) the condition log t≤d_i^β can be replaced, for every fixed ρ>0, by

    log t ≤ d_i / (1+log d_i)^(2+ρ).                           (2)

Thus for each fixed η>0 all but o(h) selected roots with d_i≥h(log h)^(2+η) have τ(u_i)≤B−1. Use ρ<η and log u_i=O(h). More strongly, if K=o(h/log h), then all but o(h) selected roots have τ(u_i)≤B−1. Indeed apply the same interval count to all selected trees with the concentration bound, using L=2 log h. This costs O(K log h)+o(h)=o(h).

Here is the change in the overlap proof. For a fixed odd target r, write y=log r. In the bin

    2^j y ≤ H_it=d_i t log p_i < 2^(j+1)y

count incidences with exact order 2d_i t. Each i occurs at most once. Put D=2^(j+5)(j+1). For the next argument we need a power of two, so **round D down** to D' = 2^floor(log D). If k=2j+8 indices have d_i≥D, take their k integers

    x_i=p_i^(d_i t/D').

Each has D'-th power −1 modulo r. All 2^k subset products are distinct integers by unique factorisation, each with log less than k 2^(j+1)y/D' ≤ y since D'>D/2 and k≤8(j+1). Hence all are distinct modulo r. But they are roots of X^(2D')=1, and 2D'≤2D<2^k, impossible.

For d_i<D the right side of (2) is O_ρ(1+2^j/(j+1)^(1+ρ)), by eventual monotonicity and evaluation at D. The log range of A_i=H_it/(d_i t (log p_i/A_i)) has length O_{c,ρ}(j+1+2^j/(j+1)^(1+ρ)). Thus by spacing the bin contains at most this many incidences, including the large d_i case. Weighting by 2^(−j) gives a convergent series. The same primitive radical inversion, lifting and simple-child count as in DivisorPacking now apply since (2) still includes every smaller divisor.

## A common dyadic divisor slightly above m

Independently of the matching assumptions, suppose a power of two D≥m^(1+ε) divides the exponents on a set of bases in [DivisorPacking](DivisorPacking.md), for fixed ε>0. Then

    Σ_p F(oddpart(e_p)) ≤ (floor(1/ε)+1+o(1)) m.              (3)

To prove this choose k=floor(1/ε)+2. Use the weight proof there with only the cutoff y/H>1/(m log(2m)). Each base retains (1−o(1))F units of weight, with at most 1+o(1) per recipient. If k bases retain the same r, choose one qualifying virtual exponent E_i per base. Put x_i=p_i^(E_i/D) and L=floor(D/(2k m log(2m))). All products with individual exponents from zero to L have log at most y/2 and are distinct integers. They yield at most 2D residues as before. However

    (L+1)^k/(2D) > D^(k−1)/(2(2k m log(2m))^k) → ∞

because ε(k−1)>1. Thus each recipient is counted by at most k−1 bases. This proves (3). It gives bounded reuse near the linear scale, with the disjoint conclusion of DivisorPacking still preferable above the quadratic scale.

None of these bounds excludes unbounded mean valuation or a large matching.

[Lean](BinaryBranches.lean) checks the two numerical inequalities for the subset count and the height budget before rounding, and a power comparison ([log](BinaryBranches.log)). The modular and asymptotic arguments are written proofs. These deductions use the [external abc statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467) through the earlier results. Its proof has not been independently rebuilt here.
