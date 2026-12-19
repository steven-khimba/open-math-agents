**[Start with the collaboration update](HANDOFF.md)** for the current determinant results, correction and open tasks.

# Erdős 1052 · An explicit escape rate for quotient support

**Paper result.** Write a = v₂(n) and k = ω(n/(2ᵃ(2ᵃ+1))) for a unitary perfect n. With natural logs iterated at least at 1,

    log^[5](a) = O((k+1)²).

The proof gives an explicit bound below. It quantifies the [earlier fixed-k argument](../research/erdos1052/erdos1052-h2-fixed-quotient-2026-12-13.md). The bound is extremely large. It gives no absolute upper bound on k. The calculation also gives a **local** test involving only primes reachable from a single odd row, even if k itself is unbounded.

## Source and notation

Use the [unitary product identity](lean-base/Core.lean). A unitary perfect n is even, since n=1 fails and otherwise an odd n has an even factor in the successor product, whose valuation at 2 must then be one. This forces a single prime power n, with n+1=2n, impossible. Write Xᵢ=i^fᵢ for the full power of a prime i in n. Then

    ∏ (Xᵢ+1) = 2n.

Every odd prime j receives exactly fⱼ copies across all successors. Since 2ᵃ+1 is odd it divides n/2ᵃ. Put u=n/(2ᵃ(2ᵃ+1)), Q=supp(u). Multiplying just the odd successors gives 2^(a+1)u, so each odd target of an odd row belongs to Q.

The external input is [Effective.log_radical_bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean) with [these constants](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Statement.lean). For 0 < η < 1/2 put

    s = 2^ceil(64000/η),   d = 2^(s^50),   Z(η) = 2^(d^3).

For a coprime positive sum x+y=z with log z ≥ Z(η), one has (1−η) log z < log rad(xyz). The source was inspected at the pinned revision. The full external development was not rebuilt here.

## A local inequality for every cut

Choose any source p in n (including 2) and any set S of other odd prime bases. Write H=log Xₚ, m=|S|. Factor

    Xₚ+1 = C ∏_{j∈S} j^cⱼ,      Xᵢ+1 = Dᵢ ∏_{j∈S} j^aᵢⱼ   (i∈S),

with all selected primes stripped. Put M=diag(fᵢ)−(aᵢⱼ), and wᵢ=log i. Then (Mw)ᵢ=log Dᵢ−log(1+1/Xᵢ)>0 since Dᵢ is even. For any vector v with Mv≥0, a negative minimum of vᵢ/wᵢ would give (Mv)ᵢ≤(vᵢ/wᵢ)(Mw)ᵢ<0 at a minimiser. Thus M is invertible and its inverse is nonnegative.

Let L=|det M| and h=L c M⁻¹, using L=1 for the empty set. These are integers by the adjugate formula. The incoming capacity constraint gives **c ≤ 1ᵀM** componentwise. Consequently 0 ≤ hᵢ ≤ L, regardless of how many paths or cycles are in S. Also L ≤ ∏ fᵢ. Indeed elimination of a diagonal pivot leaves nonpositive off-diagonals and decreases the remaining diagonals. The Schur complement still maps the remaining positive w to a strictly positive vector, since its output is the old remaining output minus a nonpositive multiple of the pivot output. Hence every pivot is positive and at most its starting diagonal.

Define

    A=Xₚ^L,   B=C^L ∏ Dᵢ^hᵢ,   R=rad(p C ∏_{hᵢ>0} Dᵢ),
    y=min({H} ∪ {log Xᵢ : hᵢ>0}),    N=(m+1)L.

Cancellation gives B/A=(1+1/Xₚ)^L ∏(1+1/Xᵢ)^hᵢ. Therefore 0<log(B/A)≤N exp(−y). The same upper bound holds for (B−A)/B. Write g=gcd(A,B). Since g≤B−A, log(B/g)≥y−log N. If y−log N≥Z(η), the radical estimate on A/g+(B−A)/g=B/g gives

    y − log N ≤ log(B/(B−A)) < log R + η log(B/g)
                ≤ log R + η (LH + N exp(−y)).                    (1)

Here rad(A/g · B/g) divides R. This test needs no support bound. In particular with S consisting entirely of simple primes one has L=1 for arbitrarily large S.

## Explicit estimate for every odd exponent

Start from an arbitrary odd prime p₀ in n. Let T be all odd targets reachable by one or more successor edges from p₀, including p₀ if reached again. Write k' = |T| ≤ k. In the following calculation one can use **any** integer K≥k'. Set

    E=16(K+2)5^K,     D=E^K,     η=1/(4DE),
    F=4E (Z(η)+log((K+1)D)+1).

Then fₚ₀ ≤ F. More precisely every row in {p₀} ∪ T of exponent ≥ E has logarithmic height < F.

To see this, among these rows with f≥E choose one of maximal height H and denote its base by p. If none exists we are done. Suppose H≥F. Cover 2 and all bases of exponent ≥E in {p₀} ∪ T by a starting budget W=(K+2)H/E for the sum of their logarithms. This works since log 2 ≤ H/E and each such log base is ≤ H/E. Start S with all bases in T of exponent < E. While some i∈S has log Xᵢ≤4W, remove it and increase W by log i. Each removal multiplies W by at most 1+4/fᵢ ≤5. At termination,

    H/E ≤ W ≤ H/16,    log R ≤ W,    y ≥ 4W,    L ≤ D.

Indeed every odd target from p or a selected row belongs to T, so every stripped residual uses only budgeted primes. Now log N ≤ W, 3W≥Z(η), N exp(−y)≤1, and η(DH+1)≤W. Thus (1) gives 3W<2W, impossible. Since every odd prime has log greater than 1 this also bounds the exponent as claimed.

## From exponents to the binary height

Use K=k in F. Then Ω(u)≤kF. Each odd row whose base lies outside Q divides the seed 2ᵃ+1. Such a base cannot be 7 modulo 8, since 2 would have odd order there. Consequently v₂(Xᵢ+1)≤2, and Xᵢ+1 can be a power of two only for Xᵢ=3. Every other outside row consumes at least one odd prime copy in u. There are thus at most

    M = 2 + k + k ceil(F)

rows in total, including the binary row. List their powers in increasing order. For a proper prefix of product P, the abundance is at most 2−1/P by integrality. The remaining factors have reciprocal product at most 1−1/(2P), but at least 1−M/(X+1) where X is the next power. Hence X+1≤2MP. Starting from P=1 and iterating gives

    a ≤ log₂ n ≤ (2^M−1) log₂(2M).

Finally log(1/η)=O((k+1)²). The three exponentiations defining Z, then the single exponential in the last display, give the claimed five-log estimate. The log iteration is t ↦ max(1,log t).

## Verification scope

[replay.py](replay.py) checks all local cuts on the five known examples, restricting odd-source targets to Q. It checks exact elimination, determinant and coefficient bounds, the support cover, cancellation and the relative gap. The [run](replay.log) covered 3,886 cuts, including 1,378 with a strictly fractional normalised weight. These tests do not establish the general theorem. [Gap.lean](Gap.lean) isolates the real inequality for the final contradiction, with the radical estimate as an explicit hypothesis. The matrix and number-theoretic assembly above remain on paper.

## Independent successor graph estimates

[Counting and large split primes](Coding.md) gives uniform reciprocal bounds without abc, including a transfer from Erdős 1003. [Unique.lean](Unique.lean) proves the comparison and uniqueness step ([axioms](Unique.log)). Run `bash uniform1052/check.sh Unique` and `python3 uniform1052/coding.py` from the workspace. The [62 exact checks](coding.log) cover all internally reachable rooted subsets of the five examples.

[Same-scale suppliers](Suppliers.md) strengthens the large split-prime test to every odd factor of a surviving simple successor. It includes a simultaneous prime replacement property and a uniform bound on the reciprocal mass discarded. Run `bash uniform1052/check.sh Prune` for the two finite lemmas and `python3 uniform1052/prune.py` for the separate synthetic tests.

[Terminal descriptions](Terminal.md) bound how many repeated bases can send little to the repeated part on even one admissible sublayer. The argument uses Matveev and the disjointness of simple descendants. [Terminal.lean](Terminal.lean) checks two supporting inequalities ([log](Terminal.log)). Run `python3 uniform1052/terminal_check.py` for the known examples and `python3 uniform1052/virtual_test.py` for strict synthetic sublayers.

[Transfers after self-return](Net.md) gives a spacing argument for every raw cyclotomic factor and every admissible virtual power. [Layer.lean](Layer.lean) imports [Spacing.lean](Spacing.lean). The finite checks are `python3 uniform1052/layer_check.py` and `python3 uniform1052/constant_check.py`.

[Arbitrary cuts and the binary budget](Cuts.md) extends spacing to overlapping groups via minimum cuts and gives a separate estimate for disjoint closed sets. [Exact cut replay](cuts_check.log) and [auxiliary inequalities](Isolation.log) record the verification scope.

[Shared input accounting](Pool.md) bounds reduced denominators and isolates the case of one large strongly connected component. [Counting rooted trees](Trees.md) gives a separate lower bound on the full determinant even with overlapping or cyclic supply. See the [closed-set checks](pool_check.log), [tree checks](trees_check.log) and [Lean log](Pool.log).

[Global threshold bound](Level.md) extends the denominator estimate inside cycles and proves finiteness of the full powers above any fixed relative-error threshold. [Lean matrix check](Level.log) and [exact replay](level_check.log) cover the stated supporting steps.

[Determinant-one classification](UniqueComponent.md) combines the new branching bound with the earlier pure-forest and small-core certificates. The physical determinant-one cases are 6, 60, 90 and 87360 on this paper argument. It also bounds the number of repeated components in a bounded-determinant limit. [Lean checks](Branch.log) cover only the numerical deficit steps.

[Bounding the least base](Anchor.md) gives effective finiteness of the repeated odd core and binary transfer for each fixed prime physical determinant. [Lean checks](Anchor.log) cover two supporting bounds and the [pair gap replay](pair_gap.log) covers the residual forest with the closed pair.

[Repeated graph shapes](Shapes.md) classifies the possible binary entries for determinants two and three. [Finite enumeration](shapes.log) checks small graphs. The binary exponent and unrestricted determinant remain open.

[Singleton exclusion at determinant two](Square.md) rules out a single repeated base in the nonunit component for every exponent, with or without the separate closed pair. The [arithmetic certificate](singleton.log) is reproduced by `python3 uniform1052/binary_square.py`. Only the chain shape remains at determinant two. This is a paper proof with an executable search.

[Eliminating the chain](Chain.md) completes the determinant-two exclusion on paper with arithmetic searches and the earlier prime-transfer results. The [small seed](small_seed.log), [bounded ratio](cpp1.log), [paired cases](pair_chain.log) and [direct seed](seed_window.log) checks cover different branches. This does not classify higher determinants.

[Net indegree two](NetTwo.md) independently forces a power-of-two exponent for any odd base receiving two copies from outside its own group, at arbitrary determinant. [Lean](NetTwo.log) verifies the supporting inequalities. The proof of the polynomial argument is on paper.

[Singleton at determinant three](Cube.md) leaves only Wall’s number on the paper argument with [core enumeration](cube.log), [paired cases](cube_pair.log) and [prior certificate replays](cube_replay.log).

[Prime transfer restriction](PrimeTransfer.md) extends the one-entry argument beyond bounded determinant. Apart from 90, a prime binary transfer q must exceed both 16p and p² for the least repeated base p. For determinant-three chains and forks without the pair this forces all repeated exponents to be powers of two. The argument imports earlier prime-transfer results.

[Two entries at determinant three](TwoEntries.md) uses the weighted abundance X²Y to eliminate the larger base from the first search. The [small and paired](two_short_all.log) and [large](two_long_all.log) checks leave no simultaneous completion, allowing every exponent. The single-entry shapes are treated below.

[Paired chains and forks at determinant three](PairedThree.md) reduce the entry to q<524288. The [binary searches](paired3_shards.log) find no closure in 20,657,233 states.

[Weighted cancellation](WeightedThree.md) and [reciprocal series for self-returns](ReturnSeries.md) bound the unpaired shapes by four chain bases or five fork bases. The series estimate also bounds individual outgoing payments at arbitrary determinant when a self-return occurs.

[Joint search at determinant three](JointThree.md) leaves ten possible unpaired entry primes, all excluded by the [binary replay](joint_binary.log). Together the paper arguments leave only Wall’s number for physical determinant three. The classification depends on earlier prime-transfer and pure-forest results and has no end-to-end Lean verification. Higher determinants and the full finiteness problem remain open.

[Exterior subset counting](EntryCount.md) bounds incoming multiplicity for arbitrary nonunit components with at least two vertices and classifies the multiple-entry shapes at local determinant four. [Finite checks](entry_count.log) support the argument.

[Logarithmic determinant bound](Frontier.md) shows that the least nonunit repeated base is below 10^14 L log₂(2L), L=log₂ Δ. This works at arbitrary Δ≥2. It also bounds the total crossing multiplicity after simple rows are compressed and gives an elementary exponent bound in terms of usable parent copies. [Lean checks](Frontier.log) cover three supporting inequalities and [finite graph checks](frontier_check.log) test the crossing argument.

[Shared supplier product](SupplierProduct.md) bounds the simultaneous product of weighted incoming counts at all odd targets without dividing by the target count. [Synthetic controls](supplier_product.log) check the cut argument with rational potentials. The missing global step is still an upper bound on the complexity of the solution or an exclusion of both bounded and growing determinant escape.
