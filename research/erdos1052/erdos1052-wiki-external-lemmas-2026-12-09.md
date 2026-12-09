# Wiki search: external lemmas that might help the uniform-v₂ leaf (2026-12-09)

Question: are there proved lemmas from *other* problems on
https://wiki.lefttosolve.com that can be adapted toward the single open
leaf `...R1.H2.R3.H2.R1.H3.R1.H2.R1.H2` (a uniform bound on `v₂(n)` for
unitary perfect `n` with a repeated odd prime)?

Method: API searches over several query families (finiteness criteria,
Egyptian/product equations, cyclotomic layers, primitive divisors,
logarithmic forms, S-unit equations, Dickson/WQO finiteness, digraph SCCs),
then inspection of the declaration records (`/api/decl/<id>`) for the
survivors.  PR #228887 was open at the time of the search.

## Bottom line

No external lemma closes the leaf.  The strongest borrowable asset is a
**fully formalized Baker–Feldman lower bound for linear forms in logarithms
of primes** (from Erdős 240), which can replace the *external* Matveev
citations in fixed-support steps of the research notes.  Its constants
depend on the finite prime set, so it does not apply uniformly when the
support grows with `n` — which is exactly the open leaf's regime.  The
remaining external items are formalization aids (Euler-product tails,
primitive-divisor order facts, sink-SCC existence), not new bounds.

## Candidates

### 1. Baker–Feldman lower bound for prime logarithms (Erdős 240, strongest)

- Upstream file: `proofs/Erdos240.erdos_240.variants.tijdeman_finite.R1.H1.lean`
  (250,377 bytes, on `lefttosolve2/open-math-agents@main`), namespace
  `BakerFeldman`, theorem `BakerFeldman.baker_feldman_H1`:

  ```lean
  ∀ S : Finset ℕ, (∀ p ∈ S, p.Prime) → ∃ C c : ℝ, 0 < C ∧ 0 < c ∧
    ∀ (b : ℕ → ℤ) (B : ℝ), 2 ≤ B → (∀ p ∈ S, |(b p : ℝ)| ≤ B) →
      (∃ p ∈ S, b p ≠ 0) →
      c * B ^ (-C) ≤ |∑ p ∈ S, (b p : ℝ) * Real.log p|
  ```

- The proof is self-contained (Feldman block polynomials, Siegel's lemma,
  Hermite–Schwarz extrapolation); no `sorry`, no extra axioms beyond the
  standard ones asserted by the merged checker.
- Wiki decl for the step hypothesis: 930126 (status `solved` as a reduction
  node); the proof file is the usable source.  The theorem itself is not
  surfaced by name search, so cite the GitHub file and keep its credit line
  when copying.
- **Adaptation path.**  Several research notes invoke Matveev/Yu bounds in
  prose for forms over a *fixed* finite set of ordinary primes (after the
  carrier/telescope elimination of moving primes).  Those analytic steps
  could be replaced by this formalized theorem, after rewriting composite
  bases as prime-logarithm combinations.  This is a formalization gain for
  fixed-support branches.
- **Obstruction to the uniform leaf.**  `C` and `c` depend on `S` (in the
  proof, on `m = |S|` and on `α = Σ log p`).  Taking `S = support(n)` makes
  the lower bound degrade with `n`, so it cannot contradict the upper
  bounds that shrink like `1/q_last` for large `a`.  No uniform-in-`|S|`
  version was found on the wiki.

### 2. S-unit finiteness for two-term equations (Erdős 931 / abc files)

- Decl 1240365 `OMA.SUnit.main` (proved): for every finite `S`, the set of
  coprime positive pairs `(s,e)` with prime factors of `s*e*(s+e)` contained
  in `S` is finite.  Source file (97,314 bytes):
  `proofs/Erdos931.erdos_931.variants.additional_condition.R2.H1.lean`;
  the same namespace/proof is reused in the abc files
  (`proofs/ABC.abc.R1.H1.lean`, decl 62).
- **Adaptation path.**  In a fixed-support subcase, a successor equation
  `p^e + 1 = (S-smooth)` with fixed prime `p ∈ S` is the pair `(p^e, 1)`,
  hence finite in `e`.  This could formalize fixed-support successor bounds
  without an external citation.
- **Obstruction.**  `S` must be fixed independently of `n`.  In the residual
  leaf the support grows (seed primes of `2^a+1`, moving large rows), so the
  theorem does not apply uniformly.

### 3. Dickson/WQO finiteness for bounded prime support (OEIS A046061)

- Decl 537887 `BoundedMultiperfect.finite` (proved): multiperfect `n` whose
  prime factors are all `≤ B` form a finite set.  Proof idea: exponent
  vectors in `ℕ^(B+1)` are well-quasi-ordered, so two are comparable; the
  companion lemma (decl 537886) says comparable ordinary multiperfect
  numbers are equal.
- **Why it does not adapt.**  The analogue of `eq_of_dvd` is false for
  unitary perfect numbers: `6 ∣ 60` and both are unitary perfect.  Fixed
  support finiteness for UPNs already follows from the bounded-cardinality
  product lemmas (wiki decls 98506 and 99929, both in the 1052 tree).
- **Obstruction.**  Requires a uniform bound on the primes themselves,
  stronger than the leaf and not available (seed primes grow with `a`).

### 4. Euler-product and reciprocal-tail estimates (several problems)

- Decl 230484 `Green46EulerProduct.eulerProduct_le_zeta_bound` (Green 46):
  `eulerProduct N σ ≤ 1 + 1/(σ-1)` for `σ > 1`.
- Decl 546387 `EulerTail.finite_product` (OEIS A070237): for primes `p > L`
  and `2K ≤ L`, `∏ (1 + (((p/(p-1))^K - 1)/p)) ≤ exp(2K/L)`.
- Decl 1245547 `Erdos13CoprimeSieve.plus_product_le` (Erdős 13):
  `∏_{p ∈ P, p ≤ X} (1 + 1/p) ≤ 2(1 + 4 log X)`.
- Decl 160551 `E387Selberg.sum_inv_primeFactors_subset_le` (Erdős 387) and
  decl 767514 `EnotsWolleyCofactors.sum_supported_reciprocal_powers_le`
  (OEIS A338059): reciprocal mass of integers supported on a fixed prime set
  is bounded by the corresponding Euler product.
- **Adaptation path.**  Clean formalized tail estimates for the large-row /
  large-prime abundance losses used in width arguments.
- **Obstruction.**  These bound *tails*; the uniform leaf needs a contradiction
  from the whole product, and the existing notes already carry such estimates
  in prose.  No new uniform input.

### 5. Primitive-divisor / cyclotomic order facts

- Decl 971792 `...primitiveRoot_of_dvd_cyclotomicEval` (OEIS A2326, proved):
  if `p | Φ_d(2)` and `d < p`, then `2` has exact order `d` modulo `p`.
  A short, reusable route to "layer prime ⇒ order exactly `d`" in the
  generic case.
- Decl 217970 `two_pow_totient_le_four_mul_cyclotomic` (Erdős 977 Stewart):
  `2^{φ(n)} ≤ 4 Φ_n(2)`.  A lower bound on layer *values*, useful for size
  bookkeeping; it does not lower-bound an individual prime divisor.
- Decl 1314360 `H1Bang.zsigmondy` (OEIS A261862): Bang's theorem for base 2.
  Its file states the argument was taken from an Erdős 1052 proof on main,
  so this is reverse borrowing, not a new external input.
- The 1052 tree already has the stronger internal form
  `PrimitiveDivisors.characteristic_order` (decl 863182):
  `ordCompl[p] d = orderOf (2 : ZMod p)` whenever `p | Φ_d(2)`.
- **Obstruction.**  Layer-prime existence/ordering is already available;
  the leaf's difficulty is paying for the layers simultaneously, not
  producing them.

### 6. Sink SCC in a finite digraph (OPG directed cycles)

- Decl 1057897 `...sink_component` (proved): every finite digraph has a
  nonempty closed strongly connected set.
- **Adaptation path.**  A clean formalization of "terminal SCC exists" for
  the payment graph.
- **Obstruction.**  Genuine solutions have sink SCCs (`90`: `{3,5}`;
  Wall's number has a 4-cycle), so existence gives no bound.  The same
  applies to decl 308122 `functional_periodic` (iterates of a finite map
  eventually repeat).

### 7. Ordinary sigma vs unitary sigma (OEIS A097703)

- Decl 559933 `Deldor14.Unitary.sigma_eq_iff` (proved):
  `σ(n) = σ*(n) ↔ Squarefree n`.
- **Adaptation path.**  Only relevant to the already-solved squarefree
  classification route; no uniform input for the nonsquarefree leaf.

## Negative results of the search

- No formalized **Yu p-adic logarithmic-form bound** was found (the notes'
  p-adic steps still rest on external citations).
- No formalized **Subspace theorem** was found.
- No uniform-in-support-size Baker/Matveev statement was found; the
  Erdős 240 theorem's constants depend on the support.

## Net assessment

Borrowable now, in order of value:

1. **Baker–Feldman** (Erdős 240) to replace prose Matveev citations in
   fixed-support formalizations.
2. **SUnit finiteness** (Erdős 931/abc) for fixed-support exponential
   Diophantine steps.
3. Euler-tail / primitive-divisor / sink-SCC lemmas as formalization aids.

None of these touches the uniform leaf: each needs the support fixed, and
the leaf is precisely the statement that no such fixed support exists.
Closing it still requires a new global argument bounding the width (or the
non-seed weight) uniformly in `a`.

## Follow-up: S-unit adaptation test (subagent, 2026-12-09)

The S-unit theorem (decls 1240303/1240365) adapts cleanly to fixed-support
successor equations: for fixed odd prime $q$ and fixed finite $S_0$,
$q^f+1=2^c\prod_{r\in S_0} r^{A_r}$ encodes as $(s,e)=(q^f,1)$ with
$S=S_0\cup\{2,q\}$, so $f$ (hence $c,A_r$) is bounded in terms of $(q,S_0)$.

It does *not* adapt to the boundary-three dyadic equation
$q^{2^t}+1=2p^A$ uniformly: the required support is exactly $\{2,p,q\}$,
but $p\equiv1\pmod{2^{t+1}}$ forces $p$ (and the support) to move with $t$.
A check over prime $q\le200$, $t\le3$ found 34 local solutions using 34
distinct supports, with $p$ up to $31{,}129{,}845{,}205{,}681$.  The
obstruction is quantifier order: decl 1240365 is
$\forall\,\text{fixed }S\ \exists M(S)$, while the leaf needs
$\exists A\ \forall\,\text{UPN }n\ v_2(n)\le A$; substituting
$S=S_n$ is not licensed, and $M(S)$ grows with $|S|$, $\max S$, $\prod S$
in the proof.  Seed primes of $2^a+1$ likewise keep appearing (38 distinct
odd primes for $a\le30$, max $15{,}790{,}321$ at $a=28$).

## Follow-up: Dickson/WQO and Euler-tail adaptation test (subagent, 2026-12-09)

Dickson dies at its key lemma: the ordinary-multiperfect argument uses
`m ∣ n → m = n` (decl 537886), but for unitary $\sigma^*$ exact arithmetic
gives $6\mid60$ and $6\mid90$ with $6,60,90$ all unitary perfect — indeed
$6$ and $90$ share $a=1$, $T_1=4/3$ and support inside $\{2,3,5\}$, so the
failure already occurs at fixed $a$, fixed $T_a$ and bounded support.  The
only salvage (same exact support + coordinatewise exponents ⇒ equality of
abundances forces equal exponents, then Dickson) proves fixed-support
finiteness, which is already in the tree in stronger form (decls 98488,
897810, 99929, 98506; bounded width $\iff$ the missing uniform bound).
WQO over all primes fails anyway (primes form an antichain).

For Euler tails, testing eq. (5) of
`erdos1052-binary-transfer-support-tail.md`
($\sum_{d\in\mathcal U_S} J(d)/d = \prod_{q\in S}(1+1/((1-2/q)(q-1)))\ll e^M$):
no listed lemma proves it as-is.  Decls 160551/767514 lack the weight
$J(d)$ (at $q=3$ the eq. (5) local factor is $2.5$ versus their $1.5$) and
the $e^{O(M)}$ conclusion; a corollary loses $e^M\to e^{3M}$ (harmless for
that note's qualitative use), while the sharp route is the direct
multiplicative identity.  Decl 230484 needs $\sigma>1$ (eq. (5) needs
$\sigma=1$), decl 546387 is large-prime only with $1+O(K/p^2)$ factors, and
decl 1245547 concludes in terms of $\max P$, not $e^{CM}$.  Even formalized,
that step assumes $\sum_{q\in S}1/q\le M$ and does not touch the uniform
leaf.

## Follow-up: Baker–Feldman adaptation test (subagent, 2026-12-09)

Dependence: in `baker_feldman_core` every parameter except the chosen `u`
is an explicit function of `(n, α, u)` with `α = 1 + Σ log p_i`; `u` is only
known to satisfy `C_poly * u^(n+1) <= 2^u`, with no proved upper bound in
terms of `(n,α)`.  For every admissible `u` the constructed
`C_core >= α * C_poly^(2n+1)`, `log B_0 ≳ α^(2n+2)`, and the packaged `c` is
an unquantified finite minimum over small coefficients.  So BH1 proves no
upper bound on `C(S)` or `-log c(S)` in terms of `(n,α)`.

Fixed-support use works.  In `erdos1052-width5-three-growing-repeated.md`
the smooth-successor step has a genuinely fixed prime set
`S = {2} ∪ primes(F_i)`; expanding `Λ*` over `S` gives coefficients
`O_F(T^4)`, and BH1 yields `c_S B^(-C_S) <= |Λ*| < Δ/p`, hence
`log p = O_{F,S}(1 + log T)` — the same qualitative conclusion as the cited
Matveev step, with worse fixed constants.  A Lean interface scratch
(`width5_fixed_support_interface`, `width5_fixed_support_log_bound`)
compile-checked with only standard axioms; the expansion/nonvanishing/
upper-bound inputs remain 1052-side hypotheses.

Moving-prime use does not: if `S` contains a prime `p → ∞`, then
`α ≳ log p`, and BH1's `∀S ∃C,c` gives no rate; the comparison needed is
Matveev-shaped control of `C(S_p), -log c(S_p)` in terms of `(r, α)`.
The missing quantitative lemma is a uniform prime-log bound of the form
`|Σ b_i log q_i| ≥ exp(-A_r ∏(1+log q_i) · log(2B))` (or
`C(S), -log c(S) ≤ A_r(1+α(S))^{κ_r}` with explicit `A_r, κ_r`), including a
quantitative small-coefficient case.  BH1 as stated/constructed does not
provide it, so it cannot replace the moving-base Matveev steps and does not
narrow the uniform leaf.
