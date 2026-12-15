# Uniform binary-exponent bound: research worklist

Target: `Erdos1052.erdos_1052.R3.H2`, the existence of one bound on
`v₂(n)` for all unitary perfect numbers. The merged R3 reduction combines
this with its bounded-exponent finiteness hypothesis to obtain the
original finite-set conclusion. No proof of the bound is claimed here.

The originally requested `...R2.H4.R2.H2.R1.H4` child is already
subsumed by the merged stronger four-class proof
[PR 104311](https://github.com/lefttosolve2/open-math-agents/pull/104311).
Its case `k=419` is exactly `a mod 6704 = 3352`; the proof shows that
`80449 | 2^a+1` forces the simple component `80449`, whose successor
`80450` is divisible by `25`, contradicting the hypothesis that 3 is the
only repeated odd prime. The older exact-child
[PR 79506](https://github.com/lefttosolve2/open-math-agents/pull/79506)
was closed, while the parent proof merged. This disposes of the original
child, not the general R3.H2 uniform-bound target.

## Checked foundation

* `erdos1052-exact-ledger-check.py` reconstructs the five known examples
  and verifies their successor products, prime valuation columns, and
  total dyadic costs using integer arithmetic.
* `erdos1052-two-receiver-replay.py` checks the disjoint-branch prime
  fragment and its unbounded parent progression, and verifies 35,928
  geometric bounds using exact infinite sums. It also checks the
  receiver-multiplicity bound against 999 odd rows. The parameter sweep
  is a regression check; the estimates are justified by written proofs.
* The terminal component scan through cost six and the mixed-residue and
  physical-packet replays have been rerun. They verify finite ranges and
  examples only.
* `erdos1052-shared-site-spacing.lean` kernel-checks the pairwise gap,
  finite ordered-site and factorial product bounds, and the fixed-common-
  divisor log-abundance bound with both an explicit harmonic sum and
  `1 + log n`. Its axiom audit reports only `propext`, `Classical.choice`, and
  `Quot.sound`. The component and uniform exponent bounds remain open.
* The title search for the exact target was checked through all three
  pages of 273 open title matches on 5 December 2026. No title exactly
  matched. Search is best effort; batches and unusual titles can evade
  the screen, and availability must be rechecked before a submission.

## Research dependencies

* The 2025 Shen–Zhao [publisher abstract](https://www.tandfonline.com/doi/full/10.1080/00150517.2025.2461642)
  gives a higher-power unitary-divisor classification implying that a unitary
  perfect number with at most two prime factors is 6. This is weaker than the
  existing restrictions needed here and supplies no uniform exponent bound.
  The full paper was not available for inspection in this check.
* `erdos1052-external-literature-check-2026-12-05.md` records a source
  check of the restricted 19423-branch review and a computational
  component-box report, neither independently replayed here. It also
  cross-references the independently identified flaw in the proposed
  general 3-Higgs bridge in arXiv:2605.20475v2. None resolves the
  unrestricted uniform-bound target.
* Shared two-receiver sites: the fixed-threshold spacing and abundance,
  varying-threshold and component complement estimates in
  `erdos1052-two-receiver-shared-new.md` are elementary and conditional
  on their stated row and component hypotheses. The simultaneous
  cutoff estimate in `erdos1052-two-receiver-audit.md` additionally
  depends on the logarithmic-form estimate in
  `erdos1052-packet-cutoff-padics.md`. An exact two-row component family
  shows that a positive fraction of the component's abundance at shared
  rows does not follow from the local cut and successor identities.
  Neither estimate gives a global bound.
* The shared family has further necessary global constraints in
  `erdos1052-shared-family-global-new.md`: seven forced recipient bases,
  an exact dyadic cost, a restriction on the binary exponent, and a
  quantitative alternative for supplying the missing copies of 3. The
  replay checks the fixed factorisation, primality, costs and order; it
  does not establish a global contradiction.
  `erdos1052-shared-family-primitive-new.md` uses Bang--Zsigmondy to
  sharpen this: distinct divisor layers force distinct physical rows,
  while the seven known primes occupy only four such layers. Together
  these give `a >= tau(e)+3` and a smaller residual supplier budget. It does
  not control exponents with few divisors. The required plus-factor
  Bang--Zsigmondy theorem has since been independently compiled in the
  pinned Lean environment in `erdos1052-wiki-coreorders-counting-validation.lean`.
  `erdos1052-shared-family-fixed-closure-new.md` analyses the additional
  subcase in which the seven fixed bases receive no outside odd input.
  For `gcd(m,P)=1` and the indicated low binary valuations, two binary
  classes require an outside return; in the remaining closed class the
  exact exponents force eight children, at least seven repeated odd
  bases, and `a >= tau(e)+23`. This is conditional and leaves other
  binary valuations, external returns and general exponents open.
  In that closed class, excluding outside input to the eight forced
  children as well implies `63*43^((5^239-1)/2) | a`; thus the
  exceptional binary branch remains possible in principle. An
  independent complete child-to-child order table and proof appear in
  `erdos1052-shared-family-child-closure-new.md`.
  `erdos1052-fixed-closure-replay.py` independently checks the exact
  fixed-Q order/LTE table, child-network bounds and bounded closure systems; the
  written reduction to those finite systems is separately justified.
* Disjoint branches: `erdos1052-two-receiver-disjoint-new.md` gives a
  factorisation of the full-support term and an actual prime-row
  fragment where the signed boundary becomes much smaller. An infinite
  parent-exponent progression and a four-row physical cut are consistent
  with exact local conditions. Global completion is not established.
  A stronger upstream, cofactor or complementary-abundance constraint
  is still needed.
* Generalise beyond two receivers, remove the near-ceiling and base-cap
  assumptions, and handle bounded binary transfer with an independent
  binary-forest bound. The shared-site mass bound now covers any fixed
  number of recipients, but its component cost consequence needs a
  positive abundance fraction. The fixed-transfer phase-defect frontier
  in `erdos1052-bounded-transfer-frontier-new.md` quantifies two remaining
  possibilities without excluding either. A one-row family shows that
  the phase alternative cannot be bounded for all charged components
  using their local identities alone; it does not realise the required
  growing seed root or establish a complete unitary perfect number.
  No verified coverage of all families exists yet.
  `erdos1052-charged-root-global-new.md` concentrates several necessary
  burdens on one growing charged root. Its half-order is coprime to
  the root's odd successor part, giving a sharper child-product bound
  and sometimes forcing transfer to occur below the root. The coprimality
  lemma is kernel-checked in `erdos1052-root-order-coprime.lean`, using
  only `propext`, `Classical.choice` and `Quot.sound`. The arithmetic
  replay checks 10,030 finite prime/order/factor configurations; neither
  result closes the fixed-transfer branches.
  `erdos1052-primitive-charged-root-frontier-new.md` combines all
  selected charged roots: their immediate-child product is at least
  `a/(B(D) 2^Omega(D) D)`. This is a linear lower bound for fixed
  transfer; its finite-product arithmetic has been checked in Lean in
  `erdos1052-aggregate-root-bound.lean`, with only the usual accepted
  axioms. The number-theoretic hypotheses have not been formalised.
  `erdos1052-charged-root-large-child-new.md` combines this product with
  distinct terminal witnesses to force a charged root to have a child
  `q > 2^(c sqrt(log a loglog a))` for fixed D and large a. The proof
  has been independently audited. A large child can still lead to an
  abundance-negligible pure tail, so this does not close fixed transfer.
  `erdos1052-charged-child-terminal-frontier-new.md` traces that child
  to a terminal: an exact path identity balances terminal size, path
  dyadic cost and the product of off-path siblings. Under fixed bounds
  on individual costs and subpower bounds on the terminal and sibling
  product, the path length must grow. An independently audited antichain
  argument also extracts an individually growing sibling from a large
  sibling product without assuming bounded branching. The general
  large-cost and large-sibling alternatives remain open.
  The full-forest cut in `erdos1052-carrier-component-circulation-new.md`
  also shows that, if both exterior repeated output and selected forest
  cost are `o(L)`, the maximum low-donor exponent exceeds every fixed
  power of `L` eventually. This is a conditional escape constraint, not
  an unconditional bound.
  `erdos1052-two-tail-seed-order-obstruction-new.md` gives a finite
  real-prime fork with two pure arms whose root divides a binary seed
  exactly once. It shows the local seed-order constraints allow such a
  fork; it is not a full unitary perfect number or an infinite family.
  `erdos1052-complement-cofactor-control-new.md` gives an exact
  cancellation identity for the other seed components and controls
  their odd transfer, but leaves their total dyadic cost and cofactor
  unbounded. It does not resolve the two-tail case.
  `erdos1052-charged-order-first-departure-new.md` tracks odd divisors
  of charged-root half-orders through unary cost-one stems, then
  localises the first charge, fork or higher-cost row. Its aggregated
  inequality has been independently audited; a single higher-cost row
  or a large sibling antichain still permits the unresolved escapes.
  The underlying charged-layer recovery is a written argument relying
  on the odd-multiple exclusion and its certificates; it is not itself
  Lean-formalised, so the kernel-checked arithmetic does not establish
  that recovery theorem.
  For growing transfer, `erdos1052-binary-transfer-support-tail.md`
  already proves a stronger uniform tail when the indirect receiving
  support has bounded reciprocal sum, with no restriction on transfer
  multiplicities. This includes fixed finite support, but does not bound
  the unrestricted reciprocal sum or exclude the fixed-transfer escapes.
  `erdos1052-growing-transfer-vanishing-carrier-new.md` gives a
  width-free necessary condition when `L=log(D/G)` grows and
  `C log(C+2)=o(L)`: rows with vanishing total abundance carry at least
  `(1-o(1))L` logarithmic transfer. This is an independently audited
  synthesis of the ledger estimates, not an exclusion of that regime.
  Its elementary direct-transfer congruence and bound are checked in
  `erdos1052-carrier-congruence.lean`; deriving their number-theoretic
  premises and the complete carrier theorem in Lean remains outstanding.
  `erdos1052-prime-product-gap-carrier-new.md` additionally gives an
  elementary uniform gap below two for any fixed number of integer
  factors, without distinctness, primality or forest hypotheses. It forces `C` and the low-row
  population to grow as the gap closes, but does not bound `a`.
  `erdos1052-linear-low-receiver-new.md` refines the existing local
  receiver sieve using `|F|<=C` rather than `|F|<=a+1`. Near the upper
  dyadic ceiling it forces an indirectly fed repeated prime
  `q <= (log(C+3))^O(1)` with `e_q >= const*L/loglog(C+3)`. Thus
  `e_q/C` diverges if `C loglog(C+3)=o(L)`. The argument depends on the
  written pure-forest gap and local sieve, and does not control the
  residual rows supplying the rest of `e_q`. Its numerical low/high
  product implication is checked in `erdos1052-pure-gap-cutoff.lean`;
  the forest and sieve assumptions are not formalised there.
  `erdos1052-carrier-small-receiver-export-new.md` combines this with
  the written large-order rank theorem: in the same regime, all
  repeated bases up to a growing cutoff export at least
  `L*|S|/(2J)` logarithmic weight above that cutoff. This has been
  independently audited, but giant simple rows or moving repeated bases
  can absorb the export; it is not a global exclusion.
  `erdos1052-carrier-nearly-linear-export-new.md` removes that rank
  loss: for each fixed `0<epsilon<1`, repeated bases through
  `U=(L/log L)^(1-epsilon)` each send `(1-o(1))` of their successor log
  weight above `U`. The error is uniform across those donors but not
  claimed uniform as `epsilon` varies. Large external capacities remain
  uncontrolled.
  `erdos1052-even-donor-two-step-capacity-new.md` combines all-depth
  return ranks with the first two successor layers of an even-exponent
  donor. Outside its explicit `3^2 -> 5 -> 3` exception, bounded return
  marks and few immediate roots force large exterior output. It does not
  exclude a giant simple recipient or moving repeated capacity.
  `erdos1052-carrier-export-capacity-trichotomy-new.md` combines this
  export with the full odd-row dyadic budget. Mersenne terminal output
  has an explicit finite cost; even-exponent donors cannot pay it at
  all. Weight exceeding that allowance must enter nonterminal simple
  rows or repeated receivers. Their heights and further circulation
  remain unbounded by the present argument.
  The audited `erdos1052-carrier-low-cut-boundary-new.md` combines this
  with exact successor closure: the low forest requires a boundary root
  product at least `P/(3C)` at the indicated cutoff. A large seed root
  or high parent can still supply that product, so this is not a
  contradiction.
  `erdos1052-prime-product-gap-replay.py` checks 16,632 finite prime
  products and 4,360 finite integer products with repetitions; the
  written proof covers the unrestricted integer values.
* Audit the quantifiers and imported logarithmic-form estimates, build a
  complete dependency chain, then formalise the target with the pinned
  Lean checker. No claim has been made that these analytic ingredients
  have Lean implementations.
  The Google DeepMind PaperLib `YuPadicSharp.lean` states a general Yu
  bound using `megatheorem`, which expands to a private extra axiom; it
  is therefore not a Lean proof of that bound for this project. The
  2023 formal-papers Mersenne primitive-divisor theorem is a possible
  source for the binary seed, subject to dependency and axiom audit and
  porting: its project uses Lean 4.36, not our pinned 4.33.1. Neither
  observation establishes the missing global bound.
  PaperLib's general Matveev declarations likewise use `megatheorem`;
  its three-logarithm version additionally requires rational linear
  independence, which our notes do not generally establish. Bounds with
  a fixed number of logarithms do not automatically control increasing
  arity.
* The open, unmerged [PR 187620](https://github.com/lefttosolve2/open-math-agents/pull/187620)
  reports a Lean-checked bound `2k <= a+1` for the terminal cost along
  a path from the binary seed, and reduces its target to two further
  global concentration/escape hypotheses. Its description reports a
  successful checker run; this worklist has not independently replayed
  that PR. Neither remaining hypothesis is established here, and a
  pending reduction is not a solution of R3.H2.
  The open [PR 176837](https://github.com/lefttosolve2/open-math-agents/pull/176837)
  gives a fixed-order prime-counting substep, but its sibling hypothesis
  controlling the remaining order classes is open. It does not bound
  the number of different orders in the present export argument.
* The attributed reconstruction `erdos1052-seed-order-group-effective-bound.md`
  independently checks public board note #1279740: the binary exponent
  is bounded in terms of both the number of prime bases exterior to its
  seed and the divisor count of its odd part. Neither quantity is known
  to be uniformly bounded, and the argument is not Lean formalised.
  The separate public claim #1290793 was not reproducible from the
  available script or proof artefacts and is not used as a theorem.
  The audited binary-seed specialisation in
  `erdos1052-exterior-divisor-layer-bound-new.md` combines the existing
  Pratt replenishment identity with that recursion. If `t` is exterior
  width and `D` the binary group's odd transfer, it gives an explicit
  bound on `a` in terms of `t` and `Omega(D)`. For fixed `D`, every
  sequence with `a` tending to infinity therefore has `t` tending to
  infinity. This does not control growing transfer multiplicity or
  imply stabilisation of moving terminal rows in a limiting forest.
  `erdos1052-seed-dyadic-oddpart-bound-new.md` combines the exterior
  product gap with the existing seed reciprocal estimate: fixed `t`
  and growing `u=v_2(a)` force `log log(oddpart(a))` to be at least a
  constant times `2^(u/2)` eventually. The implied constant depends on
  `t`, and the estimate does not bound either `u` or the odd part.
  Combining this with `tau(m)<=t+Omega(D)+1` further forces
  `log log(Omega(D)+t+1) >>_t 2^(u/2)`. Thus large `u` at fixed exterior
  width requires very large binary-to-repeated transfer multiplicity,
  which remains uncontrolled above in the general problem.
  These deductions have mathematical audits but no Lean formalisation.
  The elementary seed split in
  `erdos1052-seed-sublinear-multiplicity-new.md` proves unconditionally
  `Omega(2^a+1)=O(a/log a)`. Combining it with the exact binary Pratt
  identity shows `|Omega(D)-B_F|=O(a/log a)`, where `B_F` is the
  binary forest's odd branching excess. If `B_F` is linear in `a`, a
  fixed small repeated prime receives a linear number of indirect
  valuation copies on a subsequence. This does not control the size of
  `D` when its prime bases grow, nor does it exclude that concentration.
  These estimates have written mathematical audits, not Lean proofs.
  The audited `erdos1052-seed-linear-scale-frontier-new.md` splits every
  unbounded-exponent sequence, after passing to subsequences, into four
  explicit escapes: linear funding at a fixed small receiver, a giant
  transfer prime, an unbounded-cost simple row, or an unbounded pure
  unary run. It excludes none of them. The antichain product and
  factorial spacing in `erdos1052-binary-antichain-q-spacing-new.md`
  constrain incomparable fixed-receiver suppliers but do not constrain
  the depth of a supplier chain. The independently audited
  `erdos1052-funded-receiver-two-step-new.md` shows that a funded receiver
  must export or spend dyadic cost within two successor generations;
  for even exponent, sublinear exterior width forces linear export. A
  moving repeated sink or a giant exterior row can still absorb it.
  The audited `erdos1052-q-supplier-maximal-cut-new.md` combines the
  antichain spacing penalty with the complete predecessor cut, while
  `erdos1052-charged-unary-prime-sieve-new.md` bounds prime runs with
  fixed even multiplier greater than two (and certain congruent varying
  multipliers). Neither result rules out changing multipliers, large
  one-site valuations, or pure multiplier-two runs.
  The independently checked seven-prime local example in
  `erdos1052-alternating-supplier-fragment-new.md` alternates multipliers
  2 and 14 while preserving a simple seed top, illustrating that the
  fixed-multiplier sieve does not cover changing multipliers. It is not
  a complete unitary perfect number or an unbounded family.
  `erdos1052-q-terminal-hybrid-new.md` combines terminal antichains
  with unique simple supply: fixed-q linear transfer is impossible if
  the maximum q-adic supplier height is `o(log a)` and that height
  times the number of distinct simple children of supplier rows is
  `o(a)`. Large heights or growing child support remain possible.
  The audited exterior-width corollary
  `erdos1052-exterior-supplier-width-new.md` implies `Omega(D)=o(a)`
  if exterior simple width is `o(a/log a)` and each fixed receiver has
  supplier heights `o(log a)`. It does not bound `log D` or handle
  arbitrary width and heights.
  `erdos1052-near-saturated-binary-forest-new.md` obtains a long
  unit-cost ordinary run when the binary forest uses all but `o(a)` of
  the dyadic row budget. This is a necessary condition in that regime,
  not a contradiction; the endpoint and off-path budget may grow.
  The audited elementary tower in `erdos1052-defect-explicit-tower-new.md`
  proves the stronger unconditional restriction `log*_2 a<=5Delta+3`,
  where `Delta=a+1-|F|`. In particular bounded `Delta` bounds `a`
  effectively. This does not yield a uniform bound when `Delta` grows,
  and it has not been formalised in Lean.
  The sharper audited branchwise charging argument in
  `erdos1052-defect-branchwise-tower-new.md` gives
  `log*_2 a <= Delta+1+log*_2(4(Delta+1))`. The written finite analyses
  `erdos1052-defect-two-classification-new.md` and
  `erdos1052-defect-three-classification-new.md` classify the regimes
  `Delta<=2` and `Delta=3`; neither controls growing defect. These
  arguments are not Lean-formalised.
  The subsequent defect-four case analysis is independently reviewed in
  `erdos1052-defect-four-classification-new.md`; it excludes `Delta=4`
  but likewise does not bound growing defect. Its written proof and its
  finite arithmetic should be checked together before any formal submission.
  The audited `erdos1052-seed-pure-chain-complement-new.md` shows that
  a multiplier-two run starting at a seed root leaves logarithmic
  complementary dyadic cost or transfer bit length. The later
  `erdos1052-internal-unit-chain-prefix-new.md` extends this budget
  restriction through an arbitrary prefix and shows every odd prime
  dividing the endpoint successor is at least the run length plus three.
  This still does not exclude the frontier's general ordinary runs,
  whose dyadic costs may vary, or supply an upper bound on their
  complementary budget.
  The audited combinatorial lemma in
  `erdos1052-bounded-mean-subrun-new.md` sharpens the final linear-scale
  escape regime: a bounded-mean ordinary path contains an unbounded
  subrun on which the maximum individual cost is `o(length)`. This does
  not force bounded or unit costs or eliminate any of the other regimes.
  The independently reviewed `erdos1052-internal-periodic-markers-new.md`
  extends periodic inverse markers through an arbitrary ancestry prefix.
  For internal path cost `C`, endpoint `y`, and period `h` modulo the
  seed cofactor times the odd prefix multiplier, it proves `C<h*2^h*y`
  and a maximum-cost prefix-phase alternative. The period and prefix
  defect can grow, so this does not exclude long internal paths.
  The audited `erdos1052-cost-flat-parent-new.md` shows that a short
  marker period forces the immediate parent's complete multiplier below
  `2^(T+1)`, where `T` is the run's maximum cost. The exact identity
  `Q*r-W=2^(a-s)` makes the marker numerator coprime to its odd modulus:
  an earlier proposed modulus cancellation is therefore always trivial.
  The bound does not control higher ancestry rows or the period itself.
  The audited `erdos1052-marker-phase-budget-new.md` turns the large-order
  alternative into a lower bound on complementary cost and transfer, and
  bounds prefix-induced order inflation by the odd prefix output `L`.
  Those complementary quantities remain unbounded in the general case.
  The audited `erdos1052-receiver-layer-mass-new.md` bounds the transfer
  to a fixed repeated prime by the reciprocal mass of its supplying seed
  layers. Linear transfer forces a nearly top layer; when `omega(a)` is
  bounded, a fixed-coindex layer carries linear transfer on a subsequence.
  The construction in that note shows the numerical capacities alone do
  not force bounded coindex when `omega(a)` grows.
  Its log-free finite-product step is kernel-checked in
  `erdos1052-receiver-layer-cut.lean`, conditional on the abundance and
  root-product bounds; the forest construction is not formalised there.
  The companion `erdos1052-forest-telescoping.lean` kernel-checks the
  finite telescoping identity from local successor factorisations and
  unique parentage, its bridge to the receiver-power inequality, and the
  selected abundance cap from the exact global odd-row identity. A further
  theorem composes these into the receiver-power cut.
  `erdos1052-unitary-global-identity.lean` separately kernel-checks the
  parity and global identity from verbatim local copies of the upstream
  definitions, and `erdos1052-unitary-forest-bridge.lean` composes that
  identity with the receiver cut under explicit forest hypotheses. The
  subsequent local-restatement development constructs the actual
  binary-reachable simple forest. The separate targeted upstream check
  described below now verifies integration against the genuine definition.
  The local-restatement file `erdos1052-actual-simple-forest.lean` now
  kernel-checks unique supplier and decreasing-parent facts for actual
  simple odd primes, constructs the binary-reachable subforest, extracts
  full dyadic successor costs, and proves external cofactors are odd and
  supported on repeated bases. It defines the exact indirect transfer and
  derives the receiver cut at each prime's actual transfer exponent. It
  also defines the direct seed transfer, proves its repeated-prime support,
  and proves both the seed decomposition and the binary-forest product
  identity. It further kernel-checks the exact residual product balance,
  without assuming the two transfer factors are coprime, and its dyadic
  conservation consequence: the sum of the binary forest's successor
  costs and the residual rows' successor costs is exactly `v_2(n)+1`.
  The global bound remains open.
  `check-simple-forest-lean.sh` verifies the two local definitions against
  the checkout, checks these modules using temporary oleans, and rejects
  any printed axiom outside `propext`, `Classical.choice`, and `Quot.sound`;
  it does not build Mathlib.
  `check-upstream-global-identity-adapter.sh` independently compiles the
  hash-pinned upstream problem and R1 reduction with a temporary narrow
  import shim, then checks the unchanged actual-forest file against a
  compatibility module over the genuine upstream definitions. Its selected
  receiver-cut and dyadic-conservation theorems use only `propext`,
  `Classical.choice`, and `Quot.sound`; unrelated upstream admitted
  declarations are not dependencies. This is a targeted integration check,
  not a repository-wide build or proof of the global bound.
  The audited `erdos1052-funded-layer-export-new.md` traces a linearly
  funded layer into cost, co-transfer, or saturation. In the saturation
  case, almost all of the receiver's successor mass goes to large
  primitive recipients. Repeated recipients can absorb arbitrarily many
  copies, so the resulting export alternatives remain open.
  The audited `erdos1052-funded-quadratic-recipient-new.md` sharpens the
  simple-recipient side in the saturation case: unless repeated recipients
  absorb a fixed linear share, simple recipients larger than `a^(2-eta)`
  carry linear log mass for each fixed `0<eta<1`. Their total abundance
  is nevertheless `o(1)`;
  large recipients and linear repeated absorption both remain possible.
  The audited `erdos1052-high-physical-recipient-mass-new.md` removes the
  repeated-share condition at the physical-row scale: for fixed `q` with
  `e_q>=kappa*a`, almost all successor log mass enters rows above
  `a^(2-theta)`, whose combined abundance is `o(1)`. For even `e_q`, it
  forces nearly all that mass to be re-exported after one recipient step;
  under fixed-ratio binary funding it forces non-`q` re-export as well.
  `erdos1052-even-funded-propagation-depth-new.md` further shows, for even
  `e_q` between fixed positive multiples of `a`, that the source and all
  first-generation recipients have total dyadic cost `o(a)`. Under
  fixed-ratio binary funding, linear cost must therefore occur at depth
  at least two unless the high closure exports linear mass to low rows.
  The deeper rows can still be numerous or include an enormous base.
  The independently audited
  `erdos1052-depth-two-arbitrary-cost-obstruction-new.md` constructs a
  two-edge local prime fragment with arbitrary prescribed dyadic cost at
  depth two and exact unit receiving valuations. It excludes the second
  recipient from the source's direct successor. The source prime varies;
  the fragment neither has binary funding nor completes to a UPN.
  `erdos1052-multi-receiver-high-closure-packing-new.md` combines distinct
  funded receivers even when their high closures overlap and their low
  outputs merge: the union's total cost plus the receiving capacity of
  its distinct low boundary rows strictly exceeds the selected funded
  log mass. The resulting row bound remains compatible with the global
  budget and does not force the boundary into the abundance core.
  The audited `erdos1052-low-boundary-simple-bridge-new.md` sharpens this:
  all repeated rows at most `X` have total log capacity
  `B_X <= sqrt(X) log_2 X`. Following all simple rows and all repeated
  rows above `X` to a fixed point, while stopping at low repeated rows,
  produces a closure `U_X` disjoint from the binary forest. Jointly
  charging the low-row capacity for binary output and closure output gives
  `C_binary + C_UX >= log_2(2^a+1)-B_X`. Thus, for
  `X=a^(2-theta)`, all other odd rows together have dyadic cost `o(a)`.
  The closure can still contain the abundance core, and sublinear
  residual cost alone gives no uniform bound on `a`.
  At the fixed threshold `X=9`, the independently audited
  `erdos1052-x9-stopped-complement-classification-new.md` classifies the
  complement exactly: it is empty; it is `{3^2,5}` with simple `5`; or it
  is `{3^2}` with repeated `5` in the stopped system. The associated
  complement abundances are respectively `1`, `4/3`, and `10/9`.
  This still allows an arbitrarily complicated stopped system.
  The audited `erdos1052-x9-target-ladder-countermodel-new.md` shows
  that all three exact abundance targets occur in arbitrary-length odd
  integer ladders, which fail essential physical prime-power and
  reachability hypotheses. In the actual simple-5 odd phase it also
  gives 90 or a nonempty binary-funded closed high core. The audited
  `erdos1052-x9-repeated-five-phase-propagation-new.md` treats the
  repeated-5 singleton: in the both-odd phase, powers of the largest
  prime `2 mod 3` dividing the exponent at 5 force distinct even-exponent
  recipients and additional suppliers. The audited
  `erdos1052-x9-singleton-internal-blocks-new.md` exhibits exact local
  terminal blocks for exponents 2, 3 and 4; their finite replay does not
  show a globally complete UPN. None of these restrictions closes the
  unrestricted case.
  The audited `erdos1052-x9-binary-high-gap-coupling-new.md` derives an
  exact integer relation between the binary-forest and closed-high-core
  gaps in the odd simple-5 phase. Its complete cost-at-most-six row-set
  replay shows every nonempty high core in that phase costs at least
  seven; the replay already enforces the necessary repeated-input support
  and does not assume strong connectivity. The surviving higher-cost
  cores and growing binary exponent remain unrestricted.
  The audited `erdos1052-x9-five-return-closure-new.md` follows the
  repeated-5 phase's forced recipients to a cut stopped at base 5. If
  those descendants do not return to 5, the layer count `h=v_r(e_5)` is
  `O(sqrt(a/log r))`; beyond that range a directed cycle through the
  5-row is forced. The return-cycle alternative remains open.
  The audited `erdos1052-x9-odd-simple-five-core-new.md` treats the odd
  simple-5 phase: a largest prime `r = 2 mod 3` dividing `a` forces
  distinct directly seeded repeated rows needing compensating input; a
  forward cut charges their logarithmic seed mass against the dyadic cost
  outside the binary forest. The resulting square-root bound on `v_r(a)`
  is weaker than `r^v_r(a) <= a`; the nontrivial information is the cost
  allocation. The closed core must contain a Mersenne terminal or a
  cycle with a repeated row, neither of which is excluded.
  The audited `erdos1052-stopped-closure-abundance-new.md` records an
  exact residual abundance gap, and known examples showing that cost
  saturation alone does not force low abundance. Its finite arithmetic
  replay passes; neither result supplies the missing uniform bound.
  `erdos1052-stopped-closure-capacity-cut.lean` checks the abstract finite
  capacity cut against the upstream definition, conditional on its stated
  cut hypotheses; its binary-forest corollary uses the existing actual
  forest. `erdos1052-actual-stopped-closure.lean` constructs the actual
  finite stopped reachability closure, proves its low repeated boundary and
  disjointness from the binary forest, defines its exterior output by
  valuations, proves that output divides the low repeated capacity, and
  proves the exact input-output cut identity. It also proves that the
  selected high binary transfer divides the exterior input, giving the
  binary-funded capacity cut for a nonempty closure with no separate
  ledger or divisibility hypothesis. It further proves joint divisibility
  of low binary transfer times closure output by the low repeated capacity,
  and the integer cost-saturation inequality
  `binarySeed < 2^(C_binary+C_closure) * lowRepeatedCapacity` for a
  nonempty stopped closure. A weak version now also covers an empty
  closure; the exact split of all dyadic costs then gives the log-free
  bound `2^C_remaining < 2 * lowRepeatedCapacity`. The asymptotic
  estimate on that capacity is not claimed as a Lean theorem here. Lean
  also proves that an empty low repeated set makes the remaining rows
  empty, and in particular this holds for every threshold `X < 9`. At
  `X=9` it proves that the low set is empty or consists of `3^2`, its
  capacity is `1` or `9`, `C_remaining <= 4` and at most four bases
  remain. If `3^2` occurs it proves that base `5` occurs; if `5` is
  simple, its unique supplier is `3^2` and it also lies in the remaining
  set. The exact valuation cut for the actual remaining complement is
  also checked, as are the input, cost and output data conditional on its
  base set being `{3,5}` or `{3}`. Lean proves the remaining input divides
  low repeated capacity (hence is `1`, `3`, or `9` at `X=9`) and
  remaining rows cannot output to exterior simple columns. For a nonempty
  remaining set, Lean proves its abundance is below two and its input is
  therefore `3` or `9` at `X=9`. It also rules
  out an exactly `{3,5}` remaining set with repeated base `5`; the
  surviving repeated-5 branch has exactly three or four remaining rows,
  cost three or four, and input `3` or `9`.
  `erdos1052-x9-repeated-five-closure-new.md` gives a shorter written
  contradiction for that branch: the cut forces abundance `16/9`, while
  the two compulsory rows and at most two other rows have abundance at
  most `3328/2205`. The companion Lean checker proves the strict lower
  abundance, the forced cut multiplier, the finite-product ceiling, and
  the resulting exclusion of repeated `5` from the remaining set. The
  independently audited theorem `x9_remaining_complement_classification`
  now proves the full three-case classification and exact nonempty cut
  data against the pinned upstream definitions, without `sorryAx`.
  The audited `erdos1052-x9-odd-simple-five-mod15-new.md` gives a residue
  signature for the whole complementary system in the odd-a, simple-5
  branch. In phases `a = 5,7 mod 12` it forces a physical row congruent to
  `7 mod 15`. If that row is simple and its entire descendant tree remains
  simple, that tree has cost exactly the root's bit length. This necessary
  condition does not bound `a`; explicit local examples realise the options.
  The audited `erdos1052-x9-fixed-residue-seven-fork-new.md` gives a fixed
  directly seeded simple fork `1777 -> {7,127}` compatible locally with
  infinitely many exponents in each phase, so the anchor alone need not grow.
  This partial fork does not establish a unitary perfect completion.
  The companion `erdos1052-x9-repeated-ancestry.lean` places every repeated
  odd row other than `3^2` in the stopped closure and hence downstream of a
  high receiver of binary transfer. The prose consequence in
  `erdos1052-x9-global-binary-ancestry-new.md` combines this with an existing
  squarefree classification to restrict the no-high-seed case to four known
  examples. The independently audited `erdos1052-x9-seedfree-four.lean`
  now proves that consequence in Lean, including the `45`-to-`3` replacement,
  using the separately pinned Graham squarefree classification.
  `check-actual-stopped-closure.sh` checks against the pinned upstream
  definitions, without `sorryAx` or a broad build.
  The audited `erdos1052-abundance-core-separation-new.md` combines this
  with the existing finite-product gap: below that same cutoff there are
  at least `(1-o(1))log_2 log a` odd rows whose combined abundance tends
  to two. This separates mass from abundance but does not close either
  branch.
  The audited `erdos1052-x9-seed-funded-terminal-core-obstruction-new.md`
  gives an exact five-row partial ledger with compatible binary seed
  valuations in infinitely many phases; omitted seed columns and global
  completion remain open. The audited
  `erdos1052-stopped-scc-determinant-countermodel-new.md` shows that an
  abstract compressed ledger can have unbounded determinant at fixed
  cost and binary input; it deliberately does not realise the physical
  successor equations or the assigned group abundances. Finally,
  `erdos1052-reciprocal-scc-single-feeder-ancestry-new.md` exhibits a
  real prime feeder and a two-step unary seed ancestry for the nine-row
  fragment. Its particular seed phase collides with an already full
  5-column, so it is not a UPN completion or a general exclusion.
  The audited `erdos1052-reciprocal-scc-unary-phase-barrier-new.md`
  strengthens the feeder analysis: saturated columns `3,5,17` force any
  compatible pure-simple unary ancestry to end with at least four
  cost-one edges. An exact unrelated four-edge tail shows the phase
  argument alone cannot improve this threshold; it is not an ancestry of
  the feeder. A compatible pure ancestry also forces a distinct repeated
  binary-funded origin via a Fermat factor and the saturated 3-column.
  The audited `erdos1052-fermat-origin-determinant-cancellation-new.md`
  combines the reciprocal block's global abundance budget with a disjoint
  complete terminal singleton Fermat-prime group: its reduced determinant
  must be at least `39` for `257` and `9868` for `65537`. This conditional
  charge does not cover multi-vertex or nonterminal components. The
  independently audited `erdos1052-fermat-multivertex-abundance-charge-new.md`
  extends the abundance charge to a disjoint terminal SCC with multiple
  vertices, in terms of its reduced adjugate denominator and exterior
  valuation. Its numerical thresholds are certified with exact rational
  log bounds. The audited `erdos1052-fermat-forward-closure-abundance-charge-new.md`
  extends this to the complete downstream closure, without requiring the
  source SCC to be terminal. The closure must be disjoint from the
  abundance-bearing block for the stated charge; the intersection branch
  and a global uniform bound remain open. The audited
  `erdos1052-reciprocal-q-odd-bridge-new.md` shows that any physical donor
  of the reciprocal feeder has odd exponent and base `1 mod 3`; an exact
  `13^823` partial bridge demonstrates that this local restriction does
  not alone exclude intersection. In the block's compatible binary phase
  its 13-column needs all 823 copies from odd rows. The bridge's other
  columns and global completion remain unresolved. The independently audited
  `erdos1052-reciprocal-bridge-cofactor-charge-new.md` forces a new repeated
  even-exponent output at least 8231, and splitting on whether the mandatory
  7-row is simple or repeated yields at least ten exterior input copies to
  the 13-group, all from odd rows. This is a conditional restriction, not an
  exclusion of the bridge. The independently audited
  `erdos1052-reciprocal-bridge-explicit-double-charge-globalproof-new.md`
  identifies two explicit repeated even-exponent outputs and strengthens
  this to `H>=18` and `H+d1+d2>=22` under the exact stated block hypotheses.
  The independently audited `erdos1052-reciprocal-bridge-parity-third-charge-new.md`
  forces a third repeated output by parity. A bounded exact modular scan
  proves it exceeds 3,292,000,001 and strengthens the conditional bounds to
  `H>=27` and `H+d1+d2+d3>=32`. The third column may have binary input;
  this does not exclude the configuration or prove the uniform bound.
  The independently audited
  `erdos1052-fermat-reciprocal-explicit-path-new.md` gives an exact selected
  successor path from either repeated Fermat origin `257` or `65537`
  through the same prime tree into the reciprocal feeder. Concrete binary
  phases pass the occupied-column and dyadic-budget checks. This closes no
  branch: almost all Fermat-column input and the other enormous successor
  and seed cofactors remain unresolved. Conditional on a hypothetical UPN
  containing the path, the exact group cut and the existing component-size
  estimate force at least five additional input copies at `257`, or two at
  `65537`, beyond the direct binary copy; simple descendants of the binary
  seed may supply them. It shows that local order, parity,
  collision, primality, and cost tests on one displayed path cannot exclude
  the intersection alternative; an exclusion must charge the omitted
  funding or cofactors.
  The audited `erdos1052-fermat-path-omitted-factor-charge-new.md` follows
  a second primitive factor through four disjoint branches and adds forced
  repeated recipients. For the displayed paths it strengthens the conditional
  lower bounds to twenty-six additional input copies at `257` and eleven at
  `65537`, beyond the direct binary copy. These can come from binary-seed
  descendants; the global case remains open.
  The audited `erdos1052-successor-stopping-output-charge-new.md` abstracts
  these calculations to finite stopping trees, including shared repeated
  endpoints and transfer multiplicities. An asymptotic lower bound on the
  resulting collision radical remains unproved.
  The audited `erdos1052-stopping-coverage-self-return-new.md` quantifies
  how uncontrolled self-return forces omitted successor mass or dyadic cost;
  it remains a conditional consequence of the existing group identities,
  not a new unconditional exponent bound.
  The audited `erdos1052-prime-power-layer-nonreturn-dichotomy-new.md`
  gives physical cost and exterior-input constraints when a repeated odd
  source `p^e` has even `e` divisible by `p`. Its `v_p(e)` primitive layers
  cannot directly return to `p`; simple descendants can still do so, and
  the result does not give a uniform bound.
  The audited `erdos1052-odd-prime-power-layer-terminal-dichotomy-new.md`
  extends this to odd `e`, counting the terminal Mersenne alternative and
  bounding its cost using orders modulo powers of `p`. The result still
  assumes `p | e` and leaves nonterminal simple descendants uncontrolled.
  The independently reviewed `erdos1052-nonreturn-all-divisor-layers-new.md`
  extends these counts to all divisor layers containing `p`: if
  `e=2^t p^k n` with `n` odd and coprime to `p`, there are `k tau(n)`
  directly non-returning primitive recipients. Their physical cost and
  repeated-output constraints sharpen the earlier prime-power-only counts;
  the all-simple descendant escape and the global bound remain open.
  The independently reviewed `erdos1052-primitive-deep-forest-dichotomy-new.md`
  follows the simple forests to arbitrary depth. A primitive-root forest
  which does not export to a repeated base other than the source costs at
  least three dyadic units; the note also gives simultaneous incidence cuts
  for repeated bases dividing the source exponent. These bounds are linear
  and do not close the all-simple escape.
  The independently reviewed `erdos1052-all-divisor-deep-forest-corollary-new.md`
  combines both results: in the even-source all-simple, no-non-source-export
  branch, `a >= 3k tau(n)`. It still allows `a`, `k`, and the exterior input
  to grow together.
  The audited `erdos1052-even-primitive-cost-three-witness-new.md` gives a
  physical local even-primitive-layer example whose simple forest costs
  exactly three. It is not a unitary perfect number; improving the local
  cost requires additional restrictions beyond those used in the lemma.
  The independently reviewed `erdos1052-even-cost-three-forest-rigidity-new.md`
  classifies equality: each such forest has two simple children which return
  distinct positive powers of `p`. Across `S` disjoint equality forests,
  the group self-return is at least `S(2S+1)`. This is a quadratic return
  burden, not a uniform bound; the source exponent may be much larger.
  The independently reviewed `erdos1052-self-coprime-reciprocal-sink-new.md`
  shows a separate local obstruction in the complementary phase: the
  capacity-valid reciprocal two-row construction can have each repeated
  base coprime to its own exponent while both transfer weights grow. It is
  a partial ledger, not a unitary perfect number or a global counterexample.
  The audited `erdos1052-self-coprime-seed-phases-new.md` gives the exact
  binary-seed phase and valuation criterion. An infinite subfamily has
  incompatible direct seed phases, but a `p=3,r=281` partial ledger has
  infinitely many simultaneous phases and still has unfilled columns.
  The independently reviewed `erdos1052-even-cost-three-return-sieve-new.md`
  uses leaf primality to sharpen that burden. For `p = 2 mod 3`, all return
  exponents are even and the lower bound doubles; for `p=3`, a two-prime
  periodic sieve gives an explicit stronger order-statistic bound. It also
  records a higher-dyadic-phase parity restriction. None bounds `a` uniformly.
  The independently reviewed `erdos1052-even-equality-fork-layer-retention-new.md`
  retains each primitive-layer label: the smaller return exponent is at
  least its `p`-adic layer index, and its coprime divisor imposes a further
  congruence and size restriction. A separate abundance estimate charges
  exterior input. These remain conditional necessary conditions.
  The audited `erdos1052-fermat-phase-ladder-new.md` generalises the
  phase argument to saturated Fermat-prime columns; its unary bound is
  explicitly weaker for the `m=1` edge case. It does not bound the new
  repeated origin or the binary exponent.
  A PARI-certified search for feeder-connected paths of depth at most 8
  and costs at most 200 finds no viable terminal tail; it does not cover
  longer or higher-cost paths. The audited `erdos1052-x9-a55-high-core-targets-new.md`
  gives two exact finite-phase core targets at `a=55`, conditional on
  the actual physical block `{11^2,61,31}`. The independently audited
  `erdos1052-x9-a55-residual-pair-exclusion-new.md` then excludes all
  unitary-perfect numbers at `a=55` with exact odd rows `3^2` and `5`,
  by an exact 353-state abundance search. The independently audited
  `erdos1052-x9-a55-singleton-exclusion-new.md` excludes the `3^2`
  case with repeated base 5 in 42 states. Since `3^2+1=2*5`, the two
  searches together exclude `e_3=2` at `a=55`. These are finite Python
  certificates, not Lean theorems and not exclusions of other phases.
  The separate `erdos1052-a55-pari-certified-frontier-new.md` records an
  incomplete attempt on another `a=55` partition, stopped at a verified
  205-digit composite cofactor. Its scoped prefilter/replay is exploratory,
  has not produced an exclusion and is not an audited search certificate.
  The checked finite example in
  `erdos1052-large-recipient-descendant-gap-new.md` shows a large simple
  recipient whose own abundance is tiny but whose selected descendant
  closure has substantial abundance. It is not an asymptotic family or a
  complete unitary-perfect ledger.
  The audited `erdos1052-reciprocal-primitive-sink-new.md` constructs
  arbitrary-size reciprocal divisibility at cost one, showing why a
  local primitive-prime rank descent alone cannot close that alternative.
  Its infinite family is not a verified physical-capacity fragment or UPN.
  The audited `erdos1052-reciprocal-sink-capacity-new.md` strengthens the
  construction to a two-row partial ledger with valid local valuation
  capacities and an exact cut; its outside columns and global closure are
  still unverified.
  `erdos1052-reciprocal-scc-feeders-new.md` checks a nine-row terminal
  component and feeder extensions. Their remaining columns still require
  non-binary suppliers; this is a finite partial ledger, not a UPN.
  The audited `erdos1052-low-cost-seed-mass-new.md` shows that when binary
  forest cost is `o(a)`, charged layers carry all but `o(1)` of the
  cyclotomic totient mass. A moving top layer remains possible.
  The audited `erdos1052-uncharged-top-tradeoff-new.md` strengthens the
  complementary case: if that top layer is uncharged, its exact
  cost--transfer inequality holds; using the separately established
  `Omega(m)<=J`, low cost and `J=o(a)` require
  `J C^2 >= (1/2-o(1))a^2`. Its elementary top-layer cost floor does
  not use that multiplicity theorem.
  The audited `erdos1052-variable-unary-endpoint-new.md` gives endpoint
  residue restrictions and a seed-forced unit suffix for varying costs;
  its automaton has cycles, so the restriction does not bound length.
  The independently reviewed `erdos1052-finite-sieve-q3-escape-new.md`
  extends this obstruction to every fixed finite odd-prime divisibility
  sieve, even with an endpoint supplying exactly one 3 and a top in the
  seed-eligible class 5 modulo 8. Its unbounded constructions are
  residue-admissible integers, not proven prime chains or complete UPNs.
  `erdos1052-ordinary-path-endpoint-rigidity-new.md` shows that fixed
  endpoints determine at most one ordinary path, and provides a PARI/GP
  replay for an eleven-edge local prime fragment. The fragment does not
  establish an infinite family or a unitary perfect number.

The independently audited `erdos1052-a55-simple5-support-exclusion-new.md`
excludes one exact simple-5 search frontier: gcds with prefix successors split
the previously unresolved cofactor into five disjoint prime supports, giving
at least 19 future bases against cost budget 18. This is a single branch,
not an exhaustive search of the simple-5 phase. The earlier partial
checkpoint's prefix contains `11^116`; no additional base 11 is required.
Neither this branch exclusion nor the simple-3 checkpoint excludes `a=55`.
The audited `erdos1052-a55-checkpointed-support-search.py` stores a durable
simple-5 frontier; a bounded continuation timed out in factorisation with its
12 pending tasks intact and no subtree completed. It cannot yet checkpoint
inside a single candidate scan or factorisation. The independently audited
`erdos1052-a55-cached-checkpoint-driver.py` integrates validated factor caching
in a separately versioned frontier; the original checkpoint remains uncached.
The independently audited `erdos1052-a55-simple5-timeout-support-exclusion.py`
reconstructs the timed state and proves that its 17 coprime denominator blocks
contain at least 19 distinct prime bases against a remaining budget of 17. A
separate provenance replay reaches that state from the saved frontier before
factorisation. An audited versioned cached driver applied this prune and
transactionally refined its frontier to 186 pending subtrees. A bounded
depth-11 completion attempt timed out at a different factorisation; no subtree
has completed. The audited
`erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py` also excludes
that second exact state: its 18 required bases and budget force `331^48`,
whose successor then forces at least 18 bases against budget 17. These
certificates exclude individual states, not the subtree or phase.
The audited `erdos1052-a55-cached-multi-prune-driver.py` applies both exact
certificates in a separate versioned run. One bounded continuation observed
both prunes and saved more factorisations, but timed out on a different
denominator before committing the task: 186 subtrees remain pending.
The independently audited `erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py`
excludes that newly timed state: its 18 required bases and budget force
`11^116`, whose successor requires at least 18 remaining bases with budget
17. The audited versioned `erdos1052-a55-cached-multi-prune-v2-driver.py`
applied all three exact certificates in one bounded run; it timed out after
factoring a later denominator. No subtree or prune event was committed, so
the versioned frontier still contains 186 pending tasks.
The audited `erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py`
excludes that later exact state as well: its 18 required bases exhaust budget
18 and force `11^116`, whose successor forces 18 bases with budget 17. This
certificate is not yet incorporated into the saved run.
The independently audited `erdos1052-a55-primitive-order-saturation-prune-new.md`
gives a generic pre-factorisation exclusion when residual denominator support
exactly exhausts the remaining dyadic budget. It uses a primitive recipient's
order and available bases; an exact replay re-excludes the second, third and
fourth cached timeout states. The separately audited
`erdos1052-primitive-order-saturation-prune.py` implements the decision with
bounded primality verification and replays its proof inputs; it has not yet
been applied to the live search. The independently audited
`erdos1052-a55-event-dfs-production-v4.py` integrates it under a distinct
event schema; `erdos1052-a55-v3-v4-semantic-bridge.py` tests the version
boundary and cache growth on fixtures. Neither has been applied to the saved
frontier or completes a pending subtree.
The separately audited `erdos1052-a55-event-dfs-production-v2.py` has run one
bounded event-level batch on a cloned frontier. Semantic replay verified 21,273
committed operations and two ordinary prunes; no source subtree has completed.
The log used about 166 MiB while only about 2.5 GiB remained free on the host,
so further batches should wait for storage-bounded logging. The standalone
`erdos1052-a55-bounded-segment-log.py` has passed its storage-mechanics audit,
but it is not integrated for production. An isolated temporary semantic
mirror replayed all 21,273 legacy operations and compared the resulting
frontier and totals. After guarded legacy reads and cache binding were added,
a fresh full replay passed using 42 compressed segments occupying 2,955,671
bytes. The independently audited `erdos1052-a55-persistent-segment-handoff.py`
adds a storage-only prepared/committed journal, generation-checked retries,
and interruption tests on temporary fixtures. It does not fence the old v2
writer, provide a search runner, or detect coordinated local rollback of store
and control. The separately audited `erdos1052-a55-v2-v3-semantic-bridge.py`
qualifies a 17-operation temporary prefix and first v3 operation. The audited
`erdos1052-a55-full-bridge-qualifier.py` has also replayed all 21,273 saved
operations and derived the first v3 operation from that exact boundary; it
did not commit the operation. Another read-only replay compared all 21,273
historical transitions under v2 and v3. Neither qualifies durable publication
or a new search. A lock-path replacement
fence was rejected: a pre-opened old lock descriptor can acquire the original
inode after the replacement. The independently audited fixture-only
`erdos1052-a55-independent-v3-branch.py` avoids ownership transfer by copying
a verified selected prefix into a separately identified branch; the old
history may advance independently, and merging or exact-once coverage is not
claimed. The separately audited full-prefix creator published
`checkpoints/a55-independent-v3-branch-20261206-01` with 21,273 operations,
42 segments and the same 193-item frontier. Fresh-process semantic replay
validated it against the separately recorded expected head in
`erdos1052-a55-independent-v3-branch-20261206-01-head.md`. The local record
is not an independent witness against coordinated filesystem rollback. The
audited `erdos1052-a55-saved-head-terminal-audit-new.md` certifies that none
of its 193 pending items is already saturated, while three stable items have
an overlap that existing v3 will prune when visited. An exponent-one candidate
survives in the closest continuation and reaches a saturated child. The
independently audited `erdos1052-a55-simple-escape-saturated-child-new.md`
excludes that one hypothetical child: its exhaustive next-row cursor has
three candidates, all ruled out by the generic saturation rule. That result
alone does not close the parent continuation. The audited
`erdos1052-a55-parent-continuation-feasibility-new.md` counts at least
33,342,016 remaining cursor transitions in two disjoint families; its
100,000-transition sample is not a full enumeration. The independently
audited `erdos1052-a55-uniform-multilayer-sieve-new.md` reduces accepted
prime-power rows in that parent suffix to at most 122,287 possibilities
whose bases divide one of 196 fixed successors; the exponent-one subcase has
at most 382. The independently audited
`erdos1052-a55-cyclotomic-divisor-diagnostic-new.md` resolves six components
and excludes 15 shared factors, reducing those bounds to 115,219 and 380;
190 distinct top-layer components remained unresolved. The independently
audited `erdos1052-a55-representative-factor-diagnostic-new.md` resolved one
of five sampled components and left four timed out, reducing the bounds to
114,815 and 378, with 189 components unresolved. A 12-case bounded tranche
then certified six eliminations and left six timeouts unknown. Separately,
four prime cofactors were excluded; the independently audited
`erdos1052-a55-cyclotomic-union-new.md` accounts for their one-record overlap
and gives 180 unresolved components, a 110,507 prime-power-row upper bound
and a 360 prime-row upper bound for this parent suffix. The independently
audited `erdos1052-a55-primitive-cofactor-rigidity-new.md` supersedes that
remaining divisor analysis: all 180 stripped primitive cofactors have exact
compositeness and non-perfect-power certificates, contradicting the necessary
prime-power condition. Its composed replay covers all precursor exclusions,
prime-power candidates and remaining cursor phases, and logically excludes
the complete saved item at index 0. The persisted frontier still records 193
items; this proof leaves 192 logically unexcluded by this certificate alone,
and does not close the other items, all `a=55`, or Erdős 1052. The independent
coverage audit checked that this item is distinct from the three stable items
at indices 36, 59 and 96 already certified for v3 `base_overlap` pruning;
taken together those four exclusions leave 189 of the 193 items without such
a certificate. The independently audited
`erdos1052-a55-next-saturated-child-exclusion-new.md` excludes one hypothetical
child below a different continuation; it does not close that parent item.
The audited `erdos1052-a55-other-continuations-rigidity-census-replay.py`
confirms the other seven continuations have 5, 10, 16, 19, 21, 23 and 26
spare slots. Its complete first-level census of the last continuation has
118 accepted children, of which seven close immediately; 111 remain to be
explored. This census does not close the parent continuation.
None has been removed from the original persisted frontier. The independently
audited `erdos1052-a55-certified-derived-frontier.py` produced the separate,
read-only `checkpoints/a55-certified-derived-frontier-20261206-01.json` with
those four items omitted and 189 ordered items retained. This is a
certificate-backed derived artifact, not an executable search checkpoint.
The independently audited `erdos1052-a55-derived-upper-bound-closures-new.md`
certifies a further 12 distinct whole stable states via the existing exact
abundance bound. This leaves 177 logical items (170 stable states and seven
continuations). The independently audited create-only generator has saved
`checkpoints/a55-certified-derived-frontier-177-20261206-01.json`; like the
189-item artifact, it is non-executable. Neither earlier source was changed.
The independently audited `erdos1052-a55-short-cursor-state-closure-new.md`
exhausts one further whole stable item by an eight-operation DFS through
rows 313, 315 and 317. The independently audited
`erdos1052-a55-three-small-dfs-closures-new.md` then exhausts three further
distinct items in 5, 8 and 5 operations. The independently audited
`erdos1052-a55-two-new-bounded-dfs-closures-new.md` exhausts two further
distinct items in 29 and 22 operations. The independently audited create-only
generator has saved `checkpoints/a55-certified-derived-frontier-171-20261206-01.json`,
containing 164 stable states and seven continuations. It is an immutable,
non-executable derived artifact; the original persisted search checkpoint is
unchanged and no executable 171-item checkpoint has been created.
The independently audited `erdos1052-a55-next-two-bounded-dfs-closures-new.md`
exhausts two further distinct items in 29 and 22 operations. This leaves 169
logical items. The independently audited
`erdos1052-a55-two-lower-bounded-dfs-closures-new.md` exhausts two further
distinct items in 14 and six operations, leaving 167 logical items. The latest
additional independently audited `erdos1052-a55-index159-bounded-dfs-closure-new.md`
exhausts one distinct item in 15 operations, leaving 166 logical items. The
independently audited `erdos1052-a55-index151-bounded-dfs-closure-new.md`
exhausts one further item in seven operations, leaving 165 logical items. The
independently audited create-only artifact
`checkpoints/a55-certified-derived-frontier-167-20261206-01.json` preserves
the 171-item source and records the four exclusions preceding these last two,
leaving 160 states and seven continuations. It is non-executable; the last two
exclusions are incorporated in the independently audited create-only
`checkpoints/a55-certified-derived-frontier-165-20261206-01.json`, with 158
states and seven continuations. Hard process death before publication can leave
a hidden staged temporary file; it does not publish a partial artifact or
modify the source. Neither artifact is an executable search checkpoint.
The independently audited `erdos1052-a55-index134-bounded-dfs-closure-new.md`
closes a further distinct item in 11 operations. This leaves 164 logical items;
the independently audited `erdos1052-a55-index123-bounded-dfs-closure-new.md`
closes one more in 19 operations. The independently audited create-only
`checkpoints/a55-certified-derived-frontier-163-20261206-01.json` records both,
leaving 156 states and seven continuations. It is non-executable and has the
same hidden staged-file housekeeping caveat after a hard crash.
The independently audited `erdos1052-a55-index108-bounded-dfs-closure-new.md`
closes a further distinct item in 22 operations. The independently audited
`checkpoints/a55-certified-derived-frontier-162-20261206-01.json` records that
closure and contains 155 states and seven continuations. It remains immutable
and non-executable, with the same staged-file hard-crash housekeeping caveat.
The independently audited `erdos1052-a55-index88-bounded-dfs-closure-new.md`
closes a further distinct item in 19 operations. The independently audited
`checkpoints/a55-certified-derived-frontier-161-20261206-01.json` records that
closure and contains 154 states and seven continuations. It is non-executable,
with the same staged-file hard-crash housekeeping caveat.
The separately versioned `erdos1052-a55-certified-177-frontier-resumable-bridge.py`
has passed independent static review and its full fixture-only self-test at
SHA-256 `8b53f6cd1f4cd5af6d311df389aa8b3ca7aaf4c24fa6c00419b9dd4ab9aa650a`.
This verifies the 177-item boundary and fixture recovery paths, not a
production search: hard process supervision and a qualified production caller
remain outstanding.
The audited
`erdos1052-smooth-mitm-interval.py` matches the exact saved cursor on an
18,956-transition slice. It materialises that bounded slice before filtering
and is not itself a large-tail accelerator. The independently audited
`erdos1052-smooth-mitm-interval-selective.py` instead counts skipped products
by bisect rank and materialises only interval products; on the same saved
slice it counts 18,956 transitions while materialising 93 interval vectors.
The independently audited `erdos1052-a55-whole-parent-selective-feasibility-new.md`
records that a bounded whole-tail probe exceeded its 25,000 interval-result
quota; this establishes at least 25,001 interval vectors, not full coverage.
The independently audited `erdos1052-a55-smooth-mitm-colex-streaming-new.md`
implements bounded count-only and resumable colex chunks, reproducing the
same saved slice under crash, tamper and quota tests. A 50-second adaptive
count-only attempt stopped incomplete; it reported completed-leaf lower
bounds of 6,768,536,505 consumed and 80,822,042 interval vectors. Its
frontier was independently reconstructed and checked, but its full event
chain and totals were not independently replayed because no event ledger
was emitted. Durable resumable counting remains to be implemented. It has
not covered the whole parent. No item has been removed from the persisted frontier by
these read-only audits. A
separate suffix runner and authority wrapper have passed independent
fixture-only crash and retry audits. A proposed production caller failed
process-lifecycle and recovery review and was replaced by a fail-closed gate;
whole-process supervision and a qualified caller remain outstanding. The local
journal can support cooperative execution but is not a witness against a
coordinated rollback. The independently audited
`erdos1052-a55-process-supervisor-fixture.py` now handles normal leader exit
with live fixture descendants, exact journal state schemas and symlink
rejection. It remains a controlled prototype: arbitrary descendant recovery,
descriptor-bound storage, aggregate OS resource limits and a persistent owner
remain production blockers. The independently audited
`erdos1052-a55-dirfd-journal-fixture.py` protects path operations while its
directory descriptor is retained and fixes a rejected-lock descriptor leak,
but its replaceable lock can split writers, it has no anti-rollback authority,
and hard crashes can leave temporary files. It is not a production journal.
The local
search has not committed a new operation. The fourth exact-state
certificate is not registered in the saved event driver. The independently
audited `erdos1052-a55-event-dfs-production-v3.py` registers all four in an
isolated new driver and passes temporary-fixture tests, but has not resumed a
search and retains the original event-log storage limitation.
The audited standalone `erdos1052-a55-candidate-cursor.py` reproduces the
candidate and tail enumeration incrementally. The independently audited
`erdos1052-a55-cursor-ledger.py` adds rooted atomic transitions and crash
tests. The experimental `erdos1052-a55-event-dfs-adapter.py` passes bounded
small-case and crash tests but cannot run the saved frontier: production
bindings, resource/event linkage and efficient log replay remain unfinished.

The independently audited `erdos1052-moving-sink-vanishing-loss-obstruction-new.md`
constructs local reciprocal blocks with unbounded return valuation, fixed
dyadic cost, abundance approaching one and vanishing proportional logarithmic
loss. Thus neither a fixed abundance charge nor a proportional log-loss
bound can be justified at the sink alone. The construction is not a family of
unitary perfect numbers; a global argument must use additional ancestry or
closure constraints.

The independently reviewed `erdos1052-wiki-boundary-depth-synthesis-new.md`
combines indexed LTS results with the simple forest: writing K for the number
of repeated odd bases plus simple terminals and d for maximum simple depth,
it bounds v₂(N) in terms of K and d. An unbounded-v₂ family therefore has
either unbounded K, or bounded K and unbounded depth. On the latter branch,
the odd divisor complexity of every repeated exponent and of v₂(N) is also
uniformly bounded in terms of K. Neither parameter is known uniformly
bounded. The attributed primitive-divisor and counting inputs have compiled
locally, as have the boundary-shift, component-valuation and bounded-prime-support
inputs, all independently reviewed with standard Lean axioms.
The independently audited `erdos1052-boundary-depth-card.lean` kernel-checks
the finite injection and the composition with the bounded-support result,
under explicit terminal-choice, ancestry-recovery and support-decomposition
hypotheses. The separately reviewed `erdos1052-actual-simple-terminal-depth.lean`
constructs the terminal, ancestry level and recovery data for the canonical
simple-supplier graph, and proves its corresponding cardinal bound. The
independently audited `erdos1052-actual-simple-terminal-adapter.lean` identifies
those terminals with the divisibility terminals and proves support
decomposition. `erdos1052-actual-boundary-depth-composition.lean` composes the
actual graph bound with the accepted bounded-support theorem, with standard
Lean axioms. It assumes bounds on the selected ancestry levels and boundary
width; it does not prove either uniformly.
The independently reviewed `erdos1052-bounded-boundary-transverse-depth-new.md`
applies the earlier bounded-repeat, bounded-off-path finiteness theorem: on
an unbounded-v₂ sequence with bounded K, the number of simple vertices off
every single path must grow without bound. A quantitative corollary yields
two increasingly long disjoint simple arms, in separate components or at a
fork. This repackages the earlier finiteness result; it leaves both the
two-tail and unbounded-boundary branches open.
The independently reviewed `erdos1052-bounded-boundary-tail-or-exponent-dichotomy-new.md`
combines earlier limiting-tail and overlap results: in the bounded-boundary
case, either a fixed repeated prime has an unbounded exponent, or at least
two limiting unary tails become pure and their rational product forces the
documented merged-position density. Both alternatives remain possible.
The independently reviewed `erdos1052-fixed-source-boundary-saving-new.md`
injects primitive layers of a repeated source into the boundary excluding the
source. For even exponent e=2^s m this strengthens the bound to
tau(m)≤K−1 and Ω(m)≤K−2; for odd e it gives tau(e)≤K and Ω(e)≤K−1.
It does not exclude growing powers of two or a moving odd exponent prime.
The independently reviewed `erdos1052-boundary-two-fixed-source-exponent-new.md`
gives an effective bound when K=2 and the repeated base p is fixed: the
binary seed is p^H with H=1 except for (a,p,H)=(3,3,2), and the repeated
exponent is respectively <3p or <54. The earlier bounded-off-path finiteness
result already gives qualitative finiteness at K=2; this adds explicit
fixed-source structure, not a resolution of K=3 or the general case.
The independently reviewed `erdos1052-prime-tail-residue-overlap-new.md`
strengthens the even-tail dyadic-denominator overlap rate in specified
modulo-3 and modulo-5 classes. For two tails, the improvement applies when
3 does not divide the reduced product numerator; all cases where it does
retain the earlier generic bound. Infinite tails are not excluded.
The independently reviewed `erdos1052-prime-tail-dyadic-carry-new.md` gives
additional necessary 2-adic carry congruences for two consecutive equality
residuals on even h≥4 pure tails. A unique minimum creation cost among the
untouched tails would sharpen the block bound, but that uniqueness is not
proved and tied costs remain possible.
The independently reviewed `erdos1052-unbounded-boundary-budget-dichotomy-new.md`
expresses boundary width as repeated bases plus external simple roots plus
simple branching excess. It bounds charged terminals by total repeated
exponent mass and Mersenne terminals by their dyadic cost. Thus an unbounded
boundary forces many repeated bases, many Mersenne terminals, or unbounded
repeated-exponent mass. This still does not rule out any of the three.
The independently reviewed `erdos1052-two-resource-boundary-layer-budget-new.md`
recasts this in actual boundary variables as 2K≤2M+3E_R and derives L≤M+E_R
for the selected primitive-layer count L. This is a direct synthesis of the
bookkeeping; an earlier weighted residual-cut result is stronger in its scope.
The independently reviewed `erdos1052-mersenne-terminal-prime-index-cost-new.md`
applies the earlier prime-index terminal cost to this boundary budget: if
Mersenne terminals dominate, then a grows at least on the order of K² log K.
The note supplies explicit elementary constants; the underlying prime-index
cap and asymptotic terminal count were already recorded in
`erdos1052-pratt-replenishment.md`.
The independently reviewed `erdos1052-bounded-local-boundary-deep-chain-new.md`
exhibits an exact 12-prime simple chain with one local terminal and one local
repeated sink, and an exact simple binary-seed occurrence at the root. Its
global boundary is unknown: neither the rest of the seed nor the repeated
column has been completed. A separate arbitrary-depth open-root construction
is conditional on Dickson's conjecture; it is not an unconditional family
of unitary perfect numbers.

An abstract ledger or a local prime-row fragment is not a unitary perfect
number. A finite enumeration cannot establish the unrestricted theorem.
