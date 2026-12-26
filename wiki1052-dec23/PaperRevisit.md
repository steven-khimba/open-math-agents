# Revisit the unitary divisor sum paper · 23 December 2026

Steven asked to save this direction for further work. Start with the [five-page draft](../output/pdf/UnitarySums.pdf) and [LaTeX source](../output/pdf/UnitarySums.tex). The earlier [Radicals paper](../output/pdf/Radicals.pdf) is a style precedent. No byline has been settled for this draft. Nothing was sent or published.

The standalone result is a lower bound for the part of σ*(2^a+1) coprime to six. It also permits increasing any of the exponents on the same prime support. The elementary argument gives exponent 1/2 uniformly and 1 away from a sparse set of prime squares, up to o(1). The draft simplifies [ThreeDispersion](ThreeDispersion.md) using adjacent pairs, retaining the mixed-order and spacing argument from [MixedThree](MixedThree.md). The elementary proof and the result using Matveev should stay separate.

## Where to restart

1. Audit Theorem 2 independently. In each group d=p,p² use the cutoff U=min(p,ord_d(3)). Small rows q have distinct (q+1)/(2·3^v₃(q+1)) modulo d below that exponent cutoff, giving a factorial gain after the Matveev prefix bound. Check the uniform Stirling error and the removal of one row before counting. Local Lean checks cover earlier components only.
2. Any infinite family violating a fixed exponent 1−ε must eventually pass **all three** tests on page 1 and page 4. The primes are exceptional ternary representatives, base-3 Wieferich, and have ord_p(3)≤p^(1/2−ε+o(1)). [Finite check](check_order_refinement.py) found no simultaneous ternary and Wieferich candidate below 3^300 among the 89 distinct odd representatives ≥5 ([log](order_refinement.log)). This tests necessary arithmetic conditions only. It gives no effective threshold for the asymptotic theorem.
3. Investigate whether the two congruences can coexist at unbounded height, or whether the prefix argument can exploit repeated residue classes beyond the order cutoff. Search the literature specifically on smooth parts of unitary divisor sums on exponential sequences. No priority claim until independent checking and a deeper search.
4. For #1052, H divides n/(2^a+1). A lower bound does not yet constrain that quotient from above. Keep the paper and the unsolved finiteness goal distinct.

Rebuild from the workspace root with `tectonic output/pdf/UnitarySums.tex`. Test files and axiom logs are in this directory.

## Follow-up for the paper

[OrderMatching](OrderMatching.md) extends the prefix count to log costs bounded by any fixed power of log d. [TerminalPacking](TerminalPacking.md) uses the unitary perfect identity to count disjoint paths across layers. Treat (1) and (3) as candidate applications to #1052, separate from the unconditional divisor-sum statement. The extra hypotheses on multiplicative order and split primes matter. Check the written proofs before incorporating either result.

## Separate lower-tail result

[SeedSieve](SeedSieve.md) bounds small values of v₃(σ*(2^a+1)) for odd and twice-odd a. It uses disjoint paths and Mertens in progressions. The existing paper bounds the part coprime to six, so this is complementary. Check priority and the written proof before deciding whether to include it.

[FiveTransfer](FiveTransfer.md) gives a separate candidate theorem outside 2 and 5 for odd and twice-odd indices. Check the new replacement at composite indices, the half quotient valuation and the use of inherited odd-index estimates before integrating it. It does not settle the exceptional prime squares in the coprime-to-six paper.

[AllFive](AllFive.md) extends FiveTransfer to every positive index and is the stronger candidate for the coprime-to-ten paper. The elementary statement includes the explicit extra-copy term. The version without that term uses the p-adic Subspace Theorem only for squares. Audit the simultaneous charge at the order-two group and the exceptional sign when a prime of B+1 is −1 modulo 5. The tests of this latter local identity include synthetic primes. The coprime-to-six paper has a different obstruction and has not been changed.

[PrimeReturn](PrimeReturn.md) separates rows paying only 2 and 3 from paths into other split primes. The local restriction and the count through prime index 100,000 concern the divisor sum itself. Equations (1)–(3) additionally use the unitary perfect identity. Keep these separate in any revision.

[SparseOrders](SparseOrders.md) is a candidate standalone extension. It bounds the count of exponents with small output outside any fixed set of primes, uniformly in extra copies. In particular the part coprime to six exceeds any fixed power of a outside a set of size A^o(1) through A. Section 4 adds the divisor count for almost all integers. Preserve the existing elementary uniform theorem. The new exceptional-set estimate permits infinitely many exceptions and does not resolve its prime-square issue.

## Separate candidates concerning #1052

[FactorialTransfer](FactorialTransfer.md) is a candidate for a separate short note. For odd a the proof is elementary. It bounds the product of repeated copies of multiply supplied primes through Ω(a) and ω(a), allowing arbitrary suppliers. Its key counting step uses the fact that nonunit denominators for distinct groups are coprime. The general even case also depends on [LongStem](LongStem.md). Audit the correction for primes dividing the initial seed separately. [LayerFork](LayerFork.md) uses Matveev and the periodicity argument to force incomparable powers. Both require unitary perfection and neither proves finiteness. No priority claim or external submission.

[TerminalCost](TerminalCost.md) strengthens the FactorialTransfer candidate. The simplest new argument counts distinct terminals, giving coefficient 1 for arbitrary selected inputs. The [shifted product proof](ShiftedTerminals.md) gives 2.00001 for whole inputs. Audit the uniform lattice estimate and weighted chain counts before using the latter in a paper. The local Lean checks cover only component steps. Keep these unitary-perfect hypotheses separate from the standalone divisor sum paper.

[Forest defect](DefectCarry.md) and [the separate factors](DefectLayers.md) form a candidate short note on unitary perfect numbers. The proof combines the earlier positive expansion with an early contribution forced by 3, a binary carry bound and distinct leaf values. It applies to arbitrary branching with whole prime-power inputs. [Signed digits](SignedLayers.md) offers a separate lemma for shared inputs. Credit the [original binary weight argument](../erdos1052-research/research/erdos1052/erdos1052-odd-index-binary-weight.md) and compare the [earlier tower estimate](../erdos1052-research/research/erdos1052/erdos1052-defect-branchwise-tower-new.md). Audit the priority, proof and scope before making a publication claim. This material is independent of the draft on unitary divisor sums.

**Finite consequence for the forest note.** [The classification through defect twelve](DefectTwelve.md) reaches all five known examples, allowing a repeated base when it receives its entire power from one supplier. The certificate uses Lucas tests and exact trial division. Keep the reduction to a≤228 and residual enumeration in scope for review. In comparing with earlier work distinguish the maximal whole-power forest from the smaller simple forest and cite the [defect-four argument](../erdos1052-research/research/erdos1052/erdos1052-defect-four-classification-new.md).

## 24 December · A separate result on the forest of suppliers

[Power bounds](ArtinForest.md) is a candidate for a separate short note.
Its main step is to cut at every run length and integrate a counting
inequality for the resulting forests. The whole-power argument uses
the density of primes with 2 primitive. The split extension uses abc
twice. Keep the two dependencies separate from the elementary statement
in UnitarySums. Review the proof of (5) and (6), the threshold argument
and literature on long prime chains before making any novelty claim.

[Steps 1 through 4](TwoSteps.md) strengthens both ArtinForest conclusions
at the same exponents. The key elementary observation is the translation
modulo 7 on the 3-step suffix. The finite counts and the optional
four-step obstruction can be separated from the analytic inputs.
The latter obstruction needs only a proof of acyclicity in a finite
graph. Neither argument establishes finiteness without further bounds.

[Run moments](ForestMoment.md) supersedes both exponents in ArtinForest
and TwoSteps. The common strict exponent 0.32303 follows by retaining
the full leaf height and cutting again at selected split vertices.
Review the disjointness of regions, the endpoint estimate for W=U′
and the integration separately. Keep the whole-payment proof as a
shorter result with only the density input. A claim of novelty or
full finiteness would require further work.

[RawTriple](RawTriple.md) and [QuotientPaths](QuotientPaths.md) form
a separate candidate result. Preserve the 236-bit finite verification
and the two applications of induction. Credit the earlier inverse
pair and three-root arguments. The seven-path bound is independent
of the analytic input. The order estimate uses the base-2 Artin
density, Bombieri–Vinogradov and Brun–Titchmarsh. Check the treatment
of small bases, the existing first-layer result and the exact-order
exceptions before any circulation. Neither claim proves finiteness
in the general problem.

[SixSteps](SixSteps.md) is a separate application of forced long
unit runs. The finite part needs a review of high powers of small
bases, including the prime-exponent test modulo 5 and 53. The
density input is used for height only. The product at the first
interruption can be much larger than the transfer to split primes.

[RunThreshold](RunThreshold.md) now gives 0.36937. Use the proof of
(2) from ForestMoment with the new telescoping inequality and the
integrated estimate for persistent unary pieces. The local form
for arbitrary groups and the odd-index application remove the old
restriction on returns. Review the external inputs and the uniform
tree estimates before claiming an unconditional result. The gap
to finiteness remains.

[AllRuns](AllRuns.md) and [ThreeFives](ThreeFives.md) add two results
to assess together. The uniform modulus uses a gap between squares.
The proof via Matveev and Yu removes the abc dependence of the
earlier 0.36937 result while retaining Artin density. Check both the
fixed-point and the large-exponent argument, including returns to
the initial mark. Grouping short runs before integration gives a
nearly linear path for polynomial G and t≤6, with a specific group
of four genuine primes every 512 steps. Replay both finite checks
and review the hypothesis on the incoming step of the first prime.
No circulation or claim of priority yet.

## 24 December · Prime path results

[RawFour](RawFour.md) supplies a four-factor congruence with no step cap under the condition P_i≡1 modulo 16. Separate the elementary finite calculation and induction from applications using prime distribution. [FiveSteps](FiveSteps.md) gives a different, elementary computer-assisted bound for up to five prime paths when four divides the exponent and steps cost at most six. It closes the even multiple of four case for the combined four-path result with that cap. The two searches have separate replays. Only local algebra in RawFour has a Lean check. Audit the written proofs and priority before considering a separate note. These results concern restricted factorisations and do not supply a uniform bound for all unitary perfect numbers.

[Escape](Escape.md) removes the global cap on the four-path step sizes at the price of an explicit exceptional pattern. The main candidate technique is deleting a column after a finite check on the carry and the initial runs of the four words. The proof uses RawFour. Preserve the full interval of initial ones in the deletion test, since an arbitrary long run preceded by other digits need not preserve all the omission sets. The prime-power corollary has four alternatives. It is not a classification of unitary perfect numbers.

[DoubleEscape](DoubleEscape.md) strengthens the single-step result. The new ingredient is the independent residue test on opposite sides of a long gap, which permits deletion across that gap. The relaxed search forces an exact gap, then the original residue condition at 11 excludes it. The two searches use different restrictions on terminal gaps. Keep the distinction between the start of a large step and the extra marker required to count it as internal. The actual unitary perfect corollary is conditional on the number of bases, supply and transfer size.

## 24 December · Finite residue graphs and step sizes through eight

[OneFive](OneFive.md) is a candidate standalone computer-assisted theorem. The essential advance is compressing paths with one incoming and one outgoing edge, retaining their full affine words and accounting for transient edges. The reverse replay supplies a uniform numerical bound. Both programs exclude all mixed cycles. This resolves the long-chain alternative previously left open by ThreeFives. Keep the result distinct from its [global application](EightSteps.md), which uses base-2 Artin density and the prior forest estimates. The transfer statement for every exponent still includes first branches and large steps. Check priority and obtain an independent mathematical audit before making any novelty claim. No submission.

## 24 December · Mixed chains

[MixedNine](MixedNine.md) combines the finite bounds of [NinePairs](NinePairs.md) with two new ingredients. A long run constrains its preceding word using 1,906 witness primes, with independent forward and backward residue calculations. Parsing into 1, 51 and 91 forces adjacent nonunits and hence prime triples. This gives a second application of the grouping argument from ThreeFives with an unresolved mixed alphabet. The finite lemmas are independent of Artin density. Keep that distinction and the separate assumptions behind the global deductions explicit.

## 24 December · Primes dividing a shifted power and the seed application

[DenseDivisibility](DenseDivisibility.md) is a possible independent theorem under the stated ERH input. It applies to arbitrary odd coefficients, and its proof does not need the unitary perfect identity. The key is to test many auxiliary prime divisors of p−1 using a second moment, then bound complete splitting for each separately. The auxiliary power exponent reduces before taking the discriminant. [PathPrices](PathPrices.md), [PathScales](PathScales.md) and [SeedPathMass](SeedPathMass.md) give three applications or extensions with additional hypotheses. The last rules out a positive proportion of seed mass on small-terminal paths even for split seeds. Verify literature priority, external theorem status and all asymptotic dependencies before any novelty or publication claim.

## 24 December · A prime-power trinomial and its application

[SeedTrinomial](SeedTrinomial.md) is a possible separate elementary result. Its second resultant uses only the roots of the common factor and an Euler derivative of the appropriate order, removing the need for abc even when a seed prime has multiple suppliers. Check priority against sparse polynomial gcd and common divisor bounds. Preserve the density hypothesis on prime divisors of the coefficient difference. A small full-degree common factor actually occurs for the prime-power path ending at 241. The [path](FreeStep.md) and [tree](FreeTree.md) applications still use external prime distribution results, including the Dedekind zeta ERH input. The exponents measure different quantities. Only the local algebra and arithmetic have Lean checks. No full proof of finiteness or claim of novelty.

## 24 December · Sparse polynomials and deleting two steps

[SparseSeed](SparseSeed.md) gives a possible standalone rigidity theorem. The derivative resultant bounds the degree left over, and the cyclotomic argument groups the powers in the common factor so the product has no overlapping terms. For up to five terms the only possible nonconstant remainder gives two binomials. This suffices for [TwoFreeTree](TwoFreeTree.md) without abc. The optional all-term-count version uses rational abc. Separate the elementary algebra from the application with ERH and primitive-root density. Normalise by the odd content before applying the lemma. The normalised coefficients can include √2.

[TwoFreeSize](TwoFreeSize.md) gives a separate route with few external dependencies. It forces extremely many Mersenne primes or a larger unitary perfect number or a larger remaining cost after two deletions, with a first-moment exception bound. Distinguish the two different moment exponents and the exceptional-set quantifiers. Review the literature on sparse cyclotomic factors and the Mersenne-pair first moment before claiming novelty. Neither theorem resolves unrestricted finiteness.

## 24 December · Selected payments and depth after breaking cycles

[SplitRun](SplitRun.md) and [SelectedTrees](SelectedTrees.md) combine arbitrary selection at each recipient with one or two deletions per tree. Consecutive divisions are controlled by applying rational abc in two ways. A single division may preserve the fixed point, in which case two long runs merge. [SplitDepth](SplitDepth.md) instead contracts whole trees and uses a bound on the height of each split root to control how far the remaining transfers travel. This second deduction does not rely on the selected-tree extension. Record dependence on rational abc, base-2 Artin density, the prime ideal estimate under ERH and the finite path bound. The [Lean file](SplitRun.lean) covers only local calculations. Review priority and the full analytic arguments before making any novelty claim. Unbounded costs or depth are still possible.

## 24 December · Dyadic squares and adjacent paths

[DyadicSquare](DyadicSquare.md) is a candidate lemma for a separate short note. Check priority against results on perfect powers with sparse binary expansions and moving coefficients. The conic uses uniform bounded-degree abc, with the discriminant term retained. The rational statement alone does not supply the required estimate. The key sources are the [MIT verification page for the Alpöge, Anonymous and Claude work](https://math.mit.edu/~drew/abc-lean/) and the [OpenAI preprint](https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026).

The application in [SquarePaths](SquarePaths.md) requires cutting also at unsplit repeated primes. The [adjacent-square argument](AdjacentSquares.md) compares three runs simultaneously, and [branching](BranchingSquares.md) uses the rank of the resulting forest. In [SparseSquares](SparseSquares.md) the reciprocal exclusion itself needs just the exact shape and the earlier finite enumeration. These written deductions and local checks are distinct from a full formal proof or a priority claim. No submission.

## 24 December · A row count with one omission per tree

[OrdinaryRows](OrdinaryRows.md) and [OrdinaryAverage](OrdinaryAverage.md) form a possible paper with a simple special case of independent interest. Start with the count using all split recipients. It already permits one deleted binary step per seed or split tree and arbitrary payments. The added exclusion of transfers to explicitly marked squares uses [PairedTransfer](PairedTransfer.md). The marked path identity gives a small positive integer controlling the dyadic valuation of a coefficient. Combining two run congruences eliminates the paired recipient. Keep both odd factors in the cleared square identity.

For the counting results one can define the marks from the exact shape alone, with no assertion that other roots satisfy the linear height estimate. In particular [PureRoot](PureRoot.md) allows a route without abc. The external prime distribution results, the finite step bound, the two-logarithm estimate and Ridout's theorem still need to be credited. Check priority, the analytic dependencies and the handling of arbitrarily many passive seed paths before considering a submission. This does not resolve unrestricted finiteness.

### 24 December · Pointwise refinements of the row count

[SeedLayers](SeedLayers.md) adds a divisor-count lower bound, a multiplicative order bound and a spacing estimate for the power of two in a. The strongest direct example for the divisor argument is a=3^k, which forces s*≥k−O(1). The key is to apply the passive mass estimate separately to every primitive cyclotomic factor. Keep the classical primitive-divisor identity attributed separately. The new application and analytic assembly remain written arguments with the external inputs of OrdinaryRows. No upper bound on the row count follows.

### 24 December · Counting distinct seed indices and removing the overlap loss

[ClosedChains](ClosedChains.md) and [LayerPayments](LayerPayments.md) form a separate potential theorem pair. Reassign every binary prime to its first index, including every split seed. The number B of indices which can reach any split replaces the multiplicity count in LongStem. The deficit in an exact closed forest forces at least g−3 unary-path vertices. Divisor variance turns this into a length and size alternative. Cancelling a repeated prime between two nearly equal ratios removes W from TerminalCost, even for moving primes. Retain the earlier split-layer, long-stem and shifted-hyperbola dependencies. Check novelty separately before attributing an original result. No publication or complete formalisation is claimed.

### 24 December · An elementary restriction on returns to an odd prime

[OddLayerCost](OddLayerCost.md) adds an integer count to [ReturnLayers](ReturnLayers.md). The degree loss is strict in every group with no extra input and no gained copies. At equal degree with shared inputs, prune branches without returns, sum the reciprocals at disjoint subtree heights and use the even numerator and odd denominator. The resulting bit bound is uniform as the prime moves. This may fit with the binary divisor-index results, with the difference that an odd starting prime forces every internal row to lose a factor of two. No external approximation theorem is used here. Check priority and the full written proof before submission.

### 24 December · Balancing exponent factors across a cut

[BalancedLayers](BalancedLayers.md) is a candidate for a standalone elementary theorem. It removes the dependence on the sizes of the moving bases in a collective estimate and removes the (log a)/h loss in the binary count. The proof uses two approximation scales and a round-robin ordering after discarding an initial part of the factor list. The discarded part is controlled by the cut prefix bound. The sum over stopping primes and the matching of distinct first indices to two-supplier targets are separate conclusions. Credit the valuation and short-relation sources in LayerRank, the truncation in LayerPatterns and the exact product argument from LayerForest. The odd-prime version needs only parity for nonvanishing. The local Lean lemmas do not formalise the whole proof. Check priority before any submission.

### 24 December · Fractional weights through multiple mergers

[WeightedMergers](WeightedMergers.md) extends the fractional weights of LayerRadicals to a finite set with overlapping inputs and cycles. The binary equality obstruction uses a rational grid of exponents obtained by inverting the internal payment matrix. Separate out the elementary theorem for total split exponent O(h). Its two cutoffs handle rare destinations with very many suppliers even though the lower bound for a single layer depends on the earlier cutoffs. A different result with no total exponent bound uses the fixed-parameter OpenAI rational abc input and allows early termination at a large exponent. Check priority for the weighted walks, geometric counting and matrix method. The conclusions assume a sparse family and do not resolve #1052.

### 24 December · Choosing divisors of shared exponents

[VirtualMergers](VirtualMergers.md) combines the divisor choice in
VirtualPairs with the matrix in WeightedMergers. The elementary
version allows lost valuations in a unique supplier column. A
nonnegative left eigenvector at eigenvalue one would give a product
strictly above one with insufficient denominator. Keep this argument
separate from the alternative using OpenAI's rational abc bound.
The hypotheses on supplier counts, powers of two and, in the
elementary version, multiplicities need to remain explicit.
The five examples do not test shortening at a shared prime. Review
the asymptotic argument and priority before considering a paper.

### 24 December · Large factors of powers plus one

[VojtaJoint](VojtaJoint.md) now gives a possible separate paper on
polynomial relations among large divisors of p^d+1 for d a growing
power of two. Lead with the algebraic independence statement and
the resulting lower bound on coefficient height at fixed degree.
Separate the joint radical bound, the [comparison of two different
roots](VojtaTwoSteps.md) and the [single-curve proof](VojtaChildren.md).
Credit the full OpenAI truncated Vojta theorem explicitly. The
fixed-parameter rational abc inequality alone does not justify
this proof. The first pairwise argument and the curve and tree
arguments received internal review. The higher-arity independence
extension still needs separate scrutiny, including descent to a
finite coefficient field, heights on the generic fibre and multiplicity
in the evaluated Bézout step. Check priority for applications of
truncated counting and gcd heights before making a novelty claim.
No submission and no full formal verification.

### 24 December · Propagation and reconstructing a power from other rows

[SaturatedPaths](SaturatedPaths.md) and [BoundaryCovers](BoundaryCovers.md)
are candidates for a separate short theorem pair under the full OpenAI
truncated Vojta inequality. The distinction between total local height
on a small prime set and a bound on repeated factors everywhere is
essential. Earlier boundary components can be reused. For the valuation
at the original prime use the scaled valuation on the generic model
and its centre under product extensions. The reconstruction proof can
adjoin an entire boundary product even when its support is unbounded.
State the matching corollary with the fixed-exponent degree condition.
Check priority for this application of logarithmic differential forms,
discrepancies, and truncated counting. The geometric and combinatorial
arguments have only local checks and internal review. No submission.

### 24 December · Counting odd suppliers separately

[GroupedTargets](GroupedTargets.md) adds a short application of the
boundary theorem to ordered families of sets. Keep the matching of
odd suppliers distinct from the earlier matching of layers. The
private subset counting method is elementary and related to
cover-free families. Check prior work on ordered versions before
making any novelty claim. The arithmetic application depends on
the full geometric argument. The local checks cover only parts of
the counting proof.

### 24 December · Approximating a rational number by functions of small-radical inputs

[PrefixTorus](PrefixTorus.md) looks like a standalone candidate under
the full OpenAI truncated Vojta inequality. Separate the approximation
bound from the finite Laurent sum and the termwise height comparison.
The latter two use different arguments. Credit Kawamata's Theorem 26
and Fujino's detailed proof in Theorem 9.3. Review the literature on
division in rings generated by units, integral points on finite covers
of tori and moving S-unit estimates before making any novelty claim.
Check carefully the generic fibre and vertical twists, the Newton
polytope compactification, the discrepancy comparison and the sum of
local estimates at moving places. [PrefixPaths](PrefixPaths.md) is a
possible application using the positive expansion of ForestDensity.
The internal reviews concerned the initial arguments. The uniform
coefficient refinement and the local version require further scrutiny.
Neither note is a full proof of #1052 or a formally verified paper.

### 24 December · Two separate candidates for the unitary perfect problem

Prioritise [the explicit lower bound](LowerGapABC.md) for a short
paper. It only needs rational abc at exponent 1.01 and the odd
prefix calculation of [LowerGap](LowerGap.md). The discriminant
argument avoids higher-dimensional geometry entirely. Check prior
upper bounds for the size of multiperfect and unitary perfect numbers
with fixed ω, including their exponential bases, before claiming
any priority. The coefficient is conservative. The threshold is
unspecified. The [Lean](LowerGap.log) and [numerical](lower_gap.log)
checks only cover components.

[SpineMatching](SpineMatching.md) and [SpineFields](SpineFields.md)
are the harder conditional result. They aim to remove the long
path alternative of PrefixPaths. Audit the geometric inputs, passage
to infinite paths, differentiation on fields of sequences, support
and valuation arguments before any submission. Keep separate the
conclusion that many split primes must occur in the sparse case
and the outstanding need to rule them out. Neither paper candidate
establishes finiteness. No claim of priority or submission.

Use the [all-prime version](FixedAbundancy.md) as the main statement
of the shorter candidate. It gives a base strictly below 2 in the
exponential upper bound on log₂ n for every fixed unitary abundancy
ratio. The proof uses the elementary recurrence, rational abc and
a separate allowance for primes of the numerator A. The final zero
deficit must remain outside all logarithms. This extension has been
checked on finite examples and still needs independent review.

### 24 December · Stronger size result and a separate application to shared primes

[PrimeLedger](PrimeLedger.md) is now the main candidate for the size
result. It applies to every integer with the reduced denominator of
its unitary abundancy included explicitly. Its exponent 23/25 is
stronger than the previous [all-prime](FixedAbundancy.md) bound,
at the price of a closer-to-one abc input. Retain the earlier
argument for its different assumption and simpler analytic form.
Use [UpwardMatching](UpwardMatching.md) and [LateSupply](LateSupply.md)
as applications to the unitary perfect case. Distinguish the
abc-only results from the geometric extension past log₂(3)/2.
Credit the OpenAI and Alpöge–Anonymous–Claude abc sources, the
earlier ideas on weighted supply, and any relevant literature
before submission. No priority claim. The separate C++ implementation
verified the finite certificates independently of NumPy. Formalising
the arithmetic transfer remains open.
These results leave open the distribution of contributions from
larger powers, particularly whether a few much larger suppliers
can account for many shared primes. They also allow m/L unbounded.

### 24 December · Square identity and the 1.10 threshold

Use [SquareLedger](SquareLedger.md) for the strongest conditional
integral-abundancy bound. For variable B take the minimum of the
two exponents in PrimeLedger and SquareLedger. Keep the square
completion, zero-error cases and the AF inequality with both
maxima explicit. [Six local Lean checks](SquareLedger.log) and
[two](verify_square.log) [runs](verify_square_san.log) of the
finite certificate passed. A full formalisation and independent
review of the complete argument remain outstanding.

In the paper the specific m≤1.10L application in LateSupply now
has only finitely many possible examples, conditional on the same
input. Use the general matching estimates instead. For #1052 a
better constant alone leaves m/L unbounded. The next priority is
a constraint linking the number of distinct primes back to the
valuation budget at 2 in the remaining range.

### 24 December · A return estimate with a single copy of the intermediate prime

[ReturnDerivative](ReturnDerivative.md) is a separate conditional
result using the full truncated Vojta statement. Keep it independent
of the rational abc size paper. The key is controlling the denominator
of a logarithmic derivative away from a single prime at the intersection
of two boundary components. Independent review should focus on
the passage from simple contacts to the denominator estimate (5)
and on how the valuation extends over the small coefficient field.
The estimate depends on log q even when the next shift is q^b+1.
It does not give a bound for unrestricted numbers of payments from
a repeated seed. Avoid any priority claim pending a literature check.

[ReturnResidues](ReturnResidues.md) makes the pole in the preceding
argument compulsory and tests the derivative of a putative residue
relation. It gives a reverse-edge obstruction, a positive remainder
in individual cyclotomic factors and uniqueness for a large return
with a seed parent of bounded relative log size. Review the
single-contact argument for the last assertion separately. The
checks cover arithmetic implications, not the proof on varieties.

### 24 December · Surface proof superseding the strict return estimate

[ReturnSurface](ReturnSurface.md) is the stronger conditional candidate.
It gives o(a) uniformly per recipient without a reuse restriction.
Consider stating its classification (4) and the negative intersection
lemma independently. The boundary on the last coordinate includes
only zero and infinity, which is essential to tangent differentiation.
The direct surface Riemann–Roch argument avoids numerical descent
of the limiting height functional. The cost of the old boundary at
infinity gives strict negativity for the canonical class. The next
mathematical obstacle is a third independent coordinate, as well as
summing over arbitrarily many returns. Preserve the earlier proof
as a separate route. No external acceptance or priority established.

## 24 December · Separating normalised cyclotomic factors

Review [OddProfiles](OddProfiles.md) and [BinaryProfiles](BinaryProfiles.md) together. The key distinction from [LayerPayments](LayerPayments.md) is that every original index can be kept, except for explicit exceptions. At fixed g and parity, the first differing prime determines the distance between two factors up to constants. A nearest factor then controls even arbitrarily tiny abundance gaps. Verify priority and the arithmetic independently before any submission. The odd result needs no external geometric or abc input. The binary application for 1<k≤2^22 uses the earlier finite chain calculation.

## 24 December · Cancelling large prime powers across divisor rectangles

Prioritise [the elementary cancellation proof](RectangleCancellation.md) and [largest-input application](RectangleInputs.md) for a separate theorem candidate. The first nonzero term is located by a product of least differing primes from independent blocks. Combining rectangles with separated first terms cancels every prescribed exponent by a subset-sum collision. This removes restrictions on the sizes of those destinations under the stated assumptions on the starting exponent. The argument for omitted inputs charges each of them by an arbitrarily small fixed weight on its receiving side. Retain the [Matveev version](LayerRectangles.md) separately for its different hypotheses. Verify novelty, earlier layer and terminal arguments and all asymptotic quantifiers before any publication.

### A radical bound from a cut in the limiting component

[RadicalLayers](RadicalLayers.md) combines the shared-target argument,
the surface argument over a rational witness of coverage and the
last transcendental coordinate derivative. Review the generalised
surface boundary and the choice of derivative for a row algebraic
over a path prefix first. This proposed conditional result keeps
repeated odd powers separate from the strict threefold cost of the
radical. The use of summable full heights requires the size bound.

### A curve estimate for a supplier of a large binary share

[TerminalRadical](TerminalRadical.md) is a conditional paper candidate.
The two-prime argument uses only the union of the poles for the old
boundary, so an integral pair with positive binary payment forces
one pole and genus zero in the dependent case. A payment above half
the terminal base forces a rational point at the binary place.
Review descent and the local reduced cost in (4), then the modified
surface argument for a zero-surplus predecessor. The global radical
statement is separate from FifthPower and leaves simultaneous
charges to a shared supplier unresolved. No novelty claim yet.

### Charging several terminal primes to one supplier

[SharedTerminals](SharedTerminals.md) gives simultaneous charges for
selected primes in the small-radical field. The positive zero comes
from scaling by normalised 2-order, using PrefixTorus §4 at 2.
Review the Laurent factor argument and the strictness step with
internal edges among suppliers. The finite-set criterion uses a
separate nonsingular matrix argument and permits cycles. The paper
should distinguish the restriction on the selected successors from
a general bound for arbitrary binary concentration.

## 25 December · Square exception and inverse residues

[InverseDigits](InverseDigits.md) gives a finite elementary check of
H≥ℓ²/12 when a=ℓ², ℓ≡5 mod 9 and ℓ<3^1024 by testing a modular
inverse at the exact valuation. [CoupledSquare](CoupledSquare.md)
uses larger digits in the prefix argument to count distinct prime
recipients. Its factor-three order bound and unique partner require
unitary perfection and must stay separate from the standalone result.
The draft already treats both binary order groups. No priority claim.

## Candidate application using the full unitary perfect identity

[CoupledDeficiency](CoupledDeficiency.md) gives Δ≥(11/14−o(1))log E
using Schlickewei’s theorem. The exact cancellation uses the abundance
of a proper unitary divisor of n. Keep this as a separate application
from the standalone theorem about σ*(2^a+1). The nine symbolic checks
cover algebra only. The remaining issue for finiteness is that no
matching upper bound on Δ has been established.
